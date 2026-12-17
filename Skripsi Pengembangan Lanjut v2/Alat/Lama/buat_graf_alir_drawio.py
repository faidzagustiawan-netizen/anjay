"""Bangkitkan berkas .drawio graf alir pengujian white box inkremen 1 (Gambar 6.1 dan C.1-C.5).

Tata letak disusun planar (tanpa perpotongan garis semu dan tanpa garis menembus simpul):
  - jalur predikat utama lurus vertikal;
  - simpul keluar awal (return) berada di sisi samping dan menuju simpul akhir melalui lajur
    ortogonal bertingkat (nested orthogonal lanes);
  - simpul predikat (derajat keluar > 1) diarsir abu-abu (#D9D9D9) sesuai keterangan Lampiran C.

Berkas .drawio yang dihasilkan dapat dibuka dan dikustomisasi langsung di draw.io Desktop,
lalu diekspor ke PNG (atau dirender otomatis dengan Alat/render_drawio_png.py).

Pemakaian (dari folder "Skripsi Pengembangan Lanjut v2"):
    python Alat/buat_graf_alir_drawio.py
"""
import os
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'Proposal', 'Gambar', 'Graf')
D = 32  # diameter lingkaran simpul (px)
R = D / 2

# Daftar sisi resmi (harus persis sama dengan Pengujian/Hasil Pengujian Inkremen 1.md & Tabel 6.2)
SISI_RESMI = {
    'Gambar 6.1 Graf alir authorizeFeature': '1-2 1-3 3-4 3-5 5-6 5-7 2-8 4-8 6-8 7-8',
    'Gambar C.1 Graf alir hasPermission': '1-3 1-2 2-3 2-4 4-5 4-6 6-7 6-8 3-9 5-9 7-9 8-9',
    'Gambar C.2 Graf alir getTenantScope': (
        '1-3 1-2 2-3 2-4 4-6 4-5 5-6 5-9 6-7 6-8 9-10 9-27 10-12 10-11 11-12 11-13 13-14 13-15 '
        '15-16 15-17 17-18 17-19 19-20 19-21 21-22 21-23 23-25 23-24 24-25 24-26 27-28 27-29 '
        '29-30 29-31 3-32 7-32 8-32 12-32 14-32 16-32 18-32 20-32 22-32 25-32 26-32 28-32 30-32 31-32'
    ),
    'Gambar C.3 Graf alir normalizeFeature': '1-2 2-3 2-4 3-4 4-5 4-6 5-6',
    'Gambar C.4 Graf alir applyParentRule': '1-2 1-3 3-4 3-5 4-5 5-6 5-7 6-7 7-8 7-9 8-9 2-10 9-10',
    'Gambar C.5 Graf alir uploadPermissionPairs': (
        '1-2 1-3 3-4 3-5 5-7 5-6 6-7 6-8 8-9 8-10 10-11 10-12 12-13 12-14 '
        '2-15 4-15 7-15 9-15 11-15 13-15 14-15'
    ),
}


def parse_edges(spec):
    return [tuple(map(int, s.split('-'))) for s in spec.split()]


def build_drawio(name, pos, edges, routes, width, height):
    """Tulis satu berkas .drawio dari koordinat pusat simpul `pos[n] = (cx, cy)` dan rute sisi."""
    resmi = set(parse_edges(SISI_RESMI[name]))
    assert set(edges) == resmi and len(edges) == len(resmi), f'Sisi tidak cocok pada {name}'
    out_deg = {n: 0 for n in pos}
    for u, _ in edges:
        out_deg[u] += 1
    preds = {n for n, d in out_deg.items() if d > 1}

    mxfile = ET.Element('mxfile', host='drawio', type='device')
    diag = ET.SubElement(mxfile, 'diagram', id='g1', name=name)
    model = ET.SubElement(
        diag, 'mxGraphModel',
        dx='800', dy='800', grid='1', gridSize='5', guides='1', tooltips='1',
        connect='1', arrows='1', fold='1', page='1', pageScale='1',
        pageWidth=str(width), pageHeight=str(height), math='0', shadow='0', background='#FFFFFF',
    )
    root = ET.SubElement(model, 'root')
    ET.SubElement(root, 'mxCell', id='0')
    ET.SubElement(root, 'mxCell', id='1', parent='0')

    # Edges digambar lebih dulu atau sesudah simpul; di draw.io simpul di atas agar kepala panah rapi di tepi.
    for idx, (u, v) in enumerate(edges, 1):
        cfg = routes.get((u, v), {})
        ex, ey = cfg.get('exit', (0.5, 1))
        nx_, ny_ = cfg.get('entry', (0.5, 0))
        pts = cfg.get('pts', [])
        edge_style = (
            'edgeStyle=orthogonalEdgeStyle;rounded=1;arcSize=8;orthogonalLoop=1;jettySize=auto;'
            'html=1;endArrow=block;endFill=1;endSize=5;strokeWidth=1.15;strokeColor=#000000;'
            f'exitX={ex};exitY={ey};exitDx=0;exitDy=0;entryX={nx_};entryY={ny_};entryDx=0;entryDy=0;'
        )
        if cfg.get('straight'):
            edge_style = (
                ' html=1;endArrow=block;endFill=1;endSize=5;strokeWidth=1.15;strokeColor=#000000;'
                f'exitX={ex};exitY={ey};exitDx=0;exitDy=0;entryX={nx_};entryY={ny_};entryDx=0;entryDy=0;'
            ).strip()
        cell = ET.SubElement(
            root, 'mxCell',
            id=f'e{idx}', value='', style=edge_style,
            edge='1', parent='1', source=f'n{u}', target=f'n{v}',
        )
        geom = ET.SubElement(cell, 'mxGeometry', relative='1')
        geom.set('as', 'geometry')
        if pts:
            arr = ET.SubElement(geom, 'Array')
            arr.set('as', 'points')
            for px, py in pts:
                ET.SubElement(arr, 'mxPoint', x=str(round(px, 1)), y=str(round(py, 1)))

    for n in sorted(pos):
        cx, cy = pos[n]
        fill = '#D9D9D9' if n in preds else '#FFFFFF'
        n_style = (
            f'ellipse;whiteSpace=wrap;html=1;aspect=fixed;fillColor={fill};strokeColor=#000000;'
            'strokeWidth=1.25;fontFamily=Calibri;fontSize=13;fontStyle=1;fontColor=#000000;'
        )
        cell = ET.SubElement(
            root, 'mxCell',
            id=f'n{n}', value=str(n), style=n_style, vertex='1', parent='1',
        )
        geom = ET.SubElement(
            cell, 'mxGeometry',
            x=str(round(cx - R, 1)), y=str(round(cy - R, 1)),
            width=str(D), height=str(D),
        )
        geom.set('as', 'geometry')

    ET.indent(mxfile, space='  ')
    out_path = os.path.join(OUT, name + '.drawio')
    with open(out_path, 'w', encoding='utf-8') as fh:
        fh.write(ET.tostring(mxfile, encoding='unicode'))

    n_cnt, e_cnt, p_cnt = len(pos), len(edges), len(preds)
    vg1, vg2 = e_cnt - n_cnt + 2, p_cnt + 1
    assert vg1 == vg2, f'V(G) tidak cocok pada {name}: {vg1} != {vg2}'
    print(f'{name}.drawio -> N={n_cnt} E={e_cnt} P={p_cnt} V(G)={vg1}')


def make_f1():
    name = 'Gambar 6.1 Graf alir authorizeFeature'
    edges = parse_edges(SISI_RESMI[name])
    # Lajur kanan utama: 1 -> 3 -> 5 -> 7 -> 8; cabang keluar kiri sejajar: 2, 4, 6
    xs, xl = 155, 80
    pos = {
        1: (xs, 28),  2: (xl, 28),
        3: (xs, 90),  4: (xl, 90),
        5: (xs, 152), 6: (xl, 152),
        7: (xs, 214),
        8: (xs, 278),
    }
    routes = {
        (1, 3): {'straight': True},
        (3, 5): {'straight': True},
        (5, 7): {'straight': True},
        (7, 8): {'straight': True},
        (1, 2): {'exit': (0, 0.5), 'entry': (1, 0.5), 'straight': True},
        (3, 4): {'exit': (0, 0.5), 'entry': (1, 0.5), 'straight': True},
        (5, 6): {'exit': (0, 0.5), 'entry': (1, 0.5), 'straight': True},
        (6, 8): {'exit': (0, 0.5), 'entry': (0, 0.22), 'pts': [(46, 152), (46, 269)]},
        (4, 8): {'exit': (0, 0.5), 'entry': (0, 0.50), 'pts': [(31, 90),  (31, 278)]},
        (2, 8): {'exit': (0, 0.5), 'entry': (0, 0.78), 'pts': [(16, 28),  (16, 287)]},
    }
    build_drawio(name, pos, edges, routes, 190, 312)


def make_f2():
    name = 'Gambar C.1 Graf alir hasPermission'
    edges = parse_edges(SISI_RESMI[name])
    xs, xl = 155, 80
    pos = {
        1: (xs, 28),
        2: (xs, 90),  3: (xl, 90),
        4: (xs, 152), 5: (xl, 152),
        6: (xs, 214), 7: (xl, 214),
        8: (xs, 276),
        9: (xs, 342),
    }
    routes = {
        (1, 2): {'straight': True},
        (2, 4): {'straight': True},
        (4, 6): {'straight': True},
        (6, 8): {'straight': True},
        (8, 9): {'straight': True},
        (1, 3): {'exit': (0, 0.5), 'entry': (0.5, 0), 'pts': [(xl, 28)]},
        (2, 3): {'exit': (0, 0.5), 'entry': (1, 0.5), 'straight': True},
        (4, 5): {'exit': (0, 0.5), 'entry': (1, 0.5), 'straight': True},
        (6, 7): {'exit': (0, 0.5), 'entry': (1, 0.5), 'straight': True},
        (7, 9): {'exit': (0, 0.5), 'entry': (0, 0.25), 'pts': [(46, 214), (46, 334)]},
        (5, 9): {'exit': (0, 0.5), 'entry': (0, 0.5),  'pts': [(31, 152), (31, 342)]},
        (3, 9): {'exit': (0, 0.5), 'entry': (0, 0.75), 'pts': [(16, 90),  (16, 350)]},
    }
    build_drawio(name, pos, edges, routes, 190, 374)


def make_f4():
    name = 'Gambar C.3 Graf alir normalizeFeature'
    edges = parse_edges(SISI_RESMI[name])
    xs, xr = 55, 130
    pos = {
        1: (xs, 28),
        2: (xs, 88),
        3: (xr, 128),
        4: (xs, 168),
        5: (xr, 208),
        6: (xs, 248),
    }
    routes = {
        (1, 2): {'straight': True},
        (2, 4): {'straight': True},
        (4, 6): {'straight': True},
        (2, 3): {'exit': (1, 0.5), 'entry': (0.5, 0), 'pts': [(xr, 88)]},
        (3, 4): {'exit': (0.5, 1), 'entry': (1, 0.5), 'pts': [(xr, 168)]},
        (4, 5): {'exit': (1, 0.5), 'entry': (0.5, 0), 'pts': [(xr, 168)]},
        (5, 6): {'exit': (0.5, 1), 'entry': (1, 0.5), 'pts': [(xr, 248)]},
    }
    # Pisahkan titik keluar/masuk di simpul 4 agar 3->4 dan 4->5 tidak berimpit:
    routes[(3, 4)] = {'exit': (0.5, 1), 'entry': (1, 0.3), 'pts': [(xr, 162)]}
    routes[(4, 5)] = {'exit': (1, 0.7), 'entry': (0.5, 0), 'pts': [(xr, 174)]}
    build_drawio(name, pos, edges, routes, 170, 280)


def make_f5():
    name = 'Gambar C.4 Graf alir applyParentRule'
    edges = parse_edges(SISI_RESMI[name])
    xl, xs, xr = 36, 105, 175
    pos = {
        1: (xs, 28),
        2: (xl, 88),
        3: (xs, 88),
        4: (xr, 128),
        5: (xs, 168),
        6: (xr, 208),
        7: (xs, 248),
        8: (xr, 288),
        9: (xs, 328),
        10: (xs, 388),
    }
    routes = {
        (1, 3): {'straight': True},
        (3, 5): {'straight': True},
        (5, 7): {'straight': True},
        (7, 9): {'straight': True},
        (9, 10): {'straight': True},
        (1, 2): {'exit': (0, 0.5), 'entry': (0.5, 0), 'pts': [(xl, 28)]},
        (2, 10): {'exit': (0.5, 1), 'entry': (0, 0.5), 'pts': [(xl, 388)]},
        (3, 4): {'exit': (1, 0.5), 'entry': (0.5, 0), 'pts': [(xr, 88)]},
        (4, 5): {'exit': (0.5, 1), 'entry': (1, 0.3), 'pts': [(xr, 162)]},
        (5, 6): {'exit': (1, 0.7), 'entry': (0.5, 0), 'pts': [(xr, 174)]},
        (6, 7): {'exit': (0.5, 1), 'entry': (1, 0.3), 'pts': [(xr, 242)]},
        (7, 8): {'exit': (1, 0.7), 'entry': (0.5, 0), 'pts': [(xr, 254)]},
        (8, 9): {'exit': (0.5, 1), 'entry': (1, 0.5), 'pts': [(xr, 328)]},
    }
    build_drawio(name, pos, edges, routes, 212, 420)


def make_f6():
    name = 'Gambar C.5 Graf alir uploadPermissionPairs'
    edges = parse_edges(SISI_RESMI[name])
    xs, xl = 205, 125
    pos = {
        1:  (xs, 28),  2:  (xl, 28),
        3:  (xs, 84),  4:  (xl, 84),
        5:  (xs, 140),
        6:  (xs, 196), 7:  (xl, 196),
        8:  (xs, 252), 9:  (xl, 252),
        10: (xs, 308), 11: (xl, 308),
        12: (xs, 364), 13: (xl, 364),
        14: (xs, 420),
        15: (xs, 484),
    }
    routes = {
        (1, 3): {'straight': True},
        (3, 5): {'straight': True},
        (5, 6): {'straight': True},
        (6, 8): {'straight': True},
        (8, 10): {'straight': True},
        (10, 12): {'straight': True},
        (12, 14): {'straight': True},
        (14, 15): {'straight': True},
        (1, 2): {'exit': (0, 0.5), 'entry': (1, 0.5), 'straight': True},
        (3, 4): {'exit': (0, 0.5), 'entry': (1, 0.5), 'straight': True},
        (5, 7): {'exit': (0, 0.5), 'entry': (0.5, 0), 'pts': [(xl, 140)]},
        (6, 7): {'exit': (0, 0.5), 'entry': (1, 0.5), 'straight': True},
        (8, 9): {'exit': (0, 0.5), 'entry': (1, 0.5), 'straight': True},
        (10, 11): {'exit': (0, 0.5), 'entry': (1, 0.5), 'straight': True},
        (12, 13): {'exit': (0, 0.5), 'entry': (1, 0.5), 'straight': True},
        (13, 15): {'exit': (0, 0.5), 'entry': (0.15, 0.08), 'pts': [(88, 364), (88, 470)]},
        (11, 15): {'exit': (0, 0.5), 'entry': (0,    0.28), 'pts': [(74, 308), (74, 477)]},
        (9, 15):  {'exit': (0, 0.5), 'entry': (0,    0.50), 'pts': [(60, 252), (60, 484)]},
        (7, 15):  {'exit': (0, 0.5), 'entry': (0,    0.72), 'pts': [(46, 196), (46, 491)]},
        (4, 15):  {'exit': (0, 0.5), 'entry': (0.15, 0.92), 'pts': [(32, 84),  (32, 498)]},
        (2, 15):  {'exit': (0, 0.5), 'entry': (0.5,  1.0),  'pts': [(18, 28),  (18, 512), (xs, 512)]},
    }
    build_drawio(name, pos, edges, routes, 240, 526)


def make_f3():
    name = 'Gambar C.2 Graf alir getTenantScope'
    edges = parse_edges(SISI_RESMI[name])
    # Tata letak dua cabang seimbang:
    # - Puncak: 1 -> 2 -> 4 -> 5 -> 9 di x_main = 225; cabang 3 di kiri (x_retL = 145);
    #   cabang super_admin/owner (6 -> 7, 8) di kanan atas (x_adm = 345, 7 di 310, 8 di 385).
    # - Dari 9:
    #     * Cabang kiri-tengah (customer, x_main = 225): 10 -> 11 -> 13 -> 15 -> 17 -> 19 -> 21 -> 23 -> 24 -> 26 -> 32,
    #       dengan simpul keluar 12, 14, 16, 18, 20, 22, 25 di x_retL = 145 dan lajur kiri bertingkat ke sisi kiri 32.
    #     * Cabang kanan (staf, x_stf = 345): 27 -> 29 -> 30, 31, dan 28, dengan lajur kanan bertingkat ke sisi kanan 32.
    xm, xl = 225, 145
    xa = 345
    y0, dy = 26, 52
    pos = {
        1:  (xm, y0 + 0 * dy),
        2:  (xm, y0 + 1 * dy),  3:  (xl, y0 + 1 * dy),
        4:  (xm, y0 + 2 * dy),
        5:  (xm, y0 + 3 * dy),  6:  (xa, y0 + 3 * dy),
        9:  (xm, y0 + 4 * dy),  7:  (310, y0 + 4 * dy), 8: (390, y0 + 4 * dy),
        10: (xm, y0 + 5 * dy),
        11: (xm, y0 + 6 * dy),  12: (xl, y0 + 6 * dy),
        13: (xm, y0 + 7 * dy),  14: (xl, y0 + 7 * dy),
        15: (xm, y0 + 8 * dy),  16: (xl, y0 + 8 * dy),
        17: (xm, y0 + 9 * dy),  18: (xl, y0 + 9 * dy),
        19: (xm, y0 + 10 * dy), 20: (xl, y0 + 10 * dy),
        21: (xm, y0 + 11 * dy), 22: (xl, y0 + 11 * dy),
        23: (xm, y0 + 12 * dy),
        24: (xm, y0 + 13 * dy), 25: (xl, y0 + 13 * dy),
        26: (xm, y0 + 14 * dy),
        32: (xm, y0 + 15.3 * dy),
        # Cabang staf di sisi kanan bawah (di bawah 7 & 8 sehingga tidak beririsan sama sekali)
        27: (335, y0 + 6 * dy),
        28: (405, y0 + 7 * dy),
        29: (335, y0 + 7.5 * dy),
        30: (305, y0 + 9 * dy),
        31: (370, y0 + 9 * dy),
    }

    y32 = pos[32][1]
    routes = {
        # Rantai vertikal utama
        (1, 2): {'straight': True},
        (2, 4): {'straight': True},
        (4, 5): {'straight': True},
        (5, 9): {'straight': True},
        (9, 10): {'straight': True},
        (10, 11): {'straight': True},
        (11, 13): {'straight': True},
        (13, 15): {'straight': True},
        (15, 17): {'straight': True},
        (17, 19): {'straight': True},
        (19, 21): {'straight': True},
        (21, 23): {'straight': True},
        (23, 24): {'straight': True},
        (24, 26): {'straight': True},
        (26, 32): {'straight': True},

        # Cabang keluar sisi kiri
        (1, 3):   {'exit': (0, 0.5), 'entry': (0.5, 0), 'pts': [(xl, pos[1][1])]},
        (2, 3):   {'exit': (0, 0.5), 'entry': (1, 0.5), 'straight': True},
        (10, 12): {'exit': (0, 0.5), 'entry': (0.5, 0), 'pts': [(xl, pos[10][1])]},
        (11, 12): {'exit': (0, 0.5), 'entry': (1, 0.5), 'straight': True},
        (13, 14): {'exit': (0, 0.5), 'entry': (1, 0.5), 'straight': True},
        (15, 16): {'exit': (0, 0.5), 'entry': (1, 0.5), 'straight': True},
        (17, 18): {'exit': (0, 0.5), 'entry': (1, 0.5), 'straight': True},
        (19, 20): {'exit': (0, 0.5), 'entry': (1, 0.5), 'straight': True},
        (21, 22): {'exit': (0, 0.5), 'entry': (1, 0.5), 'straight': True},
        (23, 25): {'exit': (0, 0.5), 'entry': (0.5, 0), 'pts': [(xl, pos[23][1])]},
        (24, 25): {'exit': (0, 0.5), 'entry': (1, 0.5), 'straight': True},

        # Lajur kiri bertingkat menuju sisi kiri & bawah-kiri simpul 32 (dari dalam ke luar: 25, 22, 20, 18, 16, 14, 12, 3)
        (25, 32): {'exit': (0, 0.5), 'entry': (0.22, 0.05), 'pts': [(112, pos[25][1]), (112, y32 - 15)]},
        (22, 32): {'exit': (0, 0.5), 'entry': (0.06, 0.22), 'pts': [(99,  pos[22][1]), (99,  y32 - 9)]},
        (20, 32): {'exit': (0, 0.5), 'entry': (0,    0.42), 'pts': [(86,  pos[20][1]), (86,  y32 - 3)]},
        (18, 32): {'exit': (0, 0.5), 'entry': (0,    0.62), 'pts': [(73,  pos[18][1]), (73,  y32 + 4)]},
        (16, 32): {'exit': (0, 0.5), 'entry': (0.08, 0.82), 'pts': [(60,  pos[16][1]), (60,  y32 + 10)]},
        (14, 32): {'exit': (0, 0.5), 'entry': (0.25, 0.96), 'pts': [(47,  pos[14][1]), (47,  y32 + 24), (xm - 8, y32 + 24)]},
        (12, 32): {'exit': (0, 0.5), 'entry': (0.42, 1.0),  'pts': [(34,  pos[12][1]), (34,  y32 + 32), (xm - 3, y32 + 32)]},
        (3, 32):  {'exit': (0, 0.5), 'entry': (0.58, 1.0),  'pts': [(21,  pos[3][1]),  (21,  y32 + 40), (xm + 3, y32 + 40)]},

        # Cabang kanan atas: super_admin / owner (4, 5 -> 6 -> 7, 8 -> lajur kanan luar)
        (4, 6): {'exit': (1, 0.5), 'entry': (0.5, 0), 'pts': [(xa, pos[4][1])]},
        (5, 6): {'exit': (1, 0.5), 'entry': (0, 0.5), 'straight': True},
        (6, 7): {'exit': (0, 0.7), 'entry': (0.5, 0), 'pts': [(310, pos[6][1] + 6)]},
        (6, 8): {'exit': (1, 0.7), 'entry': (0.5, 0), 'pts': [(390, pos[6][1] + 6)]},

        # Cabang kanan bawah: staf (9 -> 27 -> 28, 29 -> 30, 31)
        # 7->32 belok ke kanan di y0+4.62*dy (di atas jalur 9->27), sedangkan 9->27 turun ke y0+5.25*dy (di bawah 7->32) sehingga 0 perpotongan!
        (9, 27):  {'exit': (1, 0.5), 'entry': (0.5, 0), 'pts': [(272, pos[9][1]), (272, y0 + 5.25 * dy), (335, y0 + 5.25 * dy)]},
        (27, 29): {'straight': True},
        (27, 28): {'exit': (1, 0.5), 'entry': (0.5, 0), 'pts': [(405, pos[27][1])]},
        (29, 30): {'exit': (0, 0.7), 'entry': (0.5, 0), 'pts': [(305, pos[29][1] + 6)]},
        (29, 31): {'exit': (1, 0.7), 'entry': (0.5, 0), 'pts': [(370, pos[29][1] + 6)]},

        # Lajur kanan bertingkat menuju sisi kanan simpul 32 (dari dalam ke luar: 30, 31, 28, 7, 8)
        (30, 32): {'exit': (0.5, 1), 'entry': (0.82, 0.08), 'pts': [(305, y32 - 14)]},
        (31, 32): {'exit': (0.5, 1), 'entry': (1,    0.32), 'pts': [(370, y32 - 6)]},
        (28, 32): {'exit': (0.5, 1), 'entry': (1,    0.55), 'pts': [(405, y32 + 2)]},
        (7, 32):  {'exit': (0.5, 1), 'entry': (0.92, 0.80), 'pts': [(310, y0 + 4.62 * dy), (436, y0 + 4.62 * dy), (436, y32 + 10)]},
        (8, 32):  {'exit': (1, 0.5), 'entry': (0.76, 0.96), 'pts': [(452, pos[8][1]), (452, y32 + 24), (xm + 8, y32 + 24)]},
    }
    build_drawio(name, pos, edges, routes, 475, int(y32 + 52))


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    make_f1()
    make_f2()
    make_f3()
    make_f4()
    make_f5()
    make_f6()
