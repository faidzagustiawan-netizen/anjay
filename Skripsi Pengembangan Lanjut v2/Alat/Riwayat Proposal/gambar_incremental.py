"""Gambar penerapan incremental pada proposal v2; adaptasi Pressman 2010 hlm.42."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).parents[1]
OUT = ROOT / 'Proposal/Gambar/Gambar 3.1 Penerapan model incremental.png'
S = 2
W, H = 1450, 1240
img = Image.new('RGB', (W*S,H*S), 'white')
d = ImageDraw.Draw(img)
fonts = {}
def font(size, bold=False):
    key=(size,bold)
    if key not in fonts:
        fonts[key]=ImageFont.truetype('C:/Windows/Fonts/calibrib.ttf' if bold else 'C:/Windows/Fonts/calibri.ttf',size*S)
    return fonts[key]
def box(x,y,w,h,fill='white'):
    d.rounded_rectangle((x*S,y*S,(x+w)*S,(y+h)*S),radius=8*S,fill=fill,outline='black',width=2*S)
def label(x,y,text,size=34,bold=False,anchor='mm'):
    d.text((x*S,y*S),text,font=font(size,bold),fill='black',anchor=anchor)
def lines(x,y,text,size=34,bold=False,line_height=44):
    for i,t in enumerate(text.split('\n')):label(x,y+i*line_height,t,size,bold)
def arrow(points):
    pts=[(x*S,y*S) for x,y in points]
    d.line(pts,fill='black',width=3*S,joint='curve')
    (x0,y0),(x1,y1)=points[-2:]
    if x1>x0:head=[(x1,y1),(x1-10,y1-6),(x1-10,y1+6)]
    elif x1<x0:head=[(x1,y1),(x1+10,y1-6),(x1+10,y1+6)]
    else:head=[(x1,y1),(x1-6,y1-10),(x1+6,y1-10)]
    d.polygon([(x*S,y*S) for x,y in head],fill='black')

box(24,18,1402,88,'#f2f2f2')
lines(W/2,45,'Analisis kebutuhan seluruh fitur (Bab 4)\nmenjadi dasar pengembangan tiga inkremen.',32,line_height=37)
titles=['Komunikasi','Perencanaan','Pemodelan','Konstruksi','Penyerahan']
details=['Penajaman\nkebutuhan\ndan masukan','Lingkup,\nprioritas, dan\nkasus uji',
         'Data,\nperilaku, dan\nantarmuka','Kode, uji\nblack box,\ndan regresi']
features=['F1 dan F2\nAkun per staf\nHak akses\nPenugasan\nproyek',
          'F3\nVerifikasi\nprogres',
          'F5 dan F4\nJejak audit\nPenghapusan\ndan pemulihan']
deliveries=['Produk inti\npada staging;\nevaluasi','Produk inti\nditambah F3;\nevaluasi',
            'Inkremen 1–2\n+ F5 dan F4;\nevaluasi']
ys=[145,490,835]; xs=[255,485,715,945,1175]; bw,bh=210,250
arrow([(360,106),(360,145)])
for n,y in enumerate(ys):
    box(24,y,207,bh,'#f2f2f2')
    label(127,y+34,f'INKREMEN {n+1}',34,True)
    lines(127,y+86,features[n],29,line_height=34)
    for j,x in enumerate(xs):
        box(x,y,bw,bh)
        label(x+bw/2,y+34,titles[j],32,True)
        d.line(((x+10)*S,(y+64)*S,(x+bw-10)*S,(y+64)*S),fill='black',width=S)
        lines(x+bw/2,y+111,details[j] if j<4 else deliveries[n],32,line_height=45)
        if j<4:arrow([(x+bw,y+bh/2),(xs[j+1],y+bh/2)])
    if n<2:
        label(815,y+bh+28,'Umpan balik untuk rencana inkremen berikutnya',30)
        arrow([(1385,y+bh/2),(1420,y+bh/2),(1420,y+bh+59),
               (360,y+bh+59),(360,ys[n+1])])
box(24,1133,1402,86,'#f2f2f2')
lines(W/2,1160,'Penyerahan dilakukan di lingkungan uji.\nInkremen selesai setelah uji dan regresi lulus serta evaluasi tercatat.',31,line_height=37)
OUT.parent.mkdir(parents=True,exist_ok=True)
img.save(OUT,dpi=(500,500))
print(OUT)
