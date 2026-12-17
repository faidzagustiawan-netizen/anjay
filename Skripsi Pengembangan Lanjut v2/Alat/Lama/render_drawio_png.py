"""Render berkas .drawio menjadi PNG (300 dpi kira-kira) dengan penampil resmi draw.io.

Cara utama: buka .drawio di draw.io Desktop, lalu File > Export as > PNG (Zoom 300%, Border 10).
Skrip ini hanya cadangan bila draw.io Desktop tidak terpasang.

Pemakaian (dari folder "Skripsi Pengembangan Lanjut v2"):
    python Alat/render_drawio_png.py "Proposal/Gambar/Gambar 3.1 Alur penelitian.drawio" [...]
PNG disimpan di samping berkas .drawio dengan nama yang sama.
Butuh Playwright + Chromium dan akses ke viewer.diagrams.net.
"""
import os
import sys

from playwright.sync_api import sync_playwright

VIEWER = "https://viewer.diagrams.net/js/viewer-static.min.js"
SKALA = 3  # faktor perbesaran piksel


def main(paths):
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(device_scale_factor=SKALA)
        pg.set_content("<html><body style='margin:0;background:#fff'><div id='c'></div>"
                       f"<script src='{VIEWER}'></script></body></html>")
        pg.wait_for_function("window.GraphViewer !== undefined")
        for path in paths:
            xml = open(path, encoding="utf-8").read()
            pg.evaluate("""(xml) => {
                const c = document.getElementById('c');
                c.innerHTML = '';
                const d = document.createElement('div');
                d.className = 'mxgraph';
                d.setAttribute('data-mxgraph', JSON.stringify({xml: xml, border: 10, toolbar: '', nav: false, resize: true}));
                c.appendChild(d);
                GraphViewer.processElements();
            }""", xml)
            pg.wait_for_selector("#c svg")
            pg.wait_for_timeout(500)
            out = os.path.splitext(path)[0] + ".png"
            pg.locator("#c svg").first.screenshot(path=out, omit_background=False)
            print("png:", out)
        b.close()


if __name__ == "__main__":
    main(sys.argv[1:])
