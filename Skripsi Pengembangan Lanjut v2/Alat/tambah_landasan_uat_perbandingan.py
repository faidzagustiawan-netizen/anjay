"""Tambahkan landasan UAT dan penilaian kontrol tanpa merakit ulang proposal.

Sumber primer diperiksa 13 Oktober 2026. Kontrol Mendeley, daftar referensi,
dan registri add-in diperbarui bersama. Tidak mengubah pustaka akun Mendeley.
"""
from pathlib import Path
from copy import deepcopy
from zipfile import ZipFile, ZIP_DEFLATED
from lxml import etree as E
import hashlib, json, re, shutil, sys, uuid
from datetime import datetime

ROOT = Path(__file__).resolve().parents[1]
PROPOSAL = ROOT / 'Proposal'
sys.path.insert(0, str(ROOT / 'Alat/Riwayat Proposal'))
import koreksi_sitasi_20261013 as ks
import terapkan_audit_20261013 as ta
ks.CSL_DIR = ROOT / 'Referensi/CSL Filkom'
W, NS = ks.W, ks.NS
qn = lambda x: '{' + W + '}' + x
OUT = ROOT / 'Analisis/Audit Sitasi 20261013/Revisi/Landasan UAT dan Perbandingan'
OUT.mkdir(parents=True, exist_ok=True)

ISTQB_URL = 'https://istqb.org/wp-content/uploads/2024/11/ISTQB-CT-AcT_Syllabus_v1.0_2019.pdf'
NIST_URL = 'https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53Ar5.pdf'
ISTQB_ID = str(uuid.uuid5(uuid.NAMESPACE_URL, ISTQB_URL))
NIST_ID = str(uuid.uuid5(uuid.NAMESPACE_URL, 'https://doi.org/10.6028/NIST.SP.800-53Ar5'))
ISTQB = {'id': ISTQB_ID, 'type': 'report', 'author': [{'literal': 'ISTQB'}],
         'title': 'Certified Tester Foundation Level Syllabus – Acceptance Testing',
         'issued': {'date-parts': [[2019]]}, 'number': 'Version 2019',
         'publisher': 'International Software Testing Qualifications Board',
         'URL': ISTQB_URL, 'accessed': {'date-parts': [[2026, 10, 13]]}}
NIST = {'id': NIST_ID, 'type': 'report', 'author': [{'literal': 'Joint Task Force'}],
        'title': 'Assessing Security and Privacy Controls in Information Systems and Organizations',
        'issued': {'date-parts': [[2022]]}, 'number': 'NIST SP 800-53A Rev. 5',
        'publisher': 'National Institute of Standards and Technology',
        'publisher-place': 'Gaithersburg, MD', 'DOI': '10.6028/NIST.SP.800-53Ar5'}

# Bentuk [rekaman CSL, lokator] menjadi kontrol sitasi asli pada DOCX.
LIT_UAT = [
    'Dasar penyusunan uji terima mengacu pada *Certified Tester Foundation Level Syllabus – Acceptance Testing* dari International Software Testing Qualifications Board (ISTQB). Pendekatan berbasis kebutuhan menurunkan kasus uji dari kriteria penerimaan setiap kebutuhan dan menjaga keterlacakan antara kebutuhan dan kasus uji ',
    (ISTQB, '15–16'),
    '. Model proses bisnis dan aturan bisnis juga digunakan untuk memilih jalur serta keputusan yang menjadi cakupan skenario uji terima ',
    (ISTQB, '20'), '.']
LIT_CONTROL_1 = [
    'Penilaian kemampuan pengendalian memerlukan hubungan antara tujuan kontrol, objek yang diperiksa, metode penilaian, dan bukti hasil. NIST SP 800-53A Rev. 5 menjelaskan tiga metode, yaitu penelaahan (*examine*), wawancara (*interview*), dan pengujian (*test*). Penelaahan memperoleh bukti dari spesifikasi, mekanisme, atau aktivitas; pengujian menjalankan objek pada kondisi tertentu dan membandingkan keadaan aktual dengan perilaku yang diharapkan ',
    (NIST, '11–12'), '.']
LIT_CONTROL_2 = [
    'Temuan penilaian dibedakan menjadi terpenuhi (*satisfied*) dan belum terpenuhi (*other than satisfied*); kategori kedua juga dapat berarti bukti belum cukup untuk mengambil keputusan, dengan alasan dicatat dalam laporan ',
    (NIST, '31'),
    '. Dalam penelitian ini, penelaahan dan pengujian diadaptasi untuk kontrol terpilih. NIST SP 800-53 Rev. 5 menjadi dasar tujuan kontrol pada subbab 2.3–2.5, sedangkan SP 800-53A Rev. 5 menjadi dasar prosedur penilaiannya. Ukuran operasional dan targetnya ditetapkan sesuai kebutuhan kasus pada subbab 3.9.']
UAT_PLAN = [
    'Instrumen uji terima disusun dengan menghubungkan setiap kebutuhan pada Bab 4 ke kriteria penerimaan dan skenario per peran, mengacu pada pendekatan berbasis kebutuhan ',
    (ISTQB, '15–16'),
    '. Cakupan meliputi alur utama, alur alternatif, aksi yang diizinkan, dan aksi yang harus ditolak pada BPMN *to-be* dan matriks hak akses. Setiap skenario memuat kode kebutuhan, kode skenario, peran, prasyarat, langkah, hasil yang diharapkan, hasil aktual, status lulus atau gagal, serta catatan pengguna. Kriteria dan cakupan dikonfirmasi pengawas sebelum pelaksanaan; instrumen ditelaah pembimbing. Ambang seluruh skenario wajib lulus merupakan kriteria penerimaan penelitian ini yang disepakati perusahaan.']
COMPARISON_PLAN = [
    'Perbandingan dilakukan secara deskriptif pada dua versi sistem di lingkungan uji. Data awal, tujuan bisnis, dan kondisi penugasan staf disetarakan; data dikembalikan ke kondisi awal sebelum setiap skenario. Penilaian pada setiap versi mengadaptasi metode penelaahan dan pengujian NIST SP 800-53A Rev. 5 ',
    (NIST, '11–12'),
    '. Penelaahan memeriksa matriks hak akses, aturan verifikasi, dan struktur catatan audit; pengujian menjalankan skenario dan mencocokkan respons, perubahan data, serta catatan audit dengan kriteria yang ditetapkan. Hasil aktual dan bukti setiap skenario dicatat sebelum dihitung menurut Tabel 3.2.']
MEASURE_INTRO = ('Dasar penurunan U1–U5 disajikan pada Tabel 3.3. Definisi, rumus, dan target pada Tabel 3.2 merupakan operasionalisasi peneliti untuk kasus ini. Tujuan kontrol mengikuti teori pada subbab 2.3–2.5 dan kebutuhan bisnis yang dikonfirmasi pada Bab 4. Target sistem baru ditetapkan sebagai kriteria keberhasilan penelitian yang disepakati perusahaan, bukan angka baku yang ditetapkan NIST.')
ROWS = [
    ['Kode', 'Dasar', 'Penurunan menjadi kriteria'],
    ['U1', 'Identitas unik (NIST IA-2) dan identitas pelaku audit (AU-3); subbab 2.4–2.5.', 'Aksi dapat dikaitkan dengan akun perorangan dan staf pemiliknya, bukan hanya akun bersama.'],
    ['U2', 'Pemisahan tugas (NIST AC-5), pemisahan tugas dinamis (subbab 2.3), dan kebutuhan verifikasi F3.', 'Pengaju dan penyetuju berbeda; progres baru atau revisi hanya tampil dan memicu notifikasi setelah persetujuan tercatat.'],
    ['U3', 'Isi catatan audit (NIST AU-3), keterlacakan kejadian (OWASP ASVS 7.1.4), dan kebutuhan F5; subbab 2.5.', 'Cakupan dihitung atas pasangan entitas–operasi yang ditetapkan; kelengkapan mencakup pelaku, waktu, serta data perubahan sesuai operasi pada Tabel 3.2.'],
    ['U4', 'Kebutuhan pemulihan F4 untuk masalah penghapusan permanen M3; subbab 1.1 dan 2.5.', 'Data yang dihapus dalam masa simpan dapat dipulihkan dengan isi dan relasi utuh; penghapusan tanpa persetujuan ditolak.'],
    ['U5', 'Hak minimum (NIST AC-6), OWASP ASVS 4.1.3 dan 4.2.1, serta kebutuhan peran dan penugasan F1–F2; subbab 2.4.', 'Aksi terlarang menurut kombinasi peran, aksi, dan proyek ditolak; percobaan di luar proyek penugasan termasuk cakupan.']]
COMPARISON_LIMIT = ('Untuk U5, aksi yang diizinkan juga diuji sebagai pengimbang agar penolakan seluruh aksi tidak dianggap keberhasilan. Hasil perbandingan menjelaskan perubahan kemampuan pada skenario yang diuji; hasil tersebut tidak digunakan untuk menyimpulkan penurunan tingkat kesalahan operasional perusahaan.')

def citation(template, record, locator):
    item = {'id': record['id'], 'itemData': deepcopy(record), 'isTemporary': True,
            'suppress-author': False, 'composite': False, 'author-only': False,
            'locator': locator, 'label': 'page'}
    return ta.new_citation(template, item)

def plain_runs(value, size=None):
    result = []
    for chunk in re.split(r'(\*[^*]+\*)', value):
        if not chunk: continue
        italic = chunk.startswith('*') and chunk.endswith('*')
        r = E.Element(qn('r'))
        if italic or size:
            rp = E.SubElement(r, qn('rPr'))
            if italic: E.SubElement(rp, qn('i'))
            if size: E.SubElement(rp, qn('sz')).set(qn('val'), str(size))
        t = E.SubElement(r, qn('t')); t.text = chunk[1:-1] if italic else chunk
        t.set(ks.XML_SPACE, 'preserve'); result.append(r)
    return result

def para(parts, template=None, style=None, cite_template=None):
    p = E.Element(qn('p'))
    if template is not None: p.append(deepcopy(template.find('w:pPr', NS)))
    else:
        pp = E.SubElement(p, qn('pPr'))
        E.SubElement(pp, qn('pStyle')).set(qn('val'), style or 'BodyTextFirstIndent')
    for part in parts if isinstance(parts, list) else [parts]:
        if isinstance(part, tuple): p.append(citation(cite_template, *part))
        else: p.extend(plain_runs(part))
    return p

def after(anchor, nodes):
    parent = anchor.getparent(); at = parent.index(anchor) + 1
    for i, node in enumerate(nodes): parent.insert(at+i, node)

def measure_table(template):
    tbl = E.Element(qn('tbl')); pr = deepcopy(template.find('w:tblPr', NS))
    pr.find('w:tblW', NS).set(qn('w'), '8153'); pr.find('w:tblW', NS).set(qn('type'), 'dxa')
    layout = pr.find('w:tblLayout', NS)
    if layout is None: layout = E.SubElement(pr, qn('tblLayout'))
    layout.set(qn('type'), 'fixed'); tbl.append(pr)
    grid = E.SubElement(tbl, qn('tblGrid')); widths = [750, 3050, 4353]
    for width in widths: E.SubElement(grid, qn('gridCol')).set(qn('w'), str(width))
    for rownum, values in enumerate(ROWS):
        tr = E.SubElement(tbl, qn('tr')); trpr = E.SubElement(tr, qn('trPr'))
        E.SubElement(trpr, qn('cantSplit'))
        if rownum == 0: E.SubElement(trpr, qn('tblHeader'))
        for width, value in zip(widths, values):
            tc = E.SubElement(tr, qn('tc')); tcp = E.SubElement(tc, qn('tcPr'))
            tw = E.SubElement(tcp, qn('tcW')); tw.set(qn('w'), str(width)); tw.set(qn('type'), 'dxa')
            p = para('', style='TableColumnTitle' if rownum == 0 else 'TableContent')
            p.extend(plain_runs(value, 20)); tc.append(p)
    return tbl

def patch_docx(path):
    with ZipFile(path) as z:
        infos = z.infolist(); data = {i.filename:z.read(i.filename) for i in infos}
    r = E.fromstring(data['word/document.xml']); body = r.find('w:body', NS)
    ps = body.findall('w:p', NS)
    assert not any('Penilaian Kemampuan Pengendalian' == ks.text(p) for p in ps), 'Sudah diterapkan'
    cite_template = r.xpath('//w:sdt[w:sdtPr/w:tag[starts-with(@w:val,"MENDELEY_CITATION_v3_")]]', namespaces=NS)[0]
    make = lambda parts: para(parts, cite_template=cite_template)
    last2 = ta.find(ps, 'Kasus uji dijalankan secara otomatis, seperti yang dilakukan Ayu')
    heading = para('Penilaian Kemampuan Pengendalian', style='Heading2')
    after(last2, [make(LIT_UAT), heading, make(LIT_CONTROL_1), make(LIT_CONTROL_2)])
    uat = ta.find(ps, 'Uji terima sebagai validasi.')
    after(uat, [make(UAT_PLAN)])
    p = ta.find(ps, 'Peneliti merangkap sebagai pengembang dan penguji.')
    ks.replace_in(p, ', pelaksanaannya direkam, dan instrumen uji terima ditelaah pembimbing sebelum dipakai.', ' dan pelaksanaannya direkam.')
    compare = ta.find(ps, 'Analisis perbandingan menjawab rumusan masalah keempat.')
    after(compare, [make(COMPARISON_PLAN)])
    cap = next(p for p in ps if ks.text(p) == 'Tabel 3.2 Definisi ukuran perbandingan')
    newcap = deepcopy(cap)
    for el in newcap.xpath('.//w:bookmarkStart | .//w:bookmarkEnd | .//w:lastRenderedPageBreak', namespaces=NS): el.getparent().remove(el)
    ks.replace_in(newcap, ' Definisi ukuran perbandingan', ' Dasar penurunan ukuran perbandingan')
    ts = newcap.xpath('./w:r/w:t', namespaces=NS)
    next(t for t in ts if t.text == '2').text = '3'
    cappr = newcap.find('w:pPr', NS)
    E.SubElement(cappr, qn('keepNext'))
    definition_table = body[body.index(cap)+1]
    assert definition_table.tag == qn('tbl')
    following = body[body.index(definition_table)+1]
    if following.tag == qn('p') and not ks.text(following).strip(): body.remove(following)
    after(definition_table, [make(MEASURE_INTRO), newcap, measure_table(definition_table), para('', style='BodyText'), make(COMPARISON_LIMIT)])

    tags = r.xpath('//w:sdt/w:sdtPr/w:tag[starts-with(@w:val,"MENDELEY_CITATION_v3_")]', namespaces=NS)
    rendered = ks.render([ks.decode(t)['citationItems'] for t in tags], OUT)
    for tag, shown in zip(tags, rendered['citations']):
        d = ks.decode(tag)
        ts = tag.getparent().getparent().xpath('./w:sdtContent//w:t', namespaces=NS)
        ts[0].text = shown
        for t in ts[1:]: t.text = ''
        d['manualOverride']['citeprocText'] = shown; ks.encode(tag, d)
    bib = r.xpath('//w:sdt[w:sdtPr/w:tag[@w:val="MENDELEY_BIBLIOGRAPHY"]]/w:sdtContent', namespaces=NS)[0]
    bp_template = next(p for p in bib.findall('w:p', NS) if ks.text(p).startswith('Joint Task Force'))
    for record in [ISTQB, NIST]:
        p = para(rendered['bibliography'][record['id']], template=bp_template)
        E.SubElement(p.find('w:pPr', NS), qn('keepLines'))
        from koreksi_bahasa_20261013 import italicize
        italicize(p, record['title'])
        order = ks.text(p).casefold()
        before = next((x for x in bib.findall('w:p', NS) if ks.text(x).strip() and ks.text(x).casefold() > order), None)
        if before is None: bib.append(p)
        else: bib.insert(bib.index(before), p)
    ex = E.fromstring(data['word/webextensions/webextension1.xml'])
    props = {x.get('name'):x for x in ex.iter() if x.get('name')}
    props['MENDELEY_CITATIONS'].set('value', json.dumps([dict(ks.decode(t), citationTag=t.get(qn('val'))) for t in tags], ensure_ascii=False, separators=(',', ':')))
    props['MENDELEY_BIBLIOGRAPHY_IS_DIRTY'].set('value', 'false')
    data['word/document.xml'] = E.tostring(r, xml_declaration=True, encoding='UTF-8', standalone=True)
    data['word/webextensions/webextension1.xml'] = E.tostring(ex, xml_declaration=True, encoding='UTF-8', standalone=True)
    assert len(tags) == 91 and len(rendered['bibliography']) == 34
    assert len(bib.findall('w:p', NS)) == 34
    for filename, content in data.items():
        if filename.endswith(('.xml', '.rels')): E.fromstring(content)
    return infos, data

def markdown(parts):
    return ''.join((f"({'ISTQB' if part[0]['id']==ISTQB_ID else 'Joint Task Force'}, {2019 if part[0]['id']==ISTQB_ID else 2022}, {'pp.' if '–' in part[1] else 'p.'}{part[1]})" if isinstance(part, tuple) else part) for part in parts)

def main():
    files = {}
    docxs = []
    for stem in [s for s in ks.STEMS if (PROPOSAL/(s+'.docx')).exists()]:
        p = PROPOSAL / (stem+'.docx'); docxs.append((p, patch_docx(p)))
    p = PROPOSAL/'Draf Bab 2.md'; text = p.read_text(encoding='utf-8').rstrip()
    assert '## 2.10' not in text
    files[p] = text+'\n\n'+markdown(LIT_UAT)+'\n\n## 2.10 Penilaian Kemampuan Pengendalian\n\n'+markdown(LIT_CONTROL_1)+'\n\n'+markdown(LIT_CONTROL_2)+'\n'
    p = PROPOSAL/'Draf Bab 3.md'; text = p.read_text(encoding='utf-8')
    anchor = 'Peneliti merangkap sebagai pengembang dan penguji.'
    assert text.count(anchor) == 1
    text = text.replace(anchor, markdown(UAT_PLAN)+'\n\n'+anchor)
    text = text.replace(', pelaksanaannya direkam, dan instrumen uji terima ditelaah pembimbing sebelum dipakai.', ' dan pelaksanaannya direkam.')
    text = text.replace('**Tabel 3.2 Definisi ukuran perbandingan**', markdown(COMPARISON_PLAN)+'\n\n**Tabel 3.2 Definisi ukuran perbandingan**')
    table = '\n'.join(['| '+' | '.join(row)+' |' for row in ROWS[:1]] + ['|---|---|---|'] + ['| '+' | '.join(row)+' |' for row in ROWS[1:]])
    insertion = MEASURE_INTRO+'\n\n**Tabel 3.3 Dasar penurunan ukuran perbandingan**\n\n'+table+'\n\n'+COMPARISON_LIMIT+'\n\n'
    text = text.replace('U2 mengukur persetujuan yang tercatat,', insertion+'U2 mengukur persetujuan yang tercatat,')
    text = text.replace('**Tabel 3.3 Peralatan penelitian**', '**Tabel 3.4 Peralatan penelitian**').replace('**Tabel 3.4 Jadwal penelitian**', '**Tabel 3.5 Jadwal penelitian**')
    files[p] = text
    bib_add = f'''\n\n% Landasan uji terima dan penilaian kontrol; diverifikasi 13 Oktober 2026.\n@techreport{{istqb2019,\n  author = {{{{ISTQB}}}},\n  title = {{Certified Tester Foundation Level Syllabus – Acceptance Testing}},\n  year = {{2019}},\n  number = {{Version 2019}},\n  institution = {{International Software Testing Qualifications Board}},\n  url = {{{ISTQB_URL}}},\n  urldate = {{2026-10-13}}\n}}\n\n@techreport{{nist53a2022,\n  author = {{{{Joint Task Force}}}},\n  title = {{Assessing Security and Privacy Controls in Information Systems and Organizations}},\n  year = {{2022}},\n  number = {{NIST SP 800-53A Rev. 5}},\n  institution = {{National Institute of Standards and Technology}},\n  address = {{Gaithersburg, MD}},\n  doi = {{10.6028/NIST.SP.800-53Ar5}}\n}}\n'''
    for rel in ['Referensi/referensi-v2.bib', 'Referensi/CSL Filkom/referensi-v2-pedoman-filkom.bib']:
        p = ROOT/rel; text = p.read_text(encoding='utf-8'); assert 'istqb2019' not in text
        files[p] = text.rstrip()+bib_add
    p = ROOT/'Referensi/Daftar Referensi v2.md'
    files[p] = p.read_text(encoding='utf-8').rstrip()+f'''\n\n## Landasan evaluasi yang ditambahkan 13 Oktober 2026\n\n| Kunci | Referensi primer | Dipakai untuk | Bagian diperiksa |\n|---|---|---|---|\n| istqb2019 | ISTQB, 2019. Certified Tester Foundation Level Syllabus – Acceptance Testing. Version 2019. International Software Testing Qualifications Board. | Kriteria penerimaan, keterlacakan kebutuhan–skenario, dan cakupan jalur proses pada 2.9 dan 3.8 | Bagian 2.1–2.2, hlm. 15–16; bagian 3.2, hlm. 20 |\n| nist53a2022 | Joint Task Force, 2022. Assessing Security and Privacy Controls in Information Systems and Organizations. NIST SP 800-53A Rev. 5. Gaithersburg, MD: NIST. DOI: 10.6028/NIST.SP.800-53Ar5. | Prosedur penelaahan dan pengujian kontrol terpilih pada 2.10 dan 3.9 | Bagian 2.4, hlm. 11–12; bagian 3.3, hlm. 31 |\n\nKedua PDF disimpan di `Referensi/PDF`. NIST SP 800-53A berbeda dari katalog kontrol SP 800-53 (nist2020). PDF resmi SP 800-53A yang diakses memuat pembaruan minor sampai rilis 5.2.0 (2025); tahun rujukan tetap 2022 sesuai publikasi Rev. 5. Rumus U1–U5 dan targetnya merupakan operasionalisasi penelitian, bukan metrik baku NIST.\n'''
    p = ROOT/'Referensi/Isi dan Kegunaan Referensi v2.md'
    files[p] = p.read_text(encoding='utf-8').rstrip()+'''\n\n## Tambahan landasan evaluasi (13 Oktober 2026)\n\n- ISTQB (2019): 2.1–2.2, hlm. 15–16, menghubungkan kebutuhan, kriteria penerimaan, dan kasus uji; 3.2, hlm. 20, mendasari pemilihan jalur dan aturan bisnis sebagai cakupan uji terima. Penerapan pada subbab 2.9 dan 3.8 terbatas pada bagian tersebut.\n- Joint Task Force (2022), NIST SP 800-53A Rev. 5: 2.4, hlm. 11–12, mendasari tujuan, objek, metode, dan bukti penilaian; 3.3, hlm. 31, menjelaskan temuan terpenuhi dan belum terpenuhi, termasuk bukti tidak cukup. Penerapan pada subbab 2.10 dan 3.9 memakai penelaahan dan pengujian kontrol terpilih.\n- Tabel 3.3 menghubungkan U1–U5 ke teori dan kebutuhan bisnis. U4 berasal dari kebutuhan pemulihan F4 dan masalah M3; tidak dinyatakan sebagai kewajiban penghapusan sementara dari NIST. Perbandingan dua versi bersifat deskriptif dalam lingkungan uji.\n'''
    p = ROOT/'Alat/rakit_proposal.py'; text = p.read_text(encoding='utf-8')
    files[p] = text.replace("    'uu8-1999': 'Nomor 8 Tahun 1999'", "    'istqb2019': 'ISTQB', 'nist53a2022': 'SP 800-53A',\n    'uu8-1999': 'Nomor 8 Tahun 1999'")
    p = PROPOSAL/'QA Mendeley/periksa_filkom.py'; text = p.read_text(encoding='utf-8')
    text = text.replace('len(citations)==85', 'len(citations)==91').replace('len(records)==32', 'len(records)==34').replace('len(entries)==32', 'len(entries)==34').replace("for i in c['citationItems'])==40", "for i in c['citationItems'])==46")
    text = text.replace("assert i['accessed']['date-parts'][0]==[2026,10,7],i['title']", "assert i['accessed']['date-parts'][0]==([2026,10,13] if i['author'][0].get('literal')=='ISTQB' else [2026,10,7]),i['title']")
    text = text.replace("assert not any('Diakses 12 Oktober' in s or 'Diakses 13 Oktober' in s for s in entries)", "assert sum('Diakses 13 Oktober 2026' in s for s in entries)==1\n    assert not any('Diakses 12 Oktober' in s for s in entries)")
    text = text.replace("assert 'NIST SP 800-53 Rev. 5' in s", "assert ('NIST SP 800-53A Rev. 5' if ', 2022.' in s else 'NIST SP 800-53 Rev. 5') in s")
    text = text.replace("BODY_COMMA = re.compile", "PRESENT += ['Penilaian Kemampuan Pengendalian', 'Tabel 3.3 Dasar penurunan ukuran perbandingan', 'Tabel 3.4 Peralatan penelitian', 'Tabel 3.5 Jadwal penelitian', '(ISTQB, 2019, pp.15–16)', '(ISTQB, 2019, p.20)', '(Joint Task Force, 2022, pp.11–12)', '(Joint Task Force, 2022, p.31)', 'data dikembalikan ke kondisi awal sebelum setiap skenario', 'operasionalisasi peneliti untuk kasus ini']\nBODY_COMMA = re.compile")
    files[p] = text
    # Parse modified Python sources before writing anything.
    for p, text in files.items():
        if p.suffix == '.py': compile(text, str(p), 'exec')
    backup = OUT/('Sebelum penambahan '+datetime.now().strftime('%H%M%S')); backup.mkdir()
    targets = list(files)+[p for p,_ in docxs]+[p.with_suffix('.pdf') for p,_ in docxs]
    hashes = {}
    for p in targets:
        hashes[str(p.relative_to(ROOT))] = hashlib.sha256(p.read_bytes()).hexdigest()
        dest = backup/p.relative_to(ROOT); dest.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(p, dest)
    for p, (infos, data) in docxs:
        temp = OUT/p.name
        with ZipFile(temp, 'w', ZIP_DEFLATED) as z:
            for info in infos: z.writestr(info, data[info.filename])
        assert hashlib.sha256(p.read_bytes()).hexdigest() == hashes[str(p.relative_to(ROOT))]
        shutil.copy2(temp, p)
        temp.unlink()
    for p, text in files.items(): p.write_text(text, encoding='utf-8')
    ris = ''
    for record in [ISTQB, NIST]:
        ris += f"TY  - RPRT\nAU  - {record['author'][0]['literal']}\nPY  - {record['issued']['date-parts'][0][0]}\nTI  - {record['title']}\nM1  - {record['number']}\nPB  - {record['publisher']}\n"
        if record.get('publisher-place'): ris += 'CY  - '+record['publisher-place']+'\n'
        if record.get('DOI'): ris += 'DO  - '+record['DOI']+'\n'
        if record.get('URL'): ris += 'UR  - '+record['URL']+'\nY2  - 2026/10/13\n'
        ris += 'ER  - \n\n'
    (ROOT/'Referensi/Tambahan ISTQB dan NIST 53A.ris').write_text(ris, encoding='utf-8')
    (OUT/'rekaman-sumber.json').write_text(json.dumps([ISTQB, NIST], ensure_ascii=False, indent=2), encoding='utf-8')
    (OUT/'hash-sebelum.json').write_text(json.dumps(hashes, ensure_ascii=False, indent=2), encoding='utf-8')
    print(len(docxs), 'DOCX dan draf diperbarui; 91 sitasi, 34 referensi. Cadangan:', backup)

if __name__ == '__main__': main()
