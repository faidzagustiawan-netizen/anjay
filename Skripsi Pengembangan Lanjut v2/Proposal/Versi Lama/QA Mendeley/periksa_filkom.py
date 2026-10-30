from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
from pypdf import PdfReader
import fitz
from PIL import Image, ImageDraw
import json, base64, math, re, sys

base = Path(__file__).parents[1]
stem = sys.argv[1] if len(sys.argv)>1 else 'Proposal Skripsi v2 - sitasi Mendeley'
ns = {'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
MULTI = '(Wanita, et al., 2023; Herdiansah, et al., 2025; Suharso dan Rahman, 2026)'
SECONDARY = {'(Lehman, 1997 disitasi dalam Pressman, 2010, p.762)',
             '(Osborne dan Chikofsky, 1990 disitasi dalam Pressman, 2010, p.763)',
             '(Boehm, 2001 disitasi dalam Pressman, 2010, p.45)',
             '(Botha dan Eloff, 2001 disitasi dalam Kim, et al., 2020, p.167)',
             '(Beizer, 1995 disitasi dalam Pressman, 2010, p.497)'}
# koreksi sitasi 13 Okt 2026: teks yang harus hilang dan yang harus ada
GONE = ['tidak boleh menyetujuinya', 'berbagi akun di tempat kerja', 'penyebab gagalnya',
        'lazim terjadi karena banyak sistem', 'tanpa tahap pemeriksaan,',
        'Survei terhadap perusahaan', 'ke orangnya', 'masing-masing sistem', 'UAT 80%', 'Monitoring pembangunan', 'perlu disesuaikan dengan konteks proyek',
        'lazim dipakai bila kebutuhan pengguna belum jelas', 'Tidak ada; progres langsung',
        '(p.159). Masalah', '(to-be) (p.22)', 'Schell, 2008', 'doi.org/10.47111']
PRESENT = ['(Yuricha dan Phan, 2023, p.342)', '(Pressman, 2010, p.76)', '(McLeod Jr. dan Schell, 2007, pp.203–208)',
           'penelaahan dokumen (pp.165–172)', 'model proses usulan (to-be) (p.21)',
           'Diterjemahkan dari Bahasa Inggris oleh A.A. Yulianto dan A.R. Fitriati. 2008. Jakarta: Salemba Empat.',
           '<https://e-journal.upr.ac.id/index.php/JTI/article/view/25283> [Diakses 7 Oktober 2026]',
           # koreksi bahasa 13 Okt 2026
           'https://doi.org/10.36342/ztavmp10.', 'https://doi.org/10.36080/bit.v20i1.2320.',
           'kemampuan setiap sistem', 'Di setiap perusahaan', 'Untuk F5, sistem mencatat', 'pelari uji (test runner)',
           'Rapid Application Development (RAD)', 'siklus hidup pengembangan sistem (SDLC)', 'Extreme Programming (XP)',
           'Kendali akses berbasis peran (RBAC) dengan Spatie',
           'Di antara sembilan penelitian pada Tabel 2.1',
           'Pemeriksaan: -; laporan progres dapat dilihat pelanggan',
           'Penghapusan data penjadwalan disertai konfirmasi',
           'Autentikasi JWT; pembatasan rinci per peran: -',
           'uji terima 88,75%', 'DatabaseSchema.md', 'APISpecification.md', 'SystemArchitecture.md',
           'jadwal retensi arsip (Pasal 44 ayat (1) huruf a)',
           'Putri, Afriansyah dan Prayesy (2026)',
           '(Fakultas Ilmu Komputer Universitas Brawijaya, 2018)',
           '(Pressman, 2010, p.40)', 'tetap diperiksa melalui uji regresi (subbab 3.7)',
           'Gambar 3.1 Model incremental', 'Gambar 3.2 Alur penelitian',
           'Sumber: Pressman (2010, p.42), Figure 2.5.']
PRESENT += ['Penilaian Kemampuan Pengendalian', 'Tabel 3.3 Dasar penurunan ukuran perbandingan', 'Tabel 3.4 Peralatan penelitian', 'Tabel 3.5 Jadwal penelitian', '(ISTQB, 2019, pp.15–16)', '(ISTQB, 2019, p.20)', '(Joint Task Force, 2022, pp.11–12)', '(Joint Task Force, 2022, p.31)', 'data dikembalikan ke kondisi awal sebelum setiap skenario', 'operasionalisasi peneliti untuk kasus ini']
BODY_COMMA = re.compile(r', (sehingga|karena|agar) ')
with ZipFile(base / (stem + '.docx')) as z:
    assert z.testzip() is None
    for name in z.namelist():
        if name.endswith('.xml') or name.endswith('.rels'):
            E.fromstring(z.read(name))
    r=E.fromstring(z.read('word/document.xml'))
    citations=[]; records={}
    for s in r.xpath('//w:sdt',namespaces=ns):
        tags=s.xpath('./w:sdtPr/w:tag/@w:val',namespaces=ns)
        if tags and tags[0].startswith('MENDELEY_CITATION_v3_'):
            d=json.loads(base64.b64decode(tags[0].split('_v3_')[1]))
            citations.append(d)
            text=''.join(s.xpath('.//w:t/text()',namespaces=ns))
            assert ' and ' not in text
            assert text == d['manualOverride']['citeprocText']
            if len(d['citationItems'])>1:
                assert text == MULTI
            if any(i.get('prefix') for i in d['citationItems']):
                assert text in SECONDARY, text
            assert not re.search(r'[^,] et al\.', text), text  # Panduan: "Berndtsson, et al., 2008"
            for i in d['citationItems']:
                records[i['id']]=i['itemData']
                if i['itemData']['type']=='legislation':
                    assert i['author-only'] is True
                    year=i['itemData']['issued']['date-parts'][0][0]
                    assert text == f"Undang-Undang Nomor {i['itemData']['number']} Tahun {year}",text
    assert len(citations)==91
    assert len(records)==34
    assert sum(bool(i.get('locator')) for c in citations for i in c['citationItems'])==46
    assert not any(c.get('manualOverride',{}).get('isManuallyOverridden') for c in citations)
    bib=r.xpath('//w:sdt[w:sdtPr/w:tag[@w:val="MENDELEY_BIBLIOGRAPHY"]]/w:sdtContent/w:p',namespaces=ns)
    entries=[''.join(p.xpath('.//w:t/text()',namespaces=ns)) for p in bib]
    entries=[s for s in entries if s.strip()]
    assert len(entries)==34
    normalize=lambda s:' '.join(s.replace('\u2019',"'").replace('\u2018',"'").replace('\u2013','-').split())
    for i in records.values():
        assert any(normalize(i['title']) in normalize(s) for s in entries),i['title']
        if i.get('URL') and not i.get('DOI'):
            assert i['accessed']['date-parts'][0]==([2026,10,13] if i['author'][0].get('literal')=='ISTQB' else [2026,10,7]),i['title']
    assert sum('Diakses 7 Oktober 2026' in s for s in entries)==8
    assert sum('Diakses 13 Oktober 2026' in s for s in entries)==1
    assert not any('Diakses 12 Oktober' in s for s in entries)
    assert not any(s.startswith('Anon.') for s in entries)
    assert not any(' and ' in s.split('. ',1)[0] for s in entries)
    for s in entries:
        if 'Undang-Undang' in s: assert 'Jakarta: Kementerian Sekretariat Negara Republik Indonesia' in s
        if 'Joint Task Force' in s: assert ('NIST SP 800-53A Rev. 5' if ', 2022.' in s else 'NIST SP 800-53 Rev. 5') in s and 'National Institute of Standards and Technology' in s
        if s.startswith('Object Management Group'): assert 'Needham, MA: Object Management Group' in s
    alltext=''.join(r.xpath('//w:t/text()',namespaces=ns))
    for bad in ('danartikel', 'terhapus.Dalam', 'backend-nya.Pengembangan',
                '(p.305).Penghapusan', '(2025),yang', 'dicatat(p.479)', 'seseorang.Matriks'):
        assert bad not in alltext, bad
    for term in ('Agile-Kanban', 'Agile'):
        method_runs=[x for x in r.xpath('//w:r',namespaces=ns)
                     if ''.join(x.xpath('./w:t/text()',namespaces=ns))==term]
        assert method_runs and all(x.find('w:rPr/w:i',ns) is not None for x in method_runs), term
    c5='Dari 37 penghapusan pembayaran yang waktu inputnya tercatat, 31 terjadi kurang dari sehari setelah diinput. Apa penyebab penghapusan tersebut—salah nominal, salah pembeli, pembatalan, atau sebab lainnya?'
    assert c5 in alltext
    assert 'Sebagian besar penghapusan pembayaran' not in alltext
    for g in GONE: assert g not in alltext, g
    body=alltext[alltext.find('Latar Belakang'):alltext.find('DAFTAR REFERENSI', alltext.find('Latar Belakang'))]
    assert not BODY_COMMA.search(body), BODY_COMMA.search(body)
    for k in PRESENT: assert k in alltext, k
    assert any(i.get('prefix')=='Lehman, 1997 disitasi dalam ' for c in citations for i in c['citationItems'])
    ex=E.fromstring(z.read('word/webextensions/webextension1.xml'))
    props={x.get('name'):x.get('value') for x in ex.iter() if x.get('name')}
    assert props['MENDELEY_BIBLIOGRAPHY_IS_DIRTY']=='false'
    registered=json.loads(props['MENDELEY_CITATIONS'])
    assert {c['citationID'] for c in registered}=={c['citationID'] for c in citations}
    for c in registered:
        tagdata=json.loads(base64.b64decode(c['citationTag'].split('_v3_')[1]))
        assert tagdata==next(x for x in citations if x['citationID']==c['citationID'])
    style=json.loads(props['MENDELEY_CITATIONS_STYLE'])
    assert style['id']=='https://csl.mendeley.com/styles/816695391/filkom-ub-harvard-anglia-indonesia'

pdf=base/(stem+'.pdf')
reader=PdfReader(pdf)
assert reader.pages and all(page.extract_text().strip() for page in reader.pages)
joined=' '.join(' '.join(p.extract_text().split()) for p in reader.pages)
# PDF text extraction inserts spaces around the em dash at the line break.
assert c5.replace('—',' ') in ' '.join(joined.replace('—',' ').split())
flat=' '.join(joined.split())
for caption in ('Gambar 3.1 Model incremental', 'Gambar 3.2 Alur penelitian'):
    assert caption in flat, caption
assert 'Sumber: Pressman (2010, p.42), Figure 2.5.' in flat
assert MULTI in flat
for k in SECONDARY: assert k in flat, k
assert not re.search(r'[^,] et al\.,', flat)
for g in ('tidak boleh menyetujuinya','Schell, 2008','doi.org/10.47111'): assert g not in flat, g
assert re.search(r'NIST SP 800\s*-\s*53 Rev\. 5', joined)
assert 'Anon. 1999' not in joined and 'Anon. 2022' not in joined
assert joined.count('Diakses 7 Oktober 2026')==8
assert joined.count('Diakses 13 Oktober 2026')==1
for added in ('2.10 Penilaian Kemampuan Pengendalian', 'Tabel 3.3 Dasar penurunan ukuran perbandingan', '(ISTQB, 2019, pp.15–16)', '(Joint Task Force, 2022, pp.11–12)'):
    assert added in re.sub(r'(?<=\d)\s*–\s*(?=\d)', '–', flat), added

out=Path(__file__).parent/('Filkom' if 'pedoman Filkom' in stem else 'Utama')
out.mkdir(exist_ok=True)
doc=fitz.open(str(pdf))
render=lambda page,scale: Image.frombytes('RGB',*(lambda m:((m.width,m.height),m.samples))(page.get_pixmap(matrix=fitz.Matrix(scale,scale))))
sheet=Image.new('RGB',(1000,math.ceil(len(doc)/5)*304),'#d0d0d0')
draw=ImageDraw.Draw(sheet)
for index in range(len(doc)):
    page=doc[index]
    image=render(page,0.32)
    image.thumbnail((188,276))
    x=(index%5)*200+(200-image.width)//2
    y=(index//5)*304+20
    sheet.paste(image,(x,y))
    draw.text(((index%5)*200+8,(index//5)*304+3),f'Halaman {index+1}',fill='black')
    if index+1 in [3,7,8,13,27,28,29,31,33]:
        render(page,1.7).save(out/f'halaman-{index+1:02}.png')
sheet.save(out/'seluruh-halaman.png')
report={'sitasi':len(citations),'sumber_unik':len(records),'daftar_referensi':len(entries),'rujukan_halaman':46,'sitasi_sekunder':len(SECONDARY),'koreksi_sitasi':'13 Oktober 2026','penggantian_manual':0,'tanggal_akses_tercetak':9,'koreksi_bahasa':'13 Oktober 2026','halaman_pdf':len(reader.pages),'C5':'sudah diperbaiki','gaya':style,'audit_diterapkan':True,'gambar_incremental':True,'landasan_uat_perbandingan':True}
(out/'hasil-pemeriksaan.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8')
print(json.dumps(report,ensure_ascii=False))
