"""Rakit skripsi v2 lengkap (bagian awal, Bab 1-7, Lampiran A-G) dari template Filkom v3.0 dan draf Markdown.

Memakai ulang seluruh fungsi Alat/rakit_proposal.py; perbedaannya:
  - bab yang dirakit: Draf Bab 1-7;
  - sampul SKRIPSI, lalu Persetujuan, Pernyataan Orisinalitas, Prakata, Abstrak, dan Abstract (Proposal/Bagian Awal.md);
  - lampiran: A (hasil wawancara), B (ringkasan temuan awal), C dan D (lembar evaluasi inkremen), E (uji penerimaan), F (tangkapan layar), G (rincian pengujian);
  - penanda draf [MENUNGGU ...], [GAMBAR ...], [SESUAIKAN ...] ikut disorot kuning.

Pemakaian (dari folder "Skripsi Pengembangan Lanjut v2"):
    python Alat/rakit_skripsi.py
    RAKIT_TANPA_PDF=1 python Alat/rakit_skripsi.py   (hanya Word)
Keluaran: Proposal/Skripsi v2 - Lengkap.docx (dan .pdf)
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rakit_proposal as rp  # noqa: E402
from docx.enum.text import WD_ALIGN_PARAGRAPH  # noqa: E402
from docx.shared import Cm  # noqa: E402

ROOT = rp.ROOT
rp.BAB = [os.path.join(ROOT, 'Proposal', f'Draf Bab {i}.md') for i in range(1, 8)]
rp.OUT = os.environ.get('RAKIT_OUT') or os.path.join(ROOT, 'Proposal', 'Skripsi v2 - Lengkap.docx')
rp.PENANDA = re.compile(r'\[(?:[Kk]onfirmasi|KONFIRMASI|VERIFIKASI|TAMBAH|CEK|MENUNGGU|GAMBAR|SESUAIKAN)[^\]]*\]')
LAMPIRAN_LEMBAR = [
    ('C', os.path.join(ROOT, 'Proposal', 'Lampiran C Lembar Evaluasi Inkremen 1.md')),
    ('D', os.path.join(ROOT, 'Proposal', 'Lampiran D Lembar Evaluasi Inkremen 2.md')),
    ('E', os.path.join(ROOT, 'Proposal', 'Lampiran E Hasil Uji Penerimaan.md')),
    ('F', os.path.join(ROOT, 'Proposal', 'Lampiran F Tangkapan Layar.md')),
    ('G', os.path.join(ROOT, 'Proposal', 'Lampiran G Rincian Pengujian.md')),
]
BAGIAN_AWAL = os.path.join(ROOT, 'Proposal', 'Bagian Awal.md')
JUDUL_BIASA = ('Pengembangan Lanjut Modul Pengelolaan Aktivitas Pengguna pada Sistem Informasi Progres Konstruksi '
               'PT PodoRukun Menggunakan Model *Incremental*')
JUDUL_INGGRIS = ('Further Development of the User Activity Management Module in the Construction Progress Information '
                 'System of PT PodoRukun Using the Incremental Model')
PENULIS, NIM = 'Muhammad Faidz Agustiawan', '235150400111013'
PEMBIMBING = [('Dr. Mahrus Ali, S.Kom., M.Kom.', 'NIP. 2026028606161001'),
              ('Faizatul Amalia, S.Pd., M.Pd.', 'NIK. 2013098608212001')]
rp.LEMBAR_TAMBAHAN = [(
    'Wawancara kebutuhan inkremen kedua',
    'Wawancara kebutuhan inkremen kedua dilaksanakan pada 15 Desember 2026 sesudah evaluasi inkremen pertama '
    '(bagian A.8); kodenya diawali huruf B sesuai lembar panduan wawancara.',
    os.path.join(ROOT, 'Kunjungan Perusahaan', 'Hasil Wawancara Inkremen 2.md'),
)]


def tulis_lampiran_lembar(doc, huruf, jalur):
    """Lampiran C dan seterusnya: keterangan tabel dan gambar ditulis biasa (tanpa SEQ) agar tidak masuk daftar tabel/gambar bab."""
    baris = rp.baca_md(jalur).split('\n')
    judul = next(b for b in baris if b.startswith('# '))[2:].strip()
    judul = re.sub(rf'^LAMPIRAN {huruf}\s+', '', judul)
    rp.add_inline(doc.add_paragraph(style='Appendix Heading 1'), judul)
    lebar_cm = rp.TEXT_WIDTH / 1440 * 2.54
    i = 0
    tunda = tunda_kode = None
    while i < len(baris):
        s = baris[i].strip()
        if s.startswith('## '):
            rp.add_inline(doc.add_paragraph(style='Appendix Heading 2'), re.sub(rf'^##\s+{huruf}\.\d+\s+', '', s))
        elif re.match(rf'^\*\*Tabel {huruf}\.\d+ ', s):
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
        elif re.match(rf'^\*\*Gambar {huruf}\.\d+ ', s):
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


def tulis_lampiran_b_dan_seterusnya(doc):
    # 21 Des 2026: C-D evaluasi inkremen; E uji penerimaan; F tangkapan layar; G rincian pengujian.
    _lampiran_b_asli(doc)
    for huruf, jalur in LAMPIRAN_LEMBAR:
        tulis_lampiran_lembar(doc, huruf, jalur)


rp.tulis_lampiran_b = tulis_lampiran_b_dan_seterusnya


def tulis_bagian_awal(doc):
    """Sisipkan Persetujuan sampai Abstract sebelum judul DAFTAR ISI."""
    anchor = next(p for p in doc.paragraphs if p.style.name == 'Default Heading' and p.text.strip() == 'DAFTAR ISI')
    nama_gaya = {s.name for s in doc.styles}

    def para(teks='', gaya='Body Text First Indent', rata=None, tebal=False, sesudah=None, indentasi=None):
        p = anchor.insert_paragraph_before(style=gaya if gaya in nama_gaya else 'Body Text')
        if teks:
            rp.add_inline(p, teks, base_bold=tebal)
        if rata is not None:
            p.alignment = rata
            p.paragraph_format.first_line_indent = Cm(0)
        if sesudah is not None:
            p.paragraph_format.space_after = Cm(sesudah)
        if indentasi is not None:
            p.paragraph_format.left_indent = Cm(indentasi)
            p.paragraph_format.first_line_indent = Cm(-0.75)
        return p

    tengah, kiri = WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT
    judul_besar = '*'.join(b.upper() for b in JUDUL_BIASA.split('*'))

    # Persetujuan (Panduan Lampiran E); diganti Pengesahan sesudah lulus ujian.
    para('PERSETUJUAN', 'Default Heading')
    para(judul_besar, 'Normal Centered', tengah, tebal=True, sesudah=0.8)
    para('SKRIPSI', 'Normal Centered', tengah, tebal=True, sesudah=0.8)
    para('Untuk memenuhi sebagian persyaratan', 'Normal Centered', tengah)
    para('memperoleh gelar Sarjana Komputer', 'Normal Centered', tengah, sesudah=0.8)
    para('Disusun oleh:', 'Normal Centered', tengah)
    para(PENULIS, 'Normal Centered', tengah)
    para(f'NIM: {NIM}', 'Normal Centered', tengah, sesudah=0.8)
    para('Telah diperiksa dan disetujui oleh:', 'Normal Centered', tengah, sesudah=0.8)
    t = doc.add_table(rows=1, cols=2)
    for sel, sebutan, (nama, nomor) in zip(t.rows[0].cells, ('Dosen Pembimbing 1', 'Dosen Pembimbing 2'), PEMBIMBING):
        for k, (teks, jarak) in enumerate(((sebutan, 2.5), (nama, 0), (nomor, 0))):
            p = sel.paragraphs[0] if k == 0 else sel.add_paragraph()
            p.alignment = tengah
            p.paragraph_format.space_after = Cm(jarak)
            p.add_run(teks)
    anchor._p.addprevious(t._tbl)

    # Pernyataan orisinalitas: bunyi template.
    para('PERNYATAAN ORISINALITAS', 'Default Heading')
    para('Saya menyatakan dengan sebenar-benarnya bahwa sepanjang pengetahuan saya, di dalam naskah skripsi ini tidak '
         'terdapat karya ilmiah yang pernah diajukan oleh orang lain untuk memperoleh gelar akademik di suatu perguruan '
         'tinggi, dan tidak terdapat karya atau pendapat yang pernah ditulis atau diterbitkan oleh orang lain, kecuali '
         'yang secara tertulis disitasi dalam naskah ini dan disebutkan dalam daftar referensi.')
    para('Apabila ternyata di dalam naskah skripsi ini dapat dibuktikan terdapat unsur-unsur plagiasi, saya bersedia '
         'skripsi ini digugurkan dan gelar akademik yang telah saya peroleh (sarjana) dibatalkan, serta diproses sesuai '
         'dengan peraturan perundang-undangan yang berlaku (UU No. 20 Tahun 2003, Pasal 25 ayat 2 dan Pasal 70).',
         sesudah=1)
    for teks, jarak in (('Malang, [SESUAIKAN: tanggal]', 3), (PENULIS, 0), (f'NIM: {NIM}', 0)):
        para(teks, 'Normal', kiri, sesudah=jarak).paragraph_format.left_indent = Cm(7.5)

    bagian = re.split(r'^## ', rp.baca_md(BAGIAN_AWAL), flags=re.M)[1:]
    for b in bagian:
        baris = [x.strip() for x in b.split('\n') if x.strip()]
        para(baris[0] if baris[0] != 'ABSTRACT' else '*ABSTRACT*', 'Default Heading')
        if baris[0] == 'ABSTRAK':
            para(f'{PENULIS}, {JUDUL_BIASA}', 'Body Text - Abstract Author', kiri, tebal=True)
            para(f'**Pembimbing: {PEMBIMBING[0][0]} dan {PEMBIMBING[1][0]}**', 'Body Text - Abstract Author', kiri, sesudah=0.4)
        elif baris[0] == 'ABSTRACT':
            para(f'***{PENULIS}, {JUDUL_INGGRIS}***', 'Body Text - Abstract Author', kiri)
            para(f'***Supervisors: {PEMBIMBING[0][0]} and {PEMBIMBING[1][0]}***', 'Body Text - Abstract Author', kiri, sesudah=0.4)
        for s in baris[1:]:
            m = re.match(r'^(\d+)\.\s+(.*)', s)
            if m:
                para(f'{m.group(1)}.\t{m.group(2)}', 'Body Text', indentasi=0.75)
            elif s.lstrip('*').startswith(('Kata kunci', 'Keywords')):
                para(s, 'Body Text', WD_ALIGN_PARAGRAPH.JUSTIFY)
            else:
                para(s)
        if baris[0] == 'PRAKATA':
            for teks, jarak in (('Malang, [SESUAIKAN: tanggal]', 1.5), ('Penulis', 0), ('[SESUAIKAN: surel]', 0)):
                para(teks, 'Normal', kiri, sesudah=jarak).paragraph_format.left_indent = Cm(9)


def main():
    import docx
    asli = docx.document.Document.save

    def simpan(self, path):
        for p in self.paragraphs[:6]:
            if p.text.strip() == 'PROPOSAL SKRIPSI':
                rp.set_text(p, 'SKRIPSI')
                syarat = p._p.getnext()
                syarat = next(q for q in self.paragraphs if q._p is syarat)
                syarat.add_run('Untuk memenuhi sebagian persyaratan')
                syarat.add_run().add_break()
                syarat.add_run('memperoleh gelar Sarjana Komputer')
                syarat.paragraph_format.space_after = Cm(0.8)
                # Jarak tambahan diimbangi dengan membuang dua paragraf kosong agar sampul tetap satu halaman.
                kosong = [q for q in self.paragraphs[4:30] if not q.text.strip()
                          and not q._p.xpath('.//w:drawing | .//w:pict | .//w:br | .//w:sectPr')][:2]
                for q in kosong:
                    q._p.getparent().remove(q._p)
                break
        tulis_bagian_awal(self)
        asli(self, path)

    docx.document.Document.save = simpan
    try:
        rp.main()
    finally:
        docx.document.Document.save = asli


if __name__ == '__main__':
    main()

