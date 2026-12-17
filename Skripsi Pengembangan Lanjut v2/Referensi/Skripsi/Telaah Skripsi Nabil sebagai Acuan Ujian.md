# Telaah Skripsi Nabil sebagai Acuan Naskah Siap Ujian

Ditelaah 17 Desember 2026 dari `Skripsi Nabil.pdf` (206 halaman, versi 15–16 Desember 2026).
Judul: *Pengembangan Lanjut Modul Pengelolaan Iuran Lingkungan pada PodoRukun Track Berbasis Perbaikan Proses Bisnis dengan Model Incremental*.
Halaman Persetujuan sudah ditandatangani Pembimbing I (Dr. Mahrus Ali) dan Pembimbing II (Riswan Septriayadi Sianturi, Ph.D.).
Pembandingnya `Draf Skripsi v2 - Bab 1-6.pdf` (121 halaman, 17 Desember 2026).

Catatan: skripsi Nabil hanya contoh naskah yang lolos ke ujian, bukan aturan. Jika ada yang bertentangan dengan revisi dosen
pembimbingmu sendiri (skill `revisi-dosen`, R01–R31), ikuti revisi dosenmu. Contohnya sitasi bernomor halaman: Nabil memakainya sekitar 168 kali,
padahal revisi R12 untuk naskahmu melarangnya.

## 1. Kelengkapan naskah

| Bagian | Nabil | Draf v2 | Tindakan |
|---|---|---|---|
| Sampul, Persetujuan bertanda tangan, Pernyataan Orisinalitas | Ada | Sampul "DRAF SKRIPSI" saja | Pakai template skripsi lengkap saat naskah final |
| Prakata | Ada (2 hlm.) | Belum | Tulis paling akhir |
| Abstrak dan *Abstract* | Ada, 1 halaman masing-masing, berisi hasil angka | Belum | Tulis sesudah Bab 6–7 selesai |
| Daftar Isi, Tabel, Gambar, Lampiran | Ada | Ada | — |
| Bab 1–6 | Lengkap | Bab 5.2 dan 6.2–6.5 masih kosong | Isi sesudah inkremen 2 dan uji penerimaan dijalankan |
| Bab 7 Penutup (Kesimpulan, Saran) | Ada, 2 hlm. | Belum | Lihat bagian 4 |
| Lampiran | A–D, termasuk **lembar evaluasi increment** bertanda tangan | A–C | Tambah lampiran lembar evaluasi inkremen 1 dan 2 serta instrumen dan hasil uji penerimaan |
| Panjang | 206 hlm.; Bab 1–7 = 168 hlm.; 42 gambar, 66 tabel, sekitar 26 referensi | 121 hlm. (Bab 1–6 belum penuh); 16 gambar, 50 tabel, 37 referensi | Jumlah halaman bukan target |

## 2. Susunan bab

| Nabil | Draf v2 |
|---|---|
| Bab 4 Analisis Kebutuhan | Bab 4 Analisis Kebutuhan |
| Bab 5 Perancangan (semua increment) | Bab 5 Perancangan dan Implementasi (per inkremen) |
| Bab 6 Implementasi dan Pengujian (per increment + UAT + Pembahasan) | Bab 6 Pengujian dan Analisis Perbandingan |
| Bab 7 Penutup | (Bab 7 Penutup, belum ditulis) |

Susunan bab berbeda, tetapi keduanya lolos ke tahap yang sesuai, jadi susunan bab v2 tetap dipakai (keputusan 30 November).
Yang patut ditiru dari Nabil adalah urutan isinya: tiap inkremen berisi implementasi, pengujian, lalu evaluasi
(6.3.1–6.3.4), dan bab ditutup dengan subbab **Pembahasan** (6.7) yang menjawab tiap RM satu per satu.

## 3. Pola isi yang membuat naskah dianggap siap ujian

1. **RM, tujuan, pembahasan, dan kesimpulan saling sejajar.** Setiap subbab 6.7.x dibuka dengan "Rumusan masalah ke-n dijawab oleh…",
   lalu butir kesimpulan 7.1 mengikuti urutan RM. Untuk v2: buat 6.x Pembahasan dengan tiga subbab untuk RM 1–3,
   lalu tiga butir kesimpulan.
2. **Kriteria penerimaan ditetapkan sebelum data dikumpulkan dan ditulis di Bab 3**, lalu Bab 6 hanya mencocokkan hasilnya
   ("indeks ≥ 68% dan tidak ada tugas gagal akibat cacat modul"). Draf v2 sudah punya kriteria (seluruh skenario lulus; Tabel 3.5 = 100%).
   Pertahankan dan rujuk ulang di Bab 6.
3. **Evaluasi inkremen terdokumentasi.** Nabil memberi kode pada setiap pernyataan penyesuaian (D1.1) dan masukan (M1.1),
   lalu kode itu ditelusuri dari evaluasi, perbaikan, uji ulang (BB-06–BB-15), sampai Tabel 5.1 akhir. Draf v2 (3.6.5) sudah
   menetapkan langkahnya. Yang belum ada adalah lampiran lembar evaluasi bertanda tangan dan kode masukan yang bisa dirujuk dari Bab 5–6.
4. **Uji regresi disebut eksplisit**, termasuk jumlah pelaksanaan dan kegagalannya (18 pelaksanaan, 1 gagal akibat lingkungan uji).
   Ini bukti bahwa modul tidak mengganggu fungsi lama, setara dengan "kompatibel dengan data dan fungsi yang sudah ada" pada RM 2 v2.
   Di draf v2, "regresi" baru muncul di Bab 6 (5 kali) dan tidak ada di Bab 3. Tambahkan satu kalimat di 3.6.4 Pengujian.
5. **Tabel temuan per inkremen** (hasil aktual, penyebab, perbaikan, uji ulang). Draf v2 sudah punya 6.1.4 Temuan dan Perbaikan.
6. **Batas kesimpulan dinyatakan jujur.** Contohnya "proyeksi pada model proses, bukan hasil pengukuran pengoperasian nyata" dan
   "kesimpulan terbatas pada skenario yang dijalankan". Untuk v2, analisis perbandingan dilakukan di lingkungan uji, jadi tulis
   batas yang sama di pembahasan dan kesimpulan.
7. **Saran turun dari keterbatasan nyata** (aksesibilitas belum diukur, KF yang dibatalkan, kebutuhan pelanggan belum digali langsung).
   Saran v2 sebaiknya juga diambil dari keterbatasan yang tercatat di Bab 3 dan temuan Bab 6.
8. **Abstrak memuat angka hasil** (persentase indeks, jumlah skenario).

## 4. Format yang sudah sama dengan Nabil dan Panduan

| Aspek | Nabil | Draf v2 |
|---|---|---|
| Nomor persamaan (2.1) rata kanan | Ya | Ya |
| "Sumber:" di bawah gambar/tabel, rata tengah | Ya (11 baris, titik tengah x ≈ 312) | Ya sejak 17 Des (6 baris, x ≈ 313) |
| Judul tabel di atas, judul gambar di bawah, tebal | Ya | Ya |
| Tabel terpenggal diberi "(lanjutan)" | Ya | Ya (9 tabel) |
| Sitasi bernomor halaman `(…, 2018, pp.22–23)` | Dipakai | **Jangan ditiru** (R12) |
| Istilah "integrasi" untuk satu sistem | Dipakai ("data iuran terintegrasi") | **Jangan ditiru** (revisi dosen) |
| Istilah asing | *Increment* tetap bahasa Inggris | "Inkremen"; pertahankan konsistensi v2 |

## 5. Daftar kerja menuju naskah siap ujian (urut)

1. Kerjakan inkremen 2 sampai evaluasi pengawas, lalu tulis 5.2 dan 6.2.
2. Jalankan uji penerimaan dan analisis perbandingan (kunjungan ketiga), lalu tulis 6.3–6.5.
3. Lengkapi 6.5 Pembahasan agar menjawab RM 1–3 secara berurutan, termasuk batas kesimpulan.
4. Tulis Bab 7: tiga butir kesimpulan sejajar RM, saran dari keterbatasan.
5. Tambah lampiran lembar evaluasi inkremen (bertanda tangan) serta instrumen dan rekap uji penerimaan.
6. Tulis abstrak, *abstract*, dan prakata; rakit dengan template skripsi lengkap (Persetujuan, Orisinalitas).
7. Jalankan urutan pemeriksaan: `periksa-spok`, `bahasa-indonesia-skripsi`, `revisi-dosen`, lalu `bersihkan-metadata`.
