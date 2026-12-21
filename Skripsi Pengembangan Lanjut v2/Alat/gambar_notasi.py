"""Ikon notasi BPMN dan UML untuk kolom simbol pada tabel notasi Bab 2.

Digambar ulang mengikuti bentuk pada OMG (2013) Tabel 7.1 dan OMG (2017) bab 9, 11, 17, dan 18.
Pemakaian (dari folder "Skripsi Pengembangan Lanjut v2"):
    python Alat/gambar_notasi.py
Keluaran: Proposal/Gambar/Notasi/<nama>.png, lebar 2,6 cm.
"""
import os

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Ellipse, FancyBboxPatch, Polygon, Rectangle

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'Proposal', 'Gambar', 'Notasi')
os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({'font.family': 'Calibri', 'font.size': 7})
W, H = 26, 12          # milimeter
LW = 0.8


def kanvas():
    fig = plt.figure(figsize=(W / 25.4, H / 25.4))
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis('off'); ax.set_aspect('equal')
    return fig, ax


def simpan(fig, nama):
    fig.savefig(os.path.join(OUT, nama + '.png'), dpi=300, facecolor='white')
    plt.close(fig)


def panah(ax, a, b, gaya='-|>', ls='-', isi=True):
    ax.annotate('', xy=b, xytext=a, arrowprops=dict(arrowstyle=gaya, lw=LW, color='black', ls=ls,
                                                    shrinkA=0, shrinkB=0, mutation_scale=8,
                                                    fc='black' if isi else 'white'))


def orang(ax, x, y, s=1.0):
    ax.add_patch(Circle((x, y + 3.2 * s), 1.0 * s, fill=False, lw=LW))
    ax.plot([x, x], [y + 2.2 * s, y - 0.6 * s], 'k-', lw=LW)
    ax.plot([x - 1.6 * s, x + 1.6 * s], [y + 1.5 * s, y + 1.5 * s], 'k-', lw=LW)
    ax.plot([x, x - 1.4 * s], [y - 0.6 * s, y - 2.8 * s], 'k-', lw=LW)
    ax.plot([x, x + 1.4 * s], [y - 0.6 * s, y - 2.8 * s], 'k-', lw=LW)


def segitiga_kosong(ax, ujung, arah=1):
    x, y = ujung
    ax.add_patch(Polygon([(x, y), (x - 2.2 * arah, y + 1.3), (x - 2.2 * arah, y - 1.3)], closed=True,
                         fc='white', ec='black', lw=LW))


def ketupat_ujung(ax, ujung, isi):
    x, y = ujung
    ax.add_patch(Polygon([(x, y), (x + 1.8, y + 1.1), (x + 3.6, y), (x + 1.8, y - 1.1)], closed=True,
                         fc='black' if isi else 'white', ec='black', lw=LW))


cy = H / 2

# ------------------------------------------------------------------ BPMN
for nama, tebal, ganda in [('bpmn_start', 0.8, False), ('bpmn_intermediate', 0.8, True), ('bpmn_end', 2.4, False)]:
    fig, ax = kanvas()
    ax.add_patch(Circle((W / 2, cy), 3.6, fill=False, lw=tebal))
    if ganda:
        ax.add_patch(Circle((W / 2, cy), 2.9, fill=False, lw=0.8))
    simpan(fig, nama)

fig, ax = kanvas()
ax.add_patch(FancyBboxPatch((4, 2), 18, 8, boxstyle='round,pad=0,rounding_size=1.5', fc='white', ec='black', lw=LW))
ax.text(W / 2, cy, 'Nama tugas', ha='center', va='center')
simpan(fig, 'bpmn_task')

for nama, tanda in [('bpmn_xor', 'x'), ('bpmn_and', '+')]:
    fig, ax = kanvas()
    ax.add_patch(Polygon([(W / 2 - 4.6, cy), (W / 2, cy + 4.6), (W / 2 + 4.6, cy), (W / 2, cy - 4.6)], closed=True,
                         fill=False, lw=LW))
    if tanda == 'x':
        ax.plot([W / 2 - 1.6, W / 2 + 1.6], [cy - 1.6, cy + 1.6], 'k-', lw=1.6)
        ax.plot([W / 2 - 1.6, W / 2 + 1.6], [cy + 1.6, cy - 1.6], 'k-', lw=1.6)
    else:
        ax.plot([W / 2 - 2.2, W / 2 + 2.2], [cy, cy], 'k-', lw=1.6)
        ax.plot([W / 2, W / 2], [cy - 2.2, cy + 2.2], 'k-', lw=1.6)
    simpan(fig, nama)

fig, ax = kanvas(); panah(ax, (2, cy), (24, cy)); simpan(fig, 'bpmn_sequence')
fig, ax = kanvas()
ax.add_patch(Circle((2.6, cy), 0.9, fc='white', ec='black', lw=LW))
panah(ax, (3.5, cy), (24, cy), gaya='-|>', ls=(0, (3, 2)), isi=False)
simpan(fig, 'bpmn_message')
fig, ax = kanvas(); ax.plot([2, 24], [cy, cy], 'k', lw=LW, ls=(0, (1, 1.5))); simpan(fig, 'bpmn_association')

fig, ax = kanvas()
ax.add_patch(Rectangle((1, 1.5), 24, 9, fill=False, lw=LW)); ax.plot([4, 4], [1.5, 10.5], 'k-', lw=LW)
ax.text(2.5, cy, 'Pool', rotation=90, ha='center', va='center', fontsize=6)
simpan(fig, 'bpmn_pool')
fig, ax = kanvas()
ax.add_patch(Rectangle((1, 1.5), 24, 9, fill=False, lw=LW)); ax.plot([4, 4], [1.5, 10.5], 'k-', lw=LW)
ax.plot([4, 25], [cy, cy], 'k-', lw=LW); ax.plot([7, 7], [1.5, 10.5], 'k-', lw=LW)
ax.text(2.5, cy, 'Pool', rotation=90, ha='center', va='center', fontsize=6)
ax.text(5.5, cy + 2.25, 'Lane', rotation=90, ha='center', va='center', fontsize=5)
ax.text(5.5, cy - 2.25, 'Lane', rotation=90, ha='center', va='center', fontsize=5)
simpan(fig, 'bpmn_lane')

fig, ax = kanvas()
x0, y0 = W / 2 - 3.2, 1.2
ax.add_patch(Polygon([(x0, y0), (x0 + 6.4, y0), (x0 + 6.4, y0 + 7.4), (x0 + 4.4, y0 + 9.4), (x0, y0 + 9.4)],
                     closed=True, fill=False, lw=LW))
ax.plot([x0 + 4.4, x0 + 4.4, x0 + 6.4], [y0 + 9.4, y0 + 7.4, y0 + 7.4], 'k-', lw=LW)
simpan(fig, 'bpmn_data_object')
fig, ax = kanvas()
ax.add_patch(Rectangle((W / 2 - 4, 2.4), 8, 6.6, fc='white', ec='none'))
ax.plot([W / 2 - 4, W / 2 - 4], [2.4, 9.0], 'k-', lw=LW); ax.plot([W / 2 + 4, W / 2 + 4], [2.4, 9.0], 'k-', lw=LW)
for yy in (9.0, 8.0):
    ax.add_patch(Ellipse((W / 2, yy), 8, 2, fill=False, lw=LW))
ax.add_patch(Ellipse((W / 2, 2.4), 8, 2, fill=False, lw=LW, theta1=180, theta2=360) if False else
             matplotlib.patches.Arc((W / 2, 2.4), 8, 2, theta1=180, theta2=360, lw=LW))
simpan(fig, 'bpmn_data_store')

# ------------------------------------------------------------------ Use case
fig, ax = kanvas(); orang(ax, W / 2, cy - 1.2, 1.0); simpan(fig, 'uc_actor')
fig, ax = kanvas(); ax.add_patch(Ellipse((W / 2, cy), 20, 7, fill=False, lw=LW))
ax.text(W / 2, cy, 'Nama use case', ha='center', va='center'); simpan(fig, 'uc_usecase')
fig, ax = kanvas(); ax.plot([2, 24], [cy, cy], 'k-', lw=LW); simpan(fig, 'uc_association')
for nama, label in [('uc_include', '«include»'), ('uc_extend', '«extend»')]:
    fig, ax = kanvas(); panah(ax, (2, cy - 1.5), (24, cy - 1.5), gaya='->', ls=(0, (3, 2)))
    ax.text(W / 2, cy + 1.5, label, ha='center', va='center'); simpan(fig, nama)
fig, ax = kanvas(); ax.plot([2, 21.8], [cy, cy], 'k-', lw=LW); segitiga_kosong(ax, (24, cy)); simpan(fig, 'uc_generalization')
fig, ax = kanvas(); ax.add_patch(Rectangle((2, 1), 22, 10, fill=False, lw=LW))
ax.text(3, 10, 'Nama sistem', ha='left', va='top', fontsize=6)
ax.add_patch(Ellipse((W / 2, 4.6), 12, 4, fill=False, lw=0.6)); simpan(fig, 'uc_boundary')

# ------------------------------------------------------------------ Class
fig, ax = kanvas()
ax.add_patch(Rectangle((5, 0.8), 16, 10.4, fill=False, lw=LW))
ax.plot([5, 21], [7.8, 7.8], 'k-', lw=LW); ax.plot([5, 21], [4.4, 4.4], 'k-', lw=LW)
ax.text(W / 2, 9.5, 'NamaKelas', ha='center', va='center', weight='bold', fontsize=6.5)
ax.text(5.6, 6.1, '- atribut: tipe', ha='left', va='center', fontsize=6)
ax.text(5.6, 2.6, '+ operasi(): tipe', ha='left', va='center', fontsize=6)
simpan(fig, 'cl_class')
fig, ax = kanvas(); ax.plot([2, 24], [cy, cy], 'k-', lw=LW)
ax.text(2.5, cy + 1.6, '1', ha='left', fontsize=6.5); ax.text(23.5, cy + 1.6, '0..*', ha='right', fontsize=6.5)
simpan(fig, 'cl_association')
for nama, isi in [('cl_aggregation', False), ('cl_composition', True)]:
    fig, ax = kanvas(); ax.plot([5.6, 24], [cy, cy], 'k-', lw=LW); ketupat_ujung(ax, (2, cy), isi); simpan(fig, nama)
fig, ax = kanvas(); ax.plot([2, 21.8], [cy, cy], 'k-', lw=LW); segitiga_kosong(ax, (24, cy)); simpan(fig, 'cl_generalization')
fig, ax = kanvas(); panah(ax, (2, cy), (24, cy), gaya='->', ls=(0, (3, 2))); simpan(fig, 'cl_dependency')

# ------------------------------------------------------------------ Sequence
fig, ax = kanvas(); orang(ax, W / 2, 6.2, 0.75); ax.plot([W / 2, W / 2], [3.1, 0.2], 'k', lw=LW, ls=(0, (3, 2)))
simpan(fig, 'sq_actor')
fig, ax = kanvas(); ax.add_patch(Rectangle((5, 7.4), 16, 4, fill=False, lw=LW))
ax.text(W / 2, 9.4, ':Objek', ha='center', va='center', fontsize=6.5)
ax.plot([W / 2, W / 2], [7.4, 0.2], 'k', lw=LW, ls=(0, (3, 2))); simpan(fig, 'sq_lifeline')
fig, ax = kanvas(); ax.plot([W / 2, W / 2], [11.8, 0.2], 'k', lw=LW, ls=(0, (3, 2)))
ax.add_patch(Rectangle((W / 2 - 1.2, 2), 2.4, 8, fc='white', ec='black', lw=LW)); simpan(fig, 'sq_activation')
fig, ax = kanvas(); panah(ax, (2, cy - 1.2), (24, cy - 1.2))
ax.text(W / 2, cy + 1.2, 'pesan()', ha='center', va='center', fontsize=6.5); simpan(fig, 'sq_sync')
fig, ax = kanvas(); panah(ax, (24, cy - 1.2), (2, cy - 1.2), gaya='->', ls=(0, (3, 2)))
ax.text(W / 2, cy + 1.2, 'balasan', ha='center', va='center', fontsize=6.5); simpan(fig, 'sq_reply')
fig, ax = kanvas(); ax.add_patch(Rectangle((1.5, 0.8), 23, 10.4, fill=False, lw=LW))
ax.add_patch(Polygon([(1.5, 11.2), (7.5, 11.2), (7.5, 9.6), (6.5, 8.6), (1.5, 8.6)], closed=True, fill=False, lw=LW))
ax.text(4.2, 9.9, 'alt', ha='center', va='center', fontsize=6.5, weight='bold')
ax.text(9, 9.9, '[kondisi]', ha='left', va='center', fontsize=6)
ax.plot([1.5, 24.5], [5.0, 5.0], 'k', lw=LW, ls=(0, (3, 2)))
ax.text(9, 4.0, '[selain itu]', ha='left', va='center', fontsize=6)
simpan(fig, 'sq_alt')
fig, ax = kanvas(); ax.add_patch(Rectangle((1.5, 0.8), 23, 10.4, fill=False, lw=LW))
ax.add_patch(Polygon([(1.5, 11.2), (7.5, 11.2), (7.5, 9.6), (6.5, 8.6), (1.5, 8.6)], closed=True, fill=False, lw=LW))
ax.text(4.2, 9.9, 'opt', ha='center', va='center', fontsize=6.5, weight='bold')
ax.text(9, 9.9, '[kondisi]', ha='left', va='center', fontsize=6)
simpan(fig, 'sq_opt')

print('tersimpan di', OUT, len(os.listdir(OUT)), 'berkas')
