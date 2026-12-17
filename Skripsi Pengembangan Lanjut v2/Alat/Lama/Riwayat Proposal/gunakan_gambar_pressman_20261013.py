"""Ganti ilustrasi penerapan dengan diagram asli Pressman Figure 2.5 hlm.42."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from lxml import etree as E
from PIL import Image
import hashlib, shutil
import koreksi_sitasi_20261013 as ks
import koreksi_bahasa_20261013 as kb

BASE=Path(__file__).parent
OUT=BASE.parent/'Analisis/Audit Sitasi 20261013/Revisi/Gambar Pressman Asli'
OUT.mkdir(parents=True,exist_ok=True)
ASSET=BASE/'Gambar/Gambar 3.1 Model incremental.png'
NS=ks.NS
N=dict(NS,a='http://schemas.openxmlformats.org/drawingml/2006/main',wp='http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing',pic='http://schemas.openxmlformats.org/drawingml/2006/picture')
qn=lambda x:'{'+ks.W+'}'+x
INTRO='Gambar 3.1 memperlihatkan model incremental menurut Pressman. Setiap inkremen menjalankan komunikasi, perencanaan, pemodelan, konstruksi, dan penyerahan sehingga fungsionalitas perangkat lunak bertambah secara bertahap. Dalam penelitian ini, tiga inkremen mengikuti pembagian fitur pada Tabel 1.1; analisis kebutuhan seluruh fitur dilakukan di awal dan hasil evaluasi menjadi masukan bagi rencana inkremen berikutnya.'

def patch(f):
    backup=OUT/f.name
    if not backup.exists():
        shutil.copy2(f,backup)
        shutil.copy2(f.with_suffix('.pdf'),OUT/f.with_suffix('.pdf').name)
    else:
        assert hashlib.sha256(f.read_bytes()).digest()==hashlib.sha256(backup.read_bytes()).digest(), 'Source changed since backup'
    with ZipFile(f) as z:infos=z.infolist();data={i.filename:z.read(i.filename) for i in infos}
    root=E.fromstring(data['word/document.xml']);ps=root.xpath('//w:body//w:p',namespaces=NS)
    cap=next(p for p in ps if ks.text(p)=='Gambar 3.1 Penerapan model incremental')
    ip=cap.getprevious();sp=cap.getnext()
    ks.replace_in(cap,'Penerapan model incremental','Model incremental');kb.italicize(cap,'incremental')
    ks.replace_in(sp,'Sumber: diadaptasi dari Pressman ','Sumber: Pressman ')
    ts=sp.xpath('./w:r/w:t',namespaces=NS);assert ts[-1].text=='.'
    ts[-1].text=', Figure 2.5.';ts[-1].set(ks.XML_SPACE,'preserve')
    p=next(p for p in ps if ks.text(p).startswith('Gambar 3.1 menunjukkan penerapan'))
    pp=p.find('w:pPr',NS)
    for c in list(p):
        if c is not pp:p.remove(c)
    rr=E.SubElement(p,qn('r'));t=E.SubElement(rr,qn('t'));t.text=INTRO;t.set(ks.XML_SPACE,'preserve');kb.italicize(p,'incremental')
    width=int(ip.find('.//wp:extent',N).get('cx'));iw,ih=Image.open(ASSET).size;height=round(width*ih/iw)
    for e in ip.xpath('.//wp:extent|.//a:xfrm/a:ext',namespaces=N):e.set('cy',str(height))
    ip.find('.//wp:docPr',N).set('name','Model incremental - Pressman')
    ip.find('.//wp:docPr',N).set('descr','Model incremental asli, Figure 2.5, Pressman 2010 halaman 42; diambil langsung dari PDF sumber.')
    ip.find('.//pic:cNvPr',N).set('name',ASSET.name)
    data['word/media/incremental-20261013.png']=ASSET.read_bytes()
    data['word/document.xml']=E.tostring(root,xml_declaration=True,encoding='UTF-8',standalone=True)
    tmp=f.with_suffix('.pressman-tmp')
    with ZipFile(tmp,'w',ZIP_DEFLATED) as z:
        for i in infos:z.writestr(i,data[i.filename])
    with ZipFile(tmp) as z:assert z.testzip() is None
    try:
        tmp.replace(f)
    except PermissionError:
        # Some preview readers permit writing but hold a handle without delete sharing.
        # The original hash was checked above and both backup and complete ZIP exist.
        content=tmp.read_bytes()
        with f.open('r+b') as stream:
            stream.seek(0);stream.write(content);stream.truncate();stream.flush()
        assert hashlib.sha256(f.read_bytes()).digest()==hashlib.sha256(content).digest()
    print(f.name, 'gambar asli Pressman diterapkan')

if __name__=='__main__':
    for stem in ks.STEMS:patch(BASE/(stem+'.docx'))
    md=BASE/'Draf Bab 3.md';shutil.copy2(md,OUT/md.name);t=md.read_text(encoding='utf-8')
    old=next(x for x in t.splitlines() if x.startswith('Gambar 3.1 menunjukkan penerapan'))
    t=t.replace(old,INTRO.replace('model incremental','model *incremental*'))
    t=t.replace('**Gambar 3.1 Penerapan model incremental**','**Gambar 3.1 Model incremental**')
    t=t.replace('![Penerapan model incremental](Gambar/Gambar 3.1 Penerapan model incremental.png)','![Model incremental asli Pressman](Gambar/Gambar 3.1 Model incremental.png)')
    t=t.replace('Sumber: diadaptasi dari Pressman (2010, p.42).','Sumber: Pressman (2010, p.42), Figure 2.5.')
    md.write_text(t,encoding='utf-8')
