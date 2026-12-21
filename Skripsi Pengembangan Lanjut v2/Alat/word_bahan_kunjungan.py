"""Ubah bahan kunjungan (.md bertabel) menjadi .docx A4 tegak untuk narasumber.

Pemakaian (dari folder "Skripsi Pengembangan Lanjut v2"):
    python Alat/word_bahan_kunjungan.py            # Bahan Demo Inkremen 1 dan Panduan Wawancara Inkremen 2
    python Alat/word_bahan_kunjungan.py BERKAS.md  # berkas .md lain, .docx di folder yang sama

Tampilan mengikuti versi PDF (cetak_bahan_demo.py): judul bagian berlatar, tabel bergaris,
kolom isian (Hasil, Catatan, Jawaban) dilebarkan untuk tulisan tangan, tabel tanda tangan tanpa garis.
Bagian "Lampiran peneliti" (sesudah garis ---) tidak ikut. Metadata penulis dikosongkan.
"""
import os
import re
import sys

from docx import Document
from docx.enum.table import WD_ROW_HEIGHT_RULE, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Mm, Pt, RGBColor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BAWAAN = [
    os.path.join(ROOT, "Kunjungan Perusahaan", "Bahan Demo Inkremen 1.md"),
    os.path.join(ROOT, "Kunjungan Perusahaan", "Panduan Wawancara Inkremen 2.md"),
]
LEBAR_ISI = 182  # mm, A4 210 dikurangi margin 14 + 14
LATAR_JUDUL, LATAR_KEPALA, GARIS = "E6EAF2", "F3F4F6", "9CA3AF"
# Proporsi kolom (persen) menurut judul kolom terakhir dan jumlah kolom.
LEBAR = {
    ("Catatan", 6): [7, 11, 26, 26, 7, 23],
    ("Jawaban", 3): [7, 50, 43],
    ("Direksi dan owner", 6): [14, 26, 15, 15, 15, 15],
    ("Sesudah inkremen 1", 2): [40, 60],
    ("Dikembalikan", 5): [32, 17, 17, 17, 17],
    ("Centang", 2): [80, 20],
    ("Catatan", 7): [8, 14, 23, 22, 13, 7, 13],
    ("Alasan diuji ulang", 3): [10, 25, 65],
}
TINGGI_ISIAN = {"Catatan": 14, "Jawaban": 22}  # mm, tinggi minimum baris yang diisi tangan


def arsir(sel, warna):
    shd = OxmlElement("w:shd")
    for k, v in (("val", "clear"), ("color", "auto"), ("fill", warna)):
        shd.set(qn("w:" + k), v)
    sel._tc.get_or_add_tcPr().append(shd)


def arsir_paragraf(p, warna):
    shd = OxmlElement("w:shd")
    for k, v in (("val", "clear"), ("color", "auto"), ("fill", warna)):
        shd.set(qn("w:" + k), v)
    p._p.get_or_add_pPr().append(shd)


def garis_tabel(tabel, ada=True):
    tblPr = tabel._tbl.tblPr
    b = OxmlElement("w:tblBorders")
    for sisi in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement("w:" + sisi)
        if ada:
            for k, v in (("val", "single"), ("sz", "4"), ("space", "0"), ("color", GARIS)):
                e.set(qn("w:" + k), v)
        else:
            e.set(qn("w:val"), "nil")
        b.append(e)
    tblPr.append(b)


def ulang_kepala(baris):
    trPr = baris._tr.get_or_add_trPr()
    e = OxmlElement("w:tblHeader")
    e.set(qn("w:val"), "true")
    trPr.append(e)


def jangan_terpotong(baris):
    trPr = baris._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:cantSplit"))


def isi(p, teks, ukuran=9.5, tebal=False):
    """Tulis teks dengan **tebal**, *miring*, `kode`, dan <br>."""
    teks = teks.replace("<br>", "\n")
    for bag in re.split(r"(\*\*.+?\*\*|`.+?`|\*.+?\*)", teks):
        if not bag:
            continue
        b, i, kode = bag.startswith("**"), bag.startswith("*") and not bag.startswith("**"), bag.startswith("`")
        bag = bag.strip("*`") if (b or i or kode) else bag
        r = p.add_run(bag)
        r.bold = tebal or b
        r.italic = i
        r.font.size = Pt(ukuran - 1 if kode else ukuran)
        if kode:
            r.font.name = "Consolas"


def format_par(p, sebelum=2, sesudah=2):
    f = p.paragraph_format
    f.space_before, f.space_after, f.line_spacing = Pt(sebelum), Pt(sesudah), 1.2


def tabel(doc, baris_md):
    baris = [r for r in baris_md if not re.fullmatch(r"\|[\s\-|:]+\|", r.strip())]
    sel = [[c.strip() for c in r.strip().strip("|").split("|")] for r in baris]
    kepala, badan = sel[0], sel[1:]
    ttd = kepala[0] in ("Pengawas", "Narasumber")
    n = len(kepala)
    if ttd:  # beri jarak dari isian di atasnya dan jaga tanda tangan tetap satu halaman
        jarak = doc.add_paragraph()
        format_par(jarak, 0, 0)
        jarak.paragraph_format.space_before = Pt(14)
        jarak.paragraph_format.keep_with_next = True
    t = doc.add_table(rows=len(sel), cols=n)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    garis_tabel(t, not ttd)

    prop = LEBAR.get((kepala[-1], n)) or ([50, 50] if ttd else [100 / n] * n)
    lebar = [Mm(LEBAR_ISI * x / 100) for x in prop]
    for i, r in enumerate(sel):
        row = t.rows[i]
        if i == 0 and not ttd:
            ulang_kepala(row)
        else:
            jangan_terpotong(row)
        for j in range(n):
            c = row.cells[j]
            c.width = lebar[j]
            p = c.paragraphs[0]
            format_par(p, 1, 1)
            # Kepala tabel tidak terpisah dari isinya; tabel pendek tidak terbelah halaman.
            p.paragraph_format.keep_with_next = not ttd and (i == 0 or (len(sel) <= 5 and i < len(sel) - 1))
            teks = r[j] if j < len(r) else ""
            if ttd:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                isi(p, teks, 10.5, tebal=(i == 0))
            else:
                isi(p, teks, 9.5, tebal=(i == 0))
                if i == 0:
                    arsir(c, LATAR_KEPALA)
                elif j > 0 and ("☐" in teks or teks == "–") and kepala[-1] in ("Dikembalikan", "Centang"):
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    for run in list(p.runs):
                        run._r.getparent().remove(run._r)
                    for bag in re.split("(☐)", teks):
                        if bag:
                            run = p.add_run(bag)
                            run.font.size = Pt(13 if bag == "☐" else 9.5)
        # Baris isian: kolom terakhir kosong diberi tinggi minimum untuk tulisan tangan.
        if i > 0 and not ttd and kepala[-1] in TINGGI_ISIAN and not (r[-1] if r else ""):
            row.height = Mm(TINGGI_ISIAN[kepala[-1]])
            row.height_rule = WD_ROW_HEIGHT_RULE.AT_LEAST
    for j, w in enumerate(lebar):  # Word membaca lebar kolom dari tblGrid
        t.columns[j].width = w
    spasi = doc.add_paragraph()
    format_par(spasi, 0, 0)
    spasi.paragraph_format.line_spacing = 0.6


def nomor_halaman(sec):
    p = sec.footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for kode in ("begin", None, "end"):
        r = p.add_run()
        r.font.size = Pt(8)
        if kode is None:
            it = OxmlElement("w:instrText")
            it.set(qn("xml:space"), "preserve")
            it.text = "PAGE"
            r._r.append(it)
        else:
            fc = OxmlElement("w:fldChar")
            fc.set(qn("w:fldCharType"), kode)
            r._r.append(fc)


def buat(src):
    out = os.path.splitext(src)[0] + ".docx"
    md = open(src, encoding="utf-8").read().split("\n---\n")[0]  # buang lampiran peneliti

    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Mm(210), Mm(297)
    sec.top_margin, sec.bottom_margin, sec.left_margin, sec.right_margin = Mm(16), Mm(16), Mm(14), Mm(14)
    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
    normal.font.size = Pt(9.5)
    normal.font.color.rgb = RGBColor(0x1F, 0x29, 0x37)
    nomor_halaman(sec)
    cp = doc.core_properties
    cp.author = cp.last_modified_by = cp.comments = cp.keywords = cp.category = ""
    cp.title = os.path.splitext(os.path.basename(src))[0]
    cp.revision = 1

    tab = []
    for line in md.splitlines() + [""]:
        if line.startswith("|"):
            tab.append(line)
            continue
        if tab:
            tabel(doc, tab)
            tab = []
        if line.startswith("# "):
            p = doc.add_paragraph()
            format_par(p, 0, 6)
            isi(p, line[2:], 15, tebal=True)
        elif line.startswith("## "):
            p = doc.add_paragraph()
            format_par(p, 10, 4)
            arsir_paragraf(p, LATAR_JUDUL)
            p.paragraph_format.keep_with_next = True
            isi(p, line[3:], 11, tebal=True)
        elif re.match(r"^\d+\. ", line):
            p = doc.add_paragraph()
            format_par(p, 1, 1)
            p.paragraph_format.left_indent, p.paragraph_format.first_line_indent = Mm(6), Mm(-6)
            isi(p, line)
        elif line.startswith(".") and set(line.strip()) == {"."}:
            p = doc.add_paragraph()  # garis titik untuk tulisan tangan
            format_par(p, 8, 2)
            isi(p, "." * 150, 9)
        elif line.strip():
            p = doc.add_paragraph()
            format_par(p)
            isi(p, line)
    doc.save(out)
    print("Tersimpan:", out)


def main():
    for src in [os.path.abspath(a) for a in sys.argv[1:]] or BAWAAN:
        buat(src)


if __name__ == "__main__":
    main()
