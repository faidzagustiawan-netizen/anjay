"""Terapkan tata letak templat J-PTIIK ke artikel tanpa mengubah teks.
Pakai: python tata_letak.py <folder_artikel_terurai> <folder_templat_terurai>
"""
import re, shutil, sys
from pathlib import Path
from lxml import etree

A, T = Path(sys.argv[1]), Path(sys.argv[2])
W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
R = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
NS = {'w': W, 'r': R,
      'wp': 'http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing',
      'a': 'http://schemas.openxmlformats.org/drawingml/2006/main'}
q = lambda t: '{%s}%s' % (W, t.split(':')[1]) if t.startswith('w:') else t

ORDER_PPR = ['pStyle', 'keepNext', 'keepLines', 'pageBreakBefore', 'framePr', 'widowControl', 'numPr',
             'suppressLineNumbers', 'pBdr', 'shd', 'tabs', 'suppressAutoHyphens', 'kinsoku', 'wordWrap',
             'overflowPunct', 'topLinePunct', 'autoSpaceDE', 'autoSpaceDN', 'bidi', 'adjustRightInd',
             'snapToGrid', 'spacing', 'ind', 'contextualSpacing', 'mirrorIndents', 'suppressOverlap', 'jc',
             'textDirection', 'textAlignment', 'textboxTightWrap', 'outlineLvl', 'divId', 'cnfStyle', 'rPr',
             'sectPr', 'pPrChange']
ORDER_RPR = ['rStyle', 'rFonts', 'b', 'bCs', 'i', 'iCs', 'caps', 'smallCaps', 'strike', 'dstrike', 'outline',
             'shadow', 'emboss', 'imprint', 'noProof', 'snapToGrid', 'vanish', 'webHidden', 'color', 'spacing',
             'w', 'kern', 'position', 'sz', 'szCs', 'highlight', 'u', 'effect', 'bdr', 'shd', 'fitText',
             'vertAlign', 'rtl', 'cs', 'em', 'lang', 'eastAsianLayout', 'specVanish', 'oMath']


def child(parent, tag, order):
    """Ambil/buat anak bertag `tag` pada posisi urutan skema yang benar."""
    el = parent.find(q('w:' + tag))
    if el is not None:
        return el
    el = etree.Element(q('w:' + tag))
    idx = order.index(tag)
    for i, c in enumerate(parent):
        name = etree.QName(c).localname
        if name in order and order.index(name) > idx:
            parent.insert(i, el)
            return el
    parent.append(el)
    return el


def ppr(p):
    el = p.find(q('w:pPr'))
    if el is None:
        el = etree.SubElement(p, q('w:pPr'))
        p.remove(el)
        p.insert(0, el)
    return el


def setp(p, spacing=None, ind=None, jc=None):
    pp = ppr(p)
    if spacing is not None:
        s = child(pp, 'spacing', ORDER_PPR)
        s.attrib.clear()
        for k, v in spacing.items():
            s.set(q('w:' + k), str(v))
    if ind is not None:
        s = child(pp, 'ind', ORDER_PPR)
        s.attrib.clear()
        for k, v in ind.items():
            s.set(q('w:' + k), str(v))
    if jc is not None:
        child(pp, 'jc', ORDER_PPR).set(q('w:val'), jc)


def setr(run, **kw):
    rp = run.find(q('w:rPr'))
    if rp is None:
        rp = etree.Element(q('w:rPr'))
        run.insert(0, rp)
    for k, v in kw.items():
        if k in ('sz', 'szCs'):
            child(rp, k, ORDER_RPR).set(q('w:val'), str(v))
        else:  # b, i
            child(rp, k, ORDER_RPR).set(q('w:val'), '1' if v else '0')


def runs(p):
    return p.findall('.//w:r', NS)


def text(p):
    return ''.join(p.itertext())


# ---------------- document.xml ----------------
dp = A / 'word/document.xml'
doc = etree.parse(str(dp))
body = doc.getroot().find(q('w:body'))
paras = [e for e in body if etree.QName(e).localname == 'p']
before_text = [text(e) for e in body.iter(q('w:p'))]

title = paras[0]
assert text(title).startswith('Pengembangan Lanjut Modul')
setp(title, spacing={'before': 120, 'after': 120}, jc='center')
for r in runs(title):
    setr(r, b=True, sz=28, szCs=28)
    rp = r.find(q('w:rPr'))
    for t in ('spacing', 'kern'):
        e = rp.find(q('w:' + t))
        if e is not None:
            rp.remove(e)

# penulis, prodi, pembimbing
for p, bold in ((paras[1], True), (paras[2], False), (paras[3], False)):
    setp(p, spacing={'before': 0, 'after': 0}, jc='center')
    for r in runs(p):
        setr(r, b=bold, i=False, sz=22, szCs=22)

idx = {text(p).strip(): i for i, p in enumerate(paras[:12])}
for head in ('Abstrak', 'Abstract'):
    p = paras[idx[head]]
    setp(p, spacing={'before': 240 if head == 'Abstrak' else 120, 'after': 120}, jc='center')
    for r in runs(p):
        setr(r, b=True, sz=22, szCs=22)
    body_p = paras[idx[head] + 1]
    setp(body_p, spacing={'before': 0, 'after': 0}, ind={'firstLine': 0}, jc='both')
    for r in runs(body_p):
        setr(r, sz=22, szCs=22, i=(head == 'Abstract'))
    kw = paras[idx[head] + 2]
    assert text(kw).startswith(('Kata kunci', 'Keywords'))
    setp(kw, spacing={'before': 120, 'after': 0}, ind={'firstLine': 0}, jc='both')
    label_done = False
    for r in runs(kw):
        t = ''.join(r.itertext())
        if not label_done:
            # label "Kata kunci:"/"Keywords:" tebal, isi miring
            setr(r, b=True, i=False, sz=22, szCs=22)
            if ':' in t:
                cut = t.index(':') + 1
                if cut < len(t):  # pisah run label dan isi
                    rest = etree.fromstring(etree.tostring(r))
                    r.find(q('w:t')).text = t[:cut]
                    rt = rest.find(q('w:t'))
                    rt.text = t[cut:]
                    rt.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
                    r.addnext(rest)
                    setr(rest, b=False, i=True, sz=22, szCs=22)
                label_done = True
        else:
            setr(r, b=False, i=True, sz=22, szCs=22)

# garis pemisah di bawah Keywords (seperti templat)
kw = paras[idx['Abstract'] + 2]
pb = child(ppr(kw), 'pBdr', ORDER_PPR)
pb.clear()
bt = etree.SubElement(pb, q('w:bottom'))
for k, v in (('val', 'single'), ('sz', '4'), ('space', '6'), ('color', '000000')):
    bt.set(q('w:' + k), v)
setp(kw, spacing={'before': 120, 'after': 240})

# isi: indentasi baris pertama 426, rata kanan-kiri; pustaka gantung 720 ukuran 11
in_refs = False
for p in paras[12:]:
    pp = p.find(q('w:pPr'))
    style = pp.find(q('w:pStyle')).get(q('w:val')) if pp is not None and pp.find(q('w:pStyle')) is not None else None
    t = text(p)
    if style == 'Heading1' and t.strip() == 'DAFTAR PUSTAKA':
        in_refs = True
        continue
    if style:
        continue
    ind = pp.find(q('w:ind')) if pp is not None else None
    if in_refs and t.strip():
        setp(p, spacing={'before': 0, 'after': 60}, ind={'left': 720, 'hanging': 720}, jc='both')
        for r in runs(p):
            setr(r, sz=22, szCs=22)
    elif ind is not None and ind.get(q('w:firstLine')) == '283':
        ind.set(q('w:firstLine'), '426')

# section: margin 3-3-2-2 cm, kolom 1 cm, kepala/kaki templat
sects = doc.getroot().findall('.//w:sectPr', NS)
for n, s in enumerate(sects):
    for e in s.findall(q('w:headerReference')) + s.findall(q('w:footerReference')):
        s.remove(e)
    refs = [('headerReference', 'default', 'rIdJH1'), ('headerReference', 'first', 'rIdJH3'),
            ('footerReference', 'default', 'rIdJF3'), ('footerReference', 'first', 'rIdJF2')]
    for i, (tag, typ, rid) in enumerate(refs):
        e = etree.Element(q('w:' + tag))
        e.set(q('w:type'), typ)
        e.set('{%s}id' % R, rid)
        s.insert(i, e)
    pg = s.find(q('w:pgMar'))
    for k, v in (('top', 1701), ('left', 1701), ('right', 1134), ('bottom', 1134), ('header', 0), ('footer', 720)):
        pg.set(q('w:' + k), str(v))
    cols = s.find(q('w:cols'))
    if cols.get(q('w:num')) == '2':
        cols.set(q('w:space'), '567')
    tp = s.find(q('w:titlePg'))
    if n == 0 and tp is None:
        dg = s.find(q('w:docGrid'))
        el = etree.Element(q('w:titlePg'))
        dg.addprevious(el) if dg is not None else s.append(el)

# lebar kolom baru = (11906-1701-1134-567)/2 = 4252
COL = 4252
for tbl in body.iter(q('w:tbl')):
    gc = tbl.findall('.//w:gridCol', NS)
    tot = sum(float(g.get(q('w:w'))) for g in gc)
    if tot > COL:
        f = COL / tot
        for g in gc:
            g.set(q('w:w'), str(int(float(g.get(q('w:w'))) * f)))
        for tw in tbl.findall('.//w:tcW', NS):
            if tw.get(q('w:type')) == 'dxa':
                tw.set(q('w:w'), str(int(float(tw.get(q('w:w'))) * f)))

# lebar khusus agar judul kolom tidak terpotong di tengah kata (urutan tabel 0-based)
KHUSUS = {1: [620, 980, 990, 960, 702], 3: [1100, 1050, 1150, 952], 4: [1250, 1000, 800, 1202]}
for n, tbl in enumerate(body.iter(q('w:tbl'))):
    tp = tbl.find(q('w:tblPr'))
    cm = child(tp, 'tblCellMar', ['tblStyle', 'tblpPr', 'tblOverlap', 'bidiVisual', 'tblStyleRowBandSize',
                                  'tblStyleColBandSize', 'tblW', 'jc', 'tblCellSpacing', 'tblInd', 'tblBorders',
                                  'shd', 'tblLayout', 'tblCellMar', 'tblLook'])
    cm.clear()
    for side in ('left', 'right'):
        e = etree.SubElement(cm, q('w:' + side))
        e.set(q('w:w'), '57')
        e.set(q('w:type'), 'dxa')
    if n in KHUSUS:
        lebar = KHUSUS[n]
        for g, v in zip(tbl.findall('.//w:gridCol', NS), lebar):
            g.set(q('w:w'), str(v))
        for tr in tbl.findall(q('w:tr')):
            tcs = tr.findall(q('w:tc'))
            assert len(tcs) == len(lebar)
            for tc, v in zip(tcs, lebar):
                tw = tc.find('w:tcPr/w:tcW', NS)
                tw.set(q('w:w'), str(v))
                tw.set(q('w:type'), 'dxa')

MAXEMU = COL * 635
for d in body.iter('{%s}inline' % NS['wp']):
    ext = d.find('wp:extent', NS)
    cx, cy = int(ext.get('cx')), int(ext.get('cy'))
    if cx > MAXEMU:
        f = MAXEMU / cx
        for e in [ext] + d.findall('.//a:ext', NS):
            e.set('cx', str(int(int(e.get('cx')) * f)))
            e.set('cy', str(int(int(e.get('cy')) * f)))

after_text = [text(e) for e in body.iter(q('w:p'))]
assert ''.join(before_text) == ''.join(after_text), 'teks berubah'
doc.write(str(dp), xml_declaration=True, encoding='UTF-8', standalone=True)

# ---------------- styles.xml ----------------
sp = A / 'word/styles.xml'
st = etree.parse(str(sp))


def style(sid):
    return st.getroot().find('w:style[@w:styleId="%s"]' % sid, NS)


def style_p(sid, spacing=None, ind=None):
    s = style(sid)
    pp = s.find(q('w:pPr'))
    if pp is None:
        pp = etree.SubElement(s, q('w:pPr'))
    if spacing:
        e = child(pp, 'spacing', ORDER_PPR)
        e.attrib.clear()
        for k, v in spacing.items():
            e.set(q('w:' + k), str(v))
    if ind:
        e = child(pp, 'ind', ORDER_PPR)
        e.attrib.clear()
        for k, v in ind.items():
            e.set(q('w:' + k), str(v))
    return s


def style_r(sid, **kw):
    s = style(sid)
    rp = s.find(q('w:rPr'))
    for k, v in kw.items():
        if k in ('sz', 'szCs'):
            child(rp, k, ORDER_RPR).set(q('w:val'), str(v))
        else:
            child(rp, k, ORDER_RPR).set(q('w:val'), '1' if v else '0')


style_p('Normal', spacing={'after': 0, 'line': 240, 'lineRule': 'auto'})
style_p('Heading1', spacing={'before': 240, 'after': 120}, ind={'left': 360, 'hanging': 360})
style_r('Heading1', sz=22, szCs=22)
style_p('Heading2', spacing={'before': 240, 'after': 120})
style_r('Heading2', sz=22, szCs=22)
style_p('Caption', spacing={'before': 120, 'after': 120, 'line': 240, 'lineRule': 'auto'})
style_r('Caption', b=False, bCs=False, sz=20, szCs=20)
st.write(str(sp), xml_declaration=True, encoding='UTF-8', standalone=True)

# keterangan gambar: jarak dari gambar diatur gaya Caption; sel tabel tetap 9 pt

# ---------------- kepala/kaki, rels, content types ----------------
for f in ('header1', 'header3', 'footer2', 'footer3'):
    shutil.copy(T / 'word' / (f + '.xml'), A / 'word' / ('jptiik_' + f + '.xml'))
old_footer = A / 'word/footer1.xml'
if old_footer.exists():
    old_footer.unlink()

rp = A / 'word/_rels/document.xml.rels'
x = rp.read_text(encoding='utf8')
x = re.sub(r'<Relationship [^>]*Target="footer1.xml"/>', '', x)
HT = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/'
add = ''.join('<Relationship Id="%s" Type="%s%s" Target="jptiik_%s.xml"/>' % (rid, HT, kind, f)
              for rid, kind, f in (('rIdJH1', 'header', 'header1'), ('rIdJH3', 'header', 'header3'),
                                   ('rIdJF3', 'footer', 'footer3'), ('rIdJF2', 'footer', 'footer2')))
x = x.replace('</Relationships>', add + '</Relationships>')
rp.write_text(x, encoding='utf8')

cp = A / '[Content_Types].xml'
x = cp.read_text(encoding='utf8')
x = x.replace('<Override PartName="/word/footer1.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/>', '')
CT = 'application/vnd.openxmlformats-officedocument.wordprocessingml.%s+xml'
add = ''.join('<Override PartName="/word/jptiik_%s.xml" ContentType="%s"/>' % (f, CT % f[:6])
              for f in ('header1', 'header3', 'footer2', 'footer3'))
x = x.replace('</Types>', add + '</Types>')
cp.write_text(x, encoding='utf8')
print('selesai')
