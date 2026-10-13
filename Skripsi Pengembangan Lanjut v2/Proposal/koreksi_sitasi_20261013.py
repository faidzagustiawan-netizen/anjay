"""Koreksi hasil pemeriksaan sitasi terhadap sumber (13 Okt 2026).

Kontrol sitasi Mendeley dipertahankan. Teks setiap sitasi diambil dari keluaran
citeproc-js dengan gaya Filkom (Referensi/CSL Filkom), sehingga sama dengan
hasil Mendeley Cite setelah gaya di csl.mendeley.com diperbarui.

1. Isi yang tidak didukung sumber: Moh (1.1 dan 2.4), Yuricha (2.4), Ginting
   (2.1 dan Tabel 2.1), Kim (1.1 dan 2.3), Kuhrmann (2.6 dan 3.3), Aprilisa (3.3).
2. Sitasi sekunder: Pressman p.763 (Osborne dan Chikofsky, 1990) dan p.45
   (Boehm, 2001), sama dengan perlakuan Lehman.
3. Lokator: Yuricha p.342, Pressman p.74 -> p.76, Dumas p.159 -> pp.165-172,
   p.22 -> p.21.
4. McLeod dan Schell: tahun karya asli 2007 dan penerjemah (Panduan Filkom
   3.6.6.3 butir 6, buku terjemahan).
5. Suharso dan Rahman: DOI tidak terdaftar (doi.org 404), diganti URL artikel.
6. Koma sebelum "et al." pada sitasi dalam kurung (contoh Panduan Filkom).
"""
import base64
import copy
import json
import shutil
import subprocess
import sys
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from lxml import etree

BASE = Path(__file__).parent
CSL_DIR = BASE.parent / 'Referensi' / 'CSL Filkom'
STEMS = ['Proposal Skripsi v2 - sitasi Mendeley',
         'Proposal Skripsi v2 - sitasi Mendeley - pedoman Filkom']
BACKUP = ' - sebelum koreksi sitasi 20261013.docx'
W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
NS = {'w': W}
PREFIX = 'MENDELEY_CITATION_v3_'
XML_SPACE = '{http://www.w3.org/XML/1998/namespace}space'

PRESSMAN = '9642c285-802a-3259-8591-23c10f7f4235'
YURICHA = '90b47f18-a7a8-35a0-b8fa-3722e8e4c2fe'
MCLEOD = '87ec4ae4-5b63-3719-8e5b-dbf2dbb674ca'
SUHARSO = '33d507c0-1ba6-34ca-b434-02aed8347d57'
SUHARSO_URL = 'https://e-journal.upr.ac.id/index.php/JTI/article/view/25283'

# (penanda paragraf, teks lama, teks baru); hanya teks di luar kontrol sitasi
TEXT = [
    ('Sebuah sistem informasi yang datanya',
     'dan kelemahannya sering menjadi penyebab gagalnya pengendalian internal',
     'dan masalahnya sering menjadi salah satu penyebab lemahnya pengendalian internal'),
    ('Penelusuran kode sistem',
     ' menemukan bahwa berbagi akun di tempat kerja lazim terjadi pada sistem yang dibangun '
     'dengan anggapan satu pengguna satu akun.',
     ' mencatat bahwa banyak sistem dibangun dengan anggapan satu akun dipakai satu pengguna, '
     'padahal berbagi akun lazim terjadi.'),
    ('Pada kelompok A,',
     'menampilkan progres langsung kepada pelanggan tanpa tahap pemeriksaan, padahal',
     'menampilkan laporan progres kepada pelanggan tanpa menyebut tahap pemeriksaan sebelumnya, padahal'),
    ('Tidak ada; progres langsung',
     'Tidak ada; progres langsung tampil ke pelanggan (p.159).',
     'Tidak dibahas; laporan progres dapat dilihat pelanggan (p.159).'),
    ('Kim, et al.',
     ' membedakan dua bentuk pemisahan tugas dalam kendali akses berbasis peran:',
     ' mencatat dua bentuk pemisahan tugas yang dikenal dalam literatur kendali akses berbasis peran:'),
    ('Pemisahan tugas hanya dapat ditegakkan',
     'berbagi akun lazim terjadi karena banyak sistem',
     'berbagi akun lazim terjadi meskipun banyak sistem'),
    ('Kendali akses berbasis peran (role-based',
     'misalnya boleh membuat pesanan tetapi tidak boleh menyetujuinya',
     'misalnya boleh membuat pesanan pembelian tetapi tidak boleh mengubah pesanan yang sudah dibuat'),
    ('Survei terhadap perusahaan',
     'Survei terhadap perusahaan perangkat lunak di Eropa menunjukkan bahwa pendekatan pengembangan '
     'dipilih dan dipadukan sesuai kebutuhan tiap proyek',
     'Survei terhadap praktisi perangkat lunak di Eropa menunjukkan bahwa perpaduan beberapa pendekatan '
     'pengembangan dipakai di hampir semua perusahaan dan diterapkan sesuai proyek masing-masing'),
    ('Pengembangan lanjut yang menyentuh proses bisnis', '(p.159)', '(pp.165–172)'),
    ('Pengembangan lanjut yang menyentuh proses bisnis', '(p.22)', '(p.21)'),
    ('Penelitian ini memakai model proses incremental',
     'karena pendekatan pengembangan perlu disesuaikan dengan konteks proyek',
     'karena dalam praktik pendekatan pengembangan diterapkan sesuai proyek masing-masing'),
    ('Waterfall adalah pembanding terdekat',
     ', sedangkan model prototyping lazim dipakai bila kebutuhan pengguna belum jelas, '
     'seperti pada Aprilisa dan Aulia ',
     ', sedangkan Aprilisa dan Aulia '),
]
# teks sesudah kontrol sitasi tertentu: (penanda paragraf, teks sitasi, lama, baru)
AFTER = [
    ('Waterfall adalah pembanding terdekat', '(2024)', '.',
     ' memakai model prototyping agar kebutuhan pengguna lebih dipahami melalui evaluasi prototipe berulang.'),
]
# daftar referensi (teks statis Mendeley): (awal entri, lama, baru)
BIB = [
    ('McLeod Jr., R.', 'Schell, G.P., 2008. ', 'Schell, G.P., 2007. '),
    ('McLeod Jr., R.', '. 10th ed. Jakarta: Salemba Empat.',
     '. 10th ed. Diterjemahkan dari Bahasa Inggris oleh A.A. Yulianto dan A.R. Fitriati. 2008. '
     'Jakarta: Salemba Empat.'),
    ('Suharso, W.', ', 20(2), pp.55–68. https://doi.org/10.47111/jti.v20i2.25283.',
     f', [online] 20(2), pp.55–68. Tersedia di: <{SUHARSO_URL}> [Diakses 13 Oktober 2026].'),
]


def text(node):
    return ''.join(node.xpath('.//w:t/text()', namespaces=NS))


def citation_sdt(node):
    for anc in node.iterancestors(f'{{{W}}}sdt'):
        tag = anc.find('w:sdtPr/w:tag', NS)
        if tag is not None and tag.get(f'{{{W}}}val', '').startswith(PREFIX):
            return anc
    return None


def replace_in(p, old, new):
    nodes = [t for t in p.xpath('.//w:t', namespaces=NS) if citation_sdt(t) is None]
    full, spans = '', []
    for t in nodes:
        spans.append((len(full), t))
        full += t.text or ''
    i = full.find(old)
    assert i >= 0 and full.count(old) == 1, (old, full[:120])
    j = i + len(old)
    hit = [(s, t) for s, t in spans if s < j and s + len(t.text or '') > i]
    # teks lama tidak boleh melintasi kontrol sitasi
    first, last = hit[0][1], hit[-1][1]
    between = False
    for t in p.xpath('.//w:t', namespaces=NS):
        if t is first:
            between = True
        elif between and citation_sdt(t) is not None:
            raise AssertionError(('melintasi sitasi', old))
        if t is last:
            break
    s0, t0 = hit[0]
    sl, tl = hit[-1]
    tail = (tl.text or '')[j - sl:]
    t0.text = (t0.text or '')[:i - s0] + new + (tail if tl is t0 else '')
    for _, t in hit[1:]:
        t.text = ''
    if len(hit) > 1:
        tl.text = tail
    t0.set(XML_SPACE, 'preserve')


def para(paras, marker, old):
    cand = [p for p in paras if marker in text(p) and old in text(p)]
    assert len(cand) == 1, (marker, old, len(cand))
    return cand[0]


def decode(tag):
    return json.loads(base64.b64decode(tag.get(f'{{{W}}}val')[len(PREFIX):]))


def encode(tag, data):
    raw = json.dumps(data, ensure_ascii=False, separators=(',', ':'))
    tag.set(f'{{{W}}}val', PREFIX + base64.b64encode(raw.encode('utf8')).decode())


def patch_item_data(d):
    if d['id'] == MCLEOD:
        d['issued'] = {'date-parts': [[2007]]}
        d['translator'] = [{'family': 'Yulianto', 'given': 'Ali Akbar'},
                           {'family': 'Fitriati', 'given': 'Afia R.'}]
    elif d['id'] == SUHARSO:
        d.pop('DOI', None)
        d['URL'] = SUHARSO_URL
        d['accessed'] = {'date-parts': [[2026, 10, 13]]}


def patch_item(item):
    patch_item_data(item['itemData'])
    if item['id'] == YURICHA:
        item['locator'], item['label'] = '342', 'page'
    elif item['id'] == PRESSMAN and item.get('locator') == '74':
        item['locator'] = '76'
    elif item['id'] == PRESSMAN and item.get('locator') == '763':
        item['prefix'] = 'Osborne dan Chikofsky, 1990 disitasi dalam '
    elif item['id'] == PRESSMAN and item.get('locator') == '45':
        item['prefix'] = 'Boehm, 2001 disitasi dalam '


def render(clusters, workdir):
    src, out = workdir / 'render_masuk.json', workdir / 'render_keluar.json'
    src.write_text(json.dumps({'citations': clusters}, ensure_ascii=False), encoding='utf8')
    subprocess.run(['node', str(CSL_DIR / 'render_sitasi.cjs'), str(src), str(out)], check=True)
    result = json.loads(out.read_text(encoding='utf8'))
    src.unlink()
    out.unlink()
    return result


def masked(root):
    """Struktur XML tanpa teks dan tag sitasi, untuk membuktikan tidak ada perubahan lain."""
    root = copy.deepcopy(root)
    for t in root.xpath('//w:t', namespaces=NS):
        t.text = ''
        t.attrib.pop(XML_SPACE, None)
    for tag in root.xpath('//w:sdtPr/w:tag', namespaces=NS):
        if tag.get(f'{{{W}}}val', '').startswith(PREFIX):
            tag.set(f'{{{W}}}val', 'CITATION')
    return etree.tostring(root, method='c14n')


def patch(path):
    with ZipFile(path) as z:
        infos = z.infolist()
        data = {i.filename: z.read(i.filename) for i in infos}
    doc = etree.fromstring(data['word/document.xml'])
    before_struct = masked(doc)
    paras = list(doc.iter(f'{{{W}}}p'))
    before_text = [text(p) for p in paras]

    # 1. data sitasi
    sdts, clusters = [], []
    for tag in doc.xpath('//w:sdt/w:sdtPr/w:tag', namespaces=NS):
        if not tag.get(f'{{{W}}}val', '').startswith(PREFIX):
            continue
        d = decode(tag)
        for item in d['citationItems']:
            patch_item(item)
        sdts.append((tag, d))
        clusters.append(d['citationItems'])
    result = render(clusters, path.parent)
    changed = []
    for (tag, d), new in zip(sdts, result['citations']):
        sdt = tag.getparent().getparent()
        ts = sdt.xpath('./w:sdtContent//w:t', namespaces=NS)
        old = ''.join(t.text or '' for t in ts)
        assert old == d['manualOverride']['citeprocText'], old
        if new != old:
            changed.append((old, new))
            ts[0].text = new
            for t in ts[1:]:
                t.text = ''
            d['manualOverride']['citeprocText'] = new
        encode(tag, d)

    # 2. teks naskah
    for marker, old, new in TEXT:
        replace_in(para(paras, marker, old), old, new)
    for marker, cite, old, new in AFTER:
        p = para(paras, marker, cite)
        sdt = [s for s in p.iter(f'{{{W}}}sdt') if text(s) == cite]
        assert len(sdt) == 1, (marker, cite)
        run = sdt[0].getnext()
        t = run.find('w:t', NS)
        assert t is not None and t.text.startswith(old), (t.text if t is not None else None)
        t.text = new + t.text[len(old):]
        t.set(XML_SPACE, 'preserve')

    # 3. daftar referensi
    bib_sdt = doc.xpath('//w:sdt[w:sdtPr/w:tag[@w:val="MENDELEY_BIBLIOGRAPHY"]]', namespaces=NS)
    assert len(bib_sdt) == 1
    entries = [p for p in bib_sdt[0].iter(f'{{{W}}}p') if text(p).strip()]
    for start, old, new in BIB:
        cand = [p for p in entries if text(p).startswith(start)]
        assert len(cand) == 1, start
        ts = [t for t in cand[0].xpath('.//w:t', namespaces=NS) if old in (t.text or '')]
        assert len(ts) == 1, (start, old)
        ts[0].text = ts[0].text.replace(old, new)
        ts[0].set(XML_SPACE, 'preserve')

    # bukti: hanya teks yang berubah, dan hanya pada paragraf yang dimaksud
    assert masked(doc) == before_struct, 'struktur XML berubah'
    after_text = [text(p) for p in paras]
    touched = sum(a != b for a, b in zip(before_text, after_text))

    # 4. registri sitasi add-in = isi tag, urut dokumen
    ordered = []
    for tag, _ in sdts:
        ordered.append(dict(decode(tag), citationTag=tag.get(f'{{{W}}}val')))
    ext = etree.fromstring(data['word/webextensions/webextension1.xml'])
    props = {e.get('name'): e for e in ext.iter() if e.get('name')}
    old_ids = {c['citationID'] for c in json.loads(props['MENDELEY_CITATIONS'].get('value'))}
    assert old_ids == {c['citationID'] for c in ordered}
    props['MENDELEY_CITATIONS'].set('value', json.dumps(ordered, ensure_ascii=False, separators=(',', ':')))

    # 5. daftar referensi harus sama dengan keluaran gaya, kecuali: tahun terjemahan
    #    McLeod (tidak dapat dihasilkan dari data Mendeley), "edn." pada locale
    #    citeproc-js (Mendeley mencetak "ed."), dan posisi "[online]" Moh yang
    #    disunting statis pada perapian cetak sebelumnya
    norm = lambda s: ' '.join(s.replace('’', "'").replace(' edn. ', ' ed. ').split())
    online = lambda s: s.replace('[online] ', '') if s.startswith('Moh, P.') else s
    expected = {k: online(norm(v)) for k, v in result['bibliography'].items()}
    expected[MCLEOD] = expected[MCLEOD].replace('Fitriati. Jakarta', 'Fitriati. 2008. Jakarta')
    actual = sorted(online(norm(text(p))) for p in entries)
    mismatch = sorted(set(actual) ^ set(expected.values()))
    assert not mismatch, mismatch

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
    print(f'{path.name}: sitasi berubah {len(changed)}, paragraf berubah {touched}, '
          f'daftar referensi 31 entri cocok dengan gaya')
    for old, new in changed:
        print(f'   {old}  ->  {new}')


if __name__ == '__main__':
    for stem in STEMS:
        patch(BASE / (stem + '.docx'))
