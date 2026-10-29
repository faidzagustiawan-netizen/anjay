"""Gambar 3.1 Alur penelitian dalam dua kolom agar muat satu halaman bersama teksnya (revisi Bu Faiz no. 14).

Pemakaian (dari folder "Skripsi Pengembangan Lanjut v2"):
    python Alat/gambar_alur.py
Keluaran: Proposal/Gambar/Gambar 3.1 Alur penelitian.png
"""
import os

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon, Circle

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'Proposal', 'Gambar', 'Gambar 3.1 Alur penelitian.png')

plt.rcParams.update({'font.family': 'Calibri', 'mathtext.fontset': 'custom', 'mathtext.rm': 'Calibri',
                     'mathtext.it': 'Calibri:italic', 'font.size': 8.5})
W, H = 112, 92
fig = plt.figure(figsize=(14.4 / 2.54, 14.4 / 2.54 * H / W))
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis('off')
BW, BH = 42, 7.4      # ukuran kotak aktivitas
DW, DH = 30, 6.0      # ukuran belah ketupat
L, R = 24, 76         # pusat kolom kiri dan kanan
KW = dict(color='black', lw=0.8)


def kotak(x, y, teks, w=BW, h=BH):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle='round,pad=0,rounding_size=1.6',
                                fc='#f1f1f1', ec='black', lw=0.8))
    ax.text(x, y, teks, ha='center', va='center', linespacing=1.15)


def ketupat(x, y, teks):
    ax.add_patch(Polygon([(x - DW / 2, y), (x - DW / 2 + 2.5, y + DH / 2), (x + DW / 2 - 2.5, y + DH / 2),
                          (x + DW / 2, y), (x + DW / 2 - 2.5, y - DH / 2), (x - DW / 2 + 2.5, y - DH / 2)],
                         closed=True, fc='#f1f1f1', ec='black', lw=0.8))
    ax.text(x, y, teks, ha='center', va='center')


def garis(*titik, panah=True, label=None, pos=None):
    xs, ys = zip(*titik)
    ax.plot(xs[:-1] + (xs[-1],), ys, **KW) if not panah else ax.plot(xs[:-1], ys[:-1], **KW)
    if panah:
        ax.annotate('', xy=titik[-1], xytext=titik[-2], arrowprops=dict(arrowstyle='-|>', lw=0.8, color='black',
                                                                         shrinkA=0, shrinkB=0, mutation_scale=7))
    if label:
        ax.text(*pos, label, ha='left', va='center', fontsize=8)


# Kolom kiri: tahap yang dikerjakan satu kali, lalu inkremen
yk = [86, 76.5, 66, 55.5, 44.5, 33.5, 23, 11.5]
ax.add_patch(Circle((L, 90), 1.4, color='black'))
kotak(L, yk[1], 'Studi pustaka dan penelaahan sistem\nberjalan (basis data, dokumen, kode)')
kotak(L, yk[2], 'Draf BPMN $\\mathit{as}$-$\\mathit{is}$ dan matriks\nhak akses saat ini')
kotak(L, yk[3], 'Kunjungan 1: wawancara konfirmasi\nproses bisnis dan kebutuhan')
kotak(L, yk[4], 'Analisis kebutuhan: BPMN $\\mathit{to}$-$\\mathit{be}$, matriks\nhak akses, kebutuhan, $\\mathit{use\\ case}$\n(tinjauan daring oleh pengawas)', h=9.4)
kotak(L, yk[5], 'Inkremen $\\mathit{n}$: perancangan, implementasi,\npengujian $\\mathit{white\\ box}$ dan $\\mathit{black\\ box}$')
ketupat(L, yk[6], 'Seluruh kasus uji lulus?')
kotak(L, yk[7], 'Perbaikan', w=20, h=5.6)

garis((L, 88.6), (L, yk[1] + BH / 2))
garis((L, yk[1] - BH / 2), (L, yk[2] + BH / 2))
garis((L, yk[2] - BH / 2), (L, yk[3] + BH / 2))
garis((L, yk[3] - BH / 2), (L, yk[4] + 4.7))
garis((L, yk[4] - 4.7), (L, yk[5] + BH / 2))
garis((L, yk[5] - BH / 2), (L, yk[6] + DH / 2))
garis((L, yk[6] - DH / 2), (L, yk[7] + 2.8), label='Tidak', pos=(L + 1, yk[6] - DH / 2 - 2))
garis((L - 10, yk[7]), (1.5, yk[7]), (1.5, yk[6]), (L - DW / 2, yk[6]))

# Kolom kanan: evaluasi, uji terima, perbandingan, kesimpulan
yr = [76.5, 65, 54, 44, 35, 28]
kotak(R, yr[0], 'Evaluasi inkremen oleh pembimbing\n(inkremen 1 juga oleh pengawas\npada kunjungan 2)', h=9.4)
ketupat(R, yr[1], 'Inkremen terakhir?')
kotak(R, yr[2], 'Kunjungan 3: uji terima per peran', h=6)
kotak(R, yr[3], 'Analisis perbandingan sebelum\ndan sesudah', h=6.6)
kotak(R, yr[4], 'Kesimpulan dan saran', h=6)
ax.add_patch(Circle((R, yr[5]), 1.9, fc='white', ec='black', lw=0.8))
ax.add_patch(Circle((R, yr[5]), 1.2, color='black'))

# "Ya" dari kolom kiri melingkar lewat tepi kanan ke puncak kolom kanan
garis((L + DW / 2, yk[6]), (W - 2, yk[6]), (W - 2, 86), (R, 86), (R, yr[0] + 4.7),
      label='Ya', pos=(L + DW / 2 + 1, yk[6] + 1.6))
# "Belum" kembali ke kotak inkremen
garis((R - DW / 2, yr[1]), (50.5, yr[1]), (50.5, yk[5]), (L + BW / 2, yk[5]),
      label='Belum', pos=(R - DW / 2 - 9.5, yr[1] + 1.6))
garis((R, yr[0] - 4.7), (R, yr[1] + DH / 2))
garis((R, yr[1] - DH / 2), (R, yr[2] + 3), label='Ya', pos=(R + 1, yr[1] - DH / 2 - 1.8))
garis((R, yr[2] - 3), (R, yr[3] + 3.3))
garis((R, yr[3] - 3.3), (R, yr[4] + 3))
garis((R, yr[4] - 3), (R, yr[5] + 1.9))

fig.savefig(OUT, dpi=300, facecolor='white')
print('tersimpan:', OUT)
