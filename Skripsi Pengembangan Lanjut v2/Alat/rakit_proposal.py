"""Rakit proposal skripsi v2 dari Template Filkom v3.0 dan draf Markdown.

Pemakaian (dari folder "Skripsi Pengembangan Lanjut v2"):
    python Alat/rakit_proposal.py
    RAKIT_TANPA_PDF=1 python Alat/rakit_proposal.py   (hanya Word, tanpa ekspor PDF)

Masukan : Proposal/Draf Bab 1-4.md, Kunjungan Perusahaan/Hasil Wawancara Kunjungan 1.md,
          Referensi/referensi-v2.bib, Proposal/Gambar/*.png, Template/Template-ProposalSkripsi-v3.0.docx
Keluaran: Proposal/Proposal Skripsi v2.docx (field daftar isi/tabel/gambar diperbarui lewat Word)
"""
import copy
import os
import re
import sys

import docx
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_COLOR_INDEX, WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

from persamaan import omath, omath_para

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, 'Template', 'Template-ProposalSkripsi-v3.0.docx')
OUT = os.environ.get('RAKIT_OUT') or os.path.join(ROOT, 'Proposal', 'Versi Lama', 'Proposal Skripsi Pengembangan Lanjut v4.docx')
BAB = [os.path.join(ROOT, 'Proposal', f'Draf Bab {i}.md') for i in (1, 2, 3, 4)]
LEMBAR = os.path.join(ROOT, 'Kunjungan Perusahaan', 'Hasil Wawancara Kunjungan 1.md')
LEMBAR_LANJUTAN = os.path.join(ROOT, 'Kunjungan Perusahaan', 'Hasil Wawancara Lanjutan 26 Oktober.md')
# Lembar wawancara inkremen berikutnya: (judul bagian, kalimat pengantar, jalur md). Hanya bagian "## A." yang dirakit.
LEMBAR_TAMBAHAN = []
BIB = os.path.join(ROOT, 'Referensi', 'referensi-v2.bib')
GAMBAR = os.path.join(ROOT, 'Proposal', 'Gambar')

JUDUL = 'PENGEMBANGAN LANJUT MODUL PENGELOLAAN AKTIVITAS PENGGUNA PADA SISTEM INFORMASI PROGRES KONSTRUKSI PT PODORUKUN MENGGUNAKAN MODEL INCREMENTAL'
TEXT_WIDTH = 8153  # dxa, lebar teks template (A4, margin kiri 4 cm, kanan 3 cm)
LAMPIRAN_B = os.path.join(ROOT, 'Proposal', 'Lampiran B Ringkasan Temuan Awal.md')

# Kunci .bib yang disitasi di Bab 1-4 beserta penanda teksnya, untuk memeriksa bahwa semuanya memang muncul.
DISITASI = {
    'majid2026': 'Majid', 'herdiansah2025': 'Herdiansah', 'wanita2023': 'Wanita', 'suharso2026': 'Suharso',
    'yuricha2023': 'Yuricha', 'regueiro2021': 'Regueiro', 'fedianto2024': 'Fedianto',
    'ayu2024': 'Ayu, et al.', 'putri2025': 'Putri, Afriansyah', 'sulaiman2025': 'Sulaiman', 'aprilisa2024': 'Aprilisa',
    'kim2020': 'Kim, et al., 2020', 'kim2025': 'Kim, et al. (2025)', 'groll2025': 'Groll, Fuchs dan Pernul',
    'song2019': 'Song, et al.', 'renaud2024': 'Renaud', 'padayachee2016': 'Padayachee', 'ullah2024': 'Ullah',
    'adlermilstein2020': 'Adler-Milstein', 'marcoperez2026': 'Marco-Pérez', 'ayalarivera2024': 'Ayala-Rivera',
    'peffers2007': 'Peffers', 'venable2016': 'Venable', 'moh2024': 'Moh, et al.', 'anas2024': 'Anas', 'nist2020': 'NIST, 2020',
    'owasp2021': 'OWASP Foundation', 'kuhrmann2019': 'Kuhrmann', 'pressman2010': 'Pressman', 'mcleod2007': 'McLeod',
    'dumas2018': 'Dumas', 'braun2006': 'Braun dan Clarke', 'omg2013': 'Object Management Group, 2013', 'omg2017': 'Object Management Group, 2017',
    'istqb2019': 'ISTQB', 'nist53a2022': 'NIST, 2022',
    'uu27-2022': 'Nomor 27 Tahun 2022',
}

PENANDA = re.compile(r'\[(?:[Kk]onfirmasi|KONFIRMASI|VERIFIKASI|TAMBAH|CEK)[^\]]*\]')


# ---------------------------------------------------------------- utilitas XML

def set_text(p, text):
    """Ganti teks paragraf, mempertahankan format run pertama."""
    runs = p.runs
    if not runs:
        p.add_run(text)
        return
    runs[0].text = text
    for r in runs[1:]:
        r._r.getparent().remove(r._r)


def field_runs(p, instr, shown):
    """Sisipkan field sederhana (begin-instr-separate-hasil-end) ke paragraf."""
    def r_with(child):
        r = OxmlElement('w:r')
        r.append(child)
        p._p.append(r)
    b = OxmlElement('w:fldChar'); b.set(qn('w:fldCharType'), 'begin'); r_with(b)
    it = OxmlElement('w:instrText'); it.set(qn('xml:space'), 'preserve'); it.text = instr; r_with(it)
    s = OxmlElement('w:fldChar'); s.set(qn('w:fldCharType'), 'separate'); r_with(s)
    t = OxmlElement('w:t'); t.text = shown; r_with(t)
    e = OxmlElement('w:fldChar'); e.set(qn('w:fldCharType'), 'end'); r_with(e)


def hyperlink(p, url):
    """Sisipkan tautan yang dapat diklik (relasi eksternal + gaya Hyperlink)."""
    rid = p.part.relate_to(url, 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink',
                           is_external=True)
    h = OxmlElement('w:hyperlink'); h.set(qn('r:id'), rid)
    # Revisi dosen 18 Des 2026: tautan DOI tidak berwarna biru; tetap dapat diklik, tampil seperti teks biasa.
    r = OxmlElement('w:r')
    t = OxmlElement('w:t'); t.text = url; r.append(t)
    h.append(r)
    p._p.append(h)


def add_inline(p, text, base_bold=False):
    """Tambahkan teks berformat Markdown sederhana: ***x***, **x**, *x*, $rumus$, dan penanda draf."""
    token = re.compile(r'(`[^`]+`|\$[^$]+\$|\*\*\*[^*]+\*\*\*|\*\*[^*]+\*\*|\*[^*]+\*|' + PENANDA.pattern + ')')
    for part in token.split(text):
        if not part:
            continue
        if part.startswith('$') and part.endswith('$') and len(part) > 2:
            p._p.append(omath(part[1:-1]))
            continue
        if part.startswith('`') and part.endswith('`') and len(part) > 2:
            r = p.add_run(part[1:-1])
            r.bold = base_bold or None
            r.font.name = 'Courier New'
            r._r.get_or_add_rPr().get_or_add_rFonts().set(qn('w:cs'), 'Courier New')
            continue
        bold, italic, mark = base_bold, False, False
        if part.startswith('***') and part.endswith('***'):
            part, bold, italic = part[3:-3], True, True
        elif part.startswith('**') and part.endswith('**'):
            part, bold = part[2:-2], True
        elif part.startswith('*') and part.endswith('*') and len(part) > 1:
            part, italic = part[1:-1], True
        elif PENANDA.fullmatch(part):
            mark = True
        # Angka superskrip Unicode (¹²³) dijadikan angka biasa berformat superskrip Word
        # agar ukuran dan posisinya seragam di semua fon.
        for i, bagian in enumerate(SUPERSKRIP_RE.split(part)):
            if not bagian:
                continue
            sup = i % 2 == 1
            r = p.add_run(bagian.translate(SUPERSKRIP) if sup else bagian)
            r.bold = bold or None
            r.italic = italic or None
            r.font.superscript = sup or None
            if mark:
                r.font.highlight_color = WD_COLOR_INDEX.YELLOW


SUPERSKRIP = str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹', '0123456789')
SUPERSKRIP_RE = re.compile('([⁰¹²³⁴⁵⁶⁷⁸⁹]+)')


def lekatkan_ke_tabel(doc):
    """Keterangan atau catatan tepat di bawah tabel dijaga sehalaman dengan baris terakhir tabel."""
    body = doc.element.body
    akhir = body[-1] if body[-1].tag != qn('w:sectPr') else body[-2]
    el = akhir
    # lewati paragraf jarak dan catatan sebelumnya sampai bertemu tabel
    while el is not None and el.tag == qn('w:p'):
        teks = ''.join(el.itertext()).strip()
        if teks and not (teks.startswith('Keterangan') or teks[:1] in '¹²³⁴⁵⁶⁷⁸⁹'):
            return
        el = el.getprevious()
    if el is None or el.tag != qn('w:tbl'):
        return
    from docx.text.paragraph import Paragraph
    anak = list(body)
    for n in anak[anak.index(el):anak.index(akhir) + 1]:
        if n.tag == qn('w:tbl'):
            for p in n.findall(qn('w:tr'))[-1].iter(qn('w:p')):
                Paragraph(p, None).paragraph_format.keep_with_next = True
        else:
            Paragraph(n, None).paragraph_format.keep_with_next = True


def catatan_tabel(doc, s):
    """Catatan di bawah tabel (¹ ...): ukuran isi tabel, rata kiri, baris lanjutan menjorok di bawah teks."""
    p = doc.add_paragraph(style='Table Content')
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pf = p.paragraph_format
    pf.left_indent, pf.first_line_indent = Cm(0.4), Cm(-0.4)
    pf.tab_stops.add_tab_stop(Cm(0.4))
    lekatkan_ke_tabel(doc)
    m = re.match(r'^([⁰¹²³⁴⁵⁶⁷⁸⁹]+)\s*(.*)$', s)
    add_inline(p, m.group(1))
    p.add_run('\t')
    add_inline(p, m.group(2))


class Penomoran:
    """Membuat numId baru per daftar agar penomoran List Number dimulai ulang dari 1."""

    def __init__(self, document):
        self.doc = document
        self.numbering = document.part.numbering_part.element
        style = document.styles['List Number']
        num_id = style.element.pPr.numPr.numId.val
        num = [n for n in self.numbering.findall(qn('w:num')) if n.get(qn('w:numId')) == str(num_id)][0]
        self.abstract = num.find(qn('w:abstractNumId')).get(qn('w:val'))
        self.next_id = max(int(n.get(qn('w:numId'))) for n in self.numbering.findall(qn('w:num'))) + 1

    def baru(self):
        num = OxmlElement('w:num'); num.set(qn('w:numId'), str(self.next_id))
        a = OxmlElement('w:abstractNumId'); a.set(qn('w:val'), self.abstract); num.append(a)
        lo = OxmlElement('w:lvlOverride'); lo.set(qn('w:ilvl'), '0')
        so = OxmlElement('w:startOverride'); so.set(qn('w:val'), '1'); lo.append(so); num.append(lo)
        self.numbering.append(num)
        self.next_id += 1
        return self.next_id - 1

    @staticmethod
    def pasang(p, num_id):
        pPr = p._p.get_or_add_pPr()
        numPr = OxmlElement('w:numPr')
        il = OxmlElement('w:ilvl'); il.set(qn('w:val'), '0'); numPr.append(il)
        ni = OxmlElement('w:numId'); ni.set(qn('w:val'), str(num_id)); numPr.append(ni)
        pPr.append(numPr)


def caption(doc, jenis, judul, posisi_atas=True):
    """Keterangan tabel/gambar dengan field STYLEREF dan SEQ seperti template."""
    p = doc.add_paragraph(style='Caption')
    p.add_run(f'{jenis} ')
    field_runs(p, ' STYLEREF 1 \\s ', '1')
    p.add_run('.')
    field_runs(p, f' SEQ {jenis} \\* ARABIC \\s 1 ', '1')
    p.add_run(' ')
    add_inline(p, judul)
    # Keterangan gambar tidak dikunci ke paragraf sesudahnya (gaya Caption menguncinya) agar gambar
    # yang masih muat tidak terdorong ke halaman berikutnya.
    p.paragraph_format.keep_with_next = bool(posisi_atas)
    return p


def kunci_grid(t, widths):
    """Lebar kolom dicatat juga pada tblGrid dan tblW. Tata letak tetap tidak dipasang di sini: Word lebih
    dahulu menyesuaikan lebar dengan isi, lalu tabel_lanjutan membekukan lebar hasil penyesuaian itu."""
    tbl = t._tbl
    grid = tbl.tblGrid
    for gc, w in zip(grid.findall(qn('w:gridCol')), widths):
        gc.set(qn('w:w'), str(int(w)))
    tblPr = tbl.tblPr
    lama = tblPr.find(qn('w:tblW'))
    if lama is not None:
        tblPr.remove(lama)
    tw = OxmlElement('w:tblW'); tw.set(qn('w:w'), str(int(sum(widths)))); tw.set(qn('w:type'), 'dxa')
    tblPr.append(tw)


GAMBAR_SEL = re.compile(r'^!\[[^\]]*\]\(([^)]+)\)$')


def tabel(doc, header, rows, lebar_teks=TEXT_WIDTH):
    """Tabel bergaris. Sel berisi ![](berkas.png) diisi gambar (misalnya simbol notasi) rata tengah."""
    asli = rows
    rows = [[('x' * 12 if GAMBAR_SEL.match(c) else c) for c in r] for r in rows]  # lebar kolom gambar tetap
    widths = []
    for i in range(len(header)):
        isi = [len(r[i]) for r in rows if i < len(r)] or [0]
        rata = sum(isi) / len(isi)
        terpanjang_kata = max(len(w) for w in (header[i] + ' ' + ' '.join(r[i] for r in rows if i < len(r))).split())
        widths.append(max(rata, terpanjang_kata * 1.3, 6) ** 0.85)
    total = sum(widths)
    widths = [int(lebar_teks * w / total) for w in widths]
    # Kolom simbol notasi dikunci 2,8 cm agar ikon (dibuat selebar 2,6 cm) tidak diperkecil
    # dan tulisan di dalamnya tetap terbaca; sisa lebar dibagi ke kolom lain sebanding.
    kol_gbr = [i for i in range(len(header)) if any(i < len(r) and GAMBAR_SEL.match(r[i]) for r in asli)]
    if kol_gbr:
        tetap = int(2.8 * 567)
        sisa = [i for i in range(len(header)) if i not in kol_gbr]
        lebar_sisa = lebar_teks - tetap * len(kol_gbr)
        jumlah_sisa = sum(widths[i] for i in sisa)
        widths = [tetap if i in kol_gbr else int(lebar_sisa * widths[i] / jumlah_sisa) for i in range(len(header))]
    t = doc.add_table(rows=1 + len(rows), cols=len(header))
    tblPr = t._tbl.tblPr
    kunci_grid(t, widths)
    borders = OxmlElement('w:tblBorders')
    for side in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        e = OxmlElement(f'w:{side}')
        e.set(qn('w:val'), 'single'); e.set(qn('w:sz'), '4'); e.set(qn('w:space'), '0'); e.set(qn('w:color'), '000000')
        borders.append(e)
    tblPr.append(borders)
    trPr = t.rows[0]._tr.get_or_add_trPr()
    trPr.append(OxmlElement('w:tblHeader'))
    # Tabel lima kolom berisi uraian panjang diperlakukan seperti tabel lebar agar barisnya tidak setinggi halaman.
    padat = len(header) == 5 and any(sum(len(c) for c in r) > 550 for r in rows)
    for ri, data in enumerate([header] + rows):
        row = t.rows[ri]
        if ri:
            cs = OxmlElement('w:cantSplit'); row._tr.get_or_add_trPr().append(cs)
        for ci in range(len(header)):
            cell = row.cells[ci]
            cell.width = Cm(widths[ci] / 567)
            p = cell.paragraphs[0]
            p.style = doc.styles['Table Column Title' if ri == 0 else 'Table Content']
            if ri:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            gbr = GAMBAR_SEL.match(asli[ri - 1][ci]) if ri and ci < len(asli[ri - 1]) else None
            if gbr:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                berkas = os.path.join(ROOT, 'Proposal', gbr.group(1))
                p.add_run().add_picture(berkas, width=Cm(min(2.6, widths[ci] / 567 - 0.3)))
                cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            else:
                add_inline(p, (data[ci] if ci < len(data) else '').replace('<br>', '\n'))
            # Judul kolom tidak boleh tertinggal sendirian di dasar halaman; tabel pendek dijaga utuh satu halaman.
            pendek = len(rows) <= 5 and sum(len(c) for r in rows for c in r) < 450 and not any(
                GAMBAR_SEL.match(c) for r in asli for c in r)
            if ri == 0 or (pendek and ri < len(rows)):
                p.paragraph_format.keep_with_next = True
            if len(header) >= 6 or padat:  # tabel lebar tetap tegak (Panduan 3.6.3.2): huruf diperkecil agar muat
                for r in p.runs:
                    r.font.size = Pt(9)
    for ri, data in enumerate(rows, 1):  # baris kelompok (hanya sel pertama terisi) dibentangkan selebar tabel
        if len(header) > 2 and data[0] and not any(c.strip() for c in data[1:]):
            t.rows[ri].cells[0].merge(t.rows[ri].cells[-1])
    doc.add_paragraph(style='Body Text')  # jarak setelah tabel
    return t


KODE_JUDUL = re.compile(r'^\*\*(Algoritme [A-Z]?\.?\d+(?:\.\d+)?:.*)\*\*\s*$')
KODE_BUKA = re.compile(r'^```\w*\s*(?:\{baris=(\d+)\})?\s*$')


def tabel_kode(doc, judul, baris_kode, awal=1):
    """Kode sumber menurut Template Skripsi Filkom v3.0 (subbab Kode Sumber): tabel dua kolom, baris
    pertama berisi judul "Algoritme n: ..." selebar tabel, kolom ke-1 nomor baris, kolom ke-2 kode,
    gaya Source Code (Courier New 9, spasi tunggal). Template menaruh seluruh kode dalam satu sel;
    di sini satu baris kode satu baris tabel tanpa garis antarbaris, supaya nomor tetap sejajar
    bila baris kode yang panjang terlipat. Nomor baris mengikuti berkas asli ({baris=n})."""
    gaya = 'Source Code' if 'Source Code' in [s.name for s in doc.styles] else 'Body Text'
    lebar_no = 600 if awal + len(baris_kode) > 100 else 450
    t = doc.add_table(rows=1 + len(baris_kode), cols=2)
    t.autofit = False
    borders = OxmlElement('w:tblBorders')
    for side, val in (('top', 'single'), ('left', 'single'), ('bottom', 'single'), ('right', 'single'),
                      ('insideH', 'nil'), ('insideV', 'single')):
        e = OxmlElement(f'w:{side}')
        e.set(qn('w:val'), val)
        if val != 'nil':
            e.set(qn('w:sz'), '4'); e.set(qn('w:space'), '0'); e.set(qn('w:color'), '000000')
        borders.append(e)
    t._tbl.tblPr.append(borders)

    def isi(cell, teks, lebar):
        cell.width = Cm(lebar / 567)
        p = cell.paragraphs[0]
        p.style = doc.styles[gaya]
        f = p.paragraph_format
        f.first_line_indent = Cm(0)
        f.space_before = f.space_after = Pt(0)
        f.line_spacing = 1.0
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT  # rata kanan-kiri meregangkan spasi kode
        f.keep_with_next = len(baris_kode) <= 12  # kode pendek dijaga utuh satu halaman
        r = p.add_run(teks)
        r.font.name = 'Courier New'
        r.font.size = Pt(9)
        r._r.get_or_add_rPr().get_or_add_rFonts().set(qn('w:cs'), 'Courier New')
        return p

    kepala = t.rows[0].cells[0].merge(t.rows[0].cells[1])
    isi(kepala, judul.replace('*', ''), TEXT_WIDTH).paragraph_format.keep_with_next = True
    tcPr = kepala._tc.get_or_add_tcPr()
    tcb = OxmlElement('w:tcBorders')
    bawah = OxmlElement('w:bottom')
    bawah.set(qn('w:val'), 'single'); bawah.set(qn('w:sz'), '4'); bawah.set(qn('w:space'), '0'); bawah.set(qn('w:color'), '000000')
    tcb.append(bawah)
    tcPr.append(tcb)
    t.rows[0]._tr.get_or_add_trPr().append(OxmlElement('w:cantSplit'))
    # Indentasi bersama dibuang (potongan dari dalam fungsi); nomor baris tetap nomor asli.
    tepi = min((len(b) - len(b.lstrip()) for b in baris_kode if b.strip()), default=0)
    baris_kode = [b[tepi:] for b in baris_kode]
    for k, kode in enumerate(baris_kode, 1):
        row = t.rows[k]
        row._tr.get_or_add_trPr().append(OxmlElement('w:cantSplit'))
        isi(row.cells[0], str(awal + k - 1), lebar_no).alignment = WD_ALIGN_PARAGRAPH.RIGHT
        isi(row.cells[1], kode.replace('\t', '  '), TEXT_WIDTH - lebar_no)
        if k <= 4:  # judul algoritme tidak tertinggal dengan satu-dua baris kode di dasar halaman
            for c in row.cells:
                c.paragraphs[0].paragraph_format.keep_with_next = True
    for p in t.rows[-1].cells[0].paragraphs + t.rows[-1].cells[1].paragraphs:
        p.paragraph_format.keep_with_next = False
    doc.add_paragraph(style='Body Text')  # jarak setelah tabel
    return t


def baca_blok_kode(baris, i):
    """Mulai di baris ``` pembuka; kembalikan (nomor awal, isi baris, indeks baris ``` penutup)."""
    m = KODE_BUKA.match(baris[i].strip())
    awal = int(m.group(1)) if m and m.group(1) else 1
    j = i + 1
    while not baris[j].strip().startswith('```'):
        j += 1
    return awal, [b.rstrip() for b in baris[i + 1:j]], j


# ---------------------------------------------------------------- Markdown -> docx

def baca_md(path):
    teks = open(path, encoding='utf8').read()
    # <!-- halaman baru --> memaksa unsur berikutnya mulai di halaman baru (dipasang penulis
    # agar judul atau awal paragraf tidak tertinggal sendiri di dasar halaman).
    teks = re.sub(r'<!--\s*halaman baru\s*-->', HALAMAN_BARU, teks)
    return re.sub(r'<!--.*?-->', '', teks, flags=re.S)


HALAMAN_BARU = '@@HALAMAN_BARU@@'


def sel(baris):
    return [c.strip() for c in baris.strip().strip('|').split('|')]


def tulis_bab(doc, nomor, path, penomoran, laporan):
    baris = baca_md(path).split('\n')
    i = 0
    tunda_tabel = tunda_gambar = tunda_kode = None
    daftar_num = None
    daftar_jenis = None
    no_persamaan = 0
    lebar_cm = TEXT_WIDTH / 1440 * 2.54
    awal_halaman = None  # indeks paragraf pertama sesudah penanda halaman baru
    while i < len(baris):
        if awal_halaman is not None and len(doc.paragraphs) > awal_halaman:
            doc.paragraphs[awal_halaman].paragraph_format.page_break_before = True
            awal_halaman = None
        b = baris[i].rstrip()
        s = b.strip()
        if s == HALAMAN_BARU:
            awal_halaman = len(doc.paragraphs)
            i += 1
            continue
        if not s:
            daftar_num = daftar_jenis = None
            i += 1
            continue
        if s.startswith('# '):
            judul = re.sub(r'^#\s+BAB\s+\d+\s+', '', s)
            doc.add_paragraph(judul, style='Heading 1')
        elif re.match(r'^#{2,4} ', s):
            # ## = Heading 2 (x.y), ### = Heading 3 (x.y.z), #### = Heading 4 (x.y.z.w); nomor dari multilevel list template
            level = len(s.split(' ', 1)[0])
            judul = re.sub(r'^#+\s+\d+(\.\d+)*\s+', '', s)
            add_inline(doc.add_paragraph(style='Heading %d' % level), judul)
        elif s.startswith('$$') and s.endswith('$$'):
            # Persamaan bernomor (Panduan 3.6.3.1): mulai 10 ketikan dari batas kiri, nomor (bab.urut) di batas kanan.
            # Dipasang dalam tabel tanpa garis dua kolom agar rumus tampil penuh (pecahan tidak diperkecil)
            # dan nomornya tetap sebaris di batas kanan.
            no_persamaan += 1
            lebar_no = Cm(1.8)
            t = doc.add_table(rows=1, cols=2)
            t.autofit = False
            kiri, kanan = t.rows[0].cells
            kiri.width = Cm(lebar_cm) - lebar_no
            kanan.width = lebar_no
            for c in (kiri, kanan):
                c.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            pk = kiri.paragraphs[0]
            pk.style = doc.styles['Body Text']
            f = pk.paragraph_format
            f.left_indent, f.first_line_indent = Cm(2.54), Cm(0)
            f.space_before = f.space_after = Pt(3)
            pk._p.append(omath_para(s[2:-2]))
            pn = kanan.paragraphs[0]
            pn.style = doc.styles['Body Text']
            pn.paragraph_format.first_line_indent = Cm(0)
            pn.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            pn.add_run('(%d.%d)' % (nomor, no_persamaan))
            trPr = t.rows[0]._tr.get_or_add_trPr()
            cs = OxmlElement('w:cantSplit'); trPr.append(cs)
        elif s == 'Keterangan:':
            p = doc.add_paragraph(s, style='Body Text')
            p.paragraph_format.first_line_indent = Cm(0)
            p.paragraph_format.keep_with_next = True
        elif re.match(r'^\$[^$]+\$ = ', s):
            # Baris keterangan simbol: simbol, tanda sama dengan, lalu uraian menggantung
            p = doc.add_paragraph(style='Body Text')
            f = p.paragraph_format
            f.left_indent, f.first_line_indent = Cm(3.6), Cm(-2.33)
            f.space_after = Pt(2)
            f.tab_stops.add_tab_stop(Cm(3.0))
            f.tab_stops.add_tab_stop(Cm(3.6))
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            simbol, uraian = s.split(' = ', 1)
            p._p.append(omath(simbol[1:-1]))
            p.add_run('\t=\t')
            add_inline(p, uraian)
            if i + 1 < len(baris) and re.match(r'^\$[^$]+\$ = ', baris[i + 1].strip()):
                f.keep_with_next = True
        elif KODE_JUDUL.match(s):
            tunda_kode = KODE_JUDUL.match(s).group(1)
        elif re.match(r'^\*\*Tabel \d+\.\d+ ', s):
            tunda_tabel = re.sub(r'^\*\*Tabel \d+\.\d+ (.*)\*\*\s*$', r'\1', s)
        elif re.match(r'^\*\*Gambar \d+\.\d+ ', s):
            tunda_gambar = re.sub(r'^\*\*Gambar (\d+\.\d+) (.*)\*\*$', r'\1|\2', s)
        elif s.startswith('![') and tunda_gambar:
            no, judul = tunda_gambar.split('|')
            # Berkas diambil dari tautan Markdown bila ada (mis. Gambar/BPMN/...), selain itu dari nama keterangan
            tautan = re.match(r'^!\[[^\]]*\]\(([^)]+)\)', s)
            # Lebar tetap opsional: ![...](berkas.png){lebar=9cm}
            lebar_tetap = re.search(r'\{lebar=([\d.]+)cm\}\s*$', s)
            berkas = os.path.join(ROOT, 'Proposal', tautan.group(1)) if tautan else ''
            if not os.path.exists(berkas):
                berkas = os.path.join(GAMBAR, 'Gambar ' + no + ' ' + judul.replace('*', '') + '.png')
            from PIL import Image
            with Image.open(berkas) as im:
                lebar_asli = im.width / im.info.get('dpi', (96, 96))[0] * 2.54
            p = doc.add_paragraph(style='Body Text')
            p.paragraph_format.first_line_indent = Cm(0)
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.keep_with_next = True
            # Gambar dipasang pada ukuran aslinya (dpi berkas) bila lebih sempit dari lebar teks;
            # gambar lebar seperti BPMN tetap mendatar selebar bidang teks pada halaman tegak
            lebar = float(lebar_tetap.group(1)) if lebar_tetap else lebar_asli
            p.add_run().add_picture(berkas, width=Cm(min(lebar, lebar_cm)))
            caption(doc, 'Gambar', judul, posisi_atas=False)
            laporan['gambar'] += 1
            tunda_gambar = None
        elif s.startswith('```') and tunda_kode:
            awal, isi_kode, i = baca_blok_kode(baris, i)
            tabel_kode(doc, tunda_kode, isi_kode, awal)
            laporan['kode'] = laporan.get('kode', 0) + 1
            tunda_kode = None
        elif s.startswith('```'):
            j = i + 1
            while not baris[j].strip().startswith('```'):
                j += 1
            if tunda_gambar:
                no, judul = tunda_gambar.split('|')
                berkas = os.path.join(GAMBAR, 'Gambar ' + no + ' ' + judul.replace('*', '') + '.png')
                p = doc.add_paragraph(style='Body Text')
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p.paragraph_format.keep_with_next = True
                p.add_run().add_picture(berkas, height=Cm(15.5))
                caption(doc, 'Gambar', judul, posisi_atas=False)
                laporan['gambar'] += 1
                tunda_gambar = None
            i = j
        elif s.startswith('|'):
            rows = []
            while i < len(baris) and baris[i].strip().startswith('|'):
                rows.append(sel(baris[i]))
                i += 1
            header, data = rows[0], [r for r in rows[2:]]
            if tunda_tabel:
                caption(doc, 'Tabel', tunda_tabel)
                tunda_tabel = None
            tabel(doc, header, data)
            laporan['tabel'] += 1
            continue
        elif re.match(r'^\d+\.\s', s):
            if daftar_jenis != 'angka':
                daftar_num, daftar_jenis = penomoran.baru(), 'angka'
            p = doc.add_paragraph(style='List Number')
            Penomoran.pasang(p, daftar_num)
            add_inline(p, re.sub(r'^\d+\.\s+', '', s))
        elif s.startswith('- '):
            daftar_jenis = 'butir'
            add_inline(doc.add_paragraph(style='List Bullet'), s[2:])
        elif re.match(r'^[⁰¹²³⁴⁵⁶⁷⁸⁹]', s):
            catatan_tabel(doc, s)
        elif s.startswith('Sumber: ') or s.startswith('Keterangan: '):
            lekatkan_ke_tabel(doc)
            p = doc.add_paragraph(style='Body Text')
            p.paragraph_format.first_line_indent = Cm(0)
            if s.startswith('Sumber: '):
                # Panduan Skripsi Filkom v3.0 subbab 3.6.6.3: sumber tabel/gambar rata tengah di bawahnya.
                p.paragraph_format.left_indent = Cm(0)
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            add_inline(p, s)
        else:
            daftar_num = daftar_jenis = None
            p = doc.add_paragraph(style='Body Text First Indent')
            add_inline(p, s)
            # Kalimat pengantar daftar tidak boleh terpisah dari daftarnya.
            # Paragraf panjang tidak dikunci karena seluruhnya ikut terdorong ke halaman berikutnya.
            if (s.endswith('berikut.') or s.endswith(':')) and len(s) <= 400:
                p.paragraph_format.keep_with_next = True
        i += 1


# ---------------------------------------------------------------- daftar referensi

LATEX = {r"{\~n}": 'ñ', r"{\'e}": 'é', r'{\"u}': 'ü', r'{\"o}': 'ö', r"{\'a}": 'á'}


def bersih(s):
    for k, v in LATEX.items():
        s = s.replace(k, v)
    return s


def baca_bib(path):
    teks = bersih(open(path, encoding='utf8').read())
    entri = {}
    for m in re.finditer(r'@(\w+)\{([^,]+),(.*?)\n\}', teks, re.S):
        jenis, kunci, isi = m.group(1).lower(), m.group(2).strip(), m.group(3)
        f = {}
        for fm in re.finditer(r'(\w+)\s*=\s*\{((?:[^{}]|\{[^{}]*\})*)\}', isi):
            f[fm.group(1).lower()] = fm.group(2)
        f['_jenis'] = jenis
        entri[kunci] = f
    return entri


def kalimat(judul):
    """Huruf kecil gaya kalimat; bagian {..} dipertahankan."""
    lindung = []

    def simpan(m):
        lindung.append(m.group(1))
        return f'\x00{len(lindung) - 1}\x00'
    t = re.sub(r'\{([^{}]*)\}', simpan, judul)
    t = t[:1] + t[1:].lower()
    return re.sub(r'\x00(\d+)\x00', lambda m: lindung[int(m.group(1))], t)


def nama(penulis):
    hasil = []
    for a in [x.strip() for x in penulis.split(' and ')]:
        if a.startswith('{') and a.endswith('}'):
            hasil.append(a[1:-1])
            continue
        if a == 'others':
            continue
        bagian = [x.strip() for x in a.split(',')]
        if len(bagian) == 1:
            hasil.append(bagian[0])
            continue
        sur, depan = bagian[0], bagian[-1]
        akhiran = ' Jr.' if len(bagian) == 3 and bagian[1].startswith('Jr') else ''
        inisial = ''.join(w[0] + '.' for w in re.split(r'[\s.]+', depan) if w)
        hasil.append(f'{sur}, {inisial}{akhiran}')
    if len(hasil) == 1:
        return hasil[0]
    return ', '.join(hasil[:-1]) + ' dan ' + hasil[-1]


def kunci_urut(f):
    a = f.get('author') or f.get('editor') or f.get('title')
    return re.sub(r'[{}]', '', a).lower()


def format_ref(k, f):
    j = f['_jenis']
    th = f.get('year', '')
    hal = f.get('pages', '').replace('--', '-')
    if j == 'misc':  # peraturan
        return [(f"{f['title']}. {f.get('address', '')}: {f.get('publisher', '')}.", False)]
    if j == 'article':
        vol = f.get('volume', '')
        no = f"({f['number']})" if f.get('number') else ''
        h = f", pp.{hal}" if '-' in hal else (f", {hal}" if hal else '')
        return [(f"{nama(f['author'])}, {th}. {kalimat(f['title'])}. ", False),
                (f"{f['journal']}", True), (f", {vol}{no}{h}.", False)]
    if j == 'inproceedings':
        return [(f"{nama(f['author'])}, {th}. {kalimat(f['title'])}. Dalam: ", False), (f['booktitle'], True),
                (f". {f.get('address', '')}: {f.get('publisher', '')}. pp.{hal}.", False)]
    if j == 'book':
        if k == 'mcleod2007':
            # Panduan Filkom, buku terjemahan: tahun karya asli lalu tahun terjemahan setelah penerjemah
            return [('McLeod, R. Jr. dan Schell, G.P., 2007. ', False), ('Sistem informasi manajemen', True),
                    ('. Edisi 10. Diterjemahkan dari bahasa Inggris oleh A.A. Yulianto dan A.R. Fitriati. '
                     '2008. Jakarta: Salemba Empat.', False)]
        siapa = nama(f['author']) if f.get('author') else nama(f['editor']) + ' ed.'
        ed = f" {f['edition']} ed." if f.get('edition') else ''
        return [(f"{siapa}, {th}. ", False), (kalimat(f['title']), True),
                (f".{ed} {f.get('address', '')}: {f.get('publisher', '')}.", False)]
    if j in ('techreport', 'manual'):
        org = re.sub(r'[{}]', '', f.get('author', f.get('organization', '')))
        nomor = (' ' + ' '.join(x for x in (f.get('type', ''), f.get('number', '')) if x) + '.') if j == 'techreport' and f.get('number') else ''
        if k == 'istqb2019':  # versi silabus ditulis sesudah judul
            return [(f"{org}, {th}. ", False), (kalimat(f['title']), True),
                    (f". {f['number']}. {f['institution']}.", False)]
        tempat = f.get('address', '')
        penerbit = f.get('institution') or f.get('organization', '')
        lok = f" {tempat}: {penerbit}." if tempat else f" {penerbit}."
        return [(f"{org}, {th}.{nomor} ", False), (kalimat(f['title']), True), (f".{lok}", False)]
    raise ValueError(k)


# ---------------------------------------------------------------- lampiran

def tulis_lembar_tambahan(doc, judul, jalur):
    """Bagian "## A. Jawaban narasumber" dari lembar hasil wawancara inkremen: ### menjadi subjudul, tabel apa adanya."""
    baris = baca_md(jalur).split('\n')
    mulai = next(k for k, b in enumerate(baris) if b.startswith('## A.'))
    selesai = next((k for k, b in enumerate(baris) if k > mulai and b.startswith('## ')), len(baris))
    baris = baris[mulai + 1:selesai]
    doc.add_paragraph(judul, style='Appendix Heading 2')
    i = 0
    while i < len(baris):
        s = baris[i].strip()
        if s.startswith('### '):
            doc.add_paragraph(re.sub(r'^###\s+[A-Z]\.\d+\s+', '', s), style='Appendix Heading 3')
        elif s.startswith('|') and i + 1 < len(baris) and set(baris[i + 1].strip()) <= set('|-: '):
            rows = []
            while i < len(baris) and baris[i].strip().startswith('|'):
                rows.append(sel(baris[i]))
                i += 1
            tabel(doc, rows[0], rows[2:])
            continue
        elif s and not s.startswith('<!--'):
            add_inline(doc.add_paragraph(style='Body Text First Indent'), s)
        i += 1


def tulis_lampiran(doc, penomoran):
    teks = baca_md(LEMBAR)
    doc.add_paragraph('HASIL WAWANCARA DENGAN PENGAWAS', style='Appendix Heading 1')
    p = doc.add_paragraph(style='Body Text First Indent')
    add_inline(p, 'Wawancara pertama dilaksanakan pada kunjungan pertama ke PT PodoRukun dengan lembar konfirmasi '
                  'proses bisnis dan kebutuhan sebagai instrumen (bagian A.1 sampai A.6). Wawancara lanjutan atas '
                  'rancangan usulan dilaksanakan secara luring pada 26 Oktober 2026 (bagian A.7). Narasumber kedua '
                  'wawancara adalah pengawas yang mewakili Perusahaan A, B, dan C. Jawaban ditulis sesuai keterangan '
                  'narasumber.' + ''.join(' ' + pengantar for _, pengantar, _ in LEMBAR_TAMBAHAN))
    for b in teks.split('\n'):
        if b.startswith('**Narasumber'):
            add_inline(doc.add_paragraph(style='Body Text'), b.strip())
    for sumber in (teks, baca_md(LEMBAR_LANJUTAN)):
        baris = sumber.split('\n')
        i = 0
        while i < len(baris):
            s = baris[i].strip()
            if s.startswith('## ') and not s.startswith('## Persetujuan'):
                doc.add_paragraph(re.sub(r'^##\s+[A-Z]\.\d*\s+', '', s), style='Appendix Heading 2')
            elif s.startswith('|') and i + 1 < len(baris) and set(baris[i + 1].strip()) <= set('|-: '):
                rows = []
                while i < len(baris) and baris[i].strip().startswith('|'):
                    rows.append(sel(baris[i]))
                    i += 1
                if rows[0][0] == 'Narasumber':
                    break
                tabel(doc, rows[0], rows[2:])
                continue
            elif s.startswith('Peneliti membawa') or s.startswith('Wawancara lanjutan dilaksanakan'):
                add_inline(doc.add_paragraph(style='Body Text First Indent'), s)
            i += 1
    for judul, _, jalur in LEMBAR_TAMBAHAN:
        tulis_lembar_tambahan(doc, judul, jalur)
    hp = doc.add_paragraph('Persetujuan', style='Appendix Heading 2')
    hp.paragraph_format.keep_with_next = True
    t = doc.add_table(rows=1, cols=2)
    t.rows[0]._tr.get_or_add_trPr().append(OxmlElement('w:cantSplit'))
    for c, (atas, bawah) in enumerate((('Narasumber', '(..........................................)'),
                                       ('Peneliti', 'Muhammad Faidz Agustiawan'))):
        sel_ = t.rows[0].cells[c]
        p1 = sel_.paragraphs[0]
        p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p1.paragraph_format.space_after = Cm(2)
        p1.add_run(atas)
        p2 = sel_.add_paragraph()
        p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p2.add_run(bawah)


def tulis_lampiran_b(doc):
    baris = baca_md(LAMPIRAN_B).split(chr(10))
    judul = next(b for b in baris if b.startswith('# '))[2:].strip().upper()
    doc.add_paragraph(judul, style='Appendix Heading 1')
    i = 0
    while i < len(baris):
        s = baris[i].strip()
        if s.startswith('## '):
            doc.add_paragraph(s[3:], style='Appendix Heading 2')
        elif s.startswith('|'):
            rows = []
            while i < len(baris) and baris[i].strip().startswith('|'):
                rows.append(sel(baris[i]))
                i += 1
            tabel(doc, rows[0], rows[2:])
            continue
        elif s and not s.startswith('# '):
            add_inline(doc.add_paragraph(style='Body Text First Indent'), s)
        i += 1


# ---------------------------------------------------------------- utama

def main():
    doc = docx.Document(TEMPLATE)
    # Template mematikan widow/orphan control sehingga satu baris paragraf dapat tertinggal
    # sendiri di dasar atau puncak halaman. Diaktifkan pada gaya dasar agar sedikitnya dua baris.
    doc.styles['Normal'].paragraph_format.widow_control = True
    doc.styles['References'].paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    # Perbaikan 17 Des 2026 (semula disunting langsung di docx): Judul 3 14 pt, margin atas bagian awal 3 cm.
    doc.styles['Heading 3'].font.size = Pt(14)
    doc.sections[0].top_margin = Cm(3)
    body = doc.element.body
    anak = list(body)

    # Sampul
    p = doc.paragraphs
    # Istilah asing pada judul sampul dicetak miring
    set_text(p[0], JUDUL.replace(' INCREMENTAL', ' '))
    miring = copy.deepcopy(p[0].runs[0]._r)
    p[0]._p.append(miring)
    p[0].runs[-1].text = 'INCREMENTAL'
    p[0].runs[-1].italic = True
    set_text(p[6], 'Muhammad Faidz Agustiawan')
    set_text(p[7], 'NIM: 235150400111013')
    set_text(p[18], 'PROGRAM STUDI SISTEM INFORMASI')
    set_text(p[19], 'DEPARTEMEN SISTEM INFORMASI')
    set_text(p[23], '2026')
    # Judul empat baris (template satu baris): buang paragraf kosong penutup sampul dan dua baris kosong
    # di bawah "PROPOSAL SKRIPSI", agar sampul tetap satu halaman dan tidak muncul halaman kosong sebelum daftar isi.
    for kosong in (p[24], p[4], p[3]):
        assert not kosong.text.strip()
        kosong._p.getparent().remove(kosong._p)

    # Buang isi contoh template: dari "PENDAHULUAN" sampai sebelum sectPr akhir
    awal = next(i for i, el in enumerate(anak) if el.tag == qn('w:p') and ''.join(el.itertext()).startswith('PENDAHULUAN'))
    for el in anak[awal:]:
        if el.tag != qn('w:sectPr'):
            body.remove(el)

    penomoran = Penomoran(doc)
    laporan = {'tabel': 0, 'gambar': 0}
    for no, path in enumerate(BAB, 1):
        tulis_bab(doc, no, path, penomoran, laporan)

    # Daftar referensi
    teks_bab = ''.join(baca_md(b) for b in BAB)
    hilang = [k for k, penanda in DISITASI.items() if penanda not in teks_bab]
    if hilang:
        sys.exit(f'Penanda sitasi tidak ditemukan di naskah: {hilang}')
    bib = baca_bib(BIB)
    doc.add_paragraph('DAFTAR REFERENSI', style='Reference Heading')
    for k in sorted(DISITASI, key=lambda k: kunci_urut(bib[k])):
        rp = doc.add_paragraph(style='References')
        for teks, miring in format_ref(k, bib[k]):
            r = rp.add_run(teks)
            r.italic = miring or None
        tautan = bib[k].get('doi')
        tautan = f'https://doi.org/{tautan}' if tautan else bib[k].get('url')
        if tautan:  # revisi Bu Faiz: DOI ditulis lengkap dengan https agar dapat diklik
            rp.add_run(' Tersedia di: <')
            hyperlink(rp, tautan)
            rp.add_run('>.')

    tulis_lampiran(doc, penomoran)
    tulis_lampiran_b(doc)
    for gaya in doc.styles:  # daftar tabel/gambar dirapatkan agar tidak menyisakan beberapa baris di halaman baru
        if gaya.name.lower() == 'table of figures':
            gaya.paragraph_format.space_after = Pt(3)
    doc.save(OUT)
    print(f"tersimpan: {OUT}\nreferensi: {len(DISITASI)} | tabel: {laporan['tabel']} | gambar: {laporan['gambar']}")
    perbarui_field(OUT)


def perbarui_field(path):
    """Perbarui daftar isi, daftar tabel/gambar, dan nomor keterangan lewat Word (Windows + Word wajib ada).

    Field TOC template memakai koma sebagai pemisah daftar style; Word dengan pengaturan regional
    Indonesia memakai titik koma, sehingga pemisahnya disesuaikan dengan pengaturan mesin.
    """
    try:
        import win32com.client as w32
    except ImportError:
        print('pywin32 tidak ada: buka di Word lalu tekan Ctrl+A, F9')
        return
    w = w32.DispatchEx('Word.Application')
    w.Visible = False
    w.DisplayAlerts = 0
    w.ScreenUpdating = False
    try:
        sep = w.International(17)  # wdListSeparator
        d = w.Documents.Open(os.path.abspath(path))
        for i in range(1, d.TablesOfContents.Count + 1):
            f = d.TablesOfContents(i).Range.Fields(1)
            kode = f.Code.Text
            m = re.search(r'\\[tT] "([^"]*)"', kode)
            if not m:
                continue
            # Nama "Heading 1" tidak dikenali Word berbahasa lain (di Word Indonesia: "Judul 1"),
            # sehingga judul bab hilang dari daftar isi. Judul bawaan diambil lewat \o yang tidak
            # bergantung bahasa; \t hanya untuk gaya kustom.
            butir = [s.strip() for s in re.split(r'[,;]', m.group(1))]
            pasangan = list(zip(butir[0::2], butir[1::2]))
            bawaan = [int(lv) for nama, lv in pasangan if re.fullmatch(r'Heading \d', nama)]
            # Subjudul lampiran tingkat 3 tidak ditampilkan agar Daftar Lampiran cukup satu halaman.
            kustom = [(nama, lv) for nama, lv in pasangan
                      if not re.fullmatch(r'Heading \d', nama) and nama != 'Appendix Heading 3']
            baru = kode.replace(m.group(0), f'\\t "{sep.join(sep.join(p) for p in kustom)}"' if kustom else '')
            if bawaan and '\\o' not in baru:
                baru = baru.replace('TOC', f'TOC \\o "{min(bawaan)}-{max(bawaan)}"', 1)
            f.Code.Text = baru
        # Gaya Title (judul sampul) bertingkat kerangka 1 sehingga ikut terambil \o; jadikan teks biasa
        # pada gayanya, karena pengaturan per paragraf tidak dihiraukan TOC.
        d.Styles(-63).ParagraphFormat.OutlineLevel = 10  # wdStyleTitle, wdOutlineLevelBodyText
        # Subjudul lampiran cukup tampil pada Daftar Lampiran (\t), tidak ikut masuk Daftar Isi (\o).
        for gaya_lamp in ('Appendix Heading 2', 'Appendix Heading 3'):
            try:
                d.Styles(gaya_lamp).ParagraphFormat.OutlineLevel = 10
            except Exception:
                pass
        d.Fields.Update()
        for i in range(1, d.TablesOfContents.Count + 1):
            d.TablesOfContents(i).Update()
        for i in range(1, d.TablesOfFigures.Count + 1):
            d.TablesOfFigures(i).Update()
        rapatkan_akhir_daftar(d)
        d.Repaginate()
        n = tabel_lanjutan(d)
        d.Fields.Update()
        for i in range(1, d.TablesOfContents.Count + 1):
            d.TablesOfContents(i).Update()
        for i in range(1, d.TablesOfFigures.Count + 1):
            d.TablesOfFigures(i).Update()
        d.Repaginate()
        print('tabel dipenggal diberi label lanjutan:', n)
        print('halaman:', d.ComputeStatistics(2))
        d.Save()
        if os.environ.get('RAKIT_TANPA_PDF'):  # PDF dibuat nanti setelah naskah final
            d.Close(False)
            return
        d.ExportAsFixedFormat(os.path.splitext(os.path.abspath(path))[0] + '.pdf', 17)
        d.Close(False)
    finally:
        w.Quit()


def rapatkan_akhir_daftar(d):
    """Paragraf kosong penutup field daftar isi/tabel/gambar dibuat setinggi 1 pt.

    Bila daftar tepat memenuhi satu halaman, paragraf kosong itu terdorong ke halaman baru,
    lalu judul berikutnya (page break before) membuat halaman kosong di antaranya.
    """
    for koleksi in (d.TablesOfContents, d.TablesOfFigures):
        for i in range(1, koleksi.Count + 1):
            r = koleksi(i).Range
            p = r.Paragraphs.Last
            if p.Range.Text.strip():  # paragraf penutup field berada tepat sesudah rentang daftar
                p = d.Range(r.End, r.End).Paragraphs(1)
            if p.Range.Text.strip():
                continue
            p.Range.Font.Size = 1
            p.Range.Font.Hidden = True  # 1 pt pun tetap terdorong bila halaman tepat penuh
            p.SpaceBefore = 0
            p.SpaceAfter = 0
            p.LineSpacingRule = 4  # wdLineSpaceExactly
            p.LineSpacing = 1


def tabel_lanjutan(d):
    """Panduan hlm. 49: tabel yang terpenggal diberi identitas "Tabel x.y Judul tabel (lanjutan)" di halaman berikutnya.

    Tabel dipecah pada baris pertama yang pindah halaman, lalu label (menyalin judul lengkap beserta
    format miring/kode dengan field nomor di-unlink agar tidak menggeser SEQ maupun masuk Daftar Tabel)
    dan salinan baris judul kolom disisipkan di atas potongan kedua. Diulang sampai tidak ada lagi tabel
    bernomor yang terpenggal.
    """
    WD_PAGE, WD_PARA, WD_CHAR = 3, 4, 1
    jumlah = 0
    # Lebar kolom hasil penyesuaian isi dibekukan sebelum pemecahan; tanpa ini Word menyusun ulang grid
    # potongan kedua sehingga kolomnya menyempit.
    d.Repaginate()
    for ti in range(1, d.Tables.Count + 1):
        d.Tables(ti).AutoFitBehavior(0)  # wdAutoFitFixed
    d.Repaginate()
    # Pemecahan hanya menggeser halaman sesudahnya, sehingga pemeriksaan dilanjutkan dari tabel terakhir
    # (bukan diulang dari tabel pertama; untuk naskah 80+ tabel pengulangan memakan lebih dari 10 menit).
    mulai = 1
    for _ in range(400):
        pecah = False
        for ti in range(mulai, d.Tables.Count + 1):
            mulai = ti
            t = d.Tables(ti)
            sebelum = t.Range.Previous(WD_PARA, 1)
            teks_sebelum = sebelum.Text.strip() if sebelum is not None else ''
            if not re.match(r'^Tabel (?:\d+|[A-Z])\.\d+\s+\S', teks_sebelum) or t.Rows.Count < 3:
                continue
            hal1 = t.Rows(1).Range.Information(WD_PAGE)
            if t.Rows(t.Rows.Count).Range.Information(WD_PAGE) == hal1:
                continue
            r = next((i for i in range(2, t.Rows.Count + 1) if t.Rows(i).Range.Information(WD_PAGE) != hal1), None)
            if r is None:
                continue
            if r == t.Rows.Count and r > 4:  # potongan kedua minimal dua baris data, bukan satu baris tersisa
                r -= 1
            # Potongan pertama yang hanya berisi judul kolom dan satu baris data dipindah utuh ke halaman
            # berikutnya (judul tabel diberi pindah halaman), agar tidak ada baris tunggal tertinggal.
            # Tabel dua baris data yang tinggi tetap dipecah agar tidak menyisakan halaman kosong.
            if r <= 3 and not (r == 3 and t.Rows.Count == 3):
                if not sebelum.ParagraphFormat.PageBreakBefore:
                    sebelum.ParagraphFormat.PageBreakBefore = True
                    d.Repaginate()
                    pecah = True
                    break
                continue
            jml_kol = t.Rows(1).Cells.Count
            lebar_kol = [t.Rows(1).Cells(c).Width for c in range(1, jml_kol + 1)]
            t.AllowAutoFit = False
            baru = t.Split(r)
            baru.AllowAutoFit = False
            t.Rows(t.Rows.Count).Range.ParagraphFormat.KeepWithNext = False
            label = d.Range(t.Range.End, t.Range.End).Paragraphs(1)
            label.Style = d.Styles(-35)  # wdStyleCaption; nama 'Caption' gagal bila Word berbahasa lain
            asal_judul = sebelum.Paragraphs(1).Range.Duplicate
            asal_judul.MoveEnd(WD_CHAR, -1)
            tuju_judul = label.Range.Duplicate
            tuju_judul.MoveEnd(WD_CHAR, -1)
            tuju_judul.FormattedText = asal_judul.FormattedText
            if label.Range.Fields.Count > 0:
                label.Range.Fields.Unlink()
            if not label.Range.Text.strip().endswith('(lanjutan)'):
                pos_akhir = label.Range.End - 1
                fon_awal = label.Range.Characters(1).Font.Name
                d.Range(pos_akhir, pos_akhir).InsertAfter(' (lanjutan)')
                ekor = d.Range(pos_akhir, label.Range.End - 1)
                ekor.Font.Name = fon_awal
                ekor.Font.Italic = False
                ekor.Font.Bold = True
            label.PageBreakBefore = True
            label.Range.ParagraphFormat.KeepWithNext = -1
            baru.Rows.Add(baru.Rows(1))
            if baru.Rows(1).Cells.Count != jml_kol:  # potongan kedua diawali baris kelompok bersel gabung
                baru.Rows(1).Cells(1).Split(1, jml_kol - baru.Rows(1).Cells.Count + 1)
            for c in range(1, jml_kol + 1):
                baru.Rows(1).Cells(c).Width = lebar_kol[c - 1]
                asal = t.Cell(1, c).Range; asal.MoveEnd(WD_CHAR, -1)
                tuju = baru.Cell(1, c).Range; tuju.MoveEnd(WD_CHAR, -1)
                tuju.FormattedText = asal.FormattedText
                baru.Cell(1, c).Range.Paragraphs(1).Style = t.Cell(1, c).Range.Paragraphs(1).Style
            for c in range(1, jml_kol + 1):
                try:
                    baru.Columns(c).Width = lebar_kol[c - 1]
                except Exception:  # tabel bersel gabung tidak dapat diakses per kolom
                    break
            baru.Rows(1).HeadingFormat = True
            baru.Rows(1).Range.ParagraphFormat.KeepWithNext = True
            d.Repaginate()
            jumlah += 1
            pecah = True
            break
        if not pecah:
            break
    return jumlah


if __name__ == '__main__':
    main()
