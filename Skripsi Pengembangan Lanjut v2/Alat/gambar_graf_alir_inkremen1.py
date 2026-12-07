"""Graf alir pengujian white box inkremen 1 (Gambar 6.1 dan Gambar C.1-C.5).

Simpul dan sisi disalin dari Pengujian/Hasil Pengujian Inkremen 1.md (bagian 2).
Simpul predikat diarsir abu-abu. Tata letak berlapis: lapis = jalur terpanjang dari simpul 1.

Pemakaian (dari folder "Skripsi Pengembangan Lanjut v2"):
    python Alat/gambar_graf_alir_inkremen1.py
Keluaran: Proposal/Gambar/Graf/*.png
"""
import os

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import networkx as nx

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'Proposal', 'Gambar', 'Graf')

GRAF = {
    'Gambar 6.1 Graf alir authorizeFeature': '1-2 1-3 3-4 3-5 5-6 5-7 2-8 4-8 6-8 7-8',
    'Gambar C.1 Graf alir hasPermission': '1-3 1-2 2-3 2-4 4-5 4-6 6-7 6-8 3-9 5-9 7-9 8-9',
    'Gambar C.2 Graf alir getTenantScope': (
        '1-3 1-2 2-3 2-4 4-6 4-5 5-6 5-9 6-7 6-8 9-10 9-27 10-12 10-11 11-12 11-13 13-14 13-15 '
        '15-16 15-17 17-18 17-19 19-20 19-21 21-22 21-23 23-25 23-24 24-25 24-26 27-28 27-29 '
        '29-30 29-31 3-32 7-32 8-32 12-32 14-32 16-32 18-32 20-32 22-32 25-32 26-32 28-32 30-32 31-32'),
    'Gambar C.3 Graf alir normalizeFeature': '1-2 2-3 2-4 3-4 4-5 4-6 5-6',
    'Gambar C.4 Graf alir applyParentRule': '1-2 1-3 3-4 3-5 4-5 5-6 5-7 6-7 7-8 7-9 8-9 2-10 9-10',
    'Gambar C.5 Graf alir uploadPermissionPairs': (
        '1-2 1-3 3-4 3-5 5-7 5-6 6-7 6-8 8-9 8-10 10-11 10-12 12-13 12-14 '
        '2-15 4-15 7-15 9-15 11-15 13-15 14-15'),
}

plt.rcParams.update({'font.family': 'Calibri', 'font.size': 10})

for nama, sisi in GRAF.items():
    g = nx.DiGraph([tuple(map(int, s.split('-'))) for s in sisi.split()])
    akhir = max(g.nodes)
    lapis = {}
    for n in nx.topological_sort(g):
        lapis[n] = max((lapis[p] + 1 for p in g.predecessors(n)), default=0)
    lapis[akhir] = max(lapis.values()) + (0 if lapis[akhir] == max(lapis.values()) else 0)
    per_lapis = {}
    for n in sorted(g.nodes):
        per_lapis.setdefault(lapis[n], []).append(n)
    pos = {}
    for l, ns in per_lapis.items():
        for i, n in enumerate(ns):
            pos[n] = (i - (len(ns) - 1) / 2, -l)
    lebar = max(len(v) for v in per_lapis.values())
    tinggi = len(per_lapis)
    fig, ax = plt.subplots(figsize=(max(2.6, 0.75 * lebar + 1), max(2.6, 0.62 * tinggi + 0.6)))
    pred = [n for n in g.nodes if g.out_degree(n) > 1]
    nx.draw_networkx_edges(g, pos, ax=ax, arrowsize=9, width=0.8, node_size=330,
                           connectionstyle='arc3,rad=0.12')
    nx.draw_networkx_nodes(g, pos, ax=ax, node_size=330, edgecolors='black', linewidths=0.9,
                           node_color=['#d9d9d9' if n in pred else 'white' for n in g.nodes])
    nx.draw_networkx_labels(g, pos, ax=ax, font_size=9, font_weight='bold')
    ax.axis('off')
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, nama + '.png'), dpi=300)
    plt.close(fig)
    n, e, p = g.number_of_nodes(), g.number_of_edges(), len(pred)
    print(f'{nama}: N={n} E={e} P={p} V(G)={e - n + 2}/{p + 1}')
