"""Preserve the native Mendeley document and apply only the approved C5 correction."""
from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
import base64
import json

base = Path(__file__).parent
source = base / 'Proposal Skripsi v2 - sitasi Mendeley.docx'
target = base / 'Proposal Skripsi v2 - sitasi Mendeley - pedoman Filkom.docx'
ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
old = 'Sebagian besar penghapusan pembayaran terjadi kurang dari sehari setelah diinput, dan sebagian diikuti pembayaran baru dengan nominal berbeda. Apa penyebab penghapusan tersebut (salah nominal, salah pembeli, pembatalan, atau lainnya)?'
new = 'Dari 37 penghapusan pembayaran yang waktu inputnya tercatat, 31 terjadi kurang dari sehari setelah diinput. Apa penyebab penghapusan tersebut?'

with ZipFile(source) as zin:
    original = zin.read('word/document.xml')
    root = E.fromstring(original)
    candidates = [p for p in root.xpath('//w:p', namespaces=ns)
                  if ''.join(p.xpath('.//w:t/text()', namespaces=ns)) == old]
    assert len(candidates) == 1, f'Expected exactly one approved C5 paragraph: {len(candidates)}'
    paragraph = candidates[0]
    assert not paragraph.xpath('.//w:sdt', namespaces=ns)
    texts = paragraph.xpath('.//w:t', namespaces=ns)
    texts[0].text = new
    for text in texts[1:]:
        text.text = ''
    modified = E.tostring(root, encoding='UTF-8', xml_declaration=True, standalone=True)
    # Prove that the exact original XML structure is unchanged outside this paragraph.
    reparsed = E.fromstring(modified)
    fresh_p = [p for p in reparsed.xpath('//w:p', namespaces=ns)
               if ''.join(p.xpath('.//w:t/text()', namespaces=ns)) == new]
    assert len(fresh_p) == 1
    before = E.fromstring(original)
    before_p = [p for p in before.xpath('//w:p', namespaces=ns)
                if ''.join(p.xpath('.//w:t/text()', namespaces=ns)) == old][0]
    fresh_p[0].getparent().replace(fresh_p[0], before_p)
    assert E.tostring(reparsed, method='c14n') == E.tostring(E.fromstring(original), method='c14n')
    with ZipFile(target, 'w') as zout:
        for entry in zin.infolist():
            zout.writestr(entry, modified if entry.filename == 'word/document.xml' else zin.read(entry.filename))

with ZipFile(target) as check:
    assert check.testzip() is None
    root = E.fromstring(check.read('word/document.xml'))
    tags = root.xpath('//w:sdtPr/w:tag/@w:val', namespaces=ns)
    citations = [json.loads(base64.b64decode(t.split('_v3_')[1]))
                 for t in tags if t.startswith('MENDELEY_CITATION_v3_')]
    assert len(citations) == 83
    assert sum(bool(i.get('locator')) for c in citations for i in c['citationItems']) == 37
    assert not any(c.get('manualOverride', {}).get('isManuallyOverridden') for c in citations)
print('Saved approved C5 correction; all 83 native citations and 37 locators preserved.')
print(target)
