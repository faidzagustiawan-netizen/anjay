"""Cetak Panduan Wawancara Kunjungan 1 (.md) menjadi PDF A4 tegak.

Pemakaian (dari folder "Skripsi Pengembangan Lanjut v2"):
    python Alat/cetak_panduan_wawancara.py
Keluaran: Kunjungan Perusahaan/Panduan Wawancara Kunjungan 1.pdf

Pengurai Markdown sederhana (judul, paragraf, daftar, tabel, tebal, miring).
Butir pendalaman diberi kotak centang agar mudah dicoret saat sudah terjawab.
Butuh Playwright + Chromium.
"""
import html
import os
import re

from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "Kunjungan Perusahaan", "Panduan Wawancara Kunjungan 1.md")
OUT = os.path.join(ROOT, "Kunjungan Perusahaan", "Panduan Wawancara Kunjungan 1.pdf")


def inline(t):
    t = html.escape(t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"\*(.+?)\*", r"<i>\1</i>", t)
    return re.sub(r"\(((?:A\d\.\d|A\d\.\d–A\d\.\d|A\.\d)(?:, ?A\d\.\d)*)\)", r"<span class='kode'>(\1)</span>", t)


def ke_html(md):
    out, daftar, tabel, bagian = [], [], [], ""

    def tutup():
        nonlocal daftar, tabel
        if daftar:
            cek = "cek" if bagian.startswith(("1.", "2.", "3.", "4.")) else ""
            out.append(f"<ul class='{cek}'>" + "".join(f"<li>{inline(x)}</li>" for x in daftar) + "</ul>")
            daftar = []
        if tabel:
            kepala, *isi = [r for r in tabel if not re.match(r"^\|[-| ]+\|$", r)]
            sel = lambda r: [c.strip() for c in r.strip("|").split("|")]
            out.append("<table><thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in sel(kepala))
                       + "</tr></thead><tbody>"
                       + "".join(("<tr class='buka'>" if sel(r)[1].startswith("**") else "<tr>")
                                 + "".join(f"<td>{inline(c)}</td>" for c in sel(r)) + "</tr>" for r in isi)
                       + "</tbody></table>")
            tabel = []

    for baris in md.splitlines():
        s = baris.strip()
        if s.startswith("|"):
            tabel.append(s)
            continue
        if s.startswith("- "):
            daftar.append(s[2:])
            continue
        tutup()
        if not s:
            continue
        if s.startswith("## "):
            bagian = s[3:]
            out.append(f"<h2>{inline(bagian)}</h2>")
        elif s.startswith("# "):
            out.append(f"<h1>{inline(s[2:])}</h1>")
        else:
            out.append(f"<p>{inline(s)}</p>")
    tutup()
    return "\n".join(out)


CSS = """
@page { size: A4; margin: 18mm 20mm 16mm; }
body { font-family: Calibri, Arial, sans-serif; font-size: 11.5pt; line-height: 1.4; color: #000; margin: 0; }
h1 { font-size: 17pt; margin: 0 0 3mm; border-bottom: 1.5px solid #000; padding-bottom: 2mm; }
h2 { font-size: 13pt; margin: 6mm 0 2mm; background: #e6eaf2; padding: 1.2mm 2.5mm; break-after: avoid; }
p { margin: 0 0 2mm; }
ul { margin: 0 0 2mm; padding-left: 6mm; }
li { margin-bottom: 1.4mm; break-inside: avoid; }
ul.cek { list-style: none; padding-left: 7mm; }
ul.cek li::before { content: "\\2610"; margin-left: -6mm; width: 6mm; display: inline-block; font-size: 13pt; line-height: 1; }
.kode { color: #444; font-size: 9.5pt; white-space: nowrap; }
table { border-collapse: collapse; width: 100%; font-size: 10.5pt; margin-top: 1mm; }
th, td { border: 1px solid #666; padding: 1.4mm 2mm; text-align: left; vertical-align: top; }
th { background: #e6eaf2; }
tr { break-inside: avoid; }
td { height: 18mm; }
tr.buka td { height: 33mm; }
td:first-child { width: 20mm; }
td:nth-child(2) { width: 52%; }
"""


def main():
    isi = ke_html(open(SRC, encoding="utf-8").read())
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page()
        pg.set_content(f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{isi}</body></html>")
        pg.pdf(path=OUT, format="A4", print_background=True, prefer_css_page_size=True,
               display_header_footer=True, header_template="<span></span>",
               footer_template="<div style='font-size:8pt;width:100%;text-align:center;color:#666'>"
                               "<span class='pageNumber'></span>/<span class='totalPages'></span></div>")
        b.close()
    print("tersimpan:", OUT)


if __name__ == "__main__":
    main()
