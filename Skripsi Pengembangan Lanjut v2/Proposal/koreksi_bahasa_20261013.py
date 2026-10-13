"""Koreksi bahasa hasil pemeriksaan skill bahasa-indonesia-skripsi (13 Okt 2026).

Temuan 1-19 dan perbaikan cetak miring "prototyping", ditambah DOI Putri dan
Wanita (terdaftar di Crossref) sehingga keduanya tidak lagi memerlukan
tanggal akses. Kontrol sitasi Mendeley dipertahankan; daftar referensi
dicocokkan dengan keluaran gaya CSL Filkom.
"""
import copy
import shutil
import sys
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from lxml import etree

sys.path.insert(0, str(Path(__file__).parent))
import koreksi_sitasi_20261013 as ks  # noqa: E402  (helper teks, render, dan registri sitasi)

BASE = Path(__file__).parent
BACKUP = ' - sebelum koreksi bahasa 20261013.docx'
W, NS, PREFIX, XML_SPACE = ks.W, ks.NS, ks.PREFIX, ks.XML_SPACE
PUTRI = '5fc067dc-ed31-305e-9554-b37ac0ee0574'
WANITA = '3f657521-6a63-329c-86f0-24d3bd6947b7'
DOI = {PUTRI: '10.36342/ztavmp10', WANITA: '10.36080/bit.v20i1.2320'}

TEXT = [
    # 1. koma sebelum anak kalimat yang mengikuti induk kalimat
    ('Menurut keterangan awal', 'kehilangan data, sehingga M3', 'kehilangan data sehingga M3'),
    ('Pemeriksaan progres tetap dilakukan manusia', 'dilakukan manusia, karena otomasi', 'dilakukan manusia karena otomasi'),
    ('Pemisahan tugas membagi kewenangan',
     'lebih dari satu orang, sehingga tidak ada satu orang pun yang dapat menyelesaikan proses yang rawan sendirian.',
     'lebih dari satu orang sehingga tidak ada satu orang pun yang dapat menyelesaikan sendiri proses yang rawan kecurangan.'),
    ('Jejak audit adalah catatan kronologis', 'Untuk F5, penelitian ini mencatat', 'Untuk F5, sistem mencatat'),
    ('Jejak audit adalah catatan kronologis', 'melalui aplikasi, sehingga data', 'melalui aplikasi sehingga data'),
    ('Setiap inkremen menjalankan urutan', 'dan penyerahan, sehingga fungsi', 'dan penyerahan sehingga fungsi'),
    ('Pembagian lane per bidang', 'tugas apa, sehingga masalah', 'tugas apa sehingga masalah'),
    ('Penelitian ini memakai skenario per peran', 'skenario per peran, karena yang diuji', 'skenario per peran karena yang diuji'),
    ('mewakili ketiganya', 'mewakili ketiganya, karena pengawasnya', 'mewakili ketiganya karena pengawasnya'),
    ('Model dipilih dengan membandingkan', 'keadaan kasus, karena dalam praktik', 'keadaan kasus karena dalam praktik'),
    ('adalah pembanding terdekat', 'terdekat, karena kebutuhan', 'terdekat karena kebutuhan'),
    ('adalah pembanding terdekat', 'berikutnya dimulai, sehingga bila', 'berikutnya dimulai sehingga bila'),
    ('adalah pembanding terdekat', 'seluruh implementasi, sehingga kurang', 'seluruh implementasi sehingga kurang'),
    ('adalah pembanding terdekat', 'inkremen berikutnya, sehingga evaluasinya', 'inkremen berikutnya sehingga evaluasinya'),
    ('Cakupan regresi meliputi', 'aplikasi pembeli, karena aplikasi tersebut', 'aplikasi pembeli karena aplikasi tersebut'),
    ('Kasus uji dijalankan otomatis dengan Vitest', 'dengan Vitest, sehingga status', 'dengan Vitest sehingga status'),
    ('Kasus uji dijalankan otomatis dengan Vitest', 'oleh pelari uji, bukan', 'oleh pelari uji (test runner), bukan'),
    ('U2 mengukur persetujuan', 'isi progres, sehingga hal ini', 'isi progres sehingga hal ini'),
    ('Bagian ini diisi setelah bagian', 'A.1–A.4, agar jawaban', 'A.1–A.4 agar jawaban'),
    # 2. masing-masing + nomina
    ('langkah pengoperasiannya boleh berbeda', 'kemampuan masing-masing sistem', 'kemampuan setiap sistem'),
    ('berapa orang yang memakai akun admin', 'Di masing-masing perusahaan', 'Di setiap perusahaan'),
    # 3-6. singkatan, istilah, Tabel 2.1 dan 3.1
    ('RBAC (Spatie)', 'RBAC (Spatie) dan pembatasan', 'Kendali akses berbasis peran (RBAC) dengan Spatie dan pembatasan'),
    ('Monitoring pembangunan unit rumah', 'Monitoring pembangunan unit rumah; RAD;',
     'Pemantauan pembangunan unit rumah; Rapid Application Development (RAD);'),
    ('Monitoring pembangunan perumahan;', 'Monitoring pembangunan perumahan;', 'Pemantauan pembangunan perumahan;'),
    ('Monitoring progres pembangunan perumahan;', 'Monitoring progres', 'Pemantauan progres'),
    ('Rancangan sistem pembangunan rumah; SDLC', '; SDLC;', '; siklus hidup pengembangan sistem (SDLC);'),
    ('UAT 80% dan validasi pakar', 'UAT 80%', 'Uji terima 80%'),
    ('UAT kuesioner, 16 responden', 'UAT kuesioner', 'Uji terima dengan kuesioner'),
    ('20 skenario; UAT 89,06%', 'UAT 89,06%', 'uji terima 89,06%'),
    ('(EP, BVA, keadaan hingga)', '(EP, BVA, keadaan hingga)',
     '(equivalence partitioning, boundary value analysis, pemodelan keadaan hingga)'),
    ('tim khusus (tim SWAT)', '(tim SWAT)', '(tim SWAT, skilled with advanced tools)'),
    ('/XP', '/XP', '/Extreme Programming (XP)'),
    # 9-18. kalimat efektif dan gaya
    ('Kelompok B menyediakan pola',
     'Satu-satunya penelitian yang mengubah sistem yang sudah berjalan adalah Mary dan Febriyani ',
     'Di antara penelitian yang ditelaah, satu-satunya yang mengubah sistem yang sudah berjalan adalah '
     'penelitian Mary dan Febriyani '),
    ('Kelompok B menyediakan pola', 'Log aktivitas Dewi dan Asmunin ', 'Log aktivitas pada penelitian Dewi dan Asmunin '),
    ('Pada kelompok A,', 'memeriksa progres sebelum progres sampai', 'memeriksa progres sebelum sampai'),
    ('Ketiga (M3)', 'setelah pembayaran diinput, yang mengindikasikan koreksi salah input.',
     'setelah pembayaran diinput; pola ini mengindikasikan koreksi salah input.'),
    ('Pertama (M1)', 'menelusuri tindakan ke orangnya.', 'menelusuri tindakan ke pelakunya.'),
    ('Penelitian terdahulu tentang sistem pemantauan', 'pelaporan manual atau melalui aplikasi pesan',
     'pelaporan manual atau pelaporan melalui aplikasi pesan'),
    ('S2: pengguna hanya dapat ditemui', 'dan akhir pengembangan', 'dan pada akhir pengembangan'),
    ('Sesi konfirmasi dan validasi', 'Rancangan usulan divalidasi kemudian melalui',
     'Rancangan usulan kemudian divalidasi melalui'),
]
# (penanda paragraf, teks yang dicetak miring); teks harus berada utuh di satu run
ITALIC = [
    ('Pemantauan pembangunan unit rumah', 'Rapid Application Development'),
    ('pemodelan keadaan hingga), regresi', 'Black box'),
    ('pemodelan keadaan hingga), regresi', 'equivalence partitioning'),
    ('pemodelan keadaan hingga), regresi', 'boundary value analysis'),
    ('Sistem informasi pengembang perumahan; Incremental', 'Incremental'),
    ('skilled with advanced tools', 'skilled with advanced tools'),
    ('/Extreme Programming (XP)', 'Extreme Programming'),
    ('oleh pelari uji (test runner)', 'test runner'),
    ('memakai model prototyping agar', 'prototyping'),
]
BIB = [
    ('Putri, D.L.A.',
     ', [online] 15(2), pp.1–15. Tersedia di: <https://jurnal.unai.edu/teika/article/view/4426> [Diakses 12 Oktober 2026].',
     ', 15(2), pp.1–15. https://doi.org/10.36342/ztavmp10.'),
    ('Wanita, F.',
     ', [online] 20(1), pp.17–23. Tersedia di: <https://journal.budiluhur.ac.id/index.php/bit/article/download/2320/1357> '
     '[Diakses 12 Oktober 2026].',
     ', 20(1), pp.17–23. https://doi.org/10.36080/bit.v20i1.2320.'),
]


def italicize(p, word):
    runs = [r for r in p.iter(f'{{{W}}}r') if ks.citation_sdt(r) is None
            and word in ''.join(r.xpath('./w:t/text()', namespaces=NS))]
    assert len(runs) == 1, (word, len(runs))
    run = runs[0]
    ts = run.findall('w:t', NS)
    assert len(ts) == 1, word
    text = ts[0].text
    i = text.index(word)
    parts = [(text[:i], False), (word, True), (text[i + len(word):], False)]
    new = []
    for value, italic in parts:
        if not value:
            continue
        r = copy.deepcopy(run)
        t = r.find('w:t', NS)
        t.text = value
        t.set(XML_SPACE, 'preserve')
        if italic:
            rpr = r.find('w:rPr', NS)
            if rpr is None:
                rpr = etree.SubElement(r, f'{{{W}}}rPr')
                r.insert(0, rpr)
            if rpr.find('w:i', NS) is None:
                order = ['rStyle', 'rFonts', 'b', 'bCs']
                pos = sum(1 for c in rpr if etree.QName(c).localname in order)
                rpr.insert(pos, etree.Element(f'{{{W}}}i'))
                rpr.insert(pos + 1, etree.Element(f'{{{W}}}iCs'))
        new.append(r)
    parent = run.getparent()
    at = parent.index(run)
    parent.remove(run)
    for k, r in enumerate(new):
        parent.insert(at + k, r)


def patch_item_data(d):
    if d['id'] in DOI:
        d['DOI'] = DOI[d['id']]
        d.pop('URL', None)
        d.pop('accessed', None)


def patch(path):
    with ZipFile(path) as z:
        infos = z.infolist()
        data = {i.filename: z.read(i.filename) for i in infos}
    doc = etree.fromstring(data['word/document.xml'])
    paras = list(doc.iter(f'{{{W}}}p'))
    before = [ks.text(p) for p in paras]

    sdts, clusters = [], []
    for tag in doc.xpath('//w:sdt/w:sdtPr/w:tag', namespaces=NS):
        if not tag.get(f'{{{W}}}val', '').startswith(PREFIX):
            continue
        d = ks.decode(tag)
        for item in d['citationItems']:
            patch_item_data(item['itemData'])
        ks.encode(tag, d)
        sdts.append(tag)
        clusters.append(d['citationItems'])
    result = ks.render(clusters, path.parent)
    for tag, new in zip(sdts, result['citations']):
        shown = ks.text(tag.getparent().getparent())
        assert shown == new, (shown, new)  # teks sitasi tidak berubah

    for marker, old, new in TEXT:
        ks.replace_in(ks.para(paras, marker, old), old, new)
    for marker, word in ITALIC:
        cand = [p for p in paras if marker in ks.text(p)]
        assert len(cand) == 1, (marker, len(cand))
        italicize(cand[0], word)

    bib_sdt = doc.xpath('//w:sdt[w:sdtPr/w:tag[@w:val="MENDELEY_BIBLIOGRAPHY"]]', namespaces=NS)[0]
    entries = [p for p in bib_sdt.iter(f'{{{W}}}p') if ks.text(p).strip()]
    for start, old, new in BIB:
        cand = [p for p in entries if ks.text(p).startswith(start)]
        assert len(cand) == 1, start
        ts = [t for t in cand[0].xpath('.//w:t', namespaces=NS) if old in (t.text or '')]
        assert len(ts) == 1, (start, old)
        ts[0].text = ts[0].text.replace(old, new)

    norm = lambda s: ' '.join(s.replace('’', "'").replace(' edn. ', ' ed. ').split())
    online = lambda s: s.replace('[online] ', '') if s.startswith('Moh, P.') else s
    expected = {k: online(norm(v)) for k, v in result['bibliography'].items()}
    expected[ks.MCLEOD] = expected[ks.MCLEOD].replace('Fitriati. Jakarta', 'Fitriati. 2008. Jakarta')
    actual = {online(norm(ks.text(p))) for p in entries}
    assert actual == set(expected.values()), sorted(actual ^ set(expected.values()))

    ordered = [dict(ks.decode(tag), citationTag=tag.get(f'{{{W}}}val')) for tag in sdts]
    ext = etree.fromstring(data['word/webextensions/webextension1.xml'])
    props = {e.get('name'): e for e in ext.iter() if e.get('name')}
    import json
    props['MENDELEY_CITATIONS'].set('value', json.dumps(ordered, ensure_ascii=False, separators=(',', ':')))

    after = [ks.text(p) for p in paras]
    changed = sum(a != b for a, b in zip(before, after))
    data['word/document.xml'] = etree.tostring(doc, xml_declaration=True, encoding='UTF-8', standalone=True)
    data['word/webextensions/webextension1.xml'] = etree.tostring(
        ext, xml_declaration=True, encoding='UTF-8', standalone=True)
    backup = path.with_name(path.stem + BACKUP)
    assert not backup.exists(), backup
    shutil.copy2(path, backup)
    tmp = path.with_suffix('.tmp')
    with ZipFile(tmp, 'w', ZIP_DEFLATED) as z:
        for i in infos:
            z.writestr(i, data[i.filename])
    with ZipFile(tmp) as z:
        assert z.testzip() is None
    tmp.replace(path)
    print(f'{path.name}: teks {len(TEXT)}, miring {len(ITALIC)}, DOI 2, paragraf berubah {changed}')


if __name__ == '__main__':
    for stem in ks.STEMS:
        patch(BASE / (stem + '.docx'))
