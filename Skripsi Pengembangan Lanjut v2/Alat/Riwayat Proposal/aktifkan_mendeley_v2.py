from pathlib import Path
from copy import deepcopy
import json, re, uuid, base64, zipfile, difflib, unicodedata, time
from lxml import etree as E

ROOT = Path(__file__).parent
W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
N = {'w': W}
WE = 'http://schemas.microsoft.com/office/webextensions/webextension/2010/11'
qn = lambda name: '{' + W + '}' + name
text = lambda el: ''.join(el.xpath('.//w:t/text()', namespaces=N))
records = json.loads((ROOT/'mendeley-reference-records.json').read_text(encoding='utf-8'))
seed = json.loads((ROOT/'mendeley-citation-seed.json').read_text(encoding='utf-8'))
mapping = json.loads((ROOT/'pemetaan-sitasi-mendeley-v2.json').read_text(encoding='utf-8'))
bib = (ROOT.parent/'Referensi/referensi-v2.bib').read_text(encoding='utf-8')

def braced_value(entry, field):
    m = re.search(r'\b'+field+r'\s*=\s*\{', entry)
    if not m: return ''
    start=m.end(); depth=1; end=start
    while depth:
        c=entry[end]; depth += (c=='{') - (c=='}'); end+=1
    return entry[start:end-1]

def norm(s):
    return re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFKD',s.lower()))

entries={}
for m in re.finditer(r'@\w+\{([^,]+),',bib):
    end=bib.find('\n@',m.end())
    entries[m.group(1)]=bib[m.start():end if end>=0 else len(bib)]
bykey={}
for key,entry in entries.items():
    title=braced_value(entry,'title').replace('{','').replace('}','')
    candidates=sorted(records,key=lambda r:difflib.SequenceMatcher(None,norm(title),norm(r['title'])).ratio(),reverse=True)
    score=difflib.SequenceMatcher(None,norm(title),norm(candidates[0]['title'])).ratio()
    assert score>.96,(key,score)
    bykey[key]=candidates[0]

def itemdata(key):
    r=bykey[key]
    d={'type':{'journal':'article-journal','book':'book','report':'report','conference_proceedings':'paper-conference'}.get(r['type'],'article'),'id':r['id'],'title':r['title'],'issued':{'date-parts':[[r['year']]]}}
    for src,dst in [('source','container-title'),('pages','page'),('issue','issue'),('volume','volume'),('publisher','publisher'),('city','publisher-place'),('edition','edition')]:
        if r.get(src): d[dst]=r[src]
    if r.get('institution'): d['publisher']=r['institution']
    if r.get('identifiers',{}).get('doi'):d['DOI']=r['identifiers']['doi']
    if r.get('websites'):d['URL']=r['websites'][0]
    if r.get('authors'):
        d['author']=[{'family':a.get('last_name',''),'given':a.get('first_name',''),'parse-names':False,'dropping-particle':'','non-dropping-particle':''} for a in r['authors']]
    if r.get('editors'):
        d['editor']=[{'family':a.get('last_name',''),'given':a.get('first_name','')} for a in r['editors']]
    d['container-title-short']=''
    return d

citations=[]
def control(keys, visible, rpr, narrative=False, locator=None, prefix=None, override=False):
    data={'citationID':'MENDELEY_CITATION_'+str(uuid.uuid4()),'properties':{'noteIndex':0},'isEdited':False,'manualOverride':{'isManuallyOverridden':override,'citeprocText':visible,'manualOverrideText':visible if override else ''},'citationItems':[]}
    for key in keys:
        item={'id':bykey[key]['id'],'itemData':itemdata(key),'isTemporary':False,'suppress-author':narrative,'composite':False,'author-only':False}
        if locator:item.update({'locator':locator,'label':'page'})
        if prefix:item['prefix']=prefix
        data['citationItems'].append(item)
    tag='MENDELEY_CITATION_v3_'+base64.b64encode(json.dumps(data,ensure_ascii=False,separators=(',',':')).encode()).decode()
    s=E.Element(qn('sdt'));pr=E.SubElement(s,qn('sdtPr'));E.SubElement(pr,qn('tag')).set(qn('val'),tag);E.SubElement(pr,qn('id')).set(qn('val'),str(uuid.uuid4().int%2000000000+1))
    content=E.SubElement(s,qn('sdtContent'));run=E.SubElement(content,qn('r'))
    if rpr is not None:run.append(deepcopy(rpr))
    t=E.SubElement(run,qn('t'));t.set('{http://www.w3.org/XML/1998/namespace}space','preserve');t.text=visible
    citations.append(dict(data,citationTag=tag))
    return s

def splitrun(run, value):
    new=deepcopy(run)
    for child in list(new):
        if child.tag != qn('rPr'):new.remove(child)
    t=E.SubElement(new,qn('t'));t.set('{http://www.w3.org/XML/1998/namespace}space','preserve');t.text=value
    return new

def replace_range(p, start, end, maker):
    pos=0; touched=[]
    for child in p:
        s=text(child)
        if s and pos<end and pos+len(s)>start:touched.append((child,pos,s))
        pos+=len(s)
    assert touched and all(c.tag==qn('r') for c,_,_ in touched),(start,end,text(p))
    first,fpos,ft=touched[0];last,lpos,lt=touched[-1];at=p.index(first);rpr=first.find('w:rPr',N)
    parts=[]
    if start>fpos:parts.append(splitrun(first,ft[:start-fpos]))
    parts.append(maker(rpr))
    if end<lpos+len(lt):parts.append(splitrun(last,lt[end-lpos:]))
    for c,_,_ in touched:p.remove(c)
    for c in reversed(parts):p.insert(at,c)

# Use the unmodified manuscript for exact textual positions, and the converted
# Word package for its current compatibility settings and real add-in properties.
with zipfile.ZipFile(ROOT/'Proposal Skripsi v2.docx') as z:package={f:z.read(f) for f in z.namelist()}
with zipfile.ZipFile(ROOT/'Proposal Skripsi v2 - sebelum Mendeley 20261012.docx') as z:
    original=E.fromstring(z.read('word/document.xml'))
x=deepcopy(original);ps=x.findall('.//w:body//w:p',N)
jobs={}
for m in mapping:
    p=ps[m['paragraph']];assert text(p)==m['context']
    start,end=m['start'],m['end'];visible=m['citation'];narrative=not visible.startswith('(')
    if narrative:
        cut=visible.index('(');start+=cut;visible=visible[cut:]
    loc=re.search(r'\bp{1,2}\.([\d-]+)',visible)
    prefix='Lehman, 1997 disitasi dalam ' if 'disitasi dalam' in visible else None
    jobs.setdefault(m['paragraph'],[]).append((start,end,m['keys'],visible,narrative,loc.group(1) if loc else None,prefix,False))

# Legal references already named in the manuscript retain their exact prose.
# Mendeley's manual override records their source while preserving that wording.
for pi,p in enumerate(ps):
    t=text(p)
    if t=='DAFTAR REFERENSI':break
    for m in re.finditer(r'Undang-Undang Nomor (27 Tahun 2022|8 Tahun 1999)',t):
        key='uu27-2022' if m.group(1).startswith('27') else 'uu8-1999'
        jobs.setdefault(pi,[]).append((m.start(),m.end(),[key],m.group(),False,None,None,True))

for pi,group in jobs.items():
    for start,end,keys,visible,narrative,locator,prefix,override in sorted(group,reverse=True):
        replace_range(ps[pi],start,end,lambda rpr,k=keys,v=visible,n=narrative,l=locator,f=prefix,o=override:control(k,v,rpr,n,l,f,o))
    assert text(ps[pi])==text(original.findall('.//w:body//w:p',N)[pi]),pi

# Order the add-in's document settings exactly like the actual content controls.
byid={c['citationID']:c for c in citations};ordered=[]
for s in x.findall('.//w:sdt',N):
    tag=s.find('w:sdtPr/w:tag',N).get(qn('val'));d=json.loads(base64.b64decode(tag.split('_v3_')[1]));ordered.append(byid[d['citationID']])
we=E.fromstring(package['word/webextensions/webextension1.xml']);props=we.find('{'+WE+'}properties')
for prop in props:
    if prop.get('name')=='MENDELEY_CITATIONS':prop.set('value',json.dumps(ordered,ensure_ascii=False,separators=(',',':')))
    if prop.get('name')=='MENDELEY_BIBLIOGRAPHY_IS_DIRTY':prop.set('value','true')
    if prop.get('name')=='MENDELEY_BIBLIOGRAPHY_LAST_MODIFIED':prop.set('value',str(int(time.time()*1000)))
package['word/webextensions/webextension1.xml']=E.tostring(we,xml_declaration=True,encoding='UTF-8',standalone=True)

body=x.find('w:body',N);direct=body.findall('w:p',N)
begin=next(i for i,p in enumerate(direct) if text(p)=='DAFTAR REFERENSI')
end=next(i for i,p in enumerate(direct[begin+1:],begin+1) if text(p)=='LEMBAR KONFIRMASI PROSES BISNIS DAN KEBUTUHAN')
refs=direct[begin+1:end]
placeholder=deepcopy(refs[0])
for c in list(placeholder):
    if c.tag!=qn('pPr'):placeholder.remove(c)
rr=E.SubElement(placeholder,qn('r'));E.SubElement(rr,qn('t')).text='MENDELEY_BIBLIOGRAPHY_INSERT_HERE'
at=body.index(refs[0])
for p in refs:body.remove(p)
body.insert(at,placeholder)
package['word/document.xml']=E.tostring(x,xml_declaration=True,encoding='UTF-8',standalone=True)
out=ROOT/'Proposal Skripsi v2 - sitasi Mendeley.docx'
if out.exists():
    with zipfile.ZipFile(out) as existing:
        if b'MENDELEY_BIBLIOGRAPHY' in existing.read('word/document.xml'):
            raise RuntimeError('Output already contains a Word-validated Mendeley bibliography; use a new output filename.')
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
    for f,b in package.items():z.writestr(f,b)
print('Active citations:',len(ordered),'unique sources:',len({i['id'] for c in ordered for i in c['citationItems']}),'locators:',sum(bool(i.get('locator')) for c in ordered for i in c['citationItems']))
print('Original prose preserved in all citation paragraphs. Output:',out)
print('All source IDs are from the 46 references imported into the user library.')
