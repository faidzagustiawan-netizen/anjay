"""Selaraskan "Lembar Konfirmasi Perusahaan.docx" dengan versi Markdown-nya, tanpa membuat dokumen baru.

Pemakaian (dari folder "Skripsi Pengembangan Lanjut v2"):
    python Alat/sinkron_lembar.py

Format docx lama (judul, tabel identitas, warna kepala tabel, tinggi baris) dipertahankan:
baris tabel ditambah dengan menyalin baris yang ada, lalu teksnya diganti dari Markdown.
"""
import copy
import os
import re

import docx

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MD = os.path.join(ROOT, "Kunjungan Perusahaan", "Lembar Konfirmasi Perusahaan.md")
DOCX = os.path.join(ROOT, "Kunjungan Perusahaan", "Lembar Konfirmasi Perusahaan.docx")


def bersih(t):
    return re.sub(r"\*+", "", t).strip()


def baca_md():
    """{huruf bagian: (judul, [paragraf pengantar], [baris tabel])}"""
    bagian, cur = {}, None
    for line in open(MD, encoding="utf-8").read().splitlines():
        m = re.match(r"## ([A-F])\. (.+)", line)
        if m:
            cur = m.group(1)
            bagian[cur] = (m.group(2), [], [])
            continue
        if line.startswith("## "):
            cur = None
        if not cur:
            continue
        if line.startswith("|"):
            sel = [c.strip() for c in line.strip().strip("|").split("|")]
            if not all(re.fullmatch(r"-+", c) for c in sel if c):
                bagian[cur][2].append(sel)
        elif line.strip():
            bagian[cur][1].append(bersih(line))
    return bagian


def isi_sel(cell, teks):
    teks = bersih(teks)
    paras = cell.paragraphs
    for p in paras[1:]:
        p._p.getparent().remove(p._p)
    p = paras[0]
    runs = p.runs
    if runs:
        r = runs[0]
        for x in runs[1:]:
            x._r.getparent().remove(x._r)
    else:
        r = p.add_run()
        r.font.size = docx.shared.Pt(11)
    for br in r._r.findall(docx.oxml.ns.qn("w:br")):
        r._r.remove(br)
    potong = re.split(r"\s*<br>\s*", teks)
    r.text = potong[0]
    for sisa in potong[1:]:
        r.add_break()
        r.add_text(sisa)


def samakan_baris(tabel, n_data):
    """Jumlah baris data = n_data; baris baru disalin dari baris data terakhir."""
    rows = tabel.rows
    while len(rows) - 1 < n_data:
        tr = copy.deepcopy(rows[-1]._tr)
        rows[-1]._tr.addnext(tr)
        rows = tabel.rows
    while len(rows) - 1 > n_data:
        rows[-1]._tr.getparent().remove(rows[-1]._tr)
        rows = tabel.rows


def ganti_paragraf(p, teks):
    runs = p.runs
    runs[0].text = teks
    for x in runs[1:]:
        x._r.getparent().remove(x._r)


def main():
    md = baca_md()
    d = docx.Document(DOCX)

    # Tabel identitas: tambah baris kewenangan narasumber bila belum ada.
    ident = d.tables[0]
    if not any("Kewenangan" in r.cells[0].text for r in ident.rows):
        tr = copy.deepcopy(ident.rows[2]._tr)
        ident.rows[2]._tr.addnext(tr)
        row = ident.rows[3]
        isi_sel(row.cells[0], "Kewenangan mewakili Perusahaan A, B, dan C")
        isi_sel(row.cells[1], "ya / tidak; dasar kewenangan: ..............................")

    # Judul bagian dan paragraf pengantar.
    judul = {p.text.strip()[:2]: p for p in d.paragraphs if re.match(r"[A-F]\. ", p.text.strip())}
    for huruf, (nama, pengantar, _) in md.items():
        p = judul[huruf + "."]
        ganti_paragraf(p, f"{huruf}. {nama}")
        nxt = p._p.getnext()
        lama = docx.text.paragraph.Paragraph(nxt, p._parent) if nxt is not None and nxt.tag.endswith("}p") else None
        if pengantar:
            if lama is not None and lama.text.strip():
                ganti_paragraf(lama, " ".join(pengantar))
        elif lama is not None and lama.text.strip():
            lama._p.getparent().remove(lama._p)

    # Tabel bagian A-F, berurutan sesuai dokumen.
    tabel_kode = [t for t in d.tables if t.rows[0].cells[0].text.strip() == "Kode"]
    for t, huruf in zip(tabel_kode, "ABCDEF"):
        _, _, baris = md[huruf]
        header, data = baris[0], baris[1:]
        samakan_baris(t, len(data))
        for ci, teks in enumerate(header):
            isi_sel(t.rows[0].cells[ci], teks)
        for ri, sel in enumerate(data, start=1):
            for ci, teks in enumerate(sel):
                isi_sel(t.rows[ri].cells[ci], teks)

    d.save(DOCX)
    print("tersimpan:", DOCX)
    for t, huruf in zip(tabel_kode, "ABCDEF"):
        print(huruf, [r.cells[0].text for r in t.rows[1:]])


if __name__ == "__main__":
    main()
