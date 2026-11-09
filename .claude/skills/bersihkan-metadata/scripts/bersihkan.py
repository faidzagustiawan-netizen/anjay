"""Bersihkan metadata pribadi dari berkas skripsi.

Format: DOCX/XLSX/PPTX, PDF, JPG/JPEG, PNG, dan teks polos
(MD/TXT/HTML/TEX/CSV/BIB: hanya karakter tak terlihat dan spasi eksotis).
Deteksi karakter tak terlihat memakai Lapis A watermarks-remover (lapis_a/).
Berkas asli tidak pernah ditimpa: hasil ditulis sebagai <nama>_bersih.<ext>
(atau ke --keluaran). Teks isi dokumen tidak diubah, kecuali karakter tak
terlihat sisa copy-paste (zero-width, kontrol bidi, tag Unicode) dan spasi
eksotis yang diganti spasi biasa.

Pemakaian:
    python bersihkan.py BERKAS... [--periksa] [--keluaran FOLDER] [--penulis NAMA]

--periksa   hanya laporkan temuan, tidak menulis berkas apa pun
--penulis   isi kolom penulis dengan nama ini (bawaan: dikosongkan)
"""
from __future__ import annotations

import argparse
import io
import re
import struct
import sys
import zipfile
from pathlib import Path

# Karakter yang dibuang dari teks: zero-width, word joiner, BOM, soft hyphen,
# kontrol arah teks (bidi), dan karakter tag Unicode.
TAK_TERLIHAT = re.compile(
    "[​‌‍⁠﻿­‪-‮⁦-⁩\U000e0000-\U000e007f]"
)
# Spasi eksotis diganti spasi biasa. NBSP (U+00A0) sengaja dipertahankan
# karena sering dipakai sah, mis. "Gambar 3.1" agar tidak terpisah baris.
# Lintasan kedua sesudah Lapis A: sama dengan TAK_TERLIHAT tanpa ZWJ (U+200D),
# karena ZWJ yang sah di dalam emoji sudah dinilai Lapis A. Kontrol bidi tetap
# dibuang semua: tidak ada pemakaian sah dalam naskah berbahasa Indonesia.
TAK_TERLIHAT_SISA = re.compile(
    "[​‌⁠﻿­‪-‮⁦-⁩󠀀-󠁿]"
)
SPASI_EKSOTIS = re.compile("[ -   　]")

PRIVATE_USE = re.compile("[-\U000f0000-\U0010fffd]")

JALUR_LOKAL = re.compile(r"(?i)(?:file:///)?[A-Z]:[\\/](?:Users|Documents and Settings)[\\/][^\"<>\s]+")


try:
    # Lapis A watermarks-remover: daftar karakter tak terlihat yang lebih
    # lengkap (pemilih varian liar, filler Hangul, karakter cadangan, dsb.)
    # dan tetap mempertahankan ZWJ emoji serta penghubung aksara yang sah.
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from lapis_a.text_unicode import clean_text as _lapis_a_clean
except Exception:  # modul hilang: pakai regex bawaan
    _lapis_a_clean = None


def bersihkan_teks(s: str) -> tuple[str, int, int]:
    if _lapis_a_clean is not None:
        # normalize_spaces=False: spasi ditangani SPASI_EKSOTIS di bawah supaya
        # NBSP tetap dipertahankan.
        # Karakter Private Use (U+E000-F8FF) dilindungi: Word memakainya untuk
        # simbol font Symbol/Wingdings (bullet, centang). Teks dipotong di
        # karakter itu, tiap potongan dibersihkan, lalu disambung lagi.
        bagian = PRIVATE_USE.split(s)
        pemisah = PRIVATE_USE.findall(s)
        n1 = 0
        bersih = []
        for potong in bagian:
            potong, st = _lapis_a_clean(potong, normalize_spaces=False)
            n1 += st["removed_count"]
            bersih.append(potong)
        s = bersih[0] + "".join(p + b for p, b in zip(pemisah, bersih[1:]))
        s, n1b = TAK_TERLIHAT_SISA.subn("", s)
        n1 += n1b
    else:
        s, n1 = TAK_TERLIHAT.subn("", s)
    s, n2 = SPASI_EKSOTIS.subn(" ", s)
    return s, n1, n2


# ---------------------------------------------------------------- teks polos

FORMAT_TEKS = (".md", ".txt", ".html", ".htm", ".tex", ".csv", ".bib")


def proses_teks(data: bytes) -> tuple[bytes, list[str]]:
    try:
        teks = data.decode("utf-8-sig")
    except UnicodeDecodeError:
        raise ValueError("bukan teks UTF-8")
    bom = data.startswith(b"\xef\xbb\xbf")
    crlf = "\r\n" in teks
    hasil, a, b = bersihkan_teks(teks)
    temuan: list[str] = []
    if bom:
        temuan.append("BOM UTF-8 di awal berkas dibuang")
    if a:
        temuan.append(f"{a} karakter tak terlihat dibuang dari teks")
    if b:
        temuan.append(f"{b} spasi eksotis diganti spasi biasa")
    for p in sorted(set(JALUR_LOKAL.findall(hasil))):
        temuan.append(f"PERLU TINDAKAN: jalur lokal di teks: {p}")
    if crlf:
        hasil = hasil.replace("\r\n", "\n").replace("\n", "\r\n")
    return hasil.encode("utf-8"), temuan


# ---------------------------------------------------------------- OOXML

def _kosongkan_tag(xml: str, tag: str, nilai: str = "") -> tuple[str, bool]:
    pola = re.compile(rf"(<{tag}(?:\s[^>]*)?>)(.*?)(</{tag}>)", re.S)
    m = pola.search(xml)
    if not m or m.group(2) == nilai:
        return xml, False
    return pola.sub(lambda m: m.group(1) + nilai + m.group(3), xml, count=1), True


def proses_ooxml(data: bytes, penulis: str) -> tuple[bytes, list[str]]:
    temuan: list[str] = []
    zin = zipfile.ZipFile(io.BytesIO(data))
    keluar = io.BytesIO()
    zout = zipfile.ZipFile(keluar, "w", zipfile.ZIP_DEFLATED)
    jml_tak_terlihat = jml_spasi = 0

    for info in zin.infolist():
        isi = zin.read(info.filename)
        nama = info.filename

        if nama == "docProps/core.xml":
            xml = isi.decode("utf-8")
            for tag, nilai in [("dc:creator", penulis), ("cp:lastModifiedBy", penulis),
                               ("cp:revision", "1"), ("cp:keywords", ""),
                               ("dc:description", ""), ("cp:category", ""),
                               ("cp:contentStatus", "")]:
                xml, ubah = _kosongkan_tag(xml, tag, nilai)
                if ubah:
                    temuan.append(f"properti {tag} diganti")
            isi = xml.encode("utf-8")

        elif nama == "docProps/app.xml":
            xml = isi.decode("utf-8")
            for tag in ["Company", "Manager", "HyperlinkBase"]:
                xml, ubah = _kosongkan_tag(xml, tag)
                if ubah:
                    temuan.append(f"properti {tag} dikosongkan")
            xml, ubah = _kosongkan_tag(xml, "TotalTime", "0")
            if ubah:
                temuan.append("waktu total penyuntingan direset")
            isi = xml.encode("utf-8")

        elif nama == "docProps/custom.xml":
            temuan.append("properti kustom dokumen dihapus")
            continue  # dibuang; referensinya dirapikan di bawah

        elif nama.endswith(".xml") and nama.startswith(("word/", "xl/", "ppt/")):
            xml = isi.decode("utf-8")
            if nama in ("word/comments.xml",) or nama.startswith(("xl/comments", "ppt/comments")):
                n = len(re.findall(r"<w:comment\b|<comment\b|<p:cm\b", xml))
                if n:
                    temuan.append(f"PERLU TINDAKAN: {n} komentar ada di {nama} (hapus lewat Word: Review > Delete All Comments)")
            if nama == "word/document.xml":
                ins = len(re.findall(r"<w:ins\b", xml))
                dele = len(re.findall(r"<w:del\b", xml))
                if ins or dele:
                    temuan.append(f"PERLU TINDAKAN: tracked changes ({ins} sisipan, {dele} hapusan) — terima/tolak dulu di Word")
            for p in set(JALUR_LOKAL.findall(xml)):
                temuan.append(f"PERLU TINDAKAN: jalur lokal di {nama}: {p}")
            if nama in ("word/document.xml", "word/footnotes.xml", "word/endnotes.xml") \
                    or nama.startswith(("word/header", "word/footer", "xl/sharedStrings", "ppt/slides/slide")):
                xml, a, b = bersihkan_teks(xml)
                jml_tak_terlihat += a
                jml_spasi += b
            isi = xml.encode("utf-8")

        elif nama.endswith(".rels"):
            xml = isi.decode("utf-8")
            for p in set(JALUR_LOKAL.findall(xml)):
                temuan.append(f"PERLU TINDAKAN: tautan ke berkas lokal ({nama}): {p}")
            if "docProps/custom.xml" in xml:
                xml = re.sub(r"<Relationship[^>]*docProps/custom\.xml[^>]*/>", "", xml)
            isi = xml.encode("utf-8")

        elif nama == "[Content_Types].xml":
            xml = isi.decode("utf-8")
            xml = re.sub(r"<Override[^>]*/docProps/custom\.xml[^>]*/>", "", xml)
            isi = xml.encode("utf-8")

        zout.writestr(info, isi)

    zout.close()
    if jml_tak_terlihat:
        temuan.append(f"{jml_tak_terlihat} karakter tak terlihat dibuang dari teks")
    if jml_spasi:
        temuan.append(f"{jml_spasi} spasi eksotis diganti spasi biasa")
    return keluar.getvalue(), temuan


# ---------------------------------------------------------------- PDF

def proses_pdf(jalur: Path, tujuan: Path | None, penulis: str) -> list[str]:
    import fitz  # PyMuPDF

    temuan: list[str] = []
    doc = fitz.open(jalur)
    meta = {k: v for k, v in (doc.metadata or {}).items() if v and k not in ("format", "encryption")}
    for k, v in meta.items():
        temuan.append(f"metadata {k}: {v!r} dibuang")
    if doc.get_xml_metadata():
        temuan.append("metadata XMP dibuang")
    n_anot = sum(1 for hal in doc for a in hal.annots() if a.type[1] in ("Text", "FreeText", "Highlight"))
    if n_anot:
        temuan.append(f"PERLU TINDAKAN: {n_anot} anotasi/komentar di halaman (tidak dihapus otomatis)")
    if tujuan:
        # Semua kolom harus disebut eksplisit; kolom yang tidak disebut
        # dibiarkan PyMuPDF apa adanya.
        doc.set_metadata({k: "" for k in ("title", "author", "subject", "keywords", "creator",
                                          "producer", "creationDate", "modDate", "trapped")}
                         | ({"author": penulis} if penulis else {}))
        doc.del_xml_metadata()
        # garbage=4 + clean menulis ulang seluruh berkas, sehingga byte
        # metadata lama tidak tertinggal di akhir berkas.
        doc.save(tujuan, garbage=4, deflate=True, clean=True)
    doc.close()
    return temuan


# ---------------------------------------------------------------- JPEG

def _orientasi_exif(app1: bytes) -> int:
    if not app1.startswith(b"Exif\0\0"):
        return 1
    t = app1[6:]
    end = "<" if t[:2] == b"II" else ">"
    off = struct.unpack(end + "I", t[4:8])[0]
    n = struct.unpack(end + "H", t[off:off + 2])[0]
    for i in range(n):
        e = t[off + 2 + 12 * i: off + 14 + 12 * i]
        if struct.unpack(end + "H", e[:2])[0] == 0x0112:
            return struct.unpack(end + "H", e[8:10])[0]
    return 1


def proses_jpeg(data: bytes) -> tuple[bytes, list[str]]:
    temuan: list[str] = []
    if data[:2] != b"\xff\xd8":
        raise ValueError("bukan JPEG")
    keluar = bytearray(b"\xff\xd8")
    i = 2
    orientasi = 1
    while i < len(data):
        if data[i] != 0xFF:
            raise ValueError("struktur JPEG rusak")
        penanda = data[i + 1]
        if penanda == 0xDA:  # awal data gambar: salin sisanya apa adanya
            keluar += data[i:]
            break
        panjang = struct.unpack(">H", data[i + 2:i + 4])[0]
        seg = data[i:i + 2 + panjang]
        isi = seg[4:]
        buang = False
        if penanda == 0xE1:  # APP1: EXIF atau XMP
            orientasi = max(orientasi, _orientasi_exif(isi))
            buang = True
            temuan.append("EXIF dibuang" if isi.startswith(b"Exif") else "XMP dibuang")
        elif penanda == 0xED:
            buang = True
            temuan.append("IPTC/Photoshop dibuang")
        elif penanda == 0xFE:
            buang = True
            temuan.append("komentar JPEG dibuang")
        elif 0xE3 <= penanda <= 0xEF and penanda != 0xEE:
            buang = True
            temuan.append(f"segmen APP{penanda - 0xE0} dibuang")
        if not buang:  # APP0 JFIF, APP2 ICC, APP14 Adobe, tabel, dll. dipertahankan
            keluar += seg
        i += 2 + panjang

    if orientasi != 1:
        # Tanpa EXIF, foto berorientasi miring akan tampil terbalik. Putar
        # piksel sesuai orientasi lalu simpan ulang (kualitas tinggi).
        from PIL import Image, ImageOps
        im = ImageOps.exif_transpose(Image.open(io.BytesIO(data)))
        buf = io.BytesIO()
        icc = im.info.get("icc_profile")
        im.save(buf, "JPEG", quality=95, subsampling=0, **({"icc_profile": icc} if icc else {}))
        temuan.append(f"orientasi EXIF {orientasi} diterapkan ke piksel (disimpan ulang, kualitas 95)")
        return buf.getvalue(), temuan
    return bytes(keluar), temuan


# ---------------------------------------------------------------- PNG

PNG_BUANG = {b"tEXt", b"zTXt", b"iTXt", b"eXIf", b"tIME"}


def proses_png(data: bytes) -> tuple[bytes, list[str]]:
    sig = b"\x89PNG\r\n\x1a\n"
    if not data.startswith(sig):
        raise ValueError("bukan PNG")
    temuan: list[str] = []
    keluar = bytearray(sig)
    i = 8
    while i < len(data):
        n = struct.unpack(">I", data[i:i + 4])[0]
        jenis = data[i + 4:i + 8]
        potong = data[i:i + 12 + n]
        if jenis in PNG_BUANG:
            kunci = data[i + 8:i + 8 + min(n, 40)].split(b"\0")[0].decode("latin-1", "replace")
            temuan.append(f"chunk {jenis.decode()} dibuang" + (f" ({kunci})" if jenis != b"tIME" else ""))
        else:
            keluar += potong
        i += 12 + n
        if jenis == b"IEND":
            break
    return bytes(keluar), temuan


# ---------------------------------------------------------------- utama

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("berkas", nargs="+", type=Path)
    ap.add_argument("--periksa", action="store_true", help="hanya laporan, tidak menulis berkas")
    ap.add_argument("--keluaran", type=Path, help="folder hasil (bawaan: di samping berkas asli)")
    ap.add_argument("--penulis", default="", help="nama penulis yang dipasang (bawaan: kosong)")
    a = ap.parse_args()

    gagal = 0
    if a.periksa:
        print("Mode periksa: belum ada yang diubah; daftar di bawah adalah yang AKAN dibersihkan.")
    for jalur in a.berkas:
        ext = jalur.suffix.lower()
        print(f"\n== {jalur}")
        if not jalur.is_file():
            print("  ! berkas tidak ditemukan")
            gagal += 1
            continue
        folder = a.keluaran or jalur.parent
        tujuan = folder / f"{jalur.stem}_bersih{jalur.suffix}"
        try:
            if ext == ".pdf":
                if not a.periksa:
                    folder.mkdir(parents=True, exist_ok=True)
                temuan = proses_pdf(jalur, None if a.periksa else tujuan, a.penulis)
            else:
                data = jalur.read_bytes()
                if ext in (".docx", ".xlsx", ".pptx", ".docm"):
                    hasil, temuan = proses_ooxml(data, a.penulis)
                elif ext in (".jpg", ".jpeg"):
                    hasil, temuan = proses_jpeg(data)
                elif ext == ".png":
                    hasil, temuan = proses_png(data)
                elif ext in FORMAT_TEKS:
                    hasil, temuan = proses_teks(data)
                else:
                    print(f"  ! format {ext} tidak didukung")
                    gagal += 1
                    continue
                if not a.periksa:
                    folder.mkdir(parents=True, exist_ok=True)
                    tujuan.write_bytes(hasil)
        except Exception as e:  # satu berkas gagal tidak menghentikan yang lain
            print(f"  ! gagal: {e}")
            gagal += 1
            continue

        for t in temuan or ["tidak ada metadata pribadi yang ditemukan"]:
            print(f"  - {t}")
        if not a.periksa:
            print(f"  => {tujuan}")
    return 1 if gagal else 0


if __name__ == "__main__":
    sys.exit(main())
