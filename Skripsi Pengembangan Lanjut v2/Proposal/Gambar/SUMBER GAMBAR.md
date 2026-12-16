# Sumber gambar naskah

Setiap gambar di naskah punya berkas mentah yang dapat dibuka dan diedit manual.
Perakit (`Alat/rakit_proposal.py`) hanya membaca berkas PNG, jadi alurnya selalu:
edit berkas mentah, ekspor PNG dengan nama yang sama di folder yang sama, lalu rakit ulang.

| Gambar | Berkas mentah | Perangkat lunak | PNG yang dipakai naskah |
|---|---|---|---|
| 2.1 Model *incremental* | Tidak ada; dikutip dari Pressman (2010) | – | `Gambar 2.1 Model incremental.png` |
| 3.1 Alur penelitian | `Gambar 3.1 Alur penelitian.drawio` | draw.io Desktop | `Gambar 3.1 Alur penelitian.png` |
| 4.1 BPMN *as-is* pelaporan progres | `BPMN/AS-IS-1-Pelaporan-Progres.bpmn` | Camunda Modeler | `BPMN/AS-IS-1-Pelaporan-Progres.png` |
| 4.2 BPMN *as-is* pencatatan pembayaran | `BPMN/AS-IS-2-Pencatatan-Pembayaran.bpmn` | Camunda Modeler | `BPMN/AS-IS-2-Pencatatan-Pembayaran.png` |
| 4.3 BPMN *as-is* koreksi dan penghapusan | `BPMN/AS-IS-3-Koreksi-Penghapusan.bpmn` | Camunda Modeler | `BPMN/AS-IS-3-Koreksi-Penghapusan.png` |
| 4.4 BPMN *to-be* pelaporan progres | `BPMN/TO-BE-1-Pelaporan-Progres.bpmn` | Camunda Modeler | `BPMN/TO-BE-1-Pelaporan-Progres.png` |
| 4.5 BPMN *to-be* pencatatan pembayaran | `BPMN/TO-BE-2-Pencatatan-Pembayaran.bpmn` | Camunda Modeler | `BPMN/TO-BE-2-Pencatatan-Pembayaran.png` |
| 4.6 BPMN *to-be* koreksi dan penghapusan | `BPMN/TO-BE-3-Koreksi-Penghapusan.bpmn` | Camunda Modeler | `BPMN/TO-BE-3-Koreksi-Penghapusan.png` |
| 4.7 Diagram *use case* | `UML/Gambar 4.7 Diagram use case.drawio` | draw.io Desktop | `UML/Gambar 4.7 Diagram use case.png` |
| 5.1 Diagram kelas inkremen 1 | `UML/Gambar 5.1 Diagram kelas inkremen 1.puml` | PlantUML (`java -jar Alat/plantuml.jar -tpng`) | `UML/Gambar 5.1 Diagram kelas inkremen 1.png` |
| 5.2 Diagram sekuens pemeriksaan hak aksi | `UML/Gambar 5.2 ....puml` | PlantUML | `UML/Gambar 5.2 Diagram sekuens pemeriksaan hak aksi.png` |
| 5.3 Diagram sekuens pengaturan hak peran | `UML/Gambar 5.3 ....puml` | PlantUML | `UML/Gambar 5.3 Diagram sekuens pengaturan hak peran.png` |
| 6.1 dan C.1-C.5 Graf alir *white box* inkremen 1 | `Graf/*.drawio` (dibangkitkan awal oleh `Alat/buat_graf_alir_drawio.py`, dapat diedit bebas) | draw.io Desktop | `Graf/*.png` |
| 5.4-5.6 Tangkapan layar panel admin inkremen 1 | Panel admin lokal (`podorukuntrack_dev` teranonimkan), akun uji pengawas dan CS, Playwright 1366 px skala 2. Gambar 5.5 dipotong ke tabel hak | Tangkapan layar | `Layar/*.png` |
| 6.2 dan D.1-D.3 Graf alir *white box* inkremen 2 | `Graf/*.drawio` (dibangkitkan awal oleh `Alat/buat_graf_alir_inkremen2.py`) | draw.io Desktop | `Graf/*.png` |
| Simbol notasi tabel Bab 2 | `Alat/gambar_notasi.py` (kode) | Python | `Notasi/*.png` |

## Cara ekspor

- **draw.io Desktop**: File > Export as > PNG. Zoom 300%, Border width 10, Transparent background tidak dicentang. Simpan menimpa PNG di atas.
- **Camunda Modeler**: buka berkas `.bpmn`, edit, simpan (Ctrl+S), lalu File > Export as image > PNG. Simpan menimpa PNG di atas.
- Cadangan tanpa aplikasi: `python Alat/render_bpmn_png.py NAMA` (BPMN) atau `python Alat/render_drawio_png.py "jalur.drawio"` (draw.io).

## Peringatan

- **Jangan jalankan lagi** `Alat/buat_bpmn.py` atau `Alat/buat_bpmn_tobe.py` setelah mengedit `.bpmn` secara manual: kedua skrip itu menulis ulang keenam berkas `.bpmn` dan menghapus hasil editan.
- `Lama/` dan `Alat/Lama/` berisi sumber versi sebelumnya (PlantUML, matplotlib); tidak dipakai naskah.
- `Gambar 3.2 Contoh graf alir ...png` tidak dipakai naskah saat ini.
