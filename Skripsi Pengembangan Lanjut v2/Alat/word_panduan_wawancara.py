"""Ubah Panduan Wawancara Kunjungan 1 (.md) menjadi .docx A4 tegak.

Pemakaian (dari folder "Skripsi Pengembangan Lanjut v2"):
    python Alat/word_panduan_wawancara.py
Keluaran: Kunjungan Perusahaan/Panduan Wawancara Kunjungan 1.docx

Tampilan mengikuti versi PDF (cetak_panduan_wawancara.py): judul bagian berlatar,
butir pendalaman berkotak centang, kode lembar kecil abu-abu.
"""
import os
import re

from docx import Document
from docx.enum.table import WD_ROW_HEIGHT_RULE
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Mm, Pt, RGBColor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "Kunjungan Perusahaan", "Panduan Wawancara Kunjungan 1.md")
OUT = os.path.join(ROOT, "Kunjungan Perusahaan", "Panduan Wawancara Kunjungan 1.docx")
LATAR = "E6EAF2"
KODE = re.compile(r"(\((?:A\d\.\d(?:–A\d\.\d)?|A\.\d)(?:, ?A\d\.\d)*\))")


def arsir(el, warna):
    pr = el.get_or_add_pPr() if el.tag == qn("w:p") else el.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), warna)
    pr.append(shd)


def garis_bawah(p):
    bdr = OxmlElement("w:pBdr")
    b = OxmlElement("w:bottom")
    for k, v in (("val", "single"), ("sz", "12"), ("space", "4"), ("color", "000000")):
        b.set(qn("w:" + k), v)
    bdr.append(b)
    p._p.get_or_add_pPr().append(bdr)


def isi_teks(p, teks, ukuran=11.5):
    """Tulis teks dengan **tebal**, *miring*, dan kode lembar kecil abu-abu."""
    for bag in re.split(r"(\*\*.+?\*\*|\*.+?\*)", teks):
        if not bag:
            continue
        tebal, miring = bag.startswith("**"), bag.startswith("*") and not bag.startswith("**")
        bag = bag.strip("*")
        for pot in KODE.split(bag):
            if not pot:
                continue
            r = p.add_run(pot)
            r.bold, r.italic = tebal, miring
            r.font.size = Pt(ukuran)
            if KODE.fullmatch(pot):
                r.font.size = Pt(9)
                r.font.color.rgb = RGBColor(0x55, 0x55, 0x55)


def jarak(p, sebelum=0, sesudah=4, kiri=None, gantung=None):
    f = p.paragraph_format
    f.space_before, f.space_after, f.line_spacing = Pt(sebelum), Pt(sesudah), 1.15
    if kiri is not None:
        f.left_indent, f.first_line_indent = Mm(kiri), Mm(-gantung)


def tabel(doc, baris):
    sel = lambda r: [c.strip() for c in r.strip("|").split("|")]
    data = [sel(r) for r in baris if not re.match(r"^\|[-| ]+\|$", r)]
    t = doc.add_table(rows=len(data), cols=len(data[0]))
    t.style = "Table Grid"
    lebar = [Mm(22), Mm(88), Mm(60)] if len(data[0]) == 3 else [Mm(24), Mm(146)]
    t.autofit = False
    for col, w in zip(t.columns, lebar):
        col.width = w
    for i, r in enumerate(data):
        if i > 0:  # ruang tulis jawaban
            t.rows[i].height = Mm(35 if r[1].startswith("**") else 20)
            t.rows[i].height_rule = WD_ROW_HEIGHT_RULE.AT_LEAST
        for j, c in enumerate(r):
            cell = t.cell(i, j)
            cell.width = lebar[j]
            p = cell.paragraphs[0]
            jarak(p, 1, 1)
            isi_teks(p, f"**{c}**" if i == 0 else c, 10.5)
            if i == 0:
                arsir(cell._tc, LATAR)


def main():
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Mm(210), Mm(297)
    sec.top_margin, sec.bottom_margin, sec.left_margin, sec.right_margin = Mm(18), Mm(16), Mm(20), Mm(20)
    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
    normal.font.size = Pt(11.5)

    # Nomor halaman di kaki: "1/3"
    kaki = sec.footer.paragraphs[0]
    kaki.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for kode in ("PAGE", None, "NUMPAGES"):
        if kode is None:
            kaki.add_run("/").font.size = Pt(8)
            continue
        r = kaki.add_run()
        r.font.size = Pt(8)
        for tipe, teks in (("begin", None), (None, kode), ("end", None)):
            if tipe:
                fc = OxmlElement("w:fldChar")
                fc.set(qn("w:fldCharType"), tipe)
                r._r.append(fc)
            else:
                it = OxmlElement("w:instrText")
                it.set(qn("xml:space"), "preserve")
                it.text = teks
                r._r.append(it)

    bagian, buf = "", []
    baris_md = open(SRC, encoding="utf-8").read().splitlines() + [""]
    for s in (b.strip() for b in baris_md):
        if s.startswith("|"):
            buf.append(s)
            continue
        if buf:
            tabel(doc, buf)
            buf = []
        if not s:
            continue
        if s.startswith("# "):
            p = doc.add_paragraph()
            isi_teks(p, f"**{s[2:]}**", 17)
            garis_bawah(p)
            jarak(p, 0, 8)
        elif s.startswith("## "):
            bagian = s[3:]
            p = doc.add_paragraph()
            isi_teks(p, f"**{bagian}**", 13)
            arsir(p._p, LATAR)
            p.paragraph_format.keep_with_next = True
            jarak(p, 12, 5)
        elif s.startswith("- "):
            cek = bagian[:2] in ("1.", "2.", "3.", "4.")
            p = doc.add_paragraph()
            r = p.add_run(("☐" if cek else "•") + "\t")
            r.font.size = Pt(13 if cek else 11.5)
            isi_teks(p, s[2:])
            p.paragraph_format.tab_stops.add_tab_stop(Mm(7))
            jarak(p, 0, 3, kiri=7, gantung=6)
        else:
            p = doc.add_paragraph()
            isi_teks(p, s)
            jarak(p, 0, 5)
            if s.startswith(("**Pembuka", "Pendalaman")):
                p.paragraph_format.keep_with_next = True
    doc.save(OUT)
    print("tersimpan:", OUT)


if __name__ == "__main__":
    main()
