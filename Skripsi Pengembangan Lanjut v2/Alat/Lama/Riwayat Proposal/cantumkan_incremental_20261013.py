"""Sisipkan diagram incremental, caption SEQ, sumber Mendeley, dan draf terkait."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from copy import deepcopy
from lxml import etree as E
import json, shutil, uuid
import koreksi_sitasi_20261013 as ks

BASE=Path(__file__).parent
ROOT=BASE.parent
OUT=ROOT/'Analisis/Audit Sitasi 20261013/Revisi/Gambar Incremental'
OUT.mkdir(parents=True,exist_ok=True)
W,NS,PREFIX=ks.W,ks.NS,ks.PREFIX
qn=lambda x:'{'+W+'}'+x
R='http://schemas.openxmlformats.org/officeDocument/2006/relationships'
N=dict(NS,a='http://schemas.openxmlformats.org/drawingml/2006/main',wp='http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing',pic='http://schemas.openxmlformats.org/drawingml/2006/picture')
IMAGE=BASE/'Gambar/Gambar 3.1 Penerapan model incremental.png'
INTRO='Gambar 3.1 menunjukkan penerapan model incremental pada tiga inkremen sesuai pembagian fitur dalam Tabel 1.1. Analisis kebutuhan seluruh fitur dilakukan di awal, sedangkan penajaman kebutuhan, perencanaan, pemodelan, konstruksi, dan penyerahan dilakukan pada setiap inkremen. Hasil evaluasi menjadi masukan bagi rencana inkremen berikutnya.'
ALUR='Alur penelitian secara keseluruhan, termasuk kunjungan perusahaan, uji terima, dan analisis perbandingan, ditunjukkan pada Gambar 3.2.'

def paragraph(value,style='BodyText',center=False):
    p=E.Element(qn('p'));pp=E.SubElement(p,qn('pPr'));E.SubElement(pp,qn('pStyle')).set(qn('val'),style)
    if center:E.SubElement(pp,qn('jc')).set(qn('val'),'center')
    r=E.SubElement(p,qn('r'));t=E.SubElement(r,qn('t'));t.text=value;t.set(ks.XML_SPACE,'preserve')
    return p

def patch(path):
    with ZipFile(path) as z:infos=z.infolist();data={i.filename:z.read(i.filename) for i in infos}
    root=E.fromstring(data['word/document.xml'])
    assert 'Penerapan model incremental' not in ks.text(root)
    ps=root.xpath('//w:body//w:p',namespaces=NS)
    caption=next(p for p in ps if ks.text(p)=='Gambar 3.1 Alur penelitian')
    imagep=caption.getprevious()
    alurp=next(p for p in ps if ks.text(p).startswith('Alur penelitian ditunjukkan'))
    ks.replace_in(alurp,ks.text(alurp),ALUR)

    # Clone the existing real Word image/caption structures, with distinct IDs.
    np=deepcopy(imagep)
    np.attrib.clear()
    rels=E.fromstring(data['word/_rels/document.xml.rels'])
    relns='http://schemas.openxmlformats.org/package/2006/relationships'
    rid='rId'+str(max(int(x.get('Id')[3:]) for x in rels if x.get('Id','').startswith('rId'))+1)
    E.SubElement(rels,'{'+relns+'}Relationship',Id=rid,Type=R+'/image',Target='media/incremental-20261013.png')
    np.find('.//a:blip',N).set('{'+R+'}embed',rid)
    dp=np.find('.//wp:docPr',N);dp.set('id',str(max(int(x.get('id')) for x in root.xpath('//wp:docPr',namespaces=N))+1));dp.set('name','Penerapan model incremental')
    dp.set('descr','Tiga inkremen dengan komunikasi, perencanaan, pemodelan, konstruksi, penyerahan di staging, dan umpan balik.')
    np.find('.//pic:cNvPr',N).set('name',IMAGE.name)
    for el in np.xpath('.//wp:inline',namespaces=N):
        for attr in list(el.attrib):
            if 'anchorId' in attr or 'editId' in attr:del el.attrib[attr]
    from PIL import Image
    iw,ih=Image.open(IMAGE).size
    sect=root.xpath('//w:sectPr',namespaces=NS)[-1]
    page=sect.find('w:pgSz',NS);margin=sect.find('w:pgMar',NS)
    width=(int(page.get(qn('w')))-int(margin.get(qn('left')))-int(margin.get(qn('right'))))*635
    height=round(width*ih/iw)
    for el in np.xpath('.//wp:extent|.//a:xfrm/a:ext',namespaces=N):el.set('cx',str(width));el.set('cy',str(height))

    nc=deepcopy(caption);nc.attrib.clear()
    for el in nc.xpath('./w:bookmarkStart|./w:bookmarkEnd',namespaces=NS):nc.remove(el)
    ks.replace_in(nc,' Alur penelitian',' Penerapan model incremental')
    E.SubElement(nc.find('w:pPr',NS),qn('keepNext'))
    # Source is a regular Mendeley citation, not a manually typed citation.
    tags=root.xpath('//w:sdt/w:sdtPr/w:tag[starts-with(@w:val,"MENDELEY_CITATION_v3_")]',namespaces=NS)
    source=next(tag.getparent().getparent() for tag in tags if any(i['id']==ks.PRESSMAN for i in ks.decode(tag)['citationItems']))
    s=deepcopy(source);tag=s.find('w:sdtPr/w:tag',NS);d=ks.decode(tag)
    item=next(deepcopy(i) for t in tags for i in ks.decode(t)['citationItems'] if i['id']==ks.PRESSMAN)
    item.update(locator='42',label='page',**{'suppress-author':True,'author-only':False});item.pop('prefix',None)
    d.update(citationID='MENDELEY_CITATION_'+str(uuid.uuid4()),citationItems=[item])
    d['manualOverride']={'isManuallyOverridden':False,'citeprocText':'','manualOverrideText':''}
    ks.encode(tag,d);s.find('w:sdtPr/w:id',NS).set(qn('val'),str(uuid.uuid4().int%2000000000+1))
    sp=paragraph('Sumber: diadaptasi dari Pressman ',center=True);sp.append(s)
    sp.append(paragraph('.').find('w:r',NS))
    for rr in sp.xpath('.//w:r',namespaces=NS):
        rp=rr.find('w:rPr',NS)
        if rp is None:rp=E.Element(qn('rPr'));rr.insert(0,rp)
        for x in rp.findall('w:sz',NS)+rp.findall('w:szCs',NS):rp.remove(x)
        E.SubElement(rp,qn('sz')).set(qn('val'),'20');E.SubElement(rp,qn('szCs')).set(qn('val'),'20')
    intro=paragraph(INTRO);E.SubElement(intro.find('w:pPr',NS),qn('keepNext'));E.SubElement(intro.find('w:pPr',NS),qn('keepLines'))
    # Italicize only the foreign method name, preserving normal surrounding prose.
    import koreksi_bahasa_20261013 as kb
    kb.italicize(intro,'incremental')
    parent=alurp.getparent();at=parent.index(alurp)
    for i,p in enumerate([intro,np,nc,sp]):parent.insert(at+i,p)

    tags=root.xpath('//w:sdt/w:sdtPr/w:tag[starts-with(@w:val,"MENDELEY_CITATION_v3_")]',namespaces=NS)
    result=ks.render([ks.decode(t)['citationItems'] for t in tags],OUT)
    for t,shown in zip(tags,result['citations']):
        dd=ks.decode(t);ts=t.getparent().getparent().xpath('./w:sdtContent//w:t',namespaces=NS)
        ts[0].text=shown
        for tt in ts[1:]:tt.text=''
        dd['manualOverride']['citeprocText']=shown;ks.encode(t,dd)
    ex=E.fromstring(data['word/webextensions/webextension1.xml'])
    prop=next(x for x in ex.iter() if x.get('name')=='MENDELEY_CITATIONS')
    prop.set('value',json.dumps([dict(ks.decode(t),citationTag=t.get(qn('val'))) for t in tags],ensure_ascii=False,separators=(',',':')))
    data['word/document.xml']=E.tostring(root,xml_declaration=True,encoding='UTF-8',standalone=True)
    data['word/_rels/document.xml.rels']=E.tostring(rels,xml_declaration=True,encoding='UTF-8',standalone=True)
    data['word/webextensions/webextension1.xml']=E.tostring(ex,xml_declaration=True,encoding='UTF-8',standalone=True)
    backup=OUT/path.name;assert not backup.exists();shutil.copy2(path,backup)
    shutil.copy2(path.with_suffix('.pdf'),OUT/path.with_suffix('.pdf').name)
    temp=path.with_suffix('.incremental-tmp')
    with ZipFile(temp,'w',ZIP_DEFLATED) as z:
        for i in infos:z.writestr(i,data[i.filename])
        z.writestr('word/media/incremental-20261013.png',IMAGE.read_bytes())
    with ZipFile(temp) as z:assert z.testzip() is None
    temp.replace(path)
    print(path.name,'gambar ditambahkan; sitasi',len(tags))

if __name__=='__main__':
    for stem in ks.STEMS:patch(BASE/(stem+'.docx'))
    md=BASE/'Draf Bab 3.md';t=md.read_text(encoding='utf-8');shutil.copy2(md,OUT/md.name)
    old='Alur penelitian ditunjukkan pada Gambar 3.1. Analisis kebutuhan dilakukan sekali untuk seluruh fitur, lalu tiga inkremen dijalankan berurutan sesuai ketergantungan fitur pada Tabel 1.1.'
    assert old in t
    section=INTRO.replace('model incremental','model *incremental*')+'\n\n**Gambar 3.1 Penerapan model incremental**\n\n![Penerapan model incremental](Gambar/Gambar 3.1 Penerapan model incremental.png)\n\nSumber: diadaptasi dari Pressman (2010, p.42).\n\n'+ALUR
    t=t.replace(old,section).replace('**Gambar 3.1 Alur penelitian** [akan digambar ulang sebagai gambar]','**Gambar 3.2 Alur penelitian**')
    md.write_text(t,encoding='utf-8')
    # Keep the old asset as an archived working file; provide the current number for the draft builder.
    for ext in ['png','puml']:
        shutil.copy2(BASE/f'Gambar/Gambar 3.1 Alur penelitian.{ext}',BASE/f'Gambar/Gambar 3.2 Alur penelitian.{ext}')
