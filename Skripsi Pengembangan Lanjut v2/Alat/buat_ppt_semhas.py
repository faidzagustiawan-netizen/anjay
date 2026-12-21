"""Membuat PPT seminar hasil dari naskah skripsi final (PDF 20 Desember 2026).

Jalankan dari folder "Skripsi Pengembangan Lanjut v2":
    python Alat/buat_ppt_semhas.py
Isi slide berada di Alat/isi_ppt_semhas.py. Penanda teks: *miring*, **tebal**.
"""
import copy, glob, io, re
from PIL import Image
from lxml import etree
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_LEGEND_POSITION
from pptx.enum.dml import MSO_THEME_COLOR as T, MSO_LINE
from pptx.enum.shapes import MSO_SHAPE as SH, MSO_CONNECTOR, PP_PLACEHOLDER as PH
from pptx.enum.text import PP_ALIGN as AL, MSO_ANCHOR as AN
from pptx.oxml.ns import qn
from pptx.util import Inches as I, Pt

GBR = "Proposal/Gambar/"
OUT = "Seminar Hasil/Seminar Hasil - Muhammad Faidz Agustiawan.pptx"
TEKS, PUTIH, NAVY, TINT = T.TEXT_1, T.BACKGROUND_1, T.TEXT_2, T.BACKGROUND_2
MERAH, ABU, HIJAU, KUNING = T.ACCENT_2, T.ACCENT_3, T.ACCENT_4, T.ACCENT_5
C, Kr, Kn = AL.CENTER, AL.LEFT, AL.RIGHT
WARNA = dict(dk1="1B1F2A", lt1="FFFFFF", dk2="101C4D", lt2="EEF1F7", accent1="101C4D",
             accent2="B5121B", accent3="5D6679", accent4="1B7F50", accent5="A86200",
             accent6="4A5FB0", hlink="4A5FB0", folHlink="5D6679")

prs = Presentation()
prs.slide_width, prs.slide_height = I(13.333), I(7.5)


# ---------- tema dan tata letak ----------
def atur_tema():
    part = next(r.target_part for r in prs.slide_master.part.rels.values() if r.reltype.endswith("/theme"))
    root = etree.fromstring(part.blob)
    a = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
    root.set("name", "Seminar Hasil PodoRukun")
    for k, v in WARNA.items():
        el = root.find(f".//{a}clrScheme/{a}{k}")
        for c in list(el):
            el.remove(c)
        etree.SubElement(el, a + "srgbClr").set("val", v)
    for f in ("majorFont", "minorFont"):
        root.find(f".//{a}{f}/{a}latin").set("typeface", "Calibri")
    part._blob = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)


def warna(fmt, c):
    fmt.theme_color = c


def tulis(tf, paras, size=16, color=TEKS, bold=False, align=None, gap=4):
    if isinstance(paras, (str, tuple)):
        paras = [paras]
    for i, p in enumerate(paras):
        o = {}
        if isinstance(p, tuple):
            p, o = p
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        if o.get("align", align):
            para.alignment = o.get("align", align)
        para.space_after = Pt(o.get("gap", gap if i < len(paras) - 1 else 0))
        if o.get("bullet") or o.get("num"):
            pPr = para._p.get_or_add_pPr()
            lekuk = "342900" if o.get("num") else "228600"
            pPr.set("marL", lekuk)
            pPr.set("indent", "-" + lekuk)
            if o.get("num"):
                etree.SubElement(pPr, qn("a:buFont")).set("typeface", "+mj-lt")
                etree.SubElement(pPr, qn("a:buAutoNum")).set("type", "arabicPeriod")
            else:
                etree.SubElement(pPr, qn("a:buFont")).set("typeface", "Arial")
                etree.SubElement(pPr, qn("a:buChar")).set("char", "•")
        for t in re.split(r"(\*\*.+?\*\*|\*.+?\*)", p):
            if not t:
                continue
            r = para.add_run()
            f = r.font
            f.size = Pt(o.get("size", size))
            f.bold = o.get("bold", bold)
            warna(f.color, o.get("color", color))
            if t.startswith("**"):
                t = t[2:-2]
                f.bold = True
            elif t.startswith("*") and len(t) > 1:
                t = t[1:-1]
                f.italic = True
            r.text = t


def teks(s, x, y, w, h, paras, anchor=AN.TOP, nama=None, **k):
    b = s.shapes.add_textbox(I(x), I(y), I(w), I(h))
    tf = b.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tulis(tf, paras, **k)
    if nama:
        b.name = nama
    return b


def kotak(s, x, y, w, h, paras=None, isi=TINT, garis=None, shape=SH.ROUNDED_RECTANGLE, r=.06,
          anchor=AN.MIDDLE, pad=.15, putus=False, **k):
    b = s.shapes.add_shape(shape, I(x), I(y), I(w), I(h))
    if shape == SH.ROUNDED_RECTANGLE:
        b.adjustments[0] = min(.5, r / min(w, h))
    b.shadow.inherit = False
    b.fill.solid()
    warna(b.fill.fore_color, isi)
    if garis is None:
        b.line.fill.background()
    else:
        warna(b.line.color, garis)
        b.line.width = Pt(1.25)
        if putus:
            b.line.dash_style = MSO_LINE.DASH
    tf = b.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = I(pad)
    tf.margin_top = tf.margin_bottom = I(min(pad, .1))
    if paras:
        k.setdefault("align", Kr)
        tulis(tf, paras, **k)
    return b


def kode(s, x, y, t, w=.62, isi=NAVY, h=.34, size=14):
    return kotak(s, x, y, w, h, t, isi=isi, color=PUTIH, bold=True, size=size, align=C, r=.17, pad=.02)


def panah(s, x1, y1, x2, y2, c=ABU, w=1.75, ujung=True):
    l = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, I(x1), I(y1), I(x2), I(y2))
    warna(l.line.color, c)
    l.line.width = Pt(w)
    if ujung:
        etree.SubElement(l.line._get_or_add_ln(), qn("a:tailEnd")).set("type", "triangle")
    return l


def jalur(s, titik, c=ABU, w=1.75):
    """Garis bersiku melalui daftar titik; kepala panah hanya di ujung akhir."""
    for i, (p, q) in enumerate(zip(titik, titik[1:])):
        panah(s, *p, *q, c=c, w=w, ujung=i == len(titik) - 2)


def gambar(s, pola, x, y, w, h, alt, crop=None, bingkai=True):
    f = glob.glob(GBR + pola + "*.png")[0]
    im = Image.open(f).convert("RGB")
    if crop:
        im = im.crop(crop)
    im.thumbnail((2600, 2600))
    b = io.BytesIO()
    im.save(b, "PNG", optimize=True)
    b.seek(0)
    k = min(w / im.width, h / im.height)
    pw, ph = im.width * k, im.height * k
    p = s.shapes.add_picture(b, I(x + (w - pw) / 2), I(y + (h - ph) / 2), I(pw), I(ph))
    p._element.nvPicPr.cNvPr.set("descr", alt)
    p.name = alt[:40]
    if bingkai:
        warna(p.line.color, ABU)
        p.line.width = Pt(.75)
    return p


def sorot(s, p, crop, area, n):
    """Bingkai bernomor di atas tangkapan layar; area memakai piksel gambar asli."""
    k = p.width / (crop[2] - crop[0]) / 914400
    x, y = p.left / 914400 + (area[0] - crop[0]) * k, p.top / 914400 + (area[1] - crop[1]) * k
    w, h = (area[2] - area[0]) * k, (area[3] - area[1]) * k
    b = s.shapes.add_shape(SH.RECTANGLE, I(x), I(y), I(w), I(h))
    b.shadow.inherit = False
    b.fill.background()
    warna(b.line.color, MERAH)
    b.line.width = Pt(2.5)
    b.name = "Sorotan " + n
    kotak(s, x, y - .37, .34, .34, n, isi=MERAH, color=PUTIH, shape=SH.OVAL, size=14, bold=True, align=C, pad=0)


def tabel(s, x, y, lebar, baris, size=14, kepala=14, tinggi=.4, rata=None, warna_sel=None, tebal_kolom=()):
    n, m = len(baris), len(lebar)
    if not isinstance(tinggi, (list, tuple)):
        tinggi = [tinggi] * n
    gf = s.shapes.add_table(n, m, I(x), I(y), I(sum(lebar)), I(sum(tinggi)))
    t = gf.table
    tp = gf._element.graphic.graphicData.tbl.tblPr
    tp.find(qn("a:tableStyleId")).text = "{2D5ABB26-0587-4C30-8999-92F81FD0307C}"
    tp.set("bandRow", "0")
    for j, w in enumerate(lebar):
        t.columns[j].width = I(w)
    for i, row in enumerate(baris):
        t.rows[i].height = I(tinggi[i])
        for j, v in enumerate(row):
            c = t.cell(i, j)
            c.vertical_anchor = AN.MIDDLE
            c.margin_left = c.margin_right = I(.1)
            c.margin_top = c.margin_bottom = I(.04)
            kep = i == 0
            khusus = warna_sel(i, j, v) if warna_sel and not kep else None
            tulis(c.text_frame, v, size=kepala if kep else size, color=PUTIH if kep else khusus or TEKS,
                  bold=bool(kep or j in tebal_kolom or khusus), align=rata[j] if rata else None, gap=0)
            c.fill.solid()
            warna(c.fill.fore_color, NAVY if kep else PUTIH)
            if not kep:
                tc = c._tc.get_or_add_tcPr()
                ln = etree.Element(qn("a:lnB"))
                ln.set("w", "9525")
                sc = etree.SubElement(etree.SubElement(ln, qn("a:solidFill")), qn("a:schemeClr"))
                sc.set("val", "accent3")
                etree.SubElement(sc, qn("a:lumMod")).set("val", "40000")
                etree.SubElement(sc, qn("a:lumOff")).set("val", "60000")
                tc.insert(0, ln)
    return gf


def siapkan_layout():
    L = prs.slide_layouts
    judul, pisah, isi, cad = L[0], L[2], L[5], L[6]
    for l in list(L):
        if l not in (judul, pisah, isi, cad):
            L.remove(l)
    for l, n in ((judul, "Judul"), (pisah, "Pemisah"), (isi, "Isi"), (cad, "Cadangan")):
        l._element.cSld.set("name", n)

    def buang(l, simpan):
        for p in list(l.placeholders):
            if p.placeholder_format.type not in simpan:
                p._element.getparent().remove(p._element)

    buang(judul, (PH.CENTER_TITLE, PH.SUBTITLE))
    buang(pisah, (PH.TITLE, PH.BODY))
    buang(isi, (PH.TITLE,))
    buang(cad, ())
    cad.shapes._spTree.append(copy.deepcopy(isi.placeholders[0]._element))
    buang(prs.slide_master, (PH.TITLE, PH.BODY))

    def pos(p, x, y, w, h, size, c, anchor, bold=True):
        p.left, p.top, p.width, p.height = I(x), I(y), I(w), I(h)
        tf = p.text_frame
        tf.vertical_anchor = anchor
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        for e in list(tf._txBody.bodyPr):
            tf._txBody.bodyPr.remove(e)
        ls = tf._txBody.find(qn("a:lstStyle"))
        for e in list(ls):
            ls.remove(e)
        l1 = etree.SubElement(ls, qn("a:lvl1pPr"))
        for k, v in (("algn", "l"), ("marL", "0"), ("indent", "0")):
            l1.set(k, v)
        etree.SubElement(l1, qn("a:buNone"))
        d = etree.SubElement(l1, qn("a:defRPr"))
        for k, v in (("sz", str(size * 100)), ("b", "1" if bold else "0"), ("cap", "none")):
            d.set(k, v)
        etree.SubElement(etree.SubElement(d, qn("a:solidFill")), qn("a:schemeClr")).set("val", c)

    for l in (judul, pisah):
        l.background.fill.solid()
        warna(l.background.fill.fore_color, NAVY)
    pos(judul.placeholders[0], .8, 2.2, 11.7, 2.2, 36, "bg1", AN.TOP)
    pos(judul.placeholders[1], .8, 4.75, 8.2, 1.4, 20, "bg1", AN.TOP, False)
    pos(pisah.placeholders[0], .8, 2.5, 11.4, 1.1, 48, "bg1", AN.BOTTOM)
    pos(pisah.placeholders[1], .8, 3.8, 11.0, 1.8, 20, "bg1", AN.TOP, False)
    ns = ('xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" '
          'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"')
    abu = '<a:solidFill><a:schemeClr val="accent3"/></a:solidFill>'
    for l, kaki in ((isi, "Seminar Hasil  |  Muhammad Faidz Agustiawan"),
                    (cad, "Slide cadangan  |  Muhammad Faidz Agustiawan")):
        pos(l.placeholders[0], .6, .4, 12.13, .85, 30, "tx2", AN.MIDDLE)
        # teks kaki dan nomor slide berada pada layout, bukan pada slide
        for i, (x, w, al, run) in enumerate((
                (.6, 6, "l", f'<a:r><a:rPr lang="id-ID" sz="1100">{abu}</a:rPr><a:t>{kaki}</a:t></a:r>'),
                (11.93, .8, "r", '<a:fld id="{B6F15528-21DE-4FAA-801E-634DDDAF4B2B}" type="slidenum">'
                                 f'<a:rPr lang="id-ID" sz="1200" b="1">{abu}</a:rPr><a:t>0</a:t></a:fld>'))):
            l.shapes._spTree.append(etree.fromstring(
                f'<p:sp {ns}><p:nvSpPr><p:cNvPr id="{90 + i}" name="{("Kaki", "Nomor slide")[i]}"/>'
                '<p:cNvSpPr txBox="1"/><p:nvPr userDrawn="1"/></p:nvSpPr>'
                f'<p:spPr><a:xfrm><a:off x="{I(x)}" y="{I(7.02)}"/><a:ext cx="{I(w)}" cy="{I(.25)}"/></a:xfrm>'
                '<a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/></p:spPr>'
                '<p:txBody><a:bodyPr wrap="square" lIns="0" tIns="0" rIns="0" bIns="0" anchor="ctr"/><a:lstStyle/>'
                f'<a:p><a:pPr algn="{al}"/>{run}</a:p></p:txBody></p:sp>'))
    return dict(judul=judul, pisah=pisah, isi=isi, cad=cad)


atur_tema()
LAY = siapkan_layout()
BAGIAN, WAKTU = [], []


def bagian(n):
    BAGIAN.append((n, []))


def isi_ph(p, t):
    tf = p.text_frame
    for i, par in enumerate(t if isinstance(t, list) else [t]):
        q = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        for u in re.split(r"(\*.+?\*)", par):
            if not u:
                continue
            r = q.add_run()
            if u.startswith("*"):
                u = u[1:-1]
                r.font.italic = True
            r.text = u


def slide(lay, judul, catatan, detik=0, sumber=None, sub=None):
    s = prs.slides.add_slide(LAY[lay])
    isi_ph(s.shapes.title, judul)
    if sub:
        isi_ph(s.placeholders[1], sub)
    if sumber:
        teks(s, 6.8, 7.02, 5.0, .25, "Naskah: " + sumber, size=11, color=ABU, align=Kn,
             anchor=AN.MIDDLE, nama="Rujukan naskah")
    kepala = f"[Waktu sasaran {detik} detik]\n\n" if detik else ""
    s.notes_slide.notes_text_frame.text = kepala + catatan.strip()
    WAKTU.append(detik)
    BAGIAN[-1][1].append(s.slide_id)
    return s


exec(compile(open("Alat/isi_ppt_semhas.py", encoding="utf8").read(), "isi_ppt_semhas.py", "exec"))

# ---------- bagian (section) PowerPoint ----------
P14 = "http://schemas.microsoft.com/office/powerpoint/2010/main"
pe = prs.part._element
ext = pe.find(qn("p:extLst"))
if ext is None:
    ext = etree.SubElement(pe, qn("p:extLst"))
e = etree.SubElement(ext, qn("p:ext"))
e.set("uri", "{521415D9-36F7-43E2-AB2F-B90AF26B5E84}")
sl = etree.SubElement(e, f"{{{P14}}}sectionLst", nsmap={"p14": P14})
for i, (n, ids) in enumerate(BAGIAN):
    sec = etree.SubElement(sl, f"{{{P14}}}section")
    sec.set("name", n)
    sec.set("id", "{%08X-0000-4000-8000-000000000000}" % (i + 1))
    li = etree.SubElement(sec, f"{{{P14}}}sldIdLst")
    for k in ids:
        etree.SubElement(li, f"{{{P14}}}sldId").set("id", str(k))

cp = prs.core_properties
cp.title, cp.author = "Seminar Hasil Skripsi", "Muhammad Faidz Agustiawan"
cp.last_modified_by = cp.comments = cp.keywords = ""
prs.save(OUT)
print(len(prs.slides), "slide; waktu slide utama", sum(WAKTU) // 60, "menit", sum(WAKTU) % 60, "detik")
