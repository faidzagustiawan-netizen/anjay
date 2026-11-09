#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""periksa.py - pemindai awal (pre-scan) naskah skripsi berbahasa Indonesia.

SIFAT ALAT INI:
  - DETEKTOR, bukan pengoreksi. Skrip ini TIDAK PERNAH menulis atau mengubah
    berkas naskah. Satu-satunya keluaran adalah laporan ke stdout.
  - Semua temuan berstatus KANDIDAT. Keputusan akhir ada pada penulis; Claude
    memakai keluaran ini sebagai daftar periksa, bukan sebagai vonis.
  - Tidak ada dependensi eksternal. Hanya pustaka standar Python 3.8+.

Format masukan yang didukung: .docx, .md, .txt (dan turunan teks lain).

Pemakaian:
    python periksa.py "Proposal/draf.docx"
    python periksa.py naskah.md --format md
    python periksa.py naskah.docx --format json
    python periksa.py bab3.md --hanya kalimat_panjang,konsistensi
    python periksa.py naskah.docx --konfigurasi konfigurasi-kampus.json
"""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import sys
import unicodedata
import zipfile
from collections import Counter, OrderedDict

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:  # Python lama atau stream yang tidak mendukung
    pass

DIR_SKRIP = os.path.dirname(os.path.abspath(__file__))
KONFIG_BAWAAN = os.path.join(DIR_SKRIP, "konfigurasi.json")

# Nama detektor -> dipakai oleh opsi --hanya / --kecuali
DETEKTOR = [
    "kata_baku",
    "preposisi",
    "prefiks",
    "gaya",
    "klaim",
    "kalimat_panjang",
    "tanda_baca",
    "angka",
    "konsistensi",
    "akronim",
]


# --------------------------------------------------------------------------
# Pembacaan berkas
# --------------------------------------------------------------------------

def baca_docx(path: str) -> str:
    """Ambil teks dari .docx memakai pustaka standar (zipfile + regex).

    .docx adalah arsip zip; teks paragraf ada di word/document.xml. Cara ini
    dipilih supaya tidak perlu memasang python-docx.
    """
    with zipfile.ZipFile(path) as z:
        nama = "word/document.xml"
        if nama not in z.namelist():
            raise ValueError("Bukan berkas .docx yang sah: word/document.xml tidak ditemukan.")
        xml = z.read(nama).decode("utf-8", errors="replace")

    # Buang isi yang bukan teks tampil (komentar sudah di berkas lain, tapi
    # w:instrText adalah kode medan/field, bukan kalimat penulis).
    xml = re.sub(r"<w:instrText[^>]*>.*?</w:instrText>", "", xml, flags=re.S)
    # Akhir paragraf dan pemutus baris menjadi baris baru.
    xml = re.sub(r"</w:p\s*>", "\n", xml)
    xml = re.sub(r"<w:br[^>]*/?>", "\n", xml)
    xml = re.sub(r"<w:tab[^>]*/?>", " ", xml)
    # Pemisah sel tabel supaya kata tidak menempel.
    xml = re.sub(r"</w:tc\s*>", " | ", xml)
    teks = re.sub(r"<[^>]+>", "", xml)
    teks = html.unescape(teks)
    return teks


def baca_teks(path: str) -> str:
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        return f.read()


def _sisakan_baris(m: re.Match) -> str:
    # Ganti potongan dengan baris baru sejumlah aslinya supaya nomor baris
    # temuan sesudahnya tetap cocok dengan berkas.
    return "\n" * m.group(0).count("\n")


def saring_markdown(teks: str) -> str:
    """Buang bagian Markdown yang bukan kalimat naskah.

    Komentar HTML (catatan draf), blok kode, dan tag gambar ![..](..)
    menghasilkan banyak temuan palsu (tanda seru, spasi ganda, akronim di
    catatan). Tag <br> di sel tabel menjadi spasi.
    """
    teks = re.sub(r"<!--.*?-->", _sisakan_baris, teks, flags=re.S)
    teks = re.sub(r"^```.*?^```[^\n]*$", _sisakan_baris, teks, flags=re.S | re.M)
    teks = re.sub(r"[^\S\n]*!\[[^\]]*\]\([^)]*\)", "", teks)
    teks = re.sub(r"<br\s*/?>", " ", teks, flags=re.I)
    return teks


def muat_naskah(path: str) -> str:
    ext = os.path.splitext(path)[1].lower()
    teks = baca_docx(path) if ext == ".docx" else baca_teks(path)
    if ext in (".md", ".markdown"):
        teks = saring_markdown(teks)
    # Normalisasi supaya tanda kutip pintar dan spasi tak-putus tidak
    # mengacaukan pencocokan pola.
    teks = teks.replace(" ", " ").replace("​", "")
    teks = unicodedata.normalize("NFC", teks)
    return teks


# --------------------------------------------------------------------------
# Struktur temuan
# --------------------------------------------------------------------------

class Temuan:
    def __init__(self, kategori, tingkat, baris, kutipan, masalah, saran):
        self.kategori = kategori
        self.tingkat = tingkat        # "peringatan" | "perhatian"
        self.baris = baris
        self.kutipan = kutipan
        self.masalah = masalah
        self.saran = saran

    def sebagai_dict(self):
        return OrderedDict(
            kategori=self.kategori,
            tingkat=self.tingkat,
            baris=self.baris,
            kutipan=self.kutipan,
            masalah=self.masalah,
            saran=self.saran,
        )


def potong(s: str, n: int = 110) -> str:
    s = re.sub(r"\s+", " ", s).strip()
    return s if len(s) <= n else s[: n - 1] + "…"


def konteks(teks: str, awal: int, akhir: int, lebar: int = 45) -> str:
    """Kutipan di sekitar temuan, DIBATASI pada baris/paragraf yang sama.

    Tanpa pembatasan ini kutipan bisa melompati judul subbab dan membingungkan
    pembaca laporan.
    """
    kiri = teks.rfind("\n", 0, awal) + 1
    kanan = teks.find("\n", akhir)
    if kanan == -1:
        kanan = len(teks)
    a = max(kiri, awal - lebar)
    b = min(kanan, akhir + lebar)
    cuplikan = teks[a:b]
    if a > kiri:
        cuplikan = "…" + cuplikan
    if b < kanan:
        cuplikan = cuplikan + "…"
    return potong(cuplikan, 140)


# --------------------------------------------------------------------------
# Utilitas segmentasi
# --------------------------------------------------------------------------

SINGKATAN = {
    "hlm", "dkk", "dll", "dsb", "tsb", "yakni", "no", "vol", "ed", "eds",
    "pp", "cet", "hal", "prof", "dr", "ir", "drs", "st", "mt", "kom", "si",
    "al", "et", "jl", "tbk", "pt", "cv", "gb", "tab",
}


def pisah_kalimat(paragraf: str):
    """Pisah paragraf menjadi kalimat.

    Aturan: pisah pada . ! ? yang diikuti spasi dan huruf kapital/kutip buka,
    kecuali bila token sebelum titik adalah singkatan lazim, satu huruf
    (inisial nama), atau angka (penomoran subbab seperti "3.1 Metode").
    """
    hasil = []
    mulai = 0
    for m in re.finditer(r"[.!?]+[\)\"”’]?\s+(?=[A-Z“\"(])", paragraf):
        sebelum = paragraf[mulai : m.start()]
        token = re.split(r"[\s(\[]", sebelum.strip())[-1] if sebelum.strip() else ""
        token = token.strip(".,;:“”\"'()")
        if token.lower() in SINGKATAN or len(token) == 1 or token.isdigit():
            continue
        hasil.append(paragraf[mulai : m.end()].strip())
        mulai = m.end()
    sisa = paragraf[mulai:].strip()
    if sisa:
        hasil.append(sisa)
    return [k for k in hasil if k]


def hitung_kata(s: str) -> int:
    return len(re.findall(r"[A-Za-zÀ-ɏ]+(?:[-'][A-Za-zÀ-ɏ]+)*", s))


def peta_baris(teks: str):
    """Kembalikan fungsi offset -> nomor baris (1-basis)."""
    awal = [0]
    for m in re.finditer(r"\n", teks):
        awal.append(m.end())

    def cari(offset: int) -> int:
        lo, hi = 0, len(awal) - 1
        while lo < hi:
            tengah = (lo + hi + 1) // 2
            if awal[tengah] <= offset:
                lo = tengah
            else:
                hi = tengah - 1
        return lo + 1

    return cari


def rentang_baris_kapital(teks: str):
    """Rentang baris yang seluruhnya huruf kapital (sampul, judul bab).

    Baris seperti "FAKULTAS ILMU KOMPUTER" bukan akronim dan bukan
    ketidakkonsistenan istilah, jadi dikecualikan dari dua detektor itu.
    """
    rentang = []
    posisi = 0
    for baris in teks.splitlines():
        huruf = [c for c in baris if c.isalpha()]
        if len(huruf) >= 3 and all(c.isupper() for c in huruf):
            rentang.append((posisi, posisi + len(baris)))
        posisi += len(baris) + 1
    return rentang


def dalam_rentang(rentang, pos: int) -> bool:
    return any(a <= pos <= b for a, b in rentang)


# --------------------------------------------------------------------------
# Detektor
# --------------------------------------------------------------------------

def _kamus_bersih(d: dict) -> dict:
    return {k: v for k, v in d.items() if not k.startswith("_")}


def det_daftar_frasa(teks, baris_dari, kamus, kategori, tingkat, label):
    """Detektor generik untuk kamus {pola: saran}."""
    temuan = []
    for salah, benar in _kamus_bersih(kamus).items():
        pola = re.escape(salah).replace(r"\ ", r"\s+")
        for m in re.finditer(r"(?<![\w-])" + pola + r"(?![\w-])", teks, re.IGNORECASE):
            temuan.append(
                Temuan(
                    kategori,
                    tingkat,
                    baris_dari(m.start()),
                    konteks(teks, m.start(), m.end()),
                    f'{label}: "{m.group(0)}"',
                    benar,
                )
            )
    return temuan


def det_kalimat_panjang(teks, baris_dari, ambang):
    peringatan = int(ambang.get("kalimat_panjang_peringatan", 25))
    serius = int(ambang.get("kalimat_panjang_serius", 35))
    temuan = []
    for pm in re.finditer(r"[^\n]+", teks):
        paragraf = pm.group(0)
        if len(paragraf.strip()) < 40:
            continue
        geser = pm.start()
        posisi = 0
        for kalimat in pisah_kalimat(paragraf):
            idx = paragraf.find(kalimat, posisi)
            if idx < 0:
                idx = posisi
            posisi = idx + len(kalimat)
            n = hitung_kata(kalimat)
            if n < peringatan:
                continue
            tingkat = "peringatan" if n >= serius else "perhatian"
            saran = (
                "Pecah menjadi dua kalimat HANYA bila hubungan logisnya tetap utuh; "
                "bila tidak, cukup rapikan koma dan buang kata mubazir."
            )
            temuan.append(
                Temuan(
                    "kalimat_panjang",
                    tingkat,
                    baris_dari(geser + idx),
                    potong(kalimat, 150),
                    f"kalimat {n} kata (ambang {peringatan})",
                    saran,
                )
            )
    return temuan


def det_tanda_baca(teks, baris_dari):
    temuan = []
    aturan = [
        (r"\s+[,;:](?=\s|$)", "spasi sebelum tanda baca", "rapatkan tanda baca ke kata sebelumnya", "peringatan"),
        (r"[,;:](?=[A-Za-zÀ-ɏ])", "tidak ada spasi setelah tanda baca", "beri satu spasi setelah tanda baca", "peringatan"),
        (r"\(\s+|\s+\)", "spasi berlebih di dalam tanda kurung", "rapatkan isi ke tanda kurung", "perhatian"),
        (r"[^\S\n]{2,}", "spasi ganda", "gunakan satu spasi", "perhatian"),
        # [^\S\n] = spasi tetapi bukan baris baru; tanpa ini judul subbab dan
        # kata pertama paragraf berikutnya salah dianggap kata terulang.
        (r"\b(\w+)[^\S\n]+\1\b", "kata terulang berurutan", "hapus salah satu", "peringatan"),
        (r"\.{2,3}(?!\.)", "titik ganda/elipsis", "periksa: tanda elipsis jarang dipakai dalam naskah skripsi", "perhatian"),
        (r"!{1,}", "tanda seru", "hindari tanda seru dalam naskah akademik", "peringatan"),
        (r"\byaitu\s*:", "'yaitu' diikuti titik dua", "pilih salah satu: 'yaitu' ATAU titik dua", "perhatian"),
        (r"\bantara lain\s*:", "'antara lain' diikuti titik dua", "pilih salah satu", "perhatian"),
        (r"\bmisalnya\s*:", "'misalnya' diikuti titik dua", "pilih salah satu", "perhatian"),
        # Ketentuan penulis (9 November 2026): rincian memakai angka, bukan butir.
        (r"(?m)^[^\S\n]*[-*•▪◦][^\S\n]+(?=\S)", "daftar berbutir", "ganti dengan daftar bernomor (1., 2., 3.)", "peringatan"),
        # Ketentuan penulis (9 November 2026, mengikuti dosen): antar ditulis terpisah, kecuali antarmuka.
        (r"\b[Aa]ntar(?!a|muka)[a-z]+", "antar digabung", "tulis terpisah (antar bidang); antarmuka tetap digabung", "peringatan"),
    ]
    for pola, masalah, saran, tingkat in aturan:
        for m in re.finditer(pola, teks):
            if m.group(0).strip() == "" and "\n" in m.group(0):
                continue
            temuan.append(
                Temuan("tanda_baca", tingkat, baris_dari(m.start()), konteks(teks, m.start(), m.end()), masalah, saran)
            )

    # Tanda kurung tidak berpasangan, dihitung per baris.
    for i, baris in enumerate(teks.split("\n"), start=1):
        if baris.count("(") != baris.count(")"):
            temuan.append(
                Temuan("tanda_baca", "peringatan", i, potong(baris), "tanda kurung tidak berpasangan", "periksa pasangan ( dan )")
            )
    return temuan


def det_angka(teks, baris_dari):
    temuan = []
    # Desimal memakai titik (gaya Inggris) - dalam bahasa Indonesia memakai koma.
    for m in re.finditer(r"(?<![\w.])\d+\.\d+\s*(detik|menit|jam|persen|%|kali|hari|MB|GB|KB)\b", teks, re.IGNORECASE):
        temuan.append(
            Temuan(
                "angka",
                "peringatan",
                baris_dari(m.start()),
                konteks(teks, m.start(), m.end(), 40),
                f'desimal memakai titik: "{m.group(0).strip()}"',
                "dalam bahasa Indonesia pemisah desimal adalah koma (1,2 detik)",
            )
        )
    # Angka satu digit di awal kalimat sebaiknya dieja.
    for m in re.finditer(r"(?:^|(?<=[.!?]\s))(\d{1,2})\s+[a-zÀ-ɏ]+", teks):
        temuan.append(
            Temuan(
                "angka",
                "perhatian",
                baris_dari(m.start()),
                potong(m.group(0)),
                "kalimat dibuka dengan angka",
                "eja bilangannya, atau susun ulang kalimat (abaikan bila ini penomoran subbab/tabel)",
            )
        )
    # Persen: pastikan tidak ada spasi menggantung yang tidak konsisten.
    spasi = len(re.findall(r"\d\s%", teks))
    rapat = len(re.findall(r"\d%", teks))
    if spasi and rapat:
        temuan.append(
            Temuan(
                "angka",
                "perhatian",
                0,
                f"{rapat} kali ditulis rapat, {spasi} kali memakai spasi",
                "penulisan tanda persen tidak konsisten",
                "pilih satu gaya untuk seluruh naskah",
            )
        )
    return temuan


def det_konsistensi(teks, konfigurasi, kapital):
    temuan = []
    kelompok = konfigurasi.get("konsistensi_istilah", {}).get("kelompok", [])
    for grup in kelompok:
        varian = sorted(grup.get("varian", []), key=len, reverse=True)
        if len(varian) < 2:
            continue
        pola = "|".join(re.escape(v).replace(r"\ ", r"\s+") for v in varian)
        cacah = Counter()
        tampilan = {}
        for m in re.finditer(r"(?<![\w-])(?:" + pola + r")(?![\w-])", teks, re.IGNORECASE):
            if dalam_rentang(kapital, m.start()):
                continue
            bentuk = re.sub(r"\s+", " ", m.group(0))
            # Huruf kapital di awal kalimat bukan ketidakkonsistenan istilah;
            # yang dihitung hanyalah kapitalisasi di dalam istilah.
            kunci = bentuk[:1].lower() + bentuk[1:]
            cacah[kunci] += 1
            tampilan.setdefault(kunci, bentuk)
        if len(cacah) > 1:
            rincian = ", ".join(f'"{tampilan[k]}" ({v}x)' for k, v in cacah.most_common())
            temuan.append(
                Temuan(
                    "konsistensi",
                    "peringatan",
                    0,
                    rincian,
                    f'bentuk tidak seragam untuk konsep "{grup.get("nama", "?")}"',
                    "pilih SATU bentuk untuk seluruh naskah; bila dua bentuk memang berbeda makna, biarkan dan catat alasannya",
                )
            )
    return temuan


def det_akronim(teks, baris_dari, konfigurasi, kapital):
    abaikan = set(konfigurasi.get("akronim_abaikan", {}).get("daftar", []))
    temuan = []
    terdefinisi = set()
    for m in re.finditer(r"\(([A-Z][A-Za-z]{1,7})\)", teks):
        terdefinisi.add(m.group(1))
    dilihat = set()
    for m in re.finditer(r"(?<![\w-])([A-Z]{2,6})(?![\w-])", teks):
        akr = m.group(1)
        if akr in abaikan or akr in terdefinisi or akr in dilihat:
            continue
        if dalam_rentang(kapital, m.start()):
            continue
        # Saring kata biasa yang kebetulan ditulis kapital seluruhnya (judul,
        # penegasan). Penanda: bentuk huruf kecilnya muncul di tempat lain
        # sebagai kata biasa.
        if re.search(r"(?<![\w-])" + re.escape(akr.lower()) + r"(?![\w-])", teks):
            continue
        dilihat.add(akr)
        temuan.append(
            Temuan(
                "akronim",
                "perhatian",
                baris_dari(m.start()),
                konteks(teks, m.start(), m.end(), 50),
                f'akronim "{akr}" tidak pernah dituliskan kepanjangannya dalam bentuk "Kepanjangan ({akr})"',
                "tulis kepanjangan pada penggunaan pertama (abaikan bila ini nama diri, kode, atau singkatan lazim)",
            )
        )
    return temuan


# --------------------------------------------------------------------------
# Perakitan laporan
# --------------------------------------------------------------------------

def periksa(teks: str, konfigurasi: dict, aktif):
    baris_dari = peta_baris(teks)
    kapital = rentang_baris_kapital(teks)
    temuan = []
    if "kata_baku" in aktif:
        temuan += det_daftar_frasa(teks, baris_dari, konfigurasi.get("kata_tidak_baku", {}), "kata_baku", "peringatan", "bentuk tidak baku")
    if "preposisi" in aktif:
        temuan += det_daftar_frasa(teks, baris_dari, konfigurasi.get("preposisi_serangkai_salah", {}), "preposisi", "peringatan", "kata depan ditulis serangkai")
    if "prefiks" in aktif:
        temuan += det_daftar_frasa(teks, baris_dari, konfigurasi.get("prefiks_terpisah_salah", {}), "prefiks", "peringatan", "awalan ditulis terpisah")
    if "gaya" in aktif:
        temuan += det_daftar_frasa(teks, baris_dari, konfigurasi.get("gaya_nonakademik", {}), "gaya", "perhatian", "ragam nonakademik")
    if "klaim" in aktif:
        temuan += det_daftar_frasa(teks, baris_dari, konfigurasi.get("klaim_berlebihan", {}), "klaim", "peringatan", "klaim perlu bukti")
    if "kalimat_panjang" in aktif:
        temuan += det_kalimat_panjang(teks, baris_dari, konfigurasi.get("ambang", {}))
    if "tanda_baca" in aktif:
        temuan += det_tanda_baca(teks, baris_dari)
    if "angka" in aktif:
        temuan += det_angka(teks, baris_dari)
    if "konsistensi" in aktif:
        temuan += det_konsistensi(teks, konfigurasi, kapital)
    if "akronim" in aktif:
        temuan += det_akronim(teks, baris_dari, konfigurasi, kapital)
    temuan.sort(key=lambda t: (t.baris, t.kategori))
    return temuan


def statistik(teks: str):
    paragraf = [p for p in teks.split("\n") if p.strip()]
    kalimat = []
    for p in paragraf:
        kalimat += pisah_kalimat(p)
    jml_kata = hitung_kata(teks)
    panjang = [hitung_kata(k) for k in kalimat] or [0]
    return OrderedDict(
        paragraf=len(paragraf),
        kalimat=len(kalimat),
        kata=jml_kata,
        rata_kata_per_kalimat=round(sum(panjang) / max(1, len(panjang)), 1),
        kalimat_terpanjang=max(panjang),
    )


def cetak_teks(path, stat, temuan):
    print("=" * 78)
    print(f"BERKAS : {path}")
    print(f"UKURAN : {stat['kata']} kata | {stat['kalimat']} kalimat | {stat['paragraf']} paragraf")
    print(f"         rata-rata {stat['rata_kata_per_kalimat']} kata/kalimat, terpanjang {stat['kalimat_terpanjang']} kata")
    print("=" * 78)
    if not temuan:
        print("Tidak ada kandidat temuan mekanis. Pemeriksaan makna tetap perlu dilakukan Claude.")
        return
    cacah = Counter(t.kategori for t in temuan)
    print("RINGKASAN: " + ", ".join(f"{k}={v}" for k, v in cacah.most_common()))
    print("-" * 78)
    for t in temuan:
        tanda = "!" if t.tingkat == "peringatan" else "~"
        lokasi = f"baris {t.baris}" if t.baris else "seluruh dokumen"
        print(f"[{tanda}] {t.kategori.upper()} ({lokasi})")
        print(f"    Konteks : {t.kutipan}")
        print(f"    Masalah : {t.masalah}")
        print(f"    Saran   : {t.saran}")
        print()
    print("-" * 78)
    print("CATATAN: seluruh butir di atas adalah KANDIDAT, bukan vonis. Jangan ubah")
    print("naskah tanpa menimbang konteks dan makna teknisnya.")


def cetak_md(path, stat, temuan):
    print(f"### Hasil pindai mekanis: `{os.path.basename(path)}`\n")
    print(
        f"{stat['kata']} kata, {stat['kalimat']} kalimat, {stat['paragraf']} paragraf; "
        f"rata-rata {stat['rata_kata_per_kalimat']} kata/kalimat.\n"
    )
    if not temuan:
        print("Tidak ada kandidat temuan mekanis.\n")
        return
    print("| No | Baris | Kategori | Kutipan | Masalah | Saran |")
    print("| -- | ----- | -------- | ------- | ------- | ----- |")
    for i, t in enumerate(temuan, 1):
        kut = t.kutipan.replace("|", "\\|")
        mas = t.masalah.replace("|", "\\|")
        sar = t.saran.replace("|", "\\|")
        lok = t.baris or "-"
        print(f"| {i} | {lok} | {t.kategori} | {kut} | {mas} | {sar} |")
    print("\n_Seluruh butir adalah kandidat, bukan vonis._\n")


def main(argv=None):
    p = argparse.ArgumentParser(
        description="Pemindai awal naskah skripsi berbahasa Indonesia (detektor, bukan pengoreksi).",
    )
    p.add_argument("berkas", nargs="+", help="berkas .docx, .md, atau .txt")
    p.add_argument("--format", choices=["teks", "md", "json"], default="teks")
    p.add_argument("--konfigurasi", default=KONFIG_BAWAAN, help="berkas konfigurasi JSON")
    p.add_argument("--hanya", default="", help="daftar detektor dipisah koma: " + ",".join(DETEKTOR))
    p.add_argument("--kecuali", default="", help="detektor yang dilewati")
    p.add_argument("--maks-kata", type=int, default=0, help="timpa ambang kalimat panjang")
    a = p.parse_args(argv)

    try:
        with open(a.konfigurasi, "r", encoding="utf-8") as f:
            konfigurasi = json.load(f)
    except Exception as e:
        print(f"Gagal membaca konfigurasi {a.konfigurasi}: {e}", file=sys.stderr)
        return 2

    if a.maks_kata:
        konfigurasi.setdefault("ambang", {})["kalimat_panjang_peringatan"] = a.maks_kata

    aktif = set(DETEKTOR)
    if a.hanya:
        aktif = {d.strip() for d in a.hanya.split(",") if d.strip()}
        tidak_dikenal = aktif - set(DETEKTOR)
        if tidak_dikenal:
            print(f"Detektor tidak dikenal: {', '.join(sorted(tidak_dikenal))}", file=sys.stderr)
            return 2
    if a.kecuali:
        aktif -= {d.strip() for d in a.kecuali.split(",") if d.strip()}

    keluaran_json = []
    for path in a.berkas:
        if not os.path.exists(path):
            print(f"Berkas tidak ditemukan: {path}", file=sys.stderr)
            continue
        try:
            teks = muat_naskah(path)
        except Exception as e:
            print(f"Gagal membaca {path}: {e}", file=sys.stderr)
            continue
        temuan = periksa(teks, konfigurasi, aktif)
        stat = statistik(teks)
        if a.format == "json":
            keluaran_json.append(
                OrderedDict(berkas=path, statistik=stat, temuan=[t.sebagai_dict() for t in temuan])
            )
        elif a.format == "md":
            cetak_md(path, stat, temuan)
        else:
            cetak_teks(path, stat, temuan)

    if a.format == "json":
        print(json.dumps(keluaran_json, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
