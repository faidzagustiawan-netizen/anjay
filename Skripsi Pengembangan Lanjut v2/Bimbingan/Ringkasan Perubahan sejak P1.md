# Ringkasan Perubahan Naskah sejak P1 (25 November 2026)

Berkas terlampir: Draf Skripsi v2 - Bab 1-6 (169 halaman). Nomor halaman di bawah mengikuti berkas tersebut.

Yth. Bapak/Ibu Dosen Pembimbing,

Berikut saya sampaikan ringkasan perubahan naskah sejak P1 pada 25 November 2026. Pada P1, naskah yang dibahas adalah proposal Bab 1–4. Sesuai arahan Bapak/Ibu, saya mengerjakan inkremen terlebih dahulu, kemudian menuliskan hasilnya. Naskah sekarang memuat Bab 1–6 beserta Lampiran A–C.

## 1. Pengerjaan inkremen

1. Inkremen 1 (akun per staf dan matriks hak akses) telah selesai dikembangkan dan diuji dengan 509 kasus uji (43 *white box* dan 466 *black box*) yang seluruhnya lulus. Pada 15 Desember 2026, inkremen 1 didemokan kepada pengawas. Keenam belas skenario demo dinilai sesuai dan inkremen 1 diterima tanpa perubahan (subbab 5.1.5, hlm. 83; Lampiran C, hlm. 157).
2. Inkremen 2 (*log* aktivitas dengan nilai lama dan nilai baru serta pemulihan data terhapus) diawali dengan wawancara kebutuhan pada hari yang sama (Lampiran A.8, hlm. 152), kemudian dikembangkan dan diuji. Seluruh 598 kasus uji kedua inkremen lulus, dan cakupan *log* aktivitas mencapai 39 dari 39 pasangan entitas dan operasi (subbab 6.2, hlm. 126).

## 2. Revisi pada Bab 1–4

1. Bab 3 disusun ulang dengan Gambar 3.1 yang baru. Analisis kebutuhan kini berada di dalam siklus setiap inkremen (subbab 3.6, hlm. 33), dan kebutuhan inkremen 2 pada Bab 4 hanya berstatus bahan awal yang dikonfirmasi ulang pada wawancara inkremen 2.
2. Sitasi pada paragraf pertama latar belakang ditulis atas nama NIST dan diletakkan pada setiap klaim.
3. Istilah "uji terima" diganti menjadi "uji penerimaan" di seluruh naskah, dan bentuk UAT dijelaskan menurut ISTQB (subbab 2.2.16, hlm. 27).
4. Judul subbab Bab 2 diringkas, dan analisis tematik dipisahkan menjadi subbab tersendiri (subbab 2.2.9, hlm. 18).
5. Subbab Jadwal Penelitian dan seluruh sitasi pada Bab 3 dihapus. Bab 3 merujuk subbab Bab 2.
6. Subbab Atribut Kualitas FURPS ditambahkan (subbab 2.2.13, hlm. 25), dan setiap kebutuhan nonfungsional diberi kategori mutu (Tabel 4.10, hlm. 61).
7. *Use case* UC01–UC03 dipecah menjadi sembilan *use case* yang masing-masing memiliki satu tujuan, dan Gambar 4.7 digambar ulang (hlm. 63).
8. Setiap kebutuhan fungsional diberi kolom Sumber berisi kode jawaban wawancara (Tabel 4.8, hlm. 58).
9. Beberapa penjelasan ditambahkan untuk memperkuat metodologi:
   1. pembeda tiga pemeriksaan pemulihan pembayaran (Tabel 3.7, hlm. 42);
   2. pembatasan klaim efektivitas menurut jenis faktor penyebab (subbab 3.9, hlm. 42);
   3. risiko bias narasumber beserta cara pengendaliannya (subbab 3.4, hlm. 30);
   4. batasan kepatuhan pemakaian akun per staf (subbab 1.5, hlm. 4).

## 3. Bagian baru

1. Bab 5 Perancangan dan Implementasi (hlm. 69) menguraikan setiap inkremen menurut tahapnya, yaitu analisis kebutuhan, perancangan, implementasi, dan evaluasi inkremen. Keutuhan data lama sesudah migrasi ditunjukkan pada Tabel 5.4 dan Tabel 5.10.
2. Bab 6 Pengujian dan Analisis Perbandingan (hlm. 101) memuat hasil pengujian setiap inkremen:
   1. pengujian *white box* sepuluh fungsi ditulis dalam empat langkah, yaitu graf alir, kompleksitas siklomatis, jalur independen, dan kasus uji (subbab 6.1.2, hlm. 101);
   2. pengujian *black box* dengan teknik kasus uji per kebutuhan fungsional, *equivalence partitioning*, *boundary value analysis*, dan regresi (subbab 6.1.3, hlm. 119);
   3. tangkapan layar eksekusi pengujian di terminal sebagai bukti pelaksanaan (Gambar 6.7, 6.8, 6.13, dan 6.14).
3. Lampiran C memuat lembar evaluasi inkremen 1 yang diisi pengawas (hlm. 157).

## 4. Perbaikan penulisan dan format

1. Tautan DOI pada daftar referensi tidak lagi berwarna biru.
2. Setiap tabel yang memuat kode diberi keterangan di bawahnya.
3. Tabel 6.16 dipisahkan per kolom L, T, U, dan H (hlm. 121), dan Tabel 6.17 memisahkan baris aksi yang diizinkan dan yang ditolak (hlm. 122).
4. Rumus pada judul kolom Tabel 6.2 dihapus sehingga kolom hanya memuat nilai (hlm. 102).
5. Judul tabel yang terlalu panjang dipendekkan sehingga tidak ada entri Daftar Tabel yang berganti baris. Halaman setengah kosong dan tabel lanjutan yang terpotong juga diperbaiki.
6. Penulisan "algoritme" dipertahankan karena mengikuti Panduan Skripsi Filkom v3.0.

## 5. Bagian yang belum selesai

Bagian yang ditandai kuning pada naskah masih menunggu pelaksanaan kegiatan berikut:

1. subbab 5.2.5 Evaluasi Inkremen 2, menunggu demo inkremen 2 kepada pengawas;
2. subbab 6.3 Uji Penerimaan, 6.4 Analisis Perbandingan, dan 6.5 Pembahasan Efektivitas, menunggu evaluasi inkremen 2 dan uji penerimaan oleh staf;
3. Bab 7 Penutup dan abstrak.

Atas perhatian dan arahan Bapak/Ibu, saya mengucapkan terima kasih.

Hormat saya,

Muhammad Faidz Agustiawan
