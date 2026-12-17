"""Narrow, reversible corrections; keep native Mendeley citation controls."""
import base64
import copy
import json
import shutil
from pathlib import Path
from zipfile import ZipFile
from lxml import etree

BASE = Path(__file__).parent
W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
NS = {'w': W}
PREFIX = 'MENDELEY_CITATION_v3_'
NEW_C5 = ('Dari 37 penghapusan pembayaran yang waktu inputnya tercatat, 31 terjadi kurang '
          'dari sehari setelah diinput. Apa penyebab penghapusan tersebut—salah nominal, '
          'salah pembeli, pembatalan, atau sebab lainnya?')
OLD_C5 = [
    'Sebagian besar penghapusan pembayaran terjadi kurang dari sehari setelah diinput, dan sebagian diikuti pembayaran baru dengan nominal berbeda. Apa penyebab penghapusan tersebut (salah nominal, salah pembeli, pembatalan, atau lainnya)?',
    'Dari 37 penghapusan pembayaran yang waktu inputnya tercatat, 31 terjadi kurang dari sehari setelah diinput. Apa penyebab penghapusan tersebut?',
]
OUTPUTS = {
 'MENDELEY_CITATION_9627a710-b4b6-456d-ac77-8ddfd6982bae': '(Wanita et al., 2023; Herdiansah et al., 2025; Suharso dan Rahman, 2026)',
 'MENDELEY_CITATION_1cb252df-9030-4c11-8cf5-5018abe4ccb6': '(Lehman, 1997 disitasi dalam Pressman, 2010, p.762)',
}

def text(node):
    return ''.join(node.xpath('.//w:t/text()', namespaces=NS))

def set_text(node, value):
    ts = node.xpath('.//w:t', namespaces=NS)
    assert ts
    ts[0].text = value
    for t in ts[1:]:
        t.text = ''

def mask_allowed(root):
    root = copy.deepcopy(root)
    for s in root.xpath('//w:sdt', namespaces=NS):
        tag = s.find('w:sdtPr/w:tag', NS)
        if tag is not None and tag.get(f'{{{W}}}val', '').startswith(PREFIX):
            tag.set(f'{{{W}}}val', 'CITATION')
            for t in s.xpath('.//w:t', namespaces=NS):
                t.text = 'CITATION_TEXT'
    for p in root.xpath('//w:p', namespaces=NS):
        if text(p) in OLD_C5 + [NEW_C5]:
            for t in p.xpath('.//w:t', namespaces=NS):
                t.text = 'C5_TEXT'
    return etree.tostring(root, method='c14n')

def patch(path):
    backup = path.with_name(path.stem + ' - sebelum koreksi kurung 20261012.docx')
    assert not backup.exists(), backup
    with ZipFile(path) as z:
        entries = [(i, z.read(i.filename)) for i in z.infolist()]
    data = dict((i.filename, b) for i, b in entries)
    doc = etree.fromstring(data['word/document.xml'])
    before = mask_allowed(doc)
    old_c5 = [p for p in doc.xpath('//w:p', namespaces=NS) if text(p) in OLD_C5]
    assert len(old_c5) == 1, [text(p) for p in doc.xpath('//w:p', namespaces=NS) if 'penghapusan pembayaran terjadi' in text(p)]
    set_text(old_c5[0], NEW_C5)
    citations = []
    legal = changes = locators = 0
    ids = set()
    for s in doc.xpath('//w:sdt', namespaces=NS):
        tag = s.find('w:sdtPr/w:tag', NS)
        if tag is None or not tag.get(f'{{{W}}}val', '').startswith(PREFIX):
            continue
        obj = json.loads(base64.b64decode(tag.get(f'{{{W}}}val')[len(PREFIX):]))
        assert not obj['manualOverride']['isManuallyOverridden']
        for item in obj['citationItems']:
            ids.add(item['id'])
            locators += bool(item.get('locator'))
            if item['itemData']['type'] == 'legislation':
                item['author-only'] = True
                legal += 1
        if obj['citationID'] in OUTPUTS:
            value = OUTPUTS[obj['citationID']]
            obj['manualOverride']['citeprocText'] = value
            set_text(s.find('w:sdtContent', NS), value)
            changes += 1
        encoded = PREFIX + base64.b64encode(json.dumps(obj, ensure_ascii=False, separators=(',', ':')).encode()).decode()
        tag.set(f'{{{W}}}val', encoded)
        citations.append(dict(obj, citationTag=encoded))
    assert (len(citations), len(ids), legal, changes, locators) == (83, 31, 4, 2, 37)
    assert before == mask_allowed(doc), 'Unrelated document XML changed'
    ext = etree.fromstring(data['word/webextensions/webextension1.xml'])
    props = {e.get('name'): e for e in ext.iter() if e.get('name')}
    old = json.loads(props['MENDELEY_CITATIONS'].get('value'))
    assert {c['citationID'] for c in old} == {c['citationID'] for c in citations}
    props['MENDELEY_CITATIONS'].set('value', json.dumps(citations, ensure_ascii=False, separators=(',', ':')))
    props['MENDELEY_BIBLIOGRAPHY_IS_DIRTY'].set('value', 'true')
    changed = {'word/document.xml': etree.tostring(doc, xml_declaration=True, encoding='UTF-8', standalone=True),
               'word/webextensions/webextension1.xml': etree.tostring(ext, xml_declaration=True, encoding='UTF-8', standalone=True)}
    shutil.copy2(path, backup)
    tmp = path.with_suffix('.corrected.docx')
    with ZipFile(tmp, 'w') as out:
        for info, blob in entries:
            out.writestr(info, changed.get(info.filename, blob))
    with ZipFile(tmp) as z:
        assert z.testzip() is None
        for info, blob in entries:
            if info.filename not in changed:
                assert z.read(info.filename) == blob
    tmp.replace(path)
    print(path.name, 'PASS: 83 citations, 31 sources, 37 locators, 4 native narrative laws; C5 corrected; unrelated XML preserved')

if __name__ == '__main__':
    for stem in ['Proposal Skripsi v2 - sitasi Mendeley', 'Proposal Skripsi v2 - sitasi Mendeley - pedoman Filkom']:
        patch(BASE / (stem + '.docx'))
