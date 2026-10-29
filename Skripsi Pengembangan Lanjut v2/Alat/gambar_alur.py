"""Gambar 3.1 Alur penelitian: satu kolom, label tahap umum, satu putaran inkremen.

Setiap kotak punya subbab sendiri di Bab 3 (3.4 sampai 3.11).
Pemakaian (dari folder "Skripsi Pengembangan Lanjut v2"):
    python Alat/gambar_alur.py
Keluaran: Proposal/Gambar/Gambar 3.1 Alur penelitian.png
"""
import os

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse, FancyBboxPatch, Polygon, Rectangle

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'Proposal', 'Gambar', 'Gambar 3.1 Alur penelitian.png')

plt.rcParams.update({'font.family': 'Calibri', 'font.size': 9})
W, H = 100, 117                     # satuan milimeter
fig = plt.figure(figsize=(W / 25.4, H / 25.4))
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis('off')
X, BW, BH = 48, 46, 5.4             # pusat kolom dan ukuran kotak
DW, DH = 46, 7.4                    # ukuran belah ketupat
TW, TH = 22, 5.4                    # ukuran terminator Mulai/Selesai
P = 7.6                             # jarak antarpusat simpul
KW = dict(color='black', lw=0.8)


def kotak(y, teks):
    ax.add_patch(FancyBboxPatch((X - BW / 2, y - BH / 2), BW, BH, boxstyle='round,pad=0,rounding_size=1.2',
                                fc='#f1f1f1', ec='black', lw=0.8))
    ax.text(X, y, teks, ha='center', va='center')


def terminator(y, teks):
    ax.add_patch(Ellipse((X, y), TW, TH, fc='white', ec='black', lw=0.8))
    ax.text(X, y, teks, ha='center', va='center')


def ketupat(y, teks):
    ax.add_patch(Polygon([(X - DW / 2, y), (X, y + DH / 2), (X + DW / 2, y), (X, y - DH / 2)],
                         closed=True, fc='#f1f1f1', ec='black', lw=0.8))
    ax.text(X, y, teks, ha='center', va='center')


def panah(*titik):
    xs, ys = zip(*titik)
    ax.plot(xs[:-1], ys[:-1], **KW)
    ax.annotate('', xy=titik[-1], xytext=titik[-2],
                arrowprops=dict(arrowstyle='-|>', lw=0.8, color='black', shrinkA=0, shrinkB=0, mutation_scale=7))


simpul = [('t', 'Mulai'), ('k', 'Identifikasi Masalah'), ('k', 'Studi Literatur'), ('k', 'Pengumpulan Data'),
          ('k', 'Analisis Kebutuhan'), ('k', 'Perancangan'), ('k', 'Implementasi'), ('k', 'Pengujian'),
          ('k', 'Evaluasi Inkremen'), ('d', 'Inkremen terakhir?'), ('k', 'Uji Terima'),
          ('k', 'Analisis Perbandingan'), ('k', 'Penarikan Kesimpulan'), ('t', 'Selesai')]
tinggi = {'t': TH, 'k': BH, 'd': DH}
jarak = [P] * (len(simpul) - 1)
jarak[4] = P + 2.5                  # ruang bingkai di atas Perancangan
jarak[8] = P + 0.8                  # belah ketupat lebih tinggi
jarak[9] = P + 3.5                  # ruang bingkai dan label Ya di bawah keputusan
ys = [H - 4]
for j in jarak:
    ys.append(ys[-1] - j)

for (jenis, teks), y in zip(simpul, ys):
    {'t': terminator, 'k': kotak, 'd': ketupat}[jenis](y, teks)
for i in range(len(simpul) - 1):
    panah((X, ys[i] - tinggi[simpul[i][0]] / 2), (X, ys[i + 1] + tinggi[simpul[i + 1][0]] / 2))

# Bingkai putus-putus untuk tahap yang diulang setiap inkremen (Perancangan sampai keputusan)
atas, bawah = ys[5] + BH / 2 + 2.6, ys[9] - DH / 2 - 2.0
ax.add_patch(Rectangle((X - DW / 2 - 13, bawah), DW + 13 + 19, atas - bawah, fill=False, ec='black', lw=0.7, ls=(0, (4, 2))))
ax.text(X + DW / 2 + 9.5, (atas + bawah) / 2, 'Diulang\nsetiap\ninkremen', ha='center', va='center', fontsize=8)

# "Belum": kembali ke Perancangan lewat sisi kiri
xb = X - DW / 2 - 10
panah((X - DW / 2, ys[9]), (xb, ys[9]), (xb, ys[5]), (X - BW / 2, ys[5]))
ax.text(xb + 1, ys[9] + 1.6, 'Belum', ha='left', va='center', fontsize=8)
ax.text(X + 1.2, bawah - 0.5, 'Ya', ha='left', va='top', fontsize=8)

fig.savefig(OUT, dpi=300, facecolor='white')
print('tersimpan:', OUT)
