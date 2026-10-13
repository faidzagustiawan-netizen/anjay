"""Tanggal akses sumber ber-URL disamakan dengan tanggal pertama diakses: 7 Oktober 2026.

Bukti: kedelapan PDF sumber dibuat di disk pada 7 Oktober 2026 (unduhan dari
situs penerbit) dan masuk git pada commit 63bf43a (7 Okt 2026 17.52).
Kontrol sitasi Mendeley dipertahankan; daftar referensi dicocokkan dengan
keluaran gaya CSL Filkom.
"""
import json
import shutil
import sys
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from lxml import etree

sys.path.insert(0, str(Path(__file__).parent))
import koreksi_sitasi_20261013 as ks  # noqa: E402

BASE = Path(__file__).parent
BACKUP = ' - sebelum tanggal akses 7 Okt 20261013.docx'
W, NS, PREFIX = ks.W, ks.NS, ks.PREFIX
ACCESSED = {'date-parts': [[2026, 10, 7]]}
URL_ONLY = {
    '7a584cc6-9b6e-3264-9a0d-d9ec3ba59c40',  # Moh et al. 2024
    '33d507c0-1ba6-34ca-b434-02aed8347d57',  # Suharso dan Rahman 2026
    '218b4b0d-fb19-3e4c-9c7a-c8e9b2364477',  # Wantah et al. 2026
    'c935c97a-4528-3c1c-9a4a-ac30754559ff',  # Dewi dan Asmunin 2026
    '10c200dd-ade4-3613-9646-e8094bf3b52d',  # OWASP 2021
    'ace0eee8-06aa-3e57-b6fe-7e05475dae60',  # Sulaiman et al. 2025
    '4e0b376e-5c76-3569-aa83-24b3639957a7',  # OMG 2013
    '6d25a963-d1e2-3228-a8be-a6d0aa5ff0b0',  # OMG 2017
}


def patch(path):
    with ZipFile(path) as z:
        infos = z.infolist()
        data = {i.filename: z.read(i.filename) for i in infos}
    doc = etree.fromstring(data['word/document.xml'])

    sdts, clusters = [], []
    for tag in doc.xpath('//w:sdt/w:sdtPr/w:tag', namespaces=NS):
        if not tag.get(f'{{{W}}}val', '').startswith(PREFIX):
            continue
        d = ks.decode(tag)
        for item in d['citationItems']:
            if item['id'] in URL_ONLY:
                assert item['itemData'].get('URL') and not item['itemData'].get('DOI')
                item['itemData']['accessed'] = ACCESSED
        ks.encode(tag, d)
        sdts.append(tag)
        clusters.append(d['citationItems'])
    result = ks.render(clusters, path.parent)
    for tag, new in zip(sdts, result['citations']):
        assert ks.text(tag.getparent().getparent()) == new

    bib_sdt = doc.xpath('//w:sdt[w:sdtPr/w:tag[@w:val="MENDELEY_BIBLIOGRAPHY"]]', namespaces=NS)[0]
    entries = [p for p in bib_sdt.iter(f'{{{W}}}p') if ks.text(p).strip()]
    changed = 0
    for p in entries:
        for t in p.xpath('.//w:t', namespaces=NS):
            for old in ('[Diakses 12 Oktober 2026]', '[Diakses 13 Oktober 2026]'):
                if old in (t.text or ''):
                    t.text = t.text.replace(old, '[Diakses 7 Oktober 2026]')
                    changed += 1
    assert changed == len(URL_ONLY), changed

    norm = lambda s: ' '.join(s.replace('’', "'").replace(' edn. ', ' ed. ').split())
    online = lambda s: s.replace('[online] ', '') if s.startswith('Moh, P.') else s
    expected = {k: online(norm(v)) for k, v in result['bibliography'].items()}
    expected[ks.MCLEOD] = expected[ks.MCLEOD].replace('Fitriati. Jakarta', 'Fitriati. 2008. Jakarta')
    actual = {online(norm(ks.text(p))) for p in entries}
    assert actual == set(expected.values()), sorted(actual ^ set(expected.values()))

    ordered = [dict(ks.decode(tag), citationTag=tag.get(f'{{{W}}}val')) for tag in sdts]
    ext = etree.fromstring(data['word/webextensions/webextension1.xml'])
    props = {e.get('name'): e for e in ext.iter() if e.get('name')}
    props['MENDELEY_CITATIONS'].set('value', json.dumps(ordered, ensure_ascii=False, separators=(',', ':')))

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
    print(f'{path.name}: {changed} tanggal akses menjadi 7 Oktober 2026')


if __name__ == '__main__':
    for stem in ks.STEMS:
        patch(BASE / (stem + '.docx'))
