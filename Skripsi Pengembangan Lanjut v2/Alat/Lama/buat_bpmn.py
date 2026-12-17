"""Bangkitkan draf BPMN as-is (BPMN 2.0 + DI, dapat dibuka di Camunda Modeler).

Pemakaian (dari folder "Skripsi Pengembangan Lanjut v2"):
    python Alat/buat_bpmn.py
Keluaran: Proposal/Gambar/BPMN/*.bpmn

Tata letak sederhana: setiap simpul diberi (lajur, kolom); garis dibuat siku.
Isi alur diturunkan dari kode backend (salinan 5 Oktober 2026) dan temuan basis data
29 Agustus 2026; bagian yang belum pasti ditandai pada anotasi "[konfirmasi]".
"""
import os
from xml.sax.saxutils import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "Proposal", "Gambar", "BPMN")

LANE_H = 150
COL_W = 150
X0 = 210          # x kolom 0 (setelah label pool dan lajur)
POOL_X = 120
LABEL_W = 30
# Ukuran diperbesar 9 November 2026 agar label huruf 15 px (render_bpmn_png.py) muat tanpa memenggal kata.
SIZE = {"start": (36, 36), "end": (36, 36), "inter": (36, 36), "task": (130, 100),
        "xor": (50, 50), "note": (215, 82)}
TAG = {"start": "startEvent", "end": "endEvent", "inter": "intermediateThrowEvent",
       "task": "task", "xor": "exclusiveGateway", "note": "textAnnotation"}


def build(name, title, pools, nodes, flows, msgs=(), notes=(), label_below=()):
    """pools: [(pool_id, nama, [(lane_id, nama_lajur), ...])]
    nodes: [(id, jenis, nama, lane_id, kolom[, geser_y])]; lanes boleh (id, nama, tinggi)
    flows: [(sumber, tujuan, label)]   aliran urutan dalam satu pool
    msgs:  [(sumber, tujuan, label)]   aliran pesan antarpool
    notes: [(id, teks, simpul_tujuan, posisi)]  posisi: below / right / left"""
    ncols = max(n[4] for n in nodes) + 1
    pool_w = (X0 - POOL_X) + ncols * COL_W + 40
    lane_y, lane_pool, lane_h, y = {}, {}, {}, 80
    pool_box = {}
    for pid, pname, lanes in pools:
        top = y
        for lane in lanes:
            lid = lane[0]
            lane_y[lid] = y
            lane_pool[lid] = pid
            lane_h[lid] = lane[2] if len(lane) > 2 else LANE_H
            y += lane_h[lid]
        pool_box[pid] = (POOL_X, top, pool_w, y - top)
        y += 64          # celah antar-pool, cukup untuk label pesan dua baris
    box = {}
    for nid, kind, _, lid, col, *dy in nodes:
        w, h = SIZE[kind]
        cx = X0 + col * COL_W + COL_W / 2
        cy = lane_y[lid] + lane_h[lid] / 2 + (dy[0] if dy else 0)
        box[nid] = (cx - w / 2, cy - h / 2, w, h)
    for aid, _, tgt, pos in notes:
        w, h = SIZE["note"]
        tx, ty, tw, th = box[tgt]
        if pos == "below":
            extra = 45 if th == 36 else 0          # beri ruang untuk label kejadian
            box[aid] = (tx - 40, ty + th + 18 + extra, w, h)
        elif pos == "right":
            box[aid] = (tx + tw + 25, ty + th / 2 - h / 2, w, h)
        else:
            box[aid] = (tx - w - 25, ty + th / 2 - h / 2, w, h)
    node_pool = {n[0]: lane_pool[n[3]] for n in nodes}

    def right(b): return (b[0] + b[2], b[1] + b[3] / 2)
    def left(b): return (b[0], b[1] + b[3] / 2)
    def top(b): return (b[0] + b[2] / 2, b[1])
    def bottom(b): return (b[0] + b[2] / 2, b[1] + b[3])

    def route(a, b):
        A, B = box[a], box[b]
        if abs((A[1] + A[3] / 2) - (B[1] + B[3] / 2)) < 1 and B[0] > A[0]:
            return [right(A), left(B)]
        if abs((A[0] + A[2] / 2) - (B[0] + B[2] / 2)) < 1:          # kolom sama: tegak
            return [bottom(A), top(B)] if B[1] > A[1] else [top(A), bottom(B)]
        if B[0] > A[0]:                                             # ke kanan, lajur lain
            s = bottom(A) if B[1] > A[1] else top(A)
            return [s, (s[0], B[1] + B[3] / 2), left(B)]
        s = bottom(A) if B[1] > A[1] else top(A)                    # mundur
        t = bottom(B) if B[1] < A[1] else top(B)
        return [s, (s[0], t[1] + (20 if B[1] < A[1] else -20)), (t[0], t[1] + (20 if B[1] < A[1] else -20)), t]

    P = []
    P.append('<?xml version="1.0" encoding="UTF-8"?>')
    P.append('<bpmn:definitions xmlns:bpmn="http://www.omg.org/spec/BPMN/20100524/MODEL" '
             'xmlns:bpmndi="http://www.omg.org/spec/BPMN/20100524/DI" xmlns:dc="http://www.omg.org/spec/DD/20100524/DC" '
             'xmlns:di="http://www.omg.org/spec/DD/20100524/DI" id="Defs_' + name + '" '
             'targetNamespace="http://podorukun.local/skripsi" exporter="buat_bpmn.py" exporterVersion="1">')
    P.append(f'  <bpmn:collaboration id="Collab_{name}">')
    for pid, pname, _ in pools:
        P.append(f'    <bpmn:participant id="{pid}" name="{escape(pname)}" processRef="Proc_{pid}" />')
    for i, (a, b, lbl) in enumerate(msgs):
        P.append(f'    <bpmn:messageFlow id="Msg_{i}" name="{escape(lbl)}" sourceRef="{a}" targetRef="{b}" />')
    for aid, text, *_ in notes:
        P.append(f'    <bpmn:textAnnotation id="{aid}"><bpmn:text>{escape(text)}</bpmn:text></bpmn:textAnnotation>')
    for aid, _, tgt, _ in notes:
        P.append(f'    <bpmn:association id="As_{aid}" sourceRef="{aid}" targetRef="{tgt}" />')
    P.append('  </bpmn:collaboration>')
    for pid, pname, lanes in pools:
        P.append(f'  <bpmn:process id="Proc_{pid}" isExecutable="false">')
        P.append(f'    <bpmn:laneSet id="LS_{pid}">')
        for lid, lname, *_ in lanes:
            P.append(f'      <bpmn:lane id="{lid}" name="{escape(lname)}">')
            for n in nodes:
                if n[3] == lid:
                    P.append(f'        <bpmn:flowNodeRef>{n[0]}</bpmn:flowNodeRef>')
            P.append('      </bpmn:lane>')
        P.append('    </bpmn:laneSet>')
        for nid, kind, nm, lid, *_ in nodes:
            if lane_pool[lid] != pid:
                continue
            inc = [f"Fl_{i}" for i, f in enumerate(flows) if f[1] == nid]
            out = [f"Fl_{i}" for i, f in enumerate(flows) if f[0] == nid]
            body = "".join(f"<bpmn:incoming>{x}</bpmn:incoming>" for x in inc) + \
                   "".join(f"<bpmn:outgoing>{x}</bpmn:outgoing>" for x in out)
            P.append(f'    <bpmn:{TAG[kind]} id="{nid}" name="{escape(nm)}">{body}</bpmn:{TAG[kind]}>')
        for i, (a, b, lbl) in enumerate(flows):
            if node_pool[a] == pid:
                nm = f' name="{escape(lbl)}"' if lbl else ""
                P.append(f'    <bpmn:sequenceFlow id="Fl_{i}"{nm} sourceRef="{a}" targetRef="{b}" />')
        P.append('  </bpmn:process>')

    P.append(f'  <bpmndi:BPMNDiagram id="Dia_{name}"><bpmndi:BPMNPlane id="Pl_{name}" bpmnElement="Collab_{name}">')
    for pid, _, lanes in pools:
        x, y0, w, h = pool_box[pid]
        P.append(f'    <bpmndi:BPMNShape id="{pid}_di" bpmnElement="{pid}" isHorizontal="true">'
                 f'<dc:Bounds x="{x}" y="{y0}" width="{w}" height="{h}" /></bpmndi:BPMNShape>')
        for lid, *_ in lanes:
            P.append(f'    <bpmndi:BPMNShape id="{lid}_di" bpmnElement="{lid}" isHorizontal="true">'
                     f'<dc:Bounds x="{x + LABEL_W}" y="{lane_y[lid]}" width="{w - LABEL_W}" height="{lane_h[lid]}" /></bpmndi:BPMNShape>')
    for nid, kind, *_ in nodes:
        x, y0, w, h = box[nid]
        mark = ' isMarkerVisible="true"' if kind == "xor" else ""
        lab = ""
        if kind == "xor" and nid not in label_below:
            lab = f'<bpmndi:BPMNLabel><dc:Bounds x="{x - 52}" y="{y0 - 50}" width="{w + 104}" height="46" /></bpmndi:BPMNLabel>'
        elif kind in ("start", "end", "inter", "xor"):
            lab = f'<bpmndi:BPMNLabel><dc:Bounds x="{x - 52}" y="{y0 + h + 4}" width="{w + 104}" height="46" /></bpmndi:BPMNLabel>'
        P.append(f'    <bpmndi:BPMNShape id="{nid}_di" bpmnElement="{nid}"{mark}>'
                 f'<dc:Bounds x="{x}" y="{y0}" width="{w}" height="{h}" />{lab}</bpmndi:BPMNShape>')
    for aid, *_ in notes:
        x, y0, w, h = box[aid]
        P.append(f'    <bpmndi:BPMNShape id="{aid}_di" bpmnElement="{aid}">'
                 f'<dc:Bounds x="{x}" y="{y0}" width="{w}" height="{h}" /></bpmndi:BPMNShape>')

    def edge_label(eid, a, b, pts):
        # Label pesan diletakkan di celah antar-pool, di kanan ruas tegak yang melintasinya,
        # agar tidak tertimpa garis putus-putus maupun kotak di dalam lajur.
        e = edge(eid, pts)
        pa, pb = pool_box[node_pool[a]], pool_box[node_pool[b]]
        atas, bawah = (pa, pb) if pa[1] < pb[1] else (pb, pa)
        gy = (atas[1] + atas[3] + bawah[1]) / 2
        sx = pts[0][0]
        for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
            if abs(x1 - x2) < 1 and min(y1, y2) <= gy <= max(y1, y2):
                sx = x1
        return e.replace("</bpmndi:BPMNEdge>", f'<bpmndi:BPMNLabel><dc:Bounds x="{sx + 6:.0f}" y="{gy - 10:.0f}" width="170" height="20" /></bpmndi:BPMNLabel></bpmndi:BPMNEdge>')

    def edge(eid, pts):
        wp = "".join(f'<di:waypoint x="{px:.0f}" y="{py:.0f}" />' for px, py in pts)
        return f'    <bpmndi:BPMNEdge id="{eid}_di" bpmnElement="{eid}">{wp}</bpmndi:BPMNEdge>'
    for i, (a, b, lbl) in enumerate(flows):
        pts = route(a, b)
        e = edge(f"Fl_{i}", pts)
        if lbl:
            (x1, y1), (x2, y2) = pts[0], pts[1]
            if abs(y1 - y2) < 1:
                # Label di atas ruas mendatar, dipusatkan pada ruas agar tidak menempel ke kotak tujuan.
                lw = max(30, min(90, abs(x2 - x1) - 8))
                lx, ly = min(x1, x2) + (abs(x2 - x1) - lw) / 2, y1 - 24
            else:
                lw = len(lbl) * 8 + 10
                lx, ly = x1 - 6 - lw, y1 + (6 if y2 > y1 else -26)   # di kiri garis tegak
            e = e.replace("</bpmndi:BPMNEdge>", f'<bpmndi:BPMNLabel><dc:Bounds x="{lx:.0f}" y="{ly:.0f}" width="{lw:.0f}" height="20" /></bpmndi:BPMNLabel></bpmndi:BPMNEdge>')
        P.append(e)
    for i, (a, b, _) in enumerate(msgs):
        A, B = box[a], box[b]
        xa = A[0] + A[2] / 2
        P.append(edge_label(f"Msg_{i}", a, b, [bottom(A) if B[1] > A[1] else top(A), (xa, B[1] if B[1] > A[1] else B[1] + B[3])]
                      if abs(xa - (B[0] + B[2] / 2)) < 1 else
                      [bottom(A) if B[1] > A[1] else top(A),
                       (xa, (A[1] + B[1] + B[3]) / 2 if B[1] < A[1] else (A[1] + A[3] + B[1]) / 2),
                       (B[0] + B[2] / 2, (A[1] + B[1] + B[3]) / 2 if B[1] < A[1] else (A[1] + A[3] + B[1]) / 2),
                       top(B) if B[1] > A[1] else bottom(B)]))
    for aid, _, tgt, pos in notes:
        A, B = box[aid], box[tgt]
        pts = {"below": [(B[0] + B[2] / 2, A[1]), bottom(B)],
               "right": [left(A), right(B)],
               "left": [right(A), left(B)]}[pos]
        P.append(edge(f"As_{aid}", pts))
    P.append('  </bpmndi:BPMNPlane></bpmndi:BPMNDiagram>')
    P.append('</bpmn:definitions>')
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, f"{name}.bpmn")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(P) + "\n")
    print("tersimpan:", path, "|", title)


def main():
    # ------------------------------------------------------------ 1. Pelaporan progres
    build(
        "AS-IS-1-Pelaporan-Progres", "Pelaporan progres pembangunan (as-is)",
        pools=[
            ("P_Peng", "Perusahaan pengembang", [
                ("L_Tek", "Tim teknis (memakai akun admin bersama)", 170),
                ("L_Sys", "PodoRukun Track", 250),
            ]),
            ("P_Beli", "Pembeli", [("L_Beli", "Pembeli")]),
        ],
        nodes=[
            ("S1", "start", "Pekerjaan tahap di lapangan berjalan", "L_Tek", 0, -20),
            ("T1", "task", "Memeriksa lapangan dan memotret", "L_Tek", 1, -20),
            ("T2", "task", "Masuk panel admin dengan akun admin bersama", "L_Tek", 2, -20),
            ("T3", "task", "Mengisi tahap, persentase, tanggal, dan catatan", "L_Tek", 3, -20),
            ("T4", "task", "Menyimpan progres", "L_Sys", 4, -50),
            ("T5", "task", "Mengirim notifikasi push ke pembeli unit", "L_Sys", 5, -50),
            ("T6", "task", "Mengunggah foto dokumentasi", "L_Tek", 6, -20),
            ("T7", "task", "Menyimpan foto ke penyimpanan berkas", "L_Sys", 7, -50),
            ("E1", "end", "Progres dan foto tampil di aplikasi pembeli", "L_Sys", 8, -50),
            ("B1", "task", "Menerima notifikasi dan melihat progres", "L_Beli", 5),
        ],
        flows=[("S1", "T1", ""), ("T1", "T2", ""), ("T2", "T3", ""), ("T3", "T4", ""), ("T4", "T5", ""),
               ("T5", "T6", ""), ("T6", "T7", ""), ("T7", "E1", "")],
        msgs=[("T5", "B1", "notifikasi progres")],
        notes=[
            ("N1", "Pembaruan rutin dilakukan dengan mengubah catatan progres yang sama", "T4", "below"),
            ("N2", "Tahap diisi bebas (19 variasi penulisan untuk ±4 tahap)", "T3", "right"),
            ("N3", "M2: perubahan progres dan foto tidak tercatat di log aktivitas", "T7", "below"),
        ],
    )

    # ------------------------------------------------------------ 2. Pencatatan pembayaran
    build(
        "AS-IS-2-Pencatatan-Pembayaran", "Pencatatan pembayaran (as-is)",
        pools=[
            ("P_Beli", "Pembeli", [("L_Beli", "Pembeli")]),
            ("P_Peng", "Perusahaan pengembang", [
                ("L_CS", "CS (memakai akun admin bersama)", 200),
                ("L_Keu", "Keuangan (di luar sistem)", 150),
                ("L_Sys", "PodoRukun Track", 240),
            ]),
        ],
        nodes=[
            ("B1", "task", "Membayar dan mengirim bukti pembayaran", "L_Beli", 0),
            ("B2", "task", "Melihat riwayat pembayaran", "L_Beli", 6),
            ("S1", "start", "Bukti pembayaran diterima", "L_CS", 0, -30),
            ("T1", "task", "Meneruskan bukti ke keuangan", "L_CS", 1, -30),
            ("K1", "task", "Mencocokkan bukti dengan rekening", "L_Keu", 2),
            ("T2", "task", "Masuk panel admin dengan akun admin bersama", "L_CS", 3, -30),
            ("T3", "task", "Mencatat nominal, tanggal, catatan, dan bukti", "L_CS", 4, -30),
            ("T4", "task", "Menyimpan pembayaran", "L_Sys", 5, -30),
            ("T5", "task", "Menghitung ulang total dibayar", "L_Sys", 6, -30),
            ("T6", "task", "Mencatat log aktivitas payment.created", "L_Sys", 7, -30),
            ("E1", "end", "Pembayaran tercatat", "L_Sys", 8, -30),
        ],
        flows=[("S1", "T1", ""), ("T1", "K1", ""), ("K1", "T2", "cocok"), ("T2", "T3", ""), ("T3", "T4", ""),
               ("T4", "T5", ""), ("T5", "T6", ""), ("T6", "E1", "")],
        msgs=[("B1", "S1", "bukti pembayaran"), ("T4", "B2", "riwayat pembayaran")],
        notes=[
            ("N1", "M1: pelaku tercatat sebagai akun admin, bukan orang", "T6", "below"),
        ],
    )

    # ------------------------------------------------------------ 3. Koreksi dan penghapusan data
    build(
        "AS-IS-3-Koreksi-Penghapusan", "Koreksi dan penghapusan data (as-is)",
        pools=[
            ("P_Peng", "Perusahaan pengembang", [
                ("L_Staf", "Staf bidang mana pun (akun admin bersama)", 220),
                ("L_Sys", "PodoRukun Track", 370),
            ]),
            ("P_Beli", "Pembeli", [("L_Beli", "Pembeli")]),
        ],
        nodes=[
            ("S1", "start", "Kesalahan data diketahui", "L_Staf", 0),
            ("G1", "xor", "Jenis koreksi?", "L_Staf", 1, 0),
            ("T1", "task", "Mengubah progres, foto, atau pembayaran", "L_Staf", 2, -50),
            ("T2", "task", "Menghapus progres, foto, atau pembayaran", "L_Staf", 6, 50),
            ("T3", "task", "Menimpa nilai lama dengan nilai baru", "L_Sys", 2, -100),
            ("G2", "xor", "Entitas pembayaran?", "L_Sys", 3, -100),
            ("T4", "task", "Mencatat log aktivitas tanpa nilai lama", "L_Sys", 4, -100),
            ("T5", "task", "Mengirim ulang notifikasi bila tahap atau persentase berubah", "L_Sys", 5, 0),
            ("T6", "task", "Menghapus baris secara permanen", "L_Sys", 6, 100),
            ("G3", "xor", "Entitas pembayaran?", "L_Sys", 7, 100),
            ("T7", "task", "Mencatat log aktivitas tanpa nominal", "L_Sys", 8, 10),
            ("E1", "end", "Data berubah; nilai lama hilang", "L_Sys", 9, -100),
            ("E2", "end", "Data terhapus; tidak dapat dipulihkan", "L_Sys", 9, 100),
            ("B1", "task", "Menerima notifikasi ulang", "L_Beli", 5),
        ],
        flows=[("S1", "G1", ""), ("G1", "T1", "ubah"), ("G1", "T2", "hapus"), ("T1", "T3", ""), ("T3", "G2", ""),
               ("G2", "T4", "ya"), ("G2", "T5", "tidak"), ("T4", "E1", ""), ("T5", "E1", ""),
               ("T2", "T6", ""), ("T6", "G3", ""), ("G3", "T7", "ya"), ("G3", "E2", "tidak"), ("T7", "E2", "")],
        msgs=[("T5", "B1", "notifikasi ulang")],
        notes=[
            ("N1", "M1: hak ubah dan hapus sama untuk semua staf, semua modul operasional", "T1", "right"),
            ("N2", "M2: progres dan foto sama sekali tidak tercatat di log aktivitas", "T3", "left"),
        ],
        label_below=("G3",),
    )


if __name__ == "__main__":
    main()
