"""Rakit draf skripsi v2 (Bab 1-6) dari Template Proposal Filkom v3.0 dan draf Markdown.

Memakai ulang seluruh fungsi Alat/rakit_proposal.py; perbedaannya:
  - bab yang dirakit: Draf Bab 1-6;
  - sampul bertulisan DRAF SKRIPSI;
  - lampiran: A (hasil wawancara), B (ringkasan temuan awal), C (lembar evaluasi inkremen 1);
  - penanda draf [MENUNGGU ...], [GAMBAR ...], [SESUAIKAN ...] ikut disorot kuning.

Bab 7, abstrak, dan lembar pengesahan belum ada; template skripsi lengkap dipakai saat naskah final.

Pemakaian (dari folder "Skripsi Pengembangan Lanjut v2"):
    python Alat/rakit_skripsi.py
    RAKIT_TANPA_PDF=1 python Alat/rakit_skripsi.py   (hanya Word)
Keluaran: Proposal/Draf Skripsi v2 - Bab 1-6.docx (dan .pdf)
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rakit_proposal as rp  # noqa: E402
from docx.enum.text import WD_ALIGN_PARAGRAPH  # noqa: E402
from docx.shared import Cm  # noqa: E402

ROOT = rp.ROOT
rp.BAB = [os.path.join(ROOT, 'Proposal', f'Draf Bab {i}.md') for i in range(1, 7)]
rp.OUT = os.environ.get('RAKIT_OUT') or os.path.join(ROOT, 'Proposal', 'Draf Skripsi v2 - Bab 1-6.docx')
rp.PENANDA = re.compile(r'\[(?:[Kk]onfirmasi|KONFIRMASI|VERIFIKASI|TAMBAH|CEK|MENUNGGU|GAMBAR|SESUAIKAN)[^\]]*\]')
LAMPIRAN_C = os.path.join(ROOT, 'Proposal', 'Lampiran C Lembar Evaluasi Inkremen 1.md')
rp.LEMBAR_TAMBAHAN = [(
    'Wawancara kebutuhan inkremen kedua',
    'Wawancara kebutuhan inkremen kedua dilaksanakan pada 15 Desember 2026 sesudah evaluasi inkremen pertama '
    '(bagian A.8); kodenya diawali huruf B sesuai lembar panduan wawancara.',
    os.path.join(ROOT, 'Kunjungan Perusahaan', 'Hasil Wawancara Inkremen 2.md'),
)]


def tulis_lampiran_c(doc):
    """Lampiran C: keterangan tabel dan gambar ditulis biasa (tanpa SEQ) agar tidak masuk daftar tabel/gambar bab."""
    baris = rp.baca_md(LAMPIRAN_C).split('\n')
    judul = next(b for b in baris if b.startswith('# '))[2:].strip()
    judul = re.sub(r'^LAMPIRAN C\s+', '', judul)
    rp.add_inline(doc.add_paragraph(style='Appendix Heading 1'), judul)
    lebar_cm = rp.TEXT_WIDTH / 1440 * 2.54
    i = 0
    tunda = tunda_kode = None
    while i < len(baris):
        s = baris[i].strip()
        if s.startswith('## '):
            rp.add_inline(doc.add_paragraph(style='Appendix Heading 2'), re.sub(r'^##\s+C\.\d+\s+', '', s))
        elif re.match(r'^\*\*Tabel C\.\d+ ', s):
            p = doc.add_paragraph(style='Body Text')
            p.paragraph_format.first_line_indent = Cm(0)
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.keep_with_next = True
            rp.add_inline(p, s.strip('*'), base_bold=True)
        elif rp.KODE_JUDUL.match(s):
            tunda_kode = rp.KODE_JUDUL.match(s).group(1)
        elif s.startswith('```') and tunda_kode:
            awal, isi_kode, i = rp.baca_blok_kode(baris, i)
            rp.tabel_kode(doc, tunda_kode, isi_kode, awal)
            tunda_kode = None
        elif re.match(r'^\*\*Gambar C\.\d+ ', s):
            tunda = s
        elif s.startswith('![') and tunda:
            tautan = re.match(r'^!\[[^\]]*\]\(([^)]+)\)', s).group(1)
            berkas = os.path.join(ROOT, 'Proposal', tautan)
            m = re.search(r'\{lebar=([\d.]+)cm\}', s)
            p = doc.add_paragraph(style='Body Text')
            p.paragraph_format.first_line_indent = Cm(0)
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.keep_with_next = True
            lebar = float(m.group(1)) if m else 5.0
            from PIL import Image
            with Image.open(berkas) as im:
                rasio = im.height / im.width
            lebar = min(lebar, lebar_cm, 19.5 / rasio)
            p.add_run().add_picture(berkas, width=Cm(lebar))
            q = doc.add_paragraph(style='Body Text')
            q.paragraph_format.first_line_indent = Cm(0)
            q.alignment = WD_ALIGN_PARAGRAPH.CENTER
            rp.add_inline(q, tunda.strip('*'), base_bold=True)
            tunda = None
        elif s.startswith('|'):
            rows = []
            while i < len(baris) and baris[i].strip().startswith('|'):
                rows.append(rp.sel(baris[i]))
                i += 1
            rp.tabel(doc, rows[0], rows[2:])
            continue
        elif s and not s.startswith('# '):
            rp.add_inline(doc.add_paragraph(style='Body Text First Indent'), s)
        i += 1
    if doc.paragraphs and not doc.paragraphs[-1].text.strip():
        akhir = doc.paragraphs[-1]._p
        akhir.getparent().remove(akhir)


_lampiran_b_asli = rp.tulis_lampiran_b


def tulis_lampiran_b_dan_c(doc):
    # 17 Des 2026: rincian white box dipindah ke subbab 6.1.2; 18 Des 2026: Lampiran C berisi lembar evaluasi inkremen 1.
    _lampiran_b_asli(doc)
    if os.path.exists(LAMPIRAN_C):
        tulis_lampiran_c(doc)


rp.tulis_lampiran_b = tulis_lampiran_b_dan_c

# Sampul: "PROPOSAL SKRIPSI" diganti "DRAF SKRIPSI" tepat sebelum disimpan.
def main():
    import docx
    asli = docx.document.Document.save

    def simpan(self, path):
        for p in self.paragraphs[:6]:
            if p.text.strip() == 'PROPOSAL SKRIPSI':
                rp.set_text(p, 'DRAF SKRIPSI')
        asli(self, path)

    docx.document.Document.save = simpan
    try:
        rp.main()
    finally:
        docx.document.Document.save = asli


if __name__ == '__main__':
    main()
