"""Cetak Bahan Demo Inkremen 1 (.md) menjadi PDF A4 untuk narasumber.

Pemakaian (dari folder "Skripsi Pengembangan Lanjut v2"):
    python Alat/cetak_bahan_demo.py            # bahan demo inkremen 1
    python Alat/cetak_bahan_demo.py BERKAS.md  # berkas .md lain, PDF di folder yang sama
Keluaran bawaan: Kunjungan Perusahaan/Bahan Demo Inkremen 1.pdf

Bagian "Lampiran peneliti" (sesudah garis ---) tidak ikut dicetak.
Butuh Playwright + Chromium.
"""
import html
import os
import re
import sys

from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "Kunjungan Perusahaan", "Bahan Demo Inkremen 1.md")
OUT = os.path.join(ROOT, "Kunjungan Perusahaan", "Bahan Demo Inkremen 1.pdf")


def inline(t):
    t = html.escape(t, quote=False).replace("&lt;br&gt;", "<br>")
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"\*(.+?)\*", r"<i>\1</i>", t)
    t = re.sub(r"`(.+?)`", r"<code>\1</code>", t)
    return t


def md_to_html(md):
    out, table = [], []

    def flush_table():
        if not table:
            return
        rows = [r for r in table if not re.fullmatch(r"\|[\s\-|:]+\|", r)]
        cells = [[c.strip() for c in r.strip("|").split("|")] for r in rows]
        head, body = cells[0], cells[1:]
        cls = " class=\"ttd\"" if head and head[0] in ("Pengawas", "Narasumber") else ""
        # Lebar kolom isian: narasumber menulis tangan di kolom Jawaban dan Catatan.
        lebar = {"Jawaban": [6, 52, 42], "Catatan": [6, 12, 26, 26, 7, 23]}.get(head[-1])
        if lebar and len(lebar) == len(head):
            colgroup = "<colgroup>" + "".join(f"<col style='width:{w}%'>" for w in lebar) + "</colgroup>"
        else:
            colgroup = ""
        h = "".join(f"<th>{inline(c)}</th>" for c in head)
        b = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body)
        out.append(f"<table{cls}>{colgroup}<thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>")
        table.clear()

    for line in md.splitlines():
        if line.startswith("|"):
            table.append(line)
            continue
        flush_table()
        if line.startswith("# "):
            out.append(f"<h1>{inline(line[2:])}</h1>")
        elif line.startswith("## "):
            out.append(f"<h2>{inline(line[3:])}</h2>")
        elif line.strip():
            out.append(f"<p>{inline(line)}</p>")
    flush_table()
    return "\n".join(out)


CSS = """
@page { size: A4; margin: 16mm 14mm; }
body { font-family: 'Segoe UI', Arial, sans-serif; font-size: 9.5pt; color: #1f2937; }
h1 { font-size: 15pt; margin: 0 0 6pt; }
h2 { font-size: 11pt; background: #E6EAF2; padding: 3pt 6pt; margin: 12pt 0 6pt; break-after: avoid; }
p { margin: 3pt 0; line-height: 1.4; }
table { width: 100%; table-layout: fixed; border-collapse: collapse; margin: 4pt 0 6pt; break-inside: auto; }
tr { break-inside: avoid; }
th, td { border: 0.6pt solid #9ca3af; padding: 3pt 4pt; vertical-align: top; text-align: left; }
th { background: #f3f4f6; }
td:empty { height: 16pt; }
table.ttd, table.ttd th, table.ttd td { border: none; text-align: center; background: none; }
code { font-size: 8.5pt; }
"""


def main():
    src = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else SRC
    out = os.path.splitext(src)[0] + ".pdf"
    md = open(src, encoding="utf-8").read()
    md = md.split("\n---\n")[0]  # buang lampiran peneliti
    page = f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{md_to_html(md)}</body></html>"
    with sync_playwright() as p:
        browser = p.chromium.launch()
        pg = browser.new_page()
        pg.set_content(page)
        pg.pdf(path=out, format="A4", print_background=True,
               margin={"top": "16mm", "bottom": "16mm", "left": "14mm", "right": "14mm"})
        browser.close()
    print("Tersimpan:", out)


if __name__ == "__main__":
    main()
