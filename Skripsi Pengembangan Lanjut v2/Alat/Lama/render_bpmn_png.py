"""Render berkas BPMN menjadi PNG dengan bpmn-js (sama dengan cetak_bahan_kunjungan.py).

Pemakaian (dari folder "Skripsi Pengembangan Lanjut v2"):
    python Alat/render_bpmn_png.py NAMA [NAMA ...]
NAMA = nama berkas di Proposal/Gambar/BPMN tanpa .bpmn. PNG disimpan di folder yang sama.
Butuh Playwright + Chromium dan akses ke unpkg.com.
"""
import os
import sys

from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BPMN_DIR = os.path.join(ROOT, "Proposal", "Gambar", "BPMN")
# Ukuran huruf label (bawaan bpmn-js 12 px); diperbesar agar terbaca setelah gambar diperkecil ke lebar halaman.
UKURAN_HURUF = 15
BPMN_JS = "https://unpkg.com/bpmn-js@17.11.1/dist/bpmn-viewer.production.min.js"


def main(names):
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page()
        pg.set_content(f"<html><body><div id='c' style='width:2000px;height:1200px'></div>"
                       f"<script src='{BPMN_JS}'></script></body></html>")
        pg.wait_for_function("window.BpmnJS !== undefined")
        for nama in names:
            xml = open(os.path.join(BPMN_DIR, nama + ".bpmn"), encoding="utf-8").read()
            svg = pg.evaluate("""async (xml) => {
                document.getElementById('c').innerHTML = '';
                const v = new BpmnJS({ container: '#c', textRenderer: { defaultStyle: { fontSize: FONT, lineHeight: 1.15 }, externalStyle: { fontSize: FONT - 1, lineHeight: 1.15 } } });
                const r = await v.importXML(xml);
                if (r.warnings.length) console.warn(r.warnings.map(w => w.message).join('; '));
                const { svg } = await v.saveSVG();
                v.destroy();
                return svg;
            }""".replace("FONT", str(UKURAN_HURUF)), xml)
            pp = b.new_page(device_scale_factor=2)
            pp.set_content("<html><body style='margin:0;background:#fff'>" + svg + "</body></html>")
            # Istilah asing "log" dicetak miring sesuai naskah.
            pp.evaluate(r"""() => {
                const NS = 'http://www.w3.org/2000/svg';
                document.querySelectorAll('svg tspan').forEach(t => {
                    if (t.children.length || !/\blog\b/i.test(t.textContent)) return;
                    const parts = t.textContent.split(/(\blog\b)/i);
                    t.textContent = '';
                    parts.forEach(s => {
                        if (!s) return;
                        const n = document.createElementNS(NS, 'tspan');
                        n.textContent = s;
                        if (/^log$/i.test(s)) n.setAttribute('font-style', 'italic');
                        t.appendChild(n);
                    });
                });
            }""")
            pp.query_selector("svg").screenshot(path=os.path.join(BPMN_DIR, nama + ".png"))
            pp.close()
            print("png:", nama)
        b.close()


if __name__ == "__main__":
    main(sys.argv[1:])
