"""Perapian sebelum cetak (13 Okt 2026); sitasi Mendeley tidak disentuh kecuali data Ayu dan Moh.

1. Gambar 3.1 diganti hasil render ulang (font 14) dan diperbesar.
2. Kode pertanyaan Lampiran A diganti A1.1, A2.1, ... agar tidak bentrok dengan F1-F5 dan Lampiran B.
3. Rujukan "Bab 4" pada 1.1 diarahkan ke Lampiran B.
4. Hubungan PT PodoRukun (induk) dan Perusahaan A, B, C (anak perusahaan).
5. Perapian kecil: rujukan subbab, sumber Panduan, huruf kapital, tanda pisah, DOI/URL.
"""
import base64
import html
import json
import re
import shutil
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from lxml import etree

BASE = Path(__file__).parent
SRC = BASE / 'Proposal Skripsi v2 - sitasi Mendeley.docx'
BACKUP = BASE / 'Proposal Skripsi v2 - sitasi Mendeley - sebelum rapikan cetak 20261013.docx'
PNG = BASE / 'Gambar' / 'Gambar 3.1 Alur penelitian.png'
W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
NS = {'w': W, 'wp': 'http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing',
      'a': 'http://schemas.openxmlformats.org/drawingml/2006/main'}
PREFIX = 'MENDELEY_CITATION_v3_'
EMU_PT = 12700
FIG_HEIGHT_PT = 600

AYU_ID = '364fcb74-249c-3987-a9a9-9d03e2caa199'
MOH_ID = '7a584cc6-9b6e-3264-9a0d-d9ec3ba59c40'
AYU_DOI = '10.24114/cess.v9i2.61621'
MOH_URL = 'https://www.usenix.org/conference/soups2024/presentation/moh'
ACCESSED = {'date-parts': [[2026, 10, 13]]}

EN = '–'
# (penanda paragraf, teks lama, teks baru); penanda memastikan paragraf yang tepat
REPLACEMENTS = [
    ('PodoRukun Track adalah',
     'yang dipakai tiga perusahaan pengembang perumahan.',
     'yang dipakai tiga anak perusahaan PT PodoRukun yang bertindak langsung sebagai pengembang perumahan.'),
    ('Kedua (M2)', 'Rincian ketiga temuan disajikan pada Bab 4.',
     'Ringkasan ketiga temuan beserta cara memperolehnya disajikan pada Lampiran B.'),
    ('Kelompok B menyediakan', '(2.3)', '(subbab 2.3)'),
    ('Berbeda dengan membangun', 'dipakai pada 3.7', 'dipakai pada subbab 3.7'),
    ('Kendali akses berbasis peran', 'matriks hak akses pada 4.4.', 'matriks hak akses pada Bab 4.'),
    ('Survei terhadap perusahaan', 'pada 3.3.', 'pada subbab 3.3.'),
    ('Karena hasil pengembangan', 'di produksi (3.2)', 'di produksi (subbab 3.2)'),
    ('Karena hasil pengembangan', 'diikuti evaluasi (2.6)', 'diikuti evaluasi (subbab 2.6)'),
    ('Karena hasil pengembangan', 'disajikan pada 3.2.', 'disajikan pada subbab 3.2.'),
    ('Implementasi memakai teknologi', '(1.5)', '(subbab 1.5)'),
    ('Pengujian dibagi menjadi', 'sesuai syarat B.1.1.4 poin 6 dan 8.',
     'sesuai syarat B.1.1.4 poin 6 dan 8 dalam Panduan Skripsi Filkom UB versi 3.0.'),
    ('Subjek penelitian adalah',
     'Subjek penelitian adalah tiga perusahaan pengembang perumahan pengguna PodoRukun Track, '
     'yang dalam naskah disamarkan menjadi Perusahaan A, B, dan C. Perusahaan utama mewakili '
     'ketiganya, karena pengawasnya mengawasi ketiga perusahaan dan memantau catatan audit. '
     'Penelitian melibatkan perusahaan utama dalam tiga kunjungan.',
     'Subjek penelitian adalah PT PodoRukun beserta tiga anak perusahaannya yang bertindak '
     'langsung sebagai pengembang perumahan dan memakai PodoRukun Track. Dalam naskah, ketiga '
     'anak perusahaan disamarkan menjadi Perusahaan A, B, dan C. PT PodoRukun sebagai perusahaan '
     'induk mewakili ketiganya, karena pengawasnya mengawasi ketiga anak perusahaan dan memantau '
     'catatan audit. Penelitian melibatkan PT PodoRukun dalam tiga kunjungan.'),
    ('Sesi konfirmasi dan validasi', 'Pengawas pada perusahaan utama', 'Pengawas pada PT PodoRukun'),
    ('Penelitian dilakukan dengan izin', 'Nama perusahaan disamarkan.', 'Nama ketiga anak perusahaan disamarkan.'),
    ('Lembar ini dipakai', 'kunjungan pertama ke perusahaan utama.', 'kunjungan pertama ke PT PodoRukun.'),
    ('Peneliti membawa draf', 'setelah bagian A-D', f'setelah bagian A.1{EN}A.4'),
    # Tabel 2.1: huruf kecil setelah titik dua
    ('Staf konstruksi memverifikasi', 'Ajuan sendiri: Pelapor', 'Ajuan sendiri: pelapor'),
    ('Penyetuju memeriksa', 'Ajuan sendiri: Pengaju', 'Ajuan sendiri: pengaju'),
    ('Pengguna selain pengaju menyetujui', 'Ajuan sendiri: Ya, sistem', 'Ajuan sendiri: ya, sistem'),
    ('Tabel riwayat persetujuan', 'Penghapusan: Admin', 'Penghapusan: admin'),
    ('Entitas dan operasi yang ditetapkan', 'Penghapusan: Hapus', 'Penghapusan: hapus'),
    # tanda pisah rentang
    ('Studi pustaka, studi data', 'Bab 1-3', f'Bab 1{EN}3'),
    ('28 Oktober', '28 Oktober - 3 November', f'28 Oktober{EN}3 November'),
    ('Kunjungan ketiga (sekitar', '19-20 November', f'19{EN}20 November'),
    ('Kunjungan ketiga (sekitar', '30-45 menit', f'30{EN}45 menit'),
    # daftar referensi
    ('Ayu, K.G.', 'pp.710–721.', f'pp.710–721. https://doi.org/{AYU_DOI}.'),
    ('Moh, P.', 'pp.219–237.',
     f'[online] pp.219–237. Tersedia di: <{MOH_URL}> [Diakses 13 Oktober 2026].'),
]
DATE_CELL = re.compile(r'^(\d+)-(\d+) (Oktober|November) 2026$')
CODE = re.compile(r'^([A-F])(\d)$')


def is_citation(node):
    for anc in node.iterancestors(f'{{{W}}}sdt'):
        tag = anc.find('w:sdtPr/w:tag', NS)
        if tag is not None and tag.get(f'{{{W}}}val', '').startswith(PREFIX):
            return True
    return False


def ptext(p):
    return ''.join(p.xpath('.//w:t/text()', namespaces=NS))


def replace_in(p, old, new):
    nodes = [t for t in p.xpath('.//w:t', namespaces=NS) if not is_citation(t)]
    full, spans = '', []
    for t in nodes:
        spans.append((len(full), t))
        full += t.text or ''
    i = full.find(old)
    assert i >= 0 and full.count(old) == 1, (old, full[:120])
    j = i + len(old)
    hit = [(s, t) for s, t in spans if s < j and s + len(t.text or '') > i]
    s0, t0 = hit[0]
    sl, tl = hit[-1]
    tail = (tl.text or '')[j - sl:]
    t0.text = (t0.text or '')[:i - s0] + new + (tail if tl is t0 else '')
    for _, t in hit[1:]:
        t.text = ''
    if len(hit) > 1:
        hit[-1][1].text = tail
    for t in (x for _, x in hit):
        t.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
    return len(hit)


def patch_item(item):
    if item.get('id') == AYU_ID:
        item['DOI'] = AYU_DOI
    elif item.get('id') == MOH_ID:
        item['URL'] = MOH_URL
        item['accessed'] = ACCESSED


def patch_citations(doc):
    n = 0
    for tag in doc.xpath('//w:sdt/w:sdtPr/w:tag', namespaces=NS):
        val = tag.get(f'{{{W}}}val', '')
        if not val.startswith(PREFIX):
            continue
        data = json.loads(base64.b64decode(val[len(PREFIX):]))
        ids = [c['itemData'].get('id') for c in data['citationItems']]
        if AYU_ID in ids or MOH_ID in ids:
            for c in data['citationItems']:
                patch_item(c['itemData'])
            raw = json.dumps(data, ensure_ascii=False, separators=(',', ':'))
            tag.set(f'{{{W}}}val', PREFIX + base64.b64encode(raw.encode('utf8')).decode())
            n += 1
    return n


def patch_webextension(xml):
    """Data sitasi di properti add-in disimpan sebagai JSON yang di-escape HTML."""
    root = etree.fromstring(xml)
    n = 0
    for prop in root.iter('{*}property'):
        v = prop.get('value', '')
        if AYU_ID not in v and MOH_ID not in v:
            continue
        data = json.loads(v)

        def walk(o):
            nonlocal n
            if isinstance(o, dict):
                if o.get('id') in (AYU_ID, MOH_ID) and 'title' in o:
                    patch_item(o)
                    n += 1
                for x in o.values():
                    walk(x)
            elif isinstance(o, list):
                for x in o:
                    walk(x)
        walk(data)
        prop.set('value', json.dumps(data, ensure_ascii=False, separators=(',', ':')))
    return etree.tostring(root, xml_declaration=True, encoding='UTF-8', standalone=True), n


def lampiran_a_tables(body):
    """Tabel antara judul Lampiran A dan Lampiran B."""
    inside, tables = False, []
    for el in body:
        if el.tag == f'{{{W}}}p':
            t = ptext(el)
            if t == 'LEMBAR KONFIRMASI PROSES BISNIS DAN KEBUTUHAN':
                inside = True
            elif t == 'RINGKASAN TEMUAN AWAL BASIS DATA DAN KODE':
                inside = False
        elif el.tag == f'{{{W}}}tbl' and inside:
            tables.append(el)
    return tables


def renumber_lampiran_a(body):
    tables = lampiran_a_tables(body)
    assert len(tables) >= 6, len(tables)
    section = {'A': 1, 'B': 2, 'C': 3, 'D': 4, 'E': 5, 'F': 6}
    # A.6: tinjauan daring (F4) dipindah ke baris pertama agar urut waktu
    for tbl in tables:
        rows = tbl.findall('w:tr', NS)
        first = [ptext(r.find('w:tc', NS)) for r in rows]
        if 'F4' in first:
            f4 = rows[first.index('F4')]
            rows[first.index('F1')].addprevious(f4)
    count = 0
    for tbl in tables:
        n = 0
        for r in tbl.findall('w:tr', NS):
            tc = r.find('w:tc', NS)
            m = CODE.match(ptext(tc))
            if not m:
                continue
            n += 1
            ts = tc.xpath('.//w:t', namespaces=NS)
            ts[0].text = f'A{section[m.group(1)]}.{n}'
            for t in ts[1:]:
                t.text = ''
            count += 1
    return count


def patch_figure(doc, rels):
    from PIL import Image
    w, h = Image.open(PNG).size
    cy = FIG_HEIGHT_PT * EMU_PT
    cx = round(cy * w / h)
    rid = re.search(r'Id="(rId\d+)"[^>]*Target="media/image2.png"', rels).group(1)
    blip = doc.xpath(f'//a:blip[@r:embed="{rid}"]',
                     namespaces={**NS, 'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'})
    assert len(blip) == 1
    drawing = next(blip[0].iterancestors(f'{{{W}}}drawing'))
    for e in drawing.xpath('.//wp:extent | .//a:xfrm/a:ext', namespaces=NS):
        e.set('cx', str(cx))
        e.set('cy', str(cy))
    return cx / EMU_PT, cy / EMU_PT


def main():
    assert not BACKUP.exists(), BACKUP
    shutil.copy2(SRC, BACKUP)
    with ZipFile(SRC) as z:
        infos = z.infolist()
        data = {i.filename: z.read(i.filename) for i in infos}
    doc = etree.fromstring(data['word/document.xml'])
    body = doc.find('w:body', NS)
    paras = list(doc.iter(f'{{{W}}}p'))

    for marker, old, new in REPLACEMENTS:
        cand = [p for p in paras if ptext(p).startswith(marker) or (marker in ptext(p) and old in ptext(p))]
        cand = [p for p in cand if old in ptext(p)]
        assert len(cand) == 1, (marker, old, len(cand))
        k = replace_in(cand[0], old, new)
        if k > 1:
            print('  lintas run:', old[:50], k)

    dates = 0
    for p in paras:
        m = DATE_CELL.match(ptext(p))
        if m:
            replace_in(p, f'{m.group(1)}-{m.group(2)}', f'{m.group(1)}{EN}{m.group(2)}')
            dates += 1
    codes = renumber_lampiran_a(body)
    cites = patch_citations(doc)
    fig = patch_figure(doc, data['word/_rels/document.xml.rels'].decode())
    web, webn = patch_webextension(data['word/webextensions/webextension1.xml'])

    data['word/document.xml'] = etree.tostring(doc, xml_declaration=True, encoding='UTF-8', standalone=True)
    data['word/webextensions/webextension1.xml'] = web
    data['word/media/image2.png'] = PNG.read_bytes()
    tmp = SRC.with_suffix('.tmp')
    with ZipFile(tmp, 'w', ZIP_DEFLATED) as z:
        for i in infos:
            z.writestr(i, data[i.filename])
    tmp.replace(SRC)
    print(f'ganti teks {len(REPLACEMENTS)}, tanggal {dates}, kode lampiran {codes}, '
          f'sitasi {cites}, data add-in {webn}, gambar {fig[0]:.0f}x{fig[1]:.0f} pt')


if __name__ == '__main__':
    main()
