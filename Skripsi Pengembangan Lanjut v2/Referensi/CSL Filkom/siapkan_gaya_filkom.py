from pathlib import Path
from lxml import etree as E

ROOT = Path(__file__).parent
NS = 'http://purl.org/net/xbiblio/csl'
N = {'c': NS}
q = lambda s: '{'+NS+'}'+s
x = E.parse(str(ROOT.parent/'harvard-anglia-ruskin-university-original.csl')).getroot()
info = x.find('c:info', N)
info.find('c:title', N).text = 'Harvard-Anglia - FILKOM UB v3.0 (Indonesia)'
info.find('c:title-short', N).text = 'Harvard FILKOM UB'
style_url = 'https://csl.mendeley.com/styles/816695391/filkom-ub-harvard-anglia-indonesia'
info.find('c:id', N).text = style_url
info.find('c:link[@rel="self"]', N).set('href', style_url)
info.find('c:summary', N).text = 'Adaptasi bahasa Indonesia dan format peraturan/standar berdasarkan Panduan Skripsi FILKOM UB v3.0, bagian 3.6.6.3. Diturunkan dari Harvard Anglia Ruskin; atribusi dan lisensi asli dipertahankan.'
info.find('c:updated', N).text = '2026-10-12T00:00:00+07:00'
terms = x.find('c:locale/c:terms', N)
for name, value in [('and','dan'),('available at','tersedia di'),('accessed','diakses'),('in','dalam')]:
    E.SubElement(terms,q('term'),name=name).text=value
months=['Januari','Februari','Maret','April','Mei','Juni','Juli','Agustus','September','Oktober','November','Desember']
for i,value in enumerate(months,1):
    E.SubElement(terms,q('term'),name=f'month-{i:02}',form='long').text=value

primary=x.find('c:macro[@name="primary-title"]/c:choose',N)
report=E.Element(q('else-if'),type='report')
group=E.SubElement(report,q('group'),delimiter=' - ')
report_number=E.SubElement(group,q('choose'))
present=E.SubElement(report_number,q('if'),variable='number')
E.SubElement(present,q('text'),variable='number')
legacy=E.SubElement(report_number,q('else'))
E.SubElement(legacy,q('text'),variable='issue')
E.SubElement(group,q('text'),variable='title',attrib={'font-style':'italic'})
primary.insert(len(primary)-1,report)

locator=x.find('c:macro[@name="locator"]/c:choose',N)
law=E.Element(q('else-if'),type='legislation bill',match='any')
E.SubElement(law,q('text'),macro='publisher',suffix='.')
locator.insert(1,law)

# One pair of layout parentheses encloses the complete citation cluster,
# including citation-item prefixes (secondary references). Legal references
# use Mendeley's native author-only mode to preserve their narrative form.
citation=x.find('c:citation/c:layout',N)
original=list(citation)[0]
citation.remove(original)
citation.set('prefix','(');citation.set('suffix',')')
choose=E.SubElement(citation,q('choose'))
law=E.SubElement(choose,q('if'),type='legislation bill',match='any')
legal_macro=E.Element(q('macro'),name='short-law')
x.insert(list(x).index(x.find('c:citation',N)),legal_macro)
legal_choose=E.SubElement(legal_macro,q('choose'))
short=E.SubElement(legal_choose,q('if'),variable='title-short')
E.SubElement(short,q('text'),variable='title-short')
number=E.SubElement(legal_choose,q('else-if'),variable='number')
legal_group=E.SubElement(number,q('group'),delimiter=' Tahun ')
E.SubElement(legal_group,q('text'),variable='number',prefix='Undang-Undang Nomor ')
E.SubElement(legal_group,q('date'),variable='issued').append(E.Element(q('date-part'),name='year'))
fallback=E.SubElement(legal_choose,q('else'))
E.SubElement(fallback,q('text'),variable='title')
names=E.SubElement(law,q('names'),variable='author')
E.SubElement(names,q('name'),form='short')
substitute=E.SubElement(names,q('substitute'))
E.SubElement(substitute,q('text'),macro='short-law')
other=E.SubElement(choose,q('else'))
other.append(original)

# Legislation begins with its complete title, not an anonymous-author token.
bib=x.find('c:bibliography/c:layout',N)
ordinary=list(bib)
for c in ordinary:bib.remove(c)
choose=E.SubElement(bib,q('choose'))
law=E.SubElement(choose,q('if'),type='legislation bill',match='any')
g=E.SubElement(law,q('group'),delimiter='. ')
E.SubElement(g,q('text'),variable='title',attrib={'font-style':'italic'})
E.SubElement(g,q('text'),macro='publisher')
other=E.SubElement(choose,q('else'))
for c in ordinary:other.append(c)

out=ROOT/'filkom-harvard-anglia-id.csl'
out.write_bytes(E.tostring(x,xml_declaration=True,encoding='utf-8',pretty_print=True))
print(out)
