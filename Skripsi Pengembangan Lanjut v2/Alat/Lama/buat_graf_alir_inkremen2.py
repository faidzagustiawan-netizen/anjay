"""Bangkitkan berkas .drawio graf alir pengujian white box inkremen 2 (Gambar 6.2 dan D.1-D.3).

Memakai pembangun yang sama dengan inkremen 1 (Alat/buat_graf_alir_drawio.py): simpul predikat
diarsir abu-abu, tata letak planar, dan V(G) diperiksa dengan dua persamaan.
Sisi resmi di bawah harus sama dengan tabel simpul dan jalur di Lampiran D serta
uji Sistem/backend/tests/inkremen2-whitebox.test.js.

Pemakaian (dari folder "Skripsi Pengembangan Lanjut v2"):
    python Alat/buat_graf_alir_inkremen2.py
    python Alat/render_drawio_png.py "Proposal/Gambar/Graf/Gambar 6.2 Graf alir pr_catat_aktivitas.drawio" ...
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import buat_graf_alir_drawio as g  # noqa: E402

SISI = {
    'Gambar 6.2 Graf alir pr_catat_aktivitas': (
        '1-2 1-3 3-4 3-5 2-6 4-6 5-6 6-7 6-10 7-8 7-9 8-18 9-18 10-11 10-16 '
        '11-12 11-13 12-19 13-14 13-15 14-15 15-18 16-17 16-18 17-18 18-19'
    ),
    'Gambar D.1 Graf alir authorize': '1-3 1-2 2-3 2-4 3-4',
    'Gambar D.2 Graf alir ambilKelompok': '1-2 1-3 3-4 4-5 4-6 2-7 5-7 6-7',
    'Gambar D.3 Graf alir pulihkan': (
        '1-2 2-3 2-4 4-5 5-6 6-5 6-7 5-12 7-8 7-9 9-10 9-11 '
        '12-13 13-14 14-13 13-15 3-16 8-16 10-16 11-16 15-16'
    ),
}
g.SISI_RESMI.update(SISI)
S = {'straight': True}


def make_f7():
    name = 'Gambar 6.2 Graf alir pr_catat_aktivitas'
    xs = 180
    pos = {
        1: (xs, 30), 2: (110, 90), 3: (xs, 90), 4: (250, 150), 5: (xs, 150), 6: (xs, 210),
        7: (360, 270), 8: (330, 330), 9: (390, 330),
        10: (xs, 270), 11: (xs, 330), 12: (100, 330), 13: (xs, 390), 14: (130, 450), 15: (xs, 510),
        16: (250, 330), 17: (250, 390),
        18: (xs, 570), 19: (xs, 630),
    }
    routes = {
        (1, 3): S, (3, 5): S, (5, 6): S, (6, 10): S, (10, 11): S, (11, 13): S, (13, 15): S,
        (15, 18): S, (18, 19): S, (16, 17): S,
        (1, 2): {'exit': (0, 0.5), 'entry': (0.5, 0), 'pts': [(110, 30)]},
        (2, 6): {'exit': (0.5, 1), 'entry': (0, 0.5), 'pts': [(110, 210)]},
        (3, 4): {'exit': (1, 0.5), 'entry': (0.5, 0), 'pts': [(250, 90)]},
        (4, 6): {'exit': (0.5, 1), 'entry': (1, 0.2), 'pts': [(250, 200.4)]},
        (6, 7): {'exit': (1, 0.8), 'entry': (0.5, 0), 'pts': [(360, 219.6)]},
        (7, 8): {'exit': (0, 0.5), 'entry': (0.5, 0), 'pts': [(330, 270)]},
        (7, 9): {'exit': (1, 0.5), 'entry': (0.5, 0), 'pts': [(390, 270)]},
        (10, 16): {'exit': (1, 0.5), 'entry': (0.5, 0), 'pts': [(250, 270)]},
        (11, 12): {'exit': (0, 0.5), 'entry': (1, 0.5), 'straight': True},
        (12, 19): {'exit': (0.5, 1), 'entry': (0, 0.5), 'pts': [(100, 630)]},
        (13, 14): {'exit': (0, 0.5), 'entry': (0.5, 0), 'pts': [(130, 390)]},
        (14, 15): {'exit': (0.5, 1), 'entry': (0, 0.5), 'pts': [(130, 510)]},
        # Lajur kanan bertingkat ke simpul 18: dalam (17) berbelok paling atas.
        (17, 18): {'exit': (0.5, 1), 'entry': (1, 0.1), 'pts': [(250, 557.2)]},
        (16, 18): {'exit': (1, 0.5), 'entry': (1, 0.35), 'pts': [(290, 330), (290, 565.2)]},
        (8, 18): {'exit': (0.5, 1), 'entry': (1, 0.6), 'pts': [(330, 573.2)]},
        (9, 18): {'exit': (0.5, 1), 'entry': (1, 0.85), 'pts': [(390, 581.2)]},
    }
    g.build_drawio(name, pos, g.parse_edges(SISI[name]), routes, 420, 662)


def make_f8():
    name = 'Gambar D.1 Graf alir authorize'
    pos = {1: (150, 30), 2: (150, 90), 3: (80, 150), 4: (150, 210)}
    routes = {
        (1, 2): S, (2, 4): S,
        (1, 3): {'exit': (0, 0.5), 'entry': (0, 0.5), 'pts': [(40, 30), (40, 150)]},
        (2, 3): {'exit': (0, 0.5), 'entry': (0.5, 0), 'pts': [(80, 90)]},
        (3, 4): {'exit': (0.5, 1), 'entry': (0, 0.5), 'pts': [(80, 210)]},
    }
    g.build_drawio(name, pos, g.parse_edges(SISI[name]), routes, 190, 242)


def make_f9():
    name = 'Gambar D.2 Graf alir ambilKelompok'
    pos = {1: (150, 30), 2: (80, 90), 3: (150, 90), 4: (150, 150), 5: (80, 210), 6: (150, 210), 7: (150, 270)}
    routes = {
        (1, 3): S, (3, 4): S, (4, 6): S, (6, 7): S,
        (1, 2): {'exit': (0, 0.5), 'entry': (0.5, 0), 'pts': [(80, 30)]},
        (4, 5): {'exit': (0, 0.5), 'entry': (0.5, 0), 'pts': [(80, 150)]},
        (5, 7): {'exit': (0.5, 1), 'entry': (0, 0.3), 'pts': [(80, 263.6)]},
        (2, 7): {'exit': (0, 0.5), 'entry': (0, 0.75), 'pts': [(40, 90), (40, 278)]},
    }
    g.build_drawio(name, pos, g.parse_edges(SISI[name]), routes, 190, 302)


def make_f10():
    name = 'Gambar D.3 Graf alir pulihkan'
    xs = 220
    pos = {
        1: (xs, 30), 2: (xs, 90), 3: (350, 90), 4: (xs, 150), 5: (xs, 210),
        6: (140, 270), 7: (140, 330), 8: (40, 390), 9: (140, 390), 10: (90, 450), 11: (140, 450),
        12: (xs, 330), 13: (xs, 390), 14: (290, 450), 15: (xs, 510), 16: (xs, 570),
    }
    routes = {
        (1, 2): S, (2, 4): S, (4, 5): S, (5, 12): S, (12, 13): S, (13, 15): S, (15, 16): S,
        (6, 7): S, (7, 9): S, (9, 11): S,
        (2, 3): {'exit': (1, 0.5), 'entry': (0, 0.5), 'straight': True},
        (3, 16): {'exit': (0.5, 1), 'entry': (1, 0.5), 'pts': [(350, 570)]},
        # Perulangan pemasukan ulang baris (5 -> 6 -> 5)
        (5, 6): {'exit': (0, 0.3), 'entry': (0.5, 0), 'pts': [(140, 203.6)]},
        (6, 5): {'exit': (1, 0.5), 'entry': (0, 0.7), 'pts': [(190, 270), (190, 216.4)]},
        # Perulangan hitung ulang unit (13 -> 14 -> 13)
        (13, 14): {'exit': (1, 0.3), 'entry': (0.5, 0), 'pts': [(290, 383.6)]},
        (14, 13): {'exit': (0, 0.5), 'entry': (1, 0.7), 'pts': [(250, 450), (250, 396.4)]},
        (7, 8): {'exit': (0, 0.5), 'entry': (0.5, 0), 'pts': [(40, 330)]},
        (9, 10): {'exit': (0, 0.5), 'entry': (0.5, 0), 'pts': [(90, 390)]},
        # Lajur kiri bertingkat ke simpul 16: dalam (11) berbelok paling atas.
        (11, 16): {'exit': (0.5, 1), 'entry': (0, 0.15), 'pts': [(140, 558.8)]},
        (10, 16): {'exit': (0.5, 1), 'entry': (0, 0.5), 'pts': [(90, 570)]},
        (8, 16): {'exit': (0.5, 1), 'entry': (0, 0.85), 'pts': [(40, 581.2)]},
    }
    g.build_drawio(name, pos, g.parse_edges(SISI[name]), routes, 380, 602)


if __name__ == '__main__':
    os.makedirs(g.OUT, exist_ok=True)
    make_f7()
    make_f8()
    make_f9()
    make_f10()
