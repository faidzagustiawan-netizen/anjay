"""Terapkan audit sumber dan lima catatan penulis; pertahankan kontrol Mendeley.

Tidak merakit ulang proposal atau menulis pustaka aplikasi Mendeley. Semua
perubahan disiapkan di memori dan diperiksa sebelum berkas sumber ditulis.
"""
from pathlib import Path
from copy import deepcopy
from zipfile import ZipFile, ZIP_DEFLATED
from lxml import etree as E
import base64, hashlib, json, re, shutil, sys, uuid

sys.path.insert(0, str(Path(__file__).parent))
import koreksi_sitasi_20261013 as ks
import koreksi_bahasa_20261013 as kb

BASE = Path(__file__).parent
ROOT = BASE.parent
OUT = ROOT / 'Analisis/Audit Sitasi 20261013/Revisi'
W, NS, PREFIX = ks.W, ks.NS, ks.PREFIX
qn = lambda x: '{' + W + '}' + x
GUIDE_ID = str(uuid.uuid5(uuid.NAMESPACE_URL, 'filkom-ub/panduan-skripsi/3.0/2018'))
GUIDE = {'id': GUIDE_ID, 'type': 'report', 'title': 'Panduan Skripsi: Versi 3.0',
         'author': [{'literal': 'Fakultas Ilmu Komputer Universitas Brawijaya'}],
         'issued': {'date-parts': [[2018]]}, 'publisher-place': 'Malang',
         'publisher': 'Fakultas Ilmu Komputer Universitas Brawijaya'}

# Teks yang identik pada DOCX dan draf (cetak miring draf ditangani terpisah).
COMMON = [
 ('Pengembangan aplikasi bergerak untuk pembeli berada di luar lingkup penelitian. Dampak pengembangan pada aplikasi tersebut mencakup data progres yang ditampilkan dan waktu pengiriman notifikasi.',
  'Pengembangan aplikasi bergerak untuk pembeli berada di luar lingkup penelitian. Aplikasi tersebut tidak diubah, tetapi dampak pengembangan terhadapnya, yaitu data progres yang ditampilkan dan waktu pengiriman notifikasi, tetap diperiksa melalui uji regresi (subbab 3.7) dan ukuran U2 (Tabel 3.2).'),
 ('Tidak dibahas; laporan progres dapat dilihat pelanggan (p.159). Ajuan sendiri: -',
  'Pemeriksaan: -; laporan progres dapat dilihat pelanggan (p.159). Ajuan sendiri: -'),
 ('Belum ada penelitian pada objek ini yang memeriksa progres sebelum sampai ke pembeli. Seluruhnya juga membangun sistem baru dan tidak membahas jejak audit maupun penghapusan data.',
  'Dalam penelitian kelompok A pada Tabel 2.1, belum ditemukan uraian pemeriksaan progres sebelum ditampilkan kepada pembeli. Penelitian tersebut merancang atau membangun sistem baru dan belum menjelaskan jejak audit perubahan maupun pemulihan data terhapus.'),
 (' hanya berbentuk statis', ' membedakan peran pengaju dan penyetuju'),
 ('Namun, pemisahan tugas pada', 'Namun, penelitian'),
 (': pengaju dan penyetuju dibedakan melalui peran, tetapi tidak dibahas apakah sistem menolak persetujuan bila satu orang memegang kedua hak.',
  ', tetapi artikel tidak menjelaskan pembatasan kombinasi peran maupun penolakan persetujuan atas ajuan sendiri.'),
 (' belum disertai penghapusan yang dapat dipulihkan, sedangkan',
  ' tidak disertai uraian mekanisme pemulihan data terhapus, sedangkan'),
 (' menghapus data secara langsung.', ' menyediakan penghapusan data barang tanpa menjelaskan mekanisme pemulihannya.'),
 ('Di antara penelitian yang ditelaah, satu-satunya yang mengubah sistem yang sudah berjalan adalah penelitian',
  'Di antara sembilan penelitian pada Tabel 2.1, penelitian yang secara eksplisit membahas penguatan sistem yang sudah berjalan adalah penelitian'),
 ('tetapi lingkupnya terbatas pada kendali akses, dan aksi admin belum dicatat',
  'yang berfokus pada RBAC dan pembatasan laju permintaan, sementara aksi admin belum dicatat'),
 ('Pemeriksaan progres tetap dilakukan manusia karena otomasi pemantauan progres berbasis visi komputer masih bersifat eksperimental dan tetap membutuhkan campur tangan manusia',
  'Pemeriksaan progres dalam penelitian ini tetap dilakukan manusia. Dalam tinjauan literatur tahun 2022, teknik otomasi pemantauan progres berbasis visi komputer masih bersifat eksperimental dan membutuhkan keterlibatan manusia'),
 ('Sebagian besar perangkat lunak yang berjalan pernah dipindahkan ke platform baru, disesuaikan dengan perubahan teknologi, dan ditingkatkan untuk memenuhi kebutuhan baru pengguna',
  'Perubahan perangkat lunak dapat mencakup pemindahan ke platform baru, penyesuaian terhadap perubahan teknologi, dan peningkatan untuk memenuhi kebutuhan baru pengguna'),
 ('Bentuk ini diterapkan melalui matriks hak akses (F1).',
  'Matriks hak akses (F1) mengatur izin per peran; matriks tersebut baru menegakkan pemisahan tugas statis apabila disertai aturan yang melarang penetapan kombinasi peran tertentu.'),
 ('Dalam praktik, berbagi akun lazim terjadi meskipun banyak sistem dibangun dengan anggapan satu pengguna satu akun, dan pengguna akun bersama cenderung mengorbankan keamanan demi kemudahan akses',
  'Pengguna akun bersama cenderung mengorbankan keamanan demi kemudahan akses'),
 ('Kendali akses yang rusak', 'Kendali akses yang rusak'),
 ('menempati urutan pertama kerentanan aplikasi web dalam OWASP Top 10 tahun 2021',
  'dilaporkan menempati urutan pertama dalam OWASP Top 10 tahun 2021 melalui survei yang merujuk dokumen tersebut'),
 ('Undang-undang yang sama juga mewajibkan data pribadi dihapus bila tidak lagi diperlukan dan dimusnahkan bila masa retensinya habis (Pasal 43 dan 44). Kedua kewajiban ini menjadi batas rancangan F4: data yang dihapus disimpan sementara agar dapat dipulihkan bila penghapusannya keliru, tetapi tidak disimpan tanpa batas waktu.',
  'Pasal 43 dan 44 mengatur penghapusan dan pemusnahan data pribadi dalam kondisi yang ditentukan. Salah satu kondisi pemusnahan ialah berakhirnya masa retensi disertai keterangan dimusnahkan berdasarkan jadwal retensi arsip (Pasal 44 ayat (1) huruf a). Dalam rancangan F4, penghapusan sementara dipilih agar kesalahan penghapusan dapat dipulihkan; masa simpan dan pemusnahan ditetapkan dengan memperhatikan kondisi dalam kedua pasal tersebut.'),
 ('Survei terhadap praktisi perangkat lunak di Eropa menunjukkan bahwa perpaduan beberapa pendekatan pengembangan dipakai di hampir semua perusahaan dan diterapkan sesuai proyek masing-masing',
  'Survei terhadap 69 praktisi perangkat lunak di Eropa menunjukkan bahwa, dalam sampel yang ditelaah, hampir semua perusahaan memakai perpaduan beberapa pendekatan pengembangan sesuai proyek masing-masing'),
 ('Penelaahan dokumen dan kode sistem. Kode sumber PodoRukun Track ditelaah untuk mengetahui pengendalian akses dan pencatatan audit yang sudah ada, serta titik integrasi fitur baru.',
  'Penelaahan dokumen dan kode sistem. Dokumen skema basis data (DatabaseSchema.md), spesifikasi API (APISpecification.md), dan arsitektur sistem (SystemArchitecture.md) ditelaah untuk memahami struktur data, antarmuka layanan, serta pengendalian akses dan pencatatan audit. Isinya dicocokkan dengan kode sumber dan salinan basis data untuk memastikan kondisi implementasi serta menentukan titik integrasi fitur baru.'),
 ('penelitian itu tidak mencakup jejak audit maupun penghapusan yang dapat dipulihkan.',
  'artikel tersebut tidak menjelaskan jejak audit perubahan maupun pemulihan data terhapus.'),
 ('Dari penelitian yang ditelaah, belum ada yang menerapkan pemisahan tugas sebelum progres terbit kepada pembeli sekaligus melengkapi jejak audit pada sistem yang sudah berjalan.',
  'Dalam sembilan penelitian yang dibandingkan pada Tabel 2.1, belum ditemukan uraian penerapan pemisahan tugas sebelum progres terbit kepada pembeli sekaligus jejak audit perubahan pada sistem yang sudah berjalan.'),
]

FOREIGN = re.compile(r'\b(?:Agile-Kanban|Agile|waterfall|incremental|prototyping|RBAC)\b', re.I)
def runs(value, rpr=None):
    result = []
    # RBAC merupakan singkatan, tetap tegak.
    pos = 0
    for m in list(FOREIGN.finditer(value)) + [None]:
        end = m.start() if m else len(value)
        chunks = [(value[pos:end], False)]
        if m:
            chunks.append((m.group(), m.group().upper() != 'RBAC'))
            pos = m.end()
        for s, italic in chunks:
            if not s: continue
            r = E.Element(qn('r'))
            if rpr is not None: r.append(deepcopy(rpr))
            rp = r.find('w:rPr', NS)
            if rp is not None:
                for tag in ['i', 'iCs']:
                    for el in rp.findall('w:' + tag, NS): rp.remove(el)
            if italic:
                if rp is None: rp = E.SubElement(r, qn('rPr'))
                at = sum(E.QName(c).localname in ['rStyle','rFonts','b','bCs'] for c in rp)
                rp.insert(at, E.Element(qn('i')))
                rp.insert(at + 1, E.Element(qn('iCs')))
            t = E.SubElement(r, qn('t')); t.text = s; t.set(ks.XML_SPACE, 'preserve')
            result.append(r)
    return result

def replace(p, old, new):
    """Ganti rentang teks, termasuk kontrol sitasi yang sengaja dihapus penuh."""
    full = ks.text(p)
    assert full.count(old) == 1, (old, full[:150])
    start = full.index(old); end = start + len(old)
    hits = []; pos = 0
    for c in p:
        s = ks.text(c)
        if s and pos < end and pos + len(s) > start: hits.append((c, pos, s))
        pos += len(s)
    assert hits, old
    first, fp, ft = hits[0]; last, lp, lt = hits[-1]
    for c, at, s in hits:
        assert c.tag == qn('r') or (c.tag == qn('sdt') and start <= at and end >= at + len(s)), old
    rpr = first.find('w:rPr', NS)
    if rpr is None: rpr = p.find('w:r/w:rPr', NS)
    parts = []
    if start > fp:
        assert first.tag == qn('r')
        before = deepcopy(first)
        ts = before.xpath('.//w:t', namespaces=NS)
        ts[0].text = ft[:start-fp]
        ts[0].set(ks.XML_SPACE, 'preserve')
        for t in ts[1:]: t.text = ''
        parts.append(before)
    for part in (new if isinstance(new, list) else [new]):
        parts.extend(runs(part, rpr) if isinstance(part, str) else [deepcopy(part)])
    if end < lp + len(lt):
        assert last.tag == qn('r')
        after = deepcopy(last); ts = after.xpath('.//w:t', namespaces=NS)
        ts[0].text = lt[end-lp:]
        ts[0].set(ks.XML_SPACE, 'preserve')
        for t in ts[1:]: t.text = ''
        parts.append(after)
    at = p.index(first)
    for c, _, _ in hits: p.remove(c)
    for i, c in enumerate(parts): p.insert(at+i, c)

def find(ps, marker):
    found = [p for p in ps if marker in ks.text(p)]
    assert len(found) == 1, (marker, len(found))
    return found[0]

def change(ps, old, new):
    replace(find(ps, old), old, new)

def new_citation(template, item):
    s = deepcopy(template); tag = s.find('w:sdtPr/w:tag', NS)
    d = ks.decode(tag)
    d['citationID'] = 'MENDELEY_CITATION_' + str(uuid.uuid4())
    d['citationItems'] = [item]
    d['manualOverride'] = {'isManuallyOverridden':False,'citeprocText':'','manualOverrideText':''}
    s.find('w:sdtPr/w:id', NS).set(qn('val'), str(uuid.uuid4().int % 2000000000 + 1))
    ks.encode(tag, d)
    return s

def patch_docx(path):
    with ZipFile(path) as z: infos = z.infolist(); data = {i.filename:z.read(i.filename) for i in infos}
    root = E.fromstring(data['word/document.xml'])
    ps = root.xpath('//w:body//w:p', namespaces=NS)
    old = [ks.text(p) for p in ps]
    bib = root.xpath('//w:sdt[w:sdtPr/w:tag[@w:val="MENDELEY_BIBLIOGRAPHY"]]/w:sdtContent', namespaces=NS)[0]
    source_sdts = root.xpath('//w:sdt[w:sdtPr/w:tag[starts-with(@w:val,"MENDELEY_CITATION_v3_")]]', namespaces=NS)
    template = source_sdts[0]
    press = next(deepcopy(i) for s in source_sdts for i in ks.decode(s.find('w:sdtPr/w:tag',NS))['citationItems'] if i['id']==ks.PRESSMAN)
    for old_s, new_s in COMMON:
        if old_s != new_s: change(ps, old_s, new_s)

    # Supresi pengulangan teori Bab 1 pada Bab 2.
    change(ps, ' Kim, et al. (2020) mencatat bahwa masalah pemisahan tugas sering menjadi penyebab kelemahan pengendalian internal, dan pemisahan tugas mencegah kecurangan dengan mempersempit peluang kolusi.', '')
    for marker, term in [('perumahan; Agile-Kanban;', 'Agile-Kanban'),('perumahan; Agile;', 'Agile')]:
        kb.italicize(find(ps, marker), term)

    # Koreksi dua sel yang sebelumnya kosong; tetap pertahankan gaya tabel.
    tab = next(t for t in root.xpath('//w:tbl', namespaces=NS) if 'Majid, Santoso' in ks.text(t) and 'Herdiansah' in ks.text(t))
    row = next(x for x in tab.findall('w:tr',NS) if 'Herdiansah' in ks.text(x))
    p = row.findall('w:tc',NS)[4].find('w:p',NS)
    replace(p, '-', 'Jejak audit: -. Penghapusan data penjadwalan disertai konfirmasi (pp.458–459); pemulihan: -')
    row = next(x for x in tab.findall('w:tr',NS) if 'Suharso' in ks.text(x))
    replace(row.findall('w:tc',NS)[2].find('w:p',NS), '-', 'Autentikasi JWT; pembatasan rinci per peran: - (p.64)')
    p = row.findall('w:tc',NS)[5].find('w:p',NS)
    replace(p, ks.text(p), 'Black box, equivalence partitioning; uji terima 88,75% (pp.65–66)')
    for term in ['Black box', 'equivalence partitioning']: kb.italicize(p, term)
    change(ps, 'Penghapusan: admin menghapus data langsung (p.304)', 'Penghapusan: admin menghapus data barang (p.304); pemulihan: -')

    # Ubah kutipan Kim menjadi kutipan sekunder Botha dan Eloff.
    p = find(ps, 'Kim, et al. (2020, p.167) mencatat dua bentuk')
    s = p.find('w:sdt', NS); d = ks.decode(s.find('w:sdtPr/w:tag', NS))
    d['citationItems'][0]['suppress-author'] = False
    d['citationItems'][0]['prefix'] = 'Botha dan Eloff, 2001 disitasi dalam '
    ks.encode(s.find('w:sdtPr/w:tag', NS), d)
    replace(p, ks.text(p), ['Literatur kendali akses berbasis peran membedakan dua bentuk pemisahan tugas ', s, ':'])
    p = find(ps, 'Pemodelan keadaan hingga')
    s = p.find('w:sdt', NS); d = ks.decode(s.find('w:sdtPr/w:tag', NS))
    assert d['citationItems'][0]['locator'] == '497'
    d['citationItems'][0]['prefix'] = 'Beizer, 1995 disitasi dalam '
    ks.encode(s.find('w:sdtPr/w:tag', NS),d)

    oldwater = 'Integrasi dan pengujian dilakukan setelah seluruh implementasi, sedangkan rencana ini membutuhkan integrasi dan regresi bertahap pada sistem yang berjalan (S4) serta evaluasi produk inti sebelum fitur yang bergantung padanya dibangun (S5); iterasi yang diminta Panduan (S6) tidak tersedia'
    change(ps, oldwater, 'Alur linear kurang sesuai dengan rencana penyerahan, integrasi, dan regresi per inkremen (S4), serta evaluasi produk inti sebelum fitur berikutnya dibangun (S5). Iterasi dapat diakomodasi secara tidak langsung (p.40); S6 bukan dasar untuk meniadakan model ini')
    p = find(ps, 'Waterfall adalah pembanding terdekat')
    press['locator'] = '40'; press['label'] = 'page'; press.pop('prefix',None)
    press['suppress-author'] = False; press['author-only'] = False
    cs = new_citation(template, press)
    replace(p, 'Urutan linear waterfall menempatkan integrasi dan pengujian setelah seluruh implementasi sehingga kurang sesuai dengan kebutuhan regresi bertahap pada sistem yang berjalan.',
            ['Waterfall dapat mengakomodasi iterasi secara tidak langsung ',cs,
             ', tetapi rencana penelitian ini membutuhkan penyerahan, integrasi, dan regresi per inkremen pada sistem yang berjalan.'])

    # Pedoman 2018 versi 3.0 dibaca langsung: sitasi tertanam dan entri pustaka.
    p = find(ps, 'sesuai syarat B.1.1.4 poin 6 dan 8 dalam Panduan Skripsi Filkom UB versi 3.0')
    item = {'id':GUIDE_ID,'itemData':GUIDE,'isTemporary':True,'suppress-author':False,'composite':False,'author-only':False}
    gs = new_citation(template,item)
    replace(p, 'dalam Panduan Skripsi Filkom UB versi 3.0.', ['dalam Panduan Skripsi Filkom UB versi 3.0 ',gs,'.'])

    # Data tertanam, keluaran citeproc, dan registri add-in harus sejalan.
    tags = root.xpath('//w:sdt/w:sdtPr/w:tag[starts-with(@w:val,"MENDELEY_CITATION_v3_")]', namespaces=NS)
    clusters = []
    for tag in tags:
        d = ks.decode(tag)
        for i in d['citationItems']:
            if i['id'] == kb.PUTRI: i['itemData']['issued'] = {'date-parts':[[2026]]}
        ks.encode(tag,d); clusters.append(d['citationItems'])
    rendered = ks.render(clusters,OUT)
    for tag, shown in zip(tags,rendered['citations']):
        d=ks.decode(tag);ts=tag.getparent().getparent().xpath('./w:sdtContent//w:t',namespaces=NS)
        ts[0].text=shown
        for t in ts[1:]: t.text=''
        d['manualOverride']['citeprocText']=shown;ks.encode(tag,d)
    putri = next(p for p in bib.findall('w:p',NS) if ks.text(p).startswith('Putri,'))
    replace(putri, ', 2025. ', ', 2026. ')
    # Salin paragraf rujukan institusional agar format hanging indent tetap sama.
    bp = deepcopy(next(p for p in bib.findall('w:p',NS) if ks.text(p).startswith('Joint Task Force')))
    replace(bp,ks.text(bp),rendered['bibliography'][GUIDE_ID])
    before = next(p for p in bib.findall('w:p',NS) if ks.text(p).startswith('Fedianto,'))
    bib.insert(bib.index(before),bp)
    # Judul karya di daftar referensi harus miring (salin properti dari judul sumber).
    kb.italicize(bp, GUIDE['title'])
    norm=lambda s:' '.join(s.replace('’',"'").replace(' edn. ',' ed. ').split())
    actual={norm(ks.text(p)).replace('[online] ','') if ks.text(p).startswith('Moh, P.') else norm(ks.text(p)) for p in bib.findall('w:p',NS) if ks.text(p).strip()}
    expected={norm(v).replace('[online] ','') if v.startswith('Moh, P.') else norm(v) for v in rendered['bibliography'].values()}
    expected={s.replace('Fitriati. Jakarta','Fitriati. 2008. Jakarta') for s in expected}
    assert actual==expected,sorted(actual^expected)
    ex=E.fromstring(data['word/webextensions/webextension1.xml'])
    props={e.get('name'):e for e in ex.iter() if e.get('name')}
    ordered=[dict(ks.decode(tag),citationTag=tag.get(qn('val'))) for tag in tags]
    props['MENDELEY_CITATIONS'].set('value',json.dumps(ordered,ensure_ascii=False,separators=(',',':')))
    data['word/document.xml']=E.tostring(root,xml_declaration=True,encoding='UTF-8',standalone=True)
    data['word/webextensions/webextension1.xml']=E.tostring(ex,xml_declaration=True,encoding='UTF-8',standalone=True)
    diff=[{'paragraph':i,'before':a,'after':ks.text(p)} for i,(a,p) in enumerate(zip(old,ps)) if a!=ks.text(p)]
    return infos,data,diff,rendered

def patch_md(path):
    txt=path.read_text(encoding='utf-8'); original=txt
    for old,new in COMMON:
        if old==new: continue
        if old in txt:
            assert txt.count(old)==1,(path.name,old)
            txt=txt.replace(old,new)
    if path.name=='Draf Bab 2.md':
        txt=txt.replace(' Kim, et al. (2020) mencatat bahwa masalah pemisahan tugas sering menjadi penyebab kelemahan pengendalian internal, dan pemisahan tugas mencegah kecurangan dengan mempersempit peluang kolusi.','')
        txt=txt.replace('; Agile-Kanban;', '; *Agile-Kanban*;').replace('; Agile;', '; *Agile*;')
        txt=txt.replace('Admin proyek (p.458) | - | - |', 'Admin proyek (p.458) | - | Jejak audit: -. Penghapusan data penjadwalan disertai konfirmasi (pp.458–459); pemulihan: - |')
        txt=txt.replace('*Incremental*; sistem baru | - | - | - | *Black box, equivalence partitioning* |', '*Incremental*; sistem baru | Autentikasi JWT; pembatasan rinci per peran: - (p.64) | - | - | *Black box*, *equivalence partitioning*; uji terima 88,75% (pp.65–66) |')
        txt=txt.replace('Penghapusan: Admin menghapus data langsung (p.304)', 'Penghapusan: Admin menghapus data barang (p.304); pemulihan: -')
        txt=txt.replace('Kim, et al. (2020, p.167) mencatat dua bentuk pemisahan tugas yang dikenal dalam literatur kendali akses berbasis peran:', 'Literatur kendali akses berbasis peran membedakan dua bentuk pemisahan tugas (Botha dan Eloff, 2001 disitasi dalam Kim, et al., 2020, p.167):')
        txt=txt.replace('(Pressman, 2010, p.497). Teknik ini', '(Beizer, 1995 disitasi dalam Pressman, 2010, p.497). Teknik ini')
        txt=txt.replace('sesuai syarat B.1.1.4 poin 6 dan 8.', 'sesuai syarat B.1.1.4 poin 6 dan 8 dalam Panduan Skripsi Filkom UB versi 3.0 (Fakultas Ilmu Komputer Universitas Brawijaya, 2018).')
        txt=txt.replace('Putri, Afriansyah dan Prayesy (2025)', 'Putri, Afriansyah dan Prayesy (2026)')
    if path.name=='Draf Bab 3.md':
        oldwater='Integrasi dan pengujian dilakukan setelah seluruh implementasi, sedangkan rencana ini membutuhkan integrasi dan regresi bertahap pada sistem yang berjalan (S4) serta evaluasi produk inti sebelum fitur yang bergantung padanya dibangun (S5); iterasi yang diminta Panduan (S6) tidak tersedia'
        txt=txt.replace(oldwater, 'Alur linear kurang sesuai dengan rencana penyerahan, integrasi, dan regresi per inkremen (S4), serta evaluasi produk inti sebelum fitur berikutnya dibangun (S5). Iterasi dapat diakomodasi secara tidak langsung (p.40); S6 bukan dasar untuk meniadakan model ini')
        txt=txt.replace('Urutan linear *waterfall* menempatkan integrasi dan pengujian setelah seluruh implementasi sehingga kurang sesuai dengan kebutuhan regresi bertahap pada sistem yang berjalan.', '*Waterfall* dapat mengakomodasi iterasi secara tidak langsung (Pressman, 2010, p.40), tetapi rencana penelitian ini membutuhkan penyerahan, integrasi, dan regresi per inkremen pada sistem yang berjalan.')
    assert txt!=original,path.name
    return txt

if __name__=='__main__':
    OUT.mkdir(parents=True,exist_ok=True)
    paths=[BASE/(s+'.docx') for s in ks.STEMS]
    prepared=[(p,*patch_docx(p)) for p in paths]
    md=[(BASE/f'Draf Bab {i}.md') for i in range(1,4)]
    mds=[(p,patch_md(p)) for p in md]
    bpaths=[ROOT/'Referensi/referensi-v2.bib',ROOT/'Referensi/CSL Filkom/referensi-v2-pedoman-filkom.bib']
    bibs=[]
    for p in bpaths:
        t=p.read_text(encoding='utf-8')
        start=t.index('@article{putri2025,'); end=t.index('\n}',start)+2
        block=t[start:end];assert '2025' in block
        block=re.sub(r'(year\s*=\s*\{)2025',r'\g<1>2026',block)
        block=re.sub(r'(note\s*=\s*\{)[^\n]*',r'\g<1>Tahun mengikuti tanggal Published dan format sitasi penerbit 2026; nomor terbitan tetap 15(2), 2025}',block)
        t=t[:start]+block+t[end:]
        assert 'filkom2018' not in t
        t+='\n\n@report{filkom2018,\n  author = {{Fakultas Ilmu Komputer Universitas Brawijaya}},\n  title = {Panduan Skripsi: Versi 3.0},\n  year = {2018},\n  institution = {Fakultas Ilmu Komputer Universitas Brawijaya},\n  address = {Malang}\n}\n'
        bibs.append((p,t))
    backup=OUT/'Sebelum revisi';backup.mkdir(exist_ok=True)
    manifest={}
    for p in paths+md+bpaths:
        dest=backup/(p.name if p not in bpaths else p.parent.name+'-'+p.name)
        assert not dest.exists(),dest
        shutil.copy2(p,dest);manifest[str(p)]={'sha256_before':hashlib.sha256(p.read_bytes()).hexdigest()}
    for p,infos,data,diff,rendered in prepared:
        temp=OUT/(p.stem+'.docx')
        with ZipFile(temp,'w',ZIP_DEFLATED) as z:
            for info in infos:z.writestr(info,data[info.filename])
        with ZipFile(temp) as z:assert z.testzip() is None
        shutil.copy2(temp,p)
        (OUT/(p.stem+'-perubahan.json')).write_text(json.dumps(diff,ensure_ascii=False,indent=2),encoding='utf-8')
        print(p.name, 'paragraf berubah',len(diff),'sitasi',len(rendered['citations']),'referensi',len(rendered['bibliography']))
    for p,t in mds+bibs:p.write_text(t,encoding='utf-8')
    for p in paths+md+bpaths:manifest[str(p)]['sha256_after']=hashlib.sha256(p.read_bytes()).hexdigest()
    (OUT/'manifest-revisi.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
    (OUT/'Panduan Filkom 2018.ris').write_text('TY  - RPRT\nAU  - Fakultas Ilmu Komputer Universitas Brawijaya\nTI  - Panduan Skripsi: Versi 3.0\nPY  - 2018\nPB  - Fakultas Ilmu Komputer Universitas Brawijaya\nCY  - Malang\nER  - \n',encoding='utf-8')
    print('Draf Bab 1–3 dan dua berkas BibTeX diselaraskan; cadangan tersimpan di',backup)
