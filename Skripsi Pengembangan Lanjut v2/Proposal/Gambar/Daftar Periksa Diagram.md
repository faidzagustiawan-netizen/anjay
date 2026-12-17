# Daftar Periksa Diagram (disunting sendiri)

Tujuan: setiap diagram dibuka, diperiksa, dan disimpan sendiri di aplikasinya, lalu diekspor ulang ke PNG dengan nama yang sama. Setelah semua selesai, naskah diperbarui dengan menukar gambar di docx, bukan dengan merakit ulang dari md.

Cara ekspor ada di `SUMBER GAMBAR.md`. Centang setiap butir setelah selesai.

## Camunda Modeler (`BPMN/*.bpmn`)

Untuk setiap berkas, periksa hal berikut:
- Urutan tugas sesuai hasil wawancara (kode A di Lampiran A).
- Setiap *gateway* berlabel pertanyaan dan setiap cabangnya berlabel.
- Setiap *end event* diberi nama.
- Garis alur tidak menimpa kotak atau label.
- Kata *log* dan istilah asing lain dicetak miring. Ini butir 4 Daftar Perubahan; Camunda tidak mendukung huruf miring, jadi pertimbangkan memakai "catatan aktivitas" atau terima huruf tegak.

| Gambar | Berkas | Dibuka dan diperiksa | Disimpan (Ctrl+S) | Diekspor PNG |
|---|---|---|---|---|
| 4.1 | `AS-IS-1-Pelaporan-Progres.bpmn` | [ ] | [ ] | [ ] |
| 4.2 | `AS-IS-2-Pencatatan-Pembayaran.bpmn` | [ ] | [ ] | [ ] |
| 4.3 | `AS-IS-3-Koreksi-Penghapusan.bpmn` | [ ] | [ ] | [ ] |
| 4.4 | `TO-BE-1-Pelaporan-Progres.bpmn` | [ ] | [ ] | [ ] |
| 4.5 | `TO-BE-2-Pencatatan-Pembayaran.bpmn` | [ ] | [ ] | [ ] |
| 4.6 | `TO-BE-3-Koreksi-Penghapusan.bpmn` | [ ] | [ ] | [ ] |

Tanda berhasil: setelah disimpan, berkas `.bpmn` memuat `exporter="Camunda Modeler"`.

## draw.io Desktop (`*.drawio`)

| Gambar | Berkas | Yang diperiksa | Disimpan | Diekspor PNG |
|---|---|---|---|---|
| 3.1 | `Gambar 3.1 Alur penelitian.drawio` | Kotak proses bersudut bulat; simbol proses diagram alir standar adalah persegi biasa | [ ] | [ ] |
| 4.7 | `UML/Gambar 4.7 Diagram use case.drawio` | Urutan UC07 terselip di antara UC04 dan UC05; pastikan memang disengaja | [ ] | [ ] |
| 6.1 | `Graf/Gambar 6.1 Graf alir authorizeFeature.drawio` | Mata panah ke simpul 8 masih miring | [ ] | [ ] |
| 6.2 | `Graf/Gambar 6.2 Graf alir pr_catat_aktivitas.drawio` | Simpul dan sisi sesuai tabel simpul di Bab 6 | [ ] | [ ] |
| C.1–C.5 | `Graf/Gambar C.*.drawio` | Simpul dan sisi sesuai tabel simpul di Lampiran C | [ ] | [ ] |
| D.1–D.3 | `Graf/Gambar D.*.drawio` | Simpul dan sisi sesuai tabel simpul di Lampiran D | [ ] | [ ] |

Untuk setiap graf alir, cocokkan jumlah simpul (N), sisi (E), dan simpul predikat (P) dengan Tabel 6.2. Rumusnya V(G) = E − N + 2 = P + 1.

Tanda berhasil: setelah disimpan, berkas `.drawio` memuat `host="Electron"`.

## PlantUML (`UML/*.puml`)

Gambar 5.1–5.3 dan 5.7–5.9 (inkremen 2, dibuat 17 Des 2026) tetap memakai PlantUML. Baca teks `.puml`, sesuaikan dengan pemahamanmu tentang kode, lalu render:

```
java -jar "Alat/plantuml.jar" -tpng "Proposal/Gambar/UML/Gambar 5.2 Diagram sekuens pemeriksaan hak aksi.puml"
```
