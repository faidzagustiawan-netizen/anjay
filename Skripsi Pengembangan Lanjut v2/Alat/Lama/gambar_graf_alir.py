"""Gambar 3.2 Contoh graf alir fungsi pemeriksaan hak akses (ilustrasi perhitungan kompleksitas siklomatis).

Pemakaian (dari folder "Skripsi Pengembangan Lanjut v2"):
    python Alat/gambar_graf_alir.py
Keluaran: Proposal/Gambar/Gambar 3.2 Contoh graf alir fungsi pemeriksaan hak akses.png
"""
import os

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'Proposal', 'Gambar', 'Gambar 3.2 Contoh graf alir fungsi pemeriksaan hak akses.png')

plt.rcParams.update({'font.family': 'Calibri', 'font.size': 9})
W, H = 120, 82                      # milimeter
fig = plt.figure(figsize=(W / 25.4, H / 25.4))
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis('off')
RAD = 3.6

# Simpul: nomor -> (x, y, keterangan, predikat?)
X = 52
simpul = {
    1: (X, 76, 'Terima permintaan aksi', False),
    2: (X, 64, 'Peran memiliki izin aksi?', True),
    3: (X, 52, 'Staf ditugaskan ke proyek?', True),
    4: (X, 40, 'Hapus data milik staf lain?', True),
    5: (X, 26, 'Izinkan aksi', False),
    6: (X + 34, 40, 'Tolak aksi', False),
    7: (X + 12, 9, 'Kembalikan hasil', False),
}
sisi = [(1, 2, ''), (2, 3, 'ya'), (2, 6, 'tidak'), (3, 4, 'ya'), (3, 6, 'tidak'),
        (4, 5, 'tidak'), (4, 6, 'ya'), (5, 7, ''), (6, 7, '')]

for n, (x, y, ket, pred) in simpul.items():
    ax.add_patch(Circle((x, y), RAD, fc='#d9d9d9' if pred else 'white', ec='black', lw=0.9))
    ax.text(x, y, str(n), ha='center', va='center', fontsize=10, weight='bold')
    if n == 6:
        ax.text(x + RAD + 1.5, y, ket, ha='left', va='center')
    elif n == 7:
        ax.text(x + RAD + 1.5, y, ket, ha='left', va='center')
    else:
        ax.text(x - RAD - 2, y, ket, ha='right', va='center')

for a, b, lab in sisi:
    (x1, y1, *_), (x2, y2, *_) = simpul[a], simpul[b]
    dx, dy = x2 - x1, y2 - y1
    d = (dx * dx + dy * dy) ** 0.5
    ux, uy = dx / d, dy / d
    ax.annotate('', xy=(x2 - ux * RAD, y2 - uy * RAD), xytext=(x1 + ux * RAD, y1 + uy * RAD),
                arrowprops=dict(arrowstyle='-|>', lw=0.9, color='black', shrinkA=0, shrinkB=0, mutation_scale=8))
    if lab:
        if b == 6:   # label dekat simpul asal, di atas garis
            t = 0.5 if a == 4 else 0.28
            ax.text(x1 + t * dx, y1 + t * dy + 1.4, lab, ha='center', va='bottom', fontsize=8, style='italic')
        else:
            ax.text((x1 + x2) / 2 + 1.5, (y1 + y2) / 2, lab, ha='left', va='center', fontsize=8, style='italic')

# Legenda
ax.add_patch(Circle((6, 6), 2.2, fc='#d9d9d9', ec='black', lw=0.8))
ax.text(10, 6, 'simpul predikat', ha='left', va='center', fontsize=8)

fig.savefig(OUT, dpi=300, facecolor='white')
print('tersimpan:', OUT)
