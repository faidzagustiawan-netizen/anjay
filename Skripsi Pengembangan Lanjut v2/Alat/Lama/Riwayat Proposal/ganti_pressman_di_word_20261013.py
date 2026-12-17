"""Patch only the requested figure in the live Word document, keeping user edits."""
from pathlib import Path
import shutil, json
import pythoncom
import win32com.client
import gunakan_gambar_pressman_20261013 as gp

BASE=Path(__file__).parent
word=win32com.client.GetActiveObject('Word.Application')
main=next(d for d in word.Documents if str(d.FullName).lower()==str(BASE/'Proposal Skripsi v2 - sitasi Mendeley.docx').lower())
before_controls=main.ContentControls.Count
main.Save()  # Preserve the user's existing edits before making the figure change.
shutil.copy2(Path(main.FullName),gp.OUT/'Proposal memuat suntingan Word - sebelum ganti gambar.docx')

def replace_in_range(range_,old,new):
    r=range_.Duplicate
    r.Find.ClearFormatting()
    assert r.Find.Execute(FindText=old,Forward=True,Wrap=0,Format=False,MatchCase=True),old
    r.Text=new
    return r

paras=list(main.Paragraphs)
intro=next(p for p in paras if p.Range.Text.startswith('Gambar 3.1 menunjukkan penerapan'))
caption=next(p for p in paras if p.Range.Text.startswith('Gambar 3.1 Penerapan model incremental') and p.Style.NameLocal.lower()=='caption')
source=next(p for p in paras if p.Range.Text.startswith('Sumber: diadaptasi dari Pressman '))
old_shape=max((s for s in main.InlineShapes if s.Range.Start<caption.Range.Start),key=lambda s:s.Range.Start)
assert 'inkremen' in old_shape.AlternativeText.lower(),old_shape.AlternativeText
old_width=old_shape.Width
place=old_shape.Range.Duplicate

word.UndoRecord.StartCustomRecord('Ganti gambar dengan Figure 2.5 Pressman')
try:
    r=intro.Range.Duplicate;r.End-=1;r.Text=gp.INTRO
    replace_in_range(intro.Range,'incremental','incremental').Font.Italic=True
    new_title=replace_in_range(caption.Range,'Penerapan model incremental','Model incremental')
    replace_in_range(new_title,'incremental','incremental').Font.Italic=True
    replace_in_range(source.Range,'Sumber: diadaptasi dari Pressman ','Sumber: Pressman ')
    tail=main.Range(source.Range.End-2,source.Range.End-1)
    assert tail.Text=='.';tail.Text=', Figure 2.5.'
    old_shape.Delete();place.Collapse(1)
    new_shape=main.InlineShapes.AddPicture(str(gp.ASSET),False,True,place)
    new_shape.LockAspectRatio=-1;new_shape.Width=old_width
    new_shape.AlternativeText='Model incremental asli: Figure 2.5, Pressman 2010 halaman 42; diambil langsung dari PDF sumber.'
finally:
    word.UndoRecord.EndCustomRecord()
assert main.ContentControls.Count==before_controls, 'A citation/content control was lost'
main.Repaginate();main.Fields.Update()
for toc in main.TablesOfContents:toc.Update()
for tof in main.TablesOfFigures:tof.Update()
main.Repaginate()
for toc in main.TablesOfContents:toc.UpdatePageNumbers()
for tof in main.TablesOfFigures:tof.UpdatePageNumbers()
main.Save();main.ExportAsFixedFormat(str(Path(main.FullName).with_suffix('.pdf')),17)
print(main.Name,'live edits preserved; exported pages=',main.ComputeStatistics(2))

other=BASE/'Proposal Skripsi v2 - sitasi Mendeley - pedoman Filkom.docx'
assert not any(str(d.FullName).lower()==str(other).lower() for d in word.Documents), 'Second document is also open'
gp.patch(other)
missing=pythoncom.Missing
doc=word.Documents.Open(str(other),False,False,False,missing,missing,False,missing,missing,missing,missing,False)
try:
    doc.Repaginate();doc.Fields.Update()
    for toc in doc.TablesOfContents:toc.Update()
    for tof in doc.TablesOfFigures:tof.Update()
    doc.Repaginate()
    for toc in doc.TablesOfContents:toc.UpdatePageNumbers()
    for tof in doc.TablesOfFigures:tof.UpdatePageNumbers()
    doc.Save();doc.ExportAsFixedFormat(str(other.with_suffix('.pdf')),17)
    print(doc.Name,'exported pages=',doc.ComputeStatistics(2))
finally:
    doc.Close(0)  # Only close the hidden document opened by this script.

md=BASE/'Draf Bab 3.md';shutil.copy2(md,gp.OUT/md.name);t=md.read_text(encoding='utf-8')
old=next(x for x in t.splitlines() if x.startswith('Gambar 3.1 menunjukkan penerapan'))
t=t.replace(old,gp.INTRO.replace('model incremental','model *incremental*'))
t=t.replace('**Gambar 3.1 Penerapan model incremental**','**Gambar 3.1 Model incremental**')
t=t.replace('![Penerapan model incremental](Gambar/Gambar 3.1 Penerapan model incremental.png)','![Model incremental asli Pressman](Gambar/Gambar 3.1 Model incremental.png)')
t=t.replace('Sumber: diadaptasi dari Pressman (2010, p.42).','Sumber: Pressman (2010, p.42), Figure 2.5.')
md.write_text(t,encoding='utf-8')
