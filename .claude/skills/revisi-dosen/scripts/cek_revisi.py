"""Periksa draf Markdown skripsi terhadap revisi dosen yang bisa dicek mesin.

Pemakaian:
    python cek_revisi.py "Draf Bab 1.md" "Draf Bab 2.md" ... [--judul "TEKS JUDUL"] [--format md|json]

Aturan otomatis (rincian di references/daftar-revisi.md):
    R01 "audit"                      R02 "integrasi" untuk satu sistem
    R03 "admin" pada judul           R04/R05 bentuk RM (subbab Rumusan Masalah)
    R10 klaim standar / ISO          R11 titik dua di tengah kalimat
    R12 sitasi bernomor halaman      R14 kalimat definisi bersitasi di Bab 3
    R24 judul subbab Bab 2 memuat "dan"
    R25 "uji terima"                 R28 subbab Jadwal Penelitian
    R29 sitasi apa pun di Bab 3      R31 nama use case memuat "dan"

R11 melewati isi tabel kecuali dengan --tabel.

Keluaran adalah KANDIDAT, bukan vonis. Status:
    x = kemungkinan besar melanggar, ! = perlu dinilai (mungkin pengecualian).
Komentar HTML, blok kode, dan tag gambar dilewati; nomor baris tetap sesuai
berkas. Skrip tidak menulis ke berkas apa pun. Bila --judul tidak diberikan,
judul dicari pada Alat/rakit_proposal.py (variabel JUDUL).
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


def _sisakan_baris(m: re.Match) -> str:
    return "\n" * m.group(0).count("\n")


def saring(teks: str) -> str:
    teks = re.sub(r"<!--.*?-->", _sisakan_baris, teks, flags=re.S)
    teks = re.sub(r"^```.*?^```[^\n]*$", _sisakan_baris, teks, flags=re.S | re.M)
    teks = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", teks)
    return teks


def potong(s: str, n: int = 120) -> str:
    s = re.sub(r"\s+", " ", s).strip()
    return s if len(s) <= n else s[: n - 1] + "…"


def konteks(baris: str, a: int, b: int, lebar: int = 50) -> str:
    kiri = max(0, a - lebar)
    kanan = min(len(baris), b + lebar)
    return ("…" if kiri else "") + baris[kiri:kanan].strip() + ("…" if kanan < len(baris) else "")


def dalam_miring(baris: str, pos: int) -> bool:
    """True bila pos berada di dalam *...* (judul karya/nama asing biasanya miring)."""
    for m in re.finditer(r"(?<!\*)\*(?!\*)([^*]+)\*(?!\*)", baris):
        if m.start() <= pos < m.end():
            return True
    return False


def kalimat_di(baris: str, pos: int) -> str:
    awal = max(baris.rfind(". ", 0, pos), baris.rfind("| ", 0, pos))
    akhir_cands = [i for i in (baris.find(". ", pos), baris.find(" |", pos)) if i != -1]
    akhir = min(akhir_cands) if akhir_cands else len(baris)
    return baris[awal + 1:akhir]


# ---------------------------------------------------------------- aturan

def r01_audit(nama, no, baris, temuan):
    for m in re.finditer(r"(?i)\baudit\w*", baris):
        if "audit_log" in m.group(0).lower() or baris[max(0, m.start() - 1):m.start()] == "`":
            continue
        kecuali = dalam_miring(baris, m.start()) or "Accountability" in baris[m.start():m.start() + 40]
        temuan.append(("R01", "!" if kecuali else "x", nama, no, konteks(baris, m.start(), m.end()),
                       "istilah 'audit'" + (" (di teks miring: mungkin judul rujukan/nama resmi)" if kecuali else ""),
                       "ganti '*log* aktivitas' kecuali judul rujukan, nama resmi, atau kutipan wawancara"))


def r02_integrasi(nama, no, baris, temuan):
    for m in re.finditer(r"(?i)\b(?:ter|di)?integrasi(?:kan)?\b", baris):
        kal = kalimat_di(baris, m.start()).lower()
        kecuali = "inkremen" in kal or dalam_miring(baris, m.start())
        temuan.append(("R02", "!" if kecuali else "x", nama, no, konteks(baris, m.start(), m.end()),
                       "istilah 'integrasi'" + (" (konteks inkremen: mungkin istilah teknis model incremental)" if kecuali else ""),
                       "untuk satu sistem pakai 'pengembangan lanjut', 'penambahan modul', atau 'kompatibel dengan sistem yang berjalan'"))


POLA_STANDAR = re.compile(r"\bISO\b|\bISO/IEC\b|(?i:\b(?:sesuai|memenuhi|berdasarkan) standar\b|\bberstandar\b)")


def r10_standar(nama, no, baris, temuan):
    for m in POLA_STANDAR.finditer(baris):
        temuan.append(("R10", "!", nama, no, konteks(baris, m.start(), m.end()),
                       "penyebutan standar", "pastikan standar tidak diklaim dipenuhi utuh; sebut kriteria yang diuji"))


def r11_titik_dua(nama, no, baris, temuan, ikut_tabel=False):
    tabel = baris.lstrip().startswith("|")
    if tabel and not ikut_tabel:
        return  # label dalam sel tabel ("Sistem: ...", "2a. kondisi: tindakan") lazim
    for m in re.finditer(r":[ \t]+(?=[a-z(*])", baris):
        sebelum = baris[:m.start()]
        if re.search(r"\d$", sebelum) or re.search(r"https?$", sebelum) or dalam_miring(baris, m.start()):
            continue  # jam/rasio, URL, atau judul karya yang miring
        if re.search(r"\*\*[^*]+$", sebelum) or re.match(r"\s*(\d+\.|-|\*)\s+\*\*", baris):
            continue  # label tebal "**Prosedur:** ..." atau butir berlabel
        temuan.append(("R11", "!" if tabel else "x", nama, no, konteks(baris, m.start(), m.end()),
                       "titik dua di tengah kalimat" + (" (di dalam tabel)" if tabel else ""),
                       "ganti dengan 'yaitu', 'antara lain', 'seperti', 'berupa', atau pecah kalimat"))


POLA_HALAMAN = re.compile(r"\([^()]*\b\d{4}[a-z]?,\s*(?:pp?\.|hlm\.|hal\.)\s*\d[^()]*\)")


def r12_halaman(nama, no, baris, temuan):
    for m in POLA_HALAMAN.finditer(baris):
        temuan.append(("R12", "x", nama, no, konteks(baris, m.start(), m.end()),
                       "sitasi bernomor halaman", "hapus nomor halaman dari naskah; catat di komentar draf"))


POLA_DEFINISI = re.compile(r"(?i)\b(adalah|merupakan|didefinisikan sebagai|ialah)\b")
POLA_SITASI = re.compile(r"\([A-Z][^()]*\d{4}[a-z]?\)|[A-Z][\w\-]+(?:,? et al\.)?(?: dan [A-Z][\w\-]+)? \(\d{4}[a-z]?\)")


def r14_teori_bab3(nama, no, baris, temuan):
    if baris.lstrip().startswith("|"):
        return
    for kal in re.split(r"(?<=\.)\s+", baris):
        if POLA_DEFINISI.search(kal) and POLA_SITASI.search(kal):
            temuan.append(("R14", "!", nama, no, potong(kal),
                           "kalimat definisi bersitasi di Bab 3", "teori dijelaskan di Bab 2; Bab 3 cukup merujuk subbabnya"))


POLA_RM_PROYEK = re.compile(r"(?i)bagaimana\s+(merancang|membangun|membuat|mengimplementasikan|rancangan|implementasi|analisis kebutuhan|hasil analisis)")


def r04_rm(nama, baris_list, temuan):
    di_rm = False
    for no, b in enumerate(baris_list, 1):
        if re.match(r"^#{2,3}\s", b):
            di_rm = bool(re.match(r"^#{2,3}\s+[\d.]*\s*Rumusan Masalah", b, re.I))
            continue
        if not di_rm or not re.match(r"^\s*\d+\.\s", b):
            continue
        m = POLA_RM_PROYEK.search(b)
        if m:
            temuan.append(("R04", "x", nama, no, potong(b), "RM berbentuk pekerjaan proyek",
                           "ubah menjadi pertanyaan yang dijawab temuan (kondisi, faktor penyebab, efektivitas)"))
        if re.search(r"(?i)analisis kebutuhan|kebutuhan (fungsional|pengguna)", b):
            temuan.append(("R05", "x", nama, no, potong(b), "analisis kebutuhan dijadikan RM",
                           "pindahkan ke metodologi (Bab 3) dan hasil (Bab 4)"))


def cari_judul(mulai: Path) -> str | None:
    for folder in [mulai, *mulai.parents]:
        p = folder / "Alat" / "rakit_proposal.py"
        if p.is_file():
            m = re.search(r"^JUDUL\s*=\s*['\"](.+?)['\"]", p.read_text(encoding="utf-8"), re.M)
            return m.group(1) if m else None
    return None


def r23_pelindungan(nama, no, baris, temuan):
    for m in re.finditer(r"(?i)\bpelindungan\b", baris):
        resmi = baris[m.start():m.start() + 32].lower().startswith("pelindungan data pribadi")
        temuan.append(("R23", "!" if resmi else "x", nama, no, konteks(baris, m.start(), m.end()),
                       "'pelindungan'" + (" (nama resmi UU 27/2022: pertahankan)" if resmi else ""),
                       "biarkan (nama resmi)" if resmi else "ganti 'perlindungan'"))


def r25_uji_terima(nama, no, baris, temuan):
    for m in re.finditer(r"(?i)\buji\s+terima\b", baris):
        temuan.append(("R25", "x", nama, no, konteks(baris, m.start(), m.end()), "istilah 'uji terima'",
                       "ganti 'uji penerimaan' (serentak di seluruh naskah)"))


def r29_sitasi_bab3(nama, no, baris, temuan):
    for m in POLA_SITASI.finditer(baris):
        temuan.append(("R29", "x", nama, no, konteks(baris, m.start(), m.end()), "sitasi di Bab 3",
                       "rujuk subbab Bab 2 yang memuat sumber ini"))


def r_judul(nama, no, baris, bab2, temuan):
    """R24, R28, R25 pada baris judul (judul dilewati aturan lain)."""
    if bab2 and re.match(r"^#{3,4}\s+\d", baris) and re.search(r"\sdan\s", baris):
        temuan.append(("R24", "x", nama, no, baris.strip("# ").strip(), "judul subbab teori memuat 'dan'",
                       "satu subbab satu teori; pecah atau ringkas judul"))
    if re.search(r"(?i)jadwal\s+penelitian", baris):
        temuan.append(("R28", "x", nama, no, baris.strip("# ").strip(), "subbab Jadwal Penelitian",
                       "hapus dari naskah skripsi"))
    r25_uji_terima(nama, no, baris, temuan)


POLA_UC = re.compile(r"\bUC\d{2}\s+([^|*\n]+)")


def r31_use_case(nama, no, baris, temuan):
    for m in POLA_UC.finditer(baris):
        if re.search(r"\sdan\s", m.group(1)) and re.match(r"(?i)^\*\*Tabel|^\|", baris.strip()):
            temuan.append(("R31", "x", nama, no, m.group(0).strip(), "nama use case memuat 'dan'",
                           "satu use case satu tujuan; ganti nama atau konfirmasi pemecahan"))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("berkas", nargs="+", type=Path)
    ap.add_argument("--judul", help="teks judul (bawaan: JUDUL di Alat/rakit_proposal.py)")
    ap.add_argument("--format", choices=["md", "json"], default="md")
    ap.add_argument("--tabel", action="store_true", help="R11 juga memeriksa isi tabel")
    a = ap.parse_args()

    temuan: list[tuple] = []
    judul = a.judul or cari_judul(a.berkas[0].resolve().parent)
    if judul:
        for m in re.finditer(r"(?i)\badmin\b", judul):
            temuan.append(("R03", "x", "judul", 0, judul, "kata 'admin' pada judul", "hapus atau ganti 'pengguna'"))

    for jalur in a.berkas:
        teks = saring(jalur.read_text(encoding="utf-8"))
        baris_list = teks.split("\n")
        nama = jalur.name
        bab3 = bool(re.search(r"(?i)bab\s*3", nama)) or bool(re.search(r"^#\s*BAB 3", teks, re.M))
        bab2 = bool(re.search(r"(?i)bab\s*2", nama)) or bool(re.search(r"^#\s*BAB 2", teks, re.M))
        r04_rm(nama, baris_list, temuan)
        for no, b in enumerate(baris_list, 1):
            if not b.strip():
                continue
            if re.match(r"^#{1,6}\s", b):
                r_judul(nama, no, b, bab2, temuan)
                continue
            r01_audit(nama, no, b, temuan)
            r02_integrasi(nama, no, b, temuan)
            r10_standar(nama, no, b, temuan)
            r11_titik_dua(nama, no, b, temuan, a.tabel)
            r12_halaman(nama, no, b, temuan)
            r25_uji_terima(nama, no, b, temuan)
            r31_use_case(nama, no, b, temuan)
            if bab3:
                r14_teori_bab3(nama, no, b, temuan)
                r29_sitasi_bab3(nama, no, b, temuan)

    temuan.sort(key=lambda t: (t[0], t[2], t[3]))
    if a.format == "json":
        kunci = ["aturan", "status", "berkas", "baris", "kutipan", "masalah", "saran"]
        json.dump([dict(zip(kunci, t)) for t in temuan], sys.stdout, ensure_ascii=False, indent=2)
        print()
        return 0

    x = sum(1 for t in temuan if t[1] == "x")
    print(f"# Cek revisi dosen\n\nKandidat: {len(temuan)} (x {x}, ! {len(temuan) - x})"
          + (f" · judul: {'ada' if judul else 'tidak ditemukan'}" ))
    if not temuan:
        print("\nTidak ada kandidat pelanggaran pada aturan otomatis.")
    aturan_kini = None
    for t in temuan:
        if t[0] != aturan_kini:
            aturan_kini = t[0]
            print(f"\n## {t[0]}\n\n| St | Lokasi | Kutipan | Masalah | Saran |\n| --- | --- | --- | --- | --- |")
        kut = t[4].replace("|", "/")
        print(f"| {t[1]} | {t[2]}:{t[3]} | {kut} | {t[5]} | {t[6]} |")
    return 0


if __name__ == "__main__":
    sys.exit(main())
