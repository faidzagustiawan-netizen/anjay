# Model Proses Bisnis (BPMN 2.0)

Dibuat 5 Oktober 2026 atas permintaan pembimbing, sebelum bahan bimbingan berikutnya disusun.

| Berkas | Isi |
|---|---|
| `BPMN kondisi berjalan (as-is).bpmn` | Sumber yang dapat disunting: lembar kerja bersama + aplikasi pesan instan |
| `BPMN kondisi usulan (to-be).bpmn` | Sumber yang dapat disunting: modul pelacakan progres PodoRukun Track |
| `BPMN kondisi usulan tanpa perangkat lunak.bpmn` | Pembanding: proses setelah diperbaiki sejauh mungkin tanpa membangun sistem (aturan kerja + fitur lembar kerja) |
| `*.png` | Hasil render untuk naskah (skala 3x, siap cetak) |
| `*.svg` | Hasil render vektor (bisa disisipkan ke Word 365) |

## Cara membuka dan menyunting

- **Di peramban:** buka <https://demo.bpmn.io>, seret berkas `.bpmn` ke halaman. Setelah selesai, unduh lewat ikon unduh di kiri bawah (BPMN untuk sumber, SVG/PNG untuk gambar).
- **Aplikasi desktop:** Camunda Modeler (gratis), File > Open.
- Berkasnya XML BPMN 2.0 baku (OMG, 2013), jadi bisa juga dibuka Bizagi atau Signavio lewat impor.

Setelah menyunting `.bpmn`, ekspor ulang PNG supaya gambar di naskah ikut berubah.

## Isi model

**Kondisi berjalan.** Pool PT PodoRukun dengan lane Tim Teknis dan Marketing, plus pool Pelanggan (kotak hitam).
- Tim Teknis: memeriksa pekerjaan di lapangan, membuka lembar kerja dan mencari baris unit, menimpa isi sel, menyimpan foto secara terpisah.
- Marketing (dipicu timer setiap hari kerja): membuka lembar kerja, mencari baris yang berubah, gerbang "Ada perubahan?", mencari pemilik dan kontak, menyusun pesan, mengirim lewat aplikasi pesan instan, gerbang "Masih ada unit yang berubah?" yang mengulang per unit.
- Anotasi M1-M5 ditempel pada aktivitas tempat masalah itu muncul, sesuai daftar permasalahan pada Tabel matriks penelusuran dan Lampiran A.

**Kondisi usulan.** Pool PT PodoRukun dengan lane Tim Teknis dan Sistem PodoRukun Track, plus pool Pelanggan. Marketing tidak lagi terlibat.
- Tim Teknis: memeriksa pekerjaan, membuka modul progres dan memilih unit, memilih tahap dan mengisi capaian, mengunggah foto, menyimpan.
- Sistem: memvalidasi isian (bila tidak valid kembali ke Tim Teknis), menyimpan entri baru beserta foto ke basis data, menentukan pemilik unit, mengirim notifikasi WhatsApp, mencatat status pengiriman.
- Anotasi "M1-M5 ditangani" menunjukkan mekanisme penanganan tiap masalah.

**Kondisi usulan tanpa perangkat lunak.** Menjawab pertanyaan "apakah cukup dengan perbaikan proses (BPI) saja?". Lane Tim Teknis dan Marketing, plus pool Pelanggan.
- Tim Teknis menambah baris baru (bukan menimpa) dengan tahap dari daftar pilihan, lalu mengisi tautan folder foto.
- Marketing tidak lagi memeriksa setiap hari, tetapi membuka pemberitahuan perubahan, mengambil kontak dari baris yang sama, lalu tetap menyusun dan mengirim pesan satu per satu.
- Anotasi: M2 dan M4 tuntas, M1, M3, M5 sebagian, dan sisa yang tidak dapat diselesaikan: lembar kerja memuat data seluruh pelanggan sehingga tidak dapat dibagikan kepada pelanggan.
- Isi model ini sejalan dengan Tabel 3.2 naskah v12 dan kolom baru Lampiran A.3.

## Yang masih harus dikonfirmasi

Model disusun dari naskah v12 (1.1, matriks penelusuran, Lampiran A) dan keterangan user. Repositori sistem tidak tersedia di mesin ini saat model dibuat, jadi butir berikut **belum dicocokkan dengan kode**:

1. Langkah "Memvalidasi isian" beserta jalur kembalinya. Perlu dicek apa yang benar-benar divalidasi di backend.
2. Pengiriman notifikasi: dimodelkan langsung dari sistem. Di kode, pengiriman lewat antrean BullMQ. Ada mekanisme pengulangan atau tidak belum dimodelkan (masih jadi kasus uji UK-05).
3. "Menyimpan foto dokumentasi secara terpisah" pada kondisi berjalan: di mana foto disimpan dulu (galeri, grup WhatsApp, folder bersama) belum diketahui.
4. Pada kondisi berjalan, siapa yang membuka lembar kerja dan seberapa sering Tim Teknis memperbarui, perlu ditanyakan pada sesi konfirmasi (Lampiran A.2).
5. Aplikasi lembar kerja yang dipakai (Google Sheets, Excel daring, atau lainnya). Model tanpa perangkat lunak mengandaikan ada fitur pemberitahuan perubahan, riwayat versi, dan validasi data.
6. Aplikasi bergerak pelanggan (cakupan Nabil) sengaja tidak dimodelkan. Pelanggan tetap kotak hitam.
