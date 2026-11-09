"""R18: cari halaman setengah kosong pada PDF hasil rakitan proposal/skripsi.

Pemakaian:
    python cek_halaman.py "Proposal Skripsi Pengembangan Lanjut v4.pdf" [--ambang 0.5] [--semua] [--format md|json]

Untuk setiap halaman diukur sampai mana isi (teks, gambar, tabel) berakhir,
dibandingkan dengan tinggi bidang tulis (margin atas dan bawah 3 cm, Panduan
Filkom). Halaman dengan isi di bawah --ambang dilaporkan beserta dugaan
penyebabnya:
    akhir bab            halaman berikutnya diawali "BAB ...", "DAFTAR PUSTAKA", atau "LAMPIRAN ..."
    gambar/tabel terdorong  halaman berikutnya diawali gambar, "Gambar", atau "Tabel"
    lain                 penyebab lain (mis. pemutus halaman manual)

Halaman bagian awal bernomor romawi dan halaman terakhir dilewati kecuali
--semua. Butuh PyMuPDF (pip install pymupdf). Skrip tidak menulis ke berkas.
"""
from __future__ import annotations

import argparse
import json
import re
import sys

MARGIN = 3 / 2.54 * 72  # 3 cm dalam poin


def blok_halaman(hal):
    """Kembalikan (blok_isi, nomor_halaman_tercetak)."""
    H = hal.rect.height
    isi, kaki = [], []
    for b in hal.get_text("blocks"):
        x0, y0, x1, y1, teks, _, jenis = b[:7]
        if jenis == 0 and not teks.strip():
            continue
        # Kaki halaman: teks pendek (nomor halaman) di 15% bawah halaman.
        adalah_kaki = jenis == 0 and y0 > H * 0.85 and len(teks.strip()) <= 8
        (kaki if adalah_kaki else isi).append(b)
    nomor = kaki[0][4].strip() if kaki else ""
    isi.sort(key=lambda b: (b[1], b[0]))
    return isi, nomor


def awal_halaman(isi) -> str:
    if not isi:
        return "kosong"
    b = isi[0]
    if b[6] == 1:
        return "gambar"
    t = b[4].strip()
    if re.match(r"BAB\s+\d+|BAB\s+[IVX]+|LAMPIRAN\b|DAFTAR (PUSTAKA|REFERENSI)\b", t):
        return "bab"
    if re.match(r"(Gambar|Tabel)\s+\d", t):
        return "gambar" if t.startswith("Gambar") else "tabel"
    return "teks"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pdf")
    ap.add_argument("--ambang", type=float, default=0.5, help="bagian bidang tulis yang minimal terisi (bawaan 0.5)")
    ap.add_argument("--semua", action="store_true", help="ikut memeriksa halaman romawi dan halaman terakhir")
    ap.add_argument("--format", choices=["md", "json"], default="md")
    a = ap.parse_args()

    try:
        import fitz
    except ImportError:
        print("PyMuPDF belum terpasang: pip install pymupdf", file=sys.stderr)
        return 2

    doc = fitz.open(a.pdf)
    data = [blok_halaman(h) for h in doc]
    temuan = []
    for i, hal in enumerate(doc):
        isi, nomor = data[i]
        romawi = bool(re.fullmatch(r"(?i)[ivxlc]+", nomor))
        terakhir = i == len(doc) - 1
        if not a.semua and (romawi or terakhir or not nomor):
            continue
        tinggi_tulis = hal.rect.height - 2 * MARGIN
        bawah = max((b[3] for b in isi), default=MARGIN)
        terisi = max(0.0, min(1.0, (bawah - MARGIN) / tinggi_tulis))
        if terisi >= a.ambang:
            continue
        berikut = awal_halaman(data[i + 1][0]) if i + 1 < len(doc) else "kosong"
        sebab = {"bab": "akhir bab", "gambar": "gambar/tabel terdorong",
                 "tabel": "gambar/tabel terdorong"}.get(berikut, "lain")
        kepala = isi[0][4].strip().split("\n")[0][:60] if isi and isi[0][6] == 0 else "(gambar)"
        temuan.append({"halaman_pdf": i + 1, "halaman": nomor, "terisi": round(terisi, 2),
                       "sebab": sebab, "awal_halaman": kepala})

    if a.format == "json":
        json.dump(temuan, sys.stdout, ensure_ascii=False, indent=2)
        print()
        return 0

    print(f"# R18 Halaman setengah kosong\n\nAmbang: {a.ambang:.0%} bidang tulis · Halaman bermasalah: {len(temuan)}")
    if not temuan:
        print("\nTidak ada halaman setengah kosong.")
        return 0
    print("\n| Hal. | PDF | Terisi | Dugaan sebab | Awal halaman |\n| --- | --- | --- | --- | --- |")
    for t in temuan:
        print(f"| {t['halaman']} | {t['halaman_pdf']} | {t['terisi']:.0%} | {t['sebab']} | {t['awal_halaman'].replace('|', '/')} |")
    print("\nPerbaikan: lihat references/daftar-revisi.md R18 (akhir bab: padatkan/pindahkan isi sebelumnya; "
          "gambar/tabel terdorong: letakkan paragraf penjelas sebelum gambar atau perkecil gambar).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
