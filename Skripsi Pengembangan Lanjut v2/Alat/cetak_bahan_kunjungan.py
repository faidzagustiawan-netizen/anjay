"""Rakit bahan cetak kunjungan 1: hak akses saat ini (bahasa awam) + tiga BPMN as-is, A4 mendatar.

Pemakaian (dari folder "Skripsi Pengembangan Lanjut v2"):
    python Alat/cetak_bahan_kunjungan.py
Keluaran: Kunjungan Perusahaan/Bahan Cetak Kunjungan 1 - Kondisi Saat Ini.pdf
          dengan argumen --png <folder>: PNG tiap BPMN (dirender dengan bpmn-js) ke folder itu

Hanya memuat kondisi saat ini (Draf Matriks Hak Akses bagian A, butir A5.1-A5.2).
Matriks usulan (bagian B) sengaja tidak dimuat agar jawaban narasumber tidak tergiring.
Butuh Playwright + Chromium dan akses ke unpkg.com untuk bpmn-js.
"""
import html
import os
import sys

from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BPMN_DIR = os.path.join(ROOT, "Proposal", "Gambar", "BPMN")
OUT = os.path.join(ROOT, "Kunjungan Perusahaan", "Bahan Cetak Kunjungan 1 - Kondisi Saat Ini.pdf")
BPMN_JS = "https://unpkg.com/bpmn-js@17.11.1/dist/bpmn-viewer.production.min.js"

PROSES = [
    ("AS-IS-1-Pelaporan-Progres", "Gambar 1. Pelaporan progres pembangunan (kondisi saat ini)"),
    ("AS-IS-2-Pencatatan-Pembayaran", "Gambar 2. Pencatatan pembayaran (kondisi saat ini)"),
    ("AS-IS-3-Koreksi-Penghapusan", "Gambar 3. Koreksi dan penghapusan data (kondisi saat ini)"),
]

PERAN = ["Pengelola sistem", "Pemilik", "Direksi", "Admin", "Pembeli"]
# Diturunkan dari Draf Matriks Hak Akses bagian A (kode backend salinan 5 Oktober 2026).
MATRIKS = [
    ("Proyek dan klaster", "L", "L", "L", "K", "–"),
    ("Unit rumah", "L", "L", "L", "K", "L (unit miliknya)"),
    ("Progres pembangunan", "L", "L", "L", "K", "L (unit miliknya)"),
    ("Foto dokumentasi", "L", "L", "L", "K", "L (unit miliknya)"),
    ("Kepemilikan unit dan pembayaran", "L", "L", "L", "K", "L (miliknya)"),
    ("Jadwal pembangunan, serah terima, retensi", "L", "L", "L", "K", "L; menanggapi serah terima"),
    ("Akun pembeli", "K", "L", "L", "K", "–"),
    ("Akun staf dan peran", "K", "L", "L", "–", "–"),
    ("Catatan riwayat perubahan (audit)", "L", "L", "L", "L", "–"),
    ("Data perusahaan dan banner", "K", "L", "L", "L", "–"),
]
JUMLAH_AKUN = "Pengelola sistem 1, pemilik 3, direksi 9, admin 5 (per salinan basis data 12 Oktober 2026)."


def halaman_matriks():
    kepala = "".join(f"<th>{html.escape(p)}</th>" for p in PERAN)
    baris = "".join(
        "<tr><td class='modul'>" + html.escape(m) + "</td>"
        + "".join(f"<td>{html.escape(x)}</td>" for x in sel) + "</tr>"
        for m, *sel in MATRIKS
    )
    return f"""
<section class="hal">
  <h1>Bahan Kunjungan 1 — Kondisi Sistem Saat Ini</h1>
  <p class="sub">Dipakai untuk butir A5.1–A5.2 lembar konfirmasi, <b>setelah</b> butir A.1–A.4 dijawab.
  Bahan ini menggambarkan sistem yang berjalan sekarang, bukan usulan.</p>
  <h2>Tabel 1. Hak akses saat ini menurut peran akun</h2>
  <table class="mx"><thead><tr><th class="modul">Data / menu</th>{kepala}</tr></thead><tbody>{baris}</tbody></table>
  <p class="ket"><b>K</b> = dapat menambah, mengubah, dan menghapus &nbsp;·&nbsp; <b>L</b> = hanya dapat melihat &nbsp;·&nbsp; <b>–</b> = tidak ada akses</p>
  <ul class="ket">
    <li>Akun admin dan direksi hanya melihat data perusahaannya sendiri; pengelola sistem dan pemilik melihat data ketiga perusahaan.</li>
    <li>Belum ada pembatasan per proyek maupun per bidang (teknis, keuangan, pemasaran).</li>
    <li>Jumlah akun: {JUMLAH_AKUN}</li>
  </ul>
  <div class="isian"><b>Catatan narasumber:</b></div>
</section>"""


def halaman_bpmn(svg, judul):
    return f"""
<section class="hal bpmn"><div class="gbr">{svg}</div><p class="cap">{html.escape(judul)}</p></section>"""


CSS = """
@page { size: A4 landscape; margin: 12mm 14mm; }
body { font-family: Calibri, Arial, sans-serif; font-size: 11pt; color: #000; margin: 0; }
.hal { page-break-after: always; height: 184mm; display: flex; flex-direction: column; }
.hal:last-child { page-break-after: auto; }
h1 { font-size: 15pt; margin: 0 0 2mm; }
h2 { font-size: 12pt; margin: 4mm 0 2mm; }
.sub { margin: 0; font-style: italic; }
table.mx { border-collapse: collapse; width: 100%; }
.mx th, .mx td { border: 1px solid #555; padding: 1.6mm 2mm; text-align: center; vertical-align: middle; }
.mx th { background: #dde3f0; }
.mx td.modul, .mx th.modul { text-align: left; width: 30%; }
.ket { margin: 2mm 0 0; font-size: 10pt; }
ul.ket { padding-left: 5mm; }
.isian { flex: 1; border: 1px solid #555; margin-top: 3mm; padding: 2mm; min-height: 18mm; }
.bpmn .gbr { flex: 1; display: flex; align-items: center; justify-content: center; overflow: hidden; }
.bpmn svg { max-width: 100%; max-height: 100%; width: 100%; height: auto; }
.cap { text-align: center; font-weight: bold; margin: 2mm 0 0; }
"""


def main():
    png_dir = sys.argv[sys.argv.index("--png") + 1] if "--png" in sys.argv else None
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(device_scale_factor=2)
        pg.set_content(f"<html><body><div id='c' style='width:2000px;height:1200px'></div>"
                       f"<script src='{BPMN_JS}'></script></body></html>")
        pg.wait_for_function("window.BpmnJS !== undefined")
        svgs = []
        for nama, _ in PROSES:
            xml = open(os.path.join(BPMN_DIR, nama + ".bpmn"), encoding="utf-8").read()
            svg = pg.evaluate("""async (xml) => {
                document.getElementById('c').innerHTML = '';
                const v = new BpmnJS({ container: '#c' });
                await v.importXML(xml);
                v.get('canvas').zoom('fit-viewport');
                const { svg } = await v.saveSVG();
                v.destroy();
                return svg;
            }""", xml)
            svgs.append(svg)
            if not png_dir:
                continue
            pp = b.new_page(device_scale_factor=2)
            pp.set_content("<html><body style='margin:0;background:#fff'>" + svg + "</body></html>")
            el = pp.query_selector("svg")
            el.screenshot(path=os.path.join(png_dir, nama + ".png"))
            pp.close()
            print("png:", nama)
        isi = halaman_matriks() + "".join(halaman_bpmn(s, j) for s, (_, j) in zip(svgs, PROSES))
        doc = b.new_page()
        doc.set_content(f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{isi}</body></html>")
        doc.pdf(path=OUT, format="A4", landscape=True, print_background=True, prefer_css_page_size=True)
        b.close()
    print("tersimpan:", OUT)


if __name__ == "__main__":
    main()
