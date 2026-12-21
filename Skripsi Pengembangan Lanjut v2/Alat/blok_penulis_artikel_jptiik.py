"""Tahap 2: blok penulis + email sesuai templat J-PTIIK, tab pada judul bab bernomor.
Pakai: python blok_penulis.py <folder_artikel_terurai_hasil_tahap1>
"""
import re, sys
from pathlib import Path
from lxml import etree

A = Path(sys.argv[1])
W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
XS = '{http://www.w3.org/XML/1998/namespace}space'
q = lambda t: '{%s}%s' % (W, t)

PENULIS = [('Muhammad Faidz Agustiawan', '1'), (', Mahrus Ali', '2'), (', Faizatul Amalia', '3')]
EMAIL = [('Email: ', None), ('faidzagustiawan@student.ub.ac.id, ', '1'),
         ('mahrusali1606@ub.ac.id, ', '2'), ('faiz_amalia@ub.ac.id', '3')]


def para(runs, bold=False, mark_sz=22, sup_first=False):
    p = etree.Element(q('p'))
    pp = etree.SubElement(p, q('pPr'))
    etree.SubElement(pp, q('spacing')).attrib.update({q('before'): '0', q('after'): '0'})
    etree.SubElement(pp, q('ind')).attrib.update({q('firstLine'): '0'})
    etree.SubElement(pp, q('jc')).set(q('val'), 'center')
    mrp = etree.SubElement(pp, q('rPr'))
    etree.SubElement(mrp, q('sz')).set(q('val'), str(mark_sz))
    etree.SubElement(mrp, q('szCs')).set(q('val'), str(mark_sz))
    for txt, sup in runs:
        for t, is_sup in (((sup, True), (txt, False)) if sup_first else ((txt, False), (sup, True))):
            if not t:
                continue
            r = etree.SubElement(p, q('r'))
            rp = etree.SubElement(r, q('rPr'))
            etree.SubElement(rp, q('b')).set(q('val'), '1' if bold else '0')
            etree.SubElement(rp, q('i')).set(q('val'), '0')
            etree.SubElement(rp, q('sz')).set(q('val'), '22')
            etree.SubElement(rp, q('szCs')).set(q('val'), '22')
            if is_sup:
                etree.SubElement(rp, q('vertAlign')).set(q('val'), 'superscript')
            te = etree.SubElement(r, q('t'))
            te.text = t
            te.set(XS, 'preserve')
    return p


dp = A / 'word/document.xml'
doc = etree.parse(str(dp))
body = doc.getroot().find(q('body'))
ps = [e for e in body if etree.QName(e).localname == 'p']
txt = lambda e: ''.join(e.itertext())
nama, prodi, pemb = ps[1], ps[2], ps[3]
assert txt(nama) == 'Muhammad Faidz Agustiawan', txt(nama)
assert txt(prodi).startswith('Program Studi Sistem Informasi')
assert txt(pemb).startswith('Pembimbing:')

baru_nama = para(PENULIS, bold=True)
nama.addprevious(baru_nama)
body.remove(nama)
baru_nama.addnext(para([], mark_sz=20))           # baris kosong 10 pt seperti templat
# prodi: hapus jarak sesudah agar rapat seperti templat
sp = prodi.find(q('pPr')).find(q('spacing'))
sp.attrib.clear(); sp.set(q('before'), '0'); sp.set(q('after'), '0')
email = para(EMAIL, sup_first=True)
pemb.addprevious(email)
body.remove(pemb)
email.addnext(para([]))                           # baris kosong sebelum Abstrak

# Abstrak: templat memakai spasi 6 pt sebelum/sesudah (baris kosong di atasnya)
for p in body.iter(q('p')):
    if txt(p).strip() == 'Abstrak':
        s = p.find(q('pPr')).find(q('spacing'))
        s.set(q('before'), '120')
        break

# judul bab "1. PENDAHULUAN": nomor lalu tab, teks mulai 360 twip (seperti daftar bernomor templat)
for p in body.iter(q('p')):
    st = p.find('w:pPr/w:pStyle', {'w': W})
    if st is None or st.get(q('val')) != 'Heading1':
        continue
    t0 = p.find('.//w:t', {'w': W})
    m = re.match(r'^(\d+\.) (.*)$', t0.text or '')
    if not m:
        continue
    r0 = t0.getparent()
    t0.text = m.group(1)
    tab = etree.Element(q('tab'))
    t0.addnext(tab)
    t1 = etree.Element(q('t')); t1.text = m.group(2); t1.set(XS, 'preserve')
    tab.addnext(t1)

doc.write(str(dp), xml_declaration=True, encoding='UTF-8', standalone=True)
print('selesai')

# tahap 2b: rapatkan garis pemisah agar isi dua kolom tetap mulai di halaman 1
doc = etree.parse(str(dp))
body = doc.getroot().find(q('body'))
NSW = {'w': W}
for p in body.iter(q('p')):
    if txt(p).startswith('Keywords:'):
        p.find('w:pPr/w:spacing', NSW).set(q('after'), '60')
    st = p.find('w:pPr/w:pStyle', NSW)
    if st is not None and st.get(q('val')) == 'Heading1' and txt(p).endswith('PENDAHULUAN'):
        pp = p.find(q('pPr'))
        s = pp.find(q('spacing'))
        if s is None:
            s = etree.Element(q('spacing')); st.addnext(s)
        s.set(q('before'), '120')
doc.write(str(dp), xml_declaration=True, encoding='UTF-8', standalone=True)
print('rapat')

