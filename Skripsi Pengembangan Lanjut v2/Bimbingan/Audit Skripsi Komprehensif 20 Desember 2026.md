# Audit Skripsi Komprehensif

Naskah: *Pengembangan Lanjut Modul Pengelolaan Aktivitas Pengguna pada Sistem Informasi Progres Konstruksi PT PodoRukun Menggunakan Model Incremental*
Tanggal audit: 20 Desember 2026
Objek: Bagian Awal, Bab 1–7, dan Lampiran A–E (berkas `.md` di folder `Proposal`), seluruh gambar, kode di folder `Sistem`, dan berkas bukti di folder `Pengujian`

**Cara membaca lokasi.** Lokasi ditulis sebagai subbab, lalu nomor baris berkas `.md` bila diperlukan (misalnya "5.2.2.4, baris 457"). Nomor halaman tidak dipakai karena berkas PDF yang ada lebih lama daripada `.md` (temuan 26).

**Penanda.** *Terverifikasi* berarti temuan dicocokkan dengan kode, log, gambar, atau sumber pustaka. *Dari teks* berarti temuan berasal dari perbandingan antarbagian naskah. *Perlu Verifikasi* berarti buktinya tidak tersedia atau belum diperiksa.

---

## A. Executive Summary

### Penilaian umum

Naskah ini lengkap, runtut, dan dapat ditelusuri dari masalah sampai kesimpulan. Hampir semua angka yang diperiksa cocok dengan buktinya. Tidak ditemukan kesalahan berkategori CRITICAL. Namun, ada dua temuan HIGH yang perlu diselesaikan sebelum sidang karena menyentuh klaim utama, yaitu angka penolakan 100% dan pelindungan data pribadi pembeli.

### Kekuatan utama

1. Rantai penelusuran jelas: masalah, faktor penyebab, kebutuhan, kasus uji, ukuran, lalu kesimpulan (Tabel 1.1, 4.22, dan 6.38).
2. Hasil dilaporkan jujur. Tingkat penerimaan 72,7% pada pelaksanaan pertama tetap disajikan walaupun lembar uji semula menandai semua skenario lulus.
3. Faktor F1 dan F5 tidak diklaim teratasi walaupun pengawas menilainya teratasi.
4. Angka teknis akurat. Jumlah kasus uji (509 dan 598), kompleksitas siklomatis F1–F10, angka basis data, dan statistik baris kode cocok dengan bukti.
5. Keterbatasan diungkap, yaitu narasumber tunggal, peserta dari satu perusahaan, jumlah aksi yang kecil, dan lingkungan uji.

### Kelemahan utama

1. Angka penolakan aksi di luar hak sebesar 100% tidak sesuai dengan Tabel 5.1 (temuan 1).
2. Data pribadi pembeli masih tertinggal pada tabel log lama setelah data dimusnahkan (temuan 2).
3. Beberapa pernyataan tentang sistem berbeda dari kode (temuan 7, 8, dan 28).
4. Beberapa pengujian yang dijanjikan di Bab 3 tidak dijalankan atau tidak dilaporkan (temuan 3, 4, dan 10).
5. Sebagian ukuran perbandingan sudah dapat ditebak hasilnya sehingga daya buktinya terbatas (temuan 20 dan 21).

### Risiko sidang terbesar

Penguji membuka Tabel 5.1, melihat bahwa CS tidak berhak atas foto sesudah perbaikan, lalu meminta demonstrasi. Sistem akan menerima aksi tersebut, padahal naskah menyatakan seluruh aksi terlarang ditolak.

### Tingkat kesiapan

**Siap maju setelah revisi wajib.** Temuan 1 dan 2 perlu keputusan penulis, yaitu memperbaiki sistem atau memperbaiki pernyataan. Temuan lain sebagian besar dapat diselesaikan dengan menyunting naskah.

---

## B. Audit Kelengkapan Dokumen

### Komponen naskah

| Komponen | Keadaan |
|---|---|
| Sampul, persetujuan, pernyataan orisinalitas | Ada; tanggal masih berupa penanda (temuan 27) |
| Prakata | Ada; dua butir, tanggal, dan surel masih berupa penanda |
| Abstrak dan *abstract* | Ada; 258 dan 298 kata, sesuai anjuran Panduan 200–300 kata |
| Kata kunci | Ada; 6 butir, sesuai anjuran 5–7 |
| Daftar isi, tabel, gambar, dan lampiran | Ada pada rakitan; perlu dirakit ulang |
| Bab 1–7 | Lengkap |
| Daftar referensi | Ada; seluruh sitasi memiliki pasangan dan sebaliknya |
| Lampiran A–E | Lengkap |
| Komponen wajib pengembangan lanjut (analisis, perancangan, implementasi, pengujian, perbandingan) | Lengkap |

### Sudah diperiksa

- Seluruh teks Bagian Awal, Bab 1–7, Lampiran A (dari berkas hasil wawancara), dan Lampiran B–E
- Seluruh gambar: 6 BPMN, alur penelitian, *use case*, 2 diagram kelas, 4 diagram sekuens, 5 tangkapan layar, 10 graf alir, 4 tangkapan terminal, dan 10 bukti uji penerimaan; pengecualiannya Gambar 2.1
- Log pengujian, log perbandingan, skrip perbandingan, dan kode modul yang terkait
- 26 DOI yang dicocokkan ke Crossref: judul, penulis, dan tahunnya sesuai; satu perbedaan terbitan dibahas pada temuan 53
- Klaim angka dan klaim utama dari 17 sumber yang dicocokkan ke berkas PDF-nya, misalnya Padayachee (91%, 73%, 64%), Song (98 dan 288 responden), Renaud (154), Moh (300), Ayala-Rivera (285), Kuhrmann (69), dan Dumas (29 heuristik): seluruh angkanya ditemukan pada sumber

### Belum dapat diverifikasi

| Hal | Sebab |
|---|---|
| Klaim dari Braun dan Clarke (2006) serta McLeod dan Schell (2007) | Berkas PDF tidak ada di folder `Referensi` |
| Ketepatan setiap parafrase Pressman, Dumas, OMG, NIST, OWASP, ISTQB, dan UU PDP | Tidak dicocokkan kalimat demi kalimat |
| Gambar 2.1 dan tampilan rumus pada Word | Belum dilihat secara visual |
| Keadaan wawancara, demo, dan uji penerimaan yang sebenarnya | Hanya diperiksa lewat dokumen, bukan rekaman |
| Eksekusi 598 kasus uji pada 19 Desember 2026 | Tidak ada log yang tersimpan (temuan 6) |
| Nomor halaman dan tata letak akhir | Rakitan belum diperbarui (temuan 26) |

Kasus uji tidak dijalankan ulang pada audit ini.

---

## C. Hasil Audit per Bab

### Bagian Awal

- **Substansi.** Abstrak memuat latar belakang, metode, hasil, batasan, dan simpulan. Versi Inggris setara dengan versi Indonesia.
- **Masalah.** Penanda `[SESUAIKAN]` belum diisi. Klaim penolakan 100% pada abstrak terdampak temuan 1.
- **Penilaian.** Baik setelah penanda diisi.

### Bab 1 Pendahuluan

- **Substansi.** Masalah didukung data dan wawancara. Rumusan masalah, tujuan, dan Tabel 1.1 selaras. Batasan masalah jelas.
- **Masalah mayor.** Tidak ada.
- **Masalah minor.** Celah penelitian bergantung pada pernyataan di 2.1 yang terlalu umum (temuan 15). Beberapa kalimat terlalu panjang (temuan 55).
- **Penilaian.** Baik.

### Bab 2 Landasan Kepustakaan

- **Substansi.** Teori dipakai di bab lain, bukan hanya definisi. Tabel 2.1 mengaitkan penelitian terdahulu dengan keputusan rancangan. Pemilihan model proses disertai perbandingan.
- **Masalah mayor.** Subbab 2.2.4 menyatakan nilai lama pada log menjadi dasar pemulihan, padahal sistem memakai tabel arsip (temuan 11). Subbab 2.1 menyatakan setiap pengendalian dibahas terpisah, padahal Ayala-Rivera menggabungkan tiga di antaranya (temuan 15).
- **Masalah minor.** Format entri ISTQB dan kalimat akhir 2.2.6.
- **Penilaian.** Baik.

### Bab 3 Metodologi Penelitian

- **Substansi.** Tahapan jelas dan sesuai dengan Gambar 3.1. Risiko peran ganda pengawas dibahas terbuka. Rumus dan batas klaim ukuran dijelaskan.
- **Masalah mayor.** Janji uji batas masa simpan tidak terpenuhi (temuan 3). Ukuran perbandingan sebagian tautologis (temuan 20 dan 21).
- **Masalah minor.** Penyamaran nama perusahaan dijelaskan dua kali pada 3.4.
- **Penilaian.** Baik. Kejujuran tentang batas metode menjadi kekuatan bab ini.

### Bab 4 Analisis Kebutuhan

- **Substansi.** Analisis tematik memisahkan fakta dan indikasi. Kebutuhan memiliki sumber yang jelas. Rancangan ulang memiliki alasan.
- **Masalah mayor.** Klaim pemisahan tugas pengawas terlalu kuat (temuan 12). Matriks Tabel 4.7 belum memuat seluruh hak pengawas (temuan 13). Gambar 4.6 tidak menampilkan notifikasi ulang (temuan 16).
- **Masalah minor.** Temuan 34, 35, 38, 39, 40, dan 48.
- **Penilaian.** Cukup baik sampai baik.

### Bab 5 Perancangan dan Implementasi

- **Substansi.** Keputusan teknis beralasan, misalnya *trigger* dibandingkan pencatatan di setiap rute dan tabel arsip dibandingkan kolom penanda. Statistik perubahan kode akurat.
- **Masalah mayor.** Tabel 5.1 berbeda dari sistem (temuan 1). Log lama masih menyimpan data pribadi (temuan 2). Tiga pernyataan tidak sesuai kode (temuan 7, 8, dan 28).
- **Masalah minor.** Temuan 29 sampai 33 dan 36.
- **Penilaian.** Baik secara teknis, tetapi ketepatan pernyataan perlu dirapikan.

### Bab 6 Pengujian dan Analisis Perbandingan

- **Substansi.** Uji jalur dasar lengkap dan seluruh perhitungannya benar. Cacat dilaporkan. Hasil uji ulang dipisahkan dari hasil pertama.
- **Masalah mayor.** Temuan 1, 3, 4, 5, 6, 9, 10, 17, dan 18.
- **Masalah minor.** Temuan 37, 41, 47, 48, 56, 64, 65, dan 66.
- **Penilaian.** Baik, tetapi bab ini paling banyak memerlukan koreksi.

### Bab 7 Penutup

- **Substansi.** Tiga kesimpulan menjawab tiga rumusan masalah. Batas klaim disebutkan. Saran berasal dari keterbatasan.
- **Masalah mayor.** Angka penolakan 100% (temuan 1). Celah akun pengawas baru muncul di bab ini (temuan 7).
- **Masalah minor.** Frasa "diterima pengawas tanpa perubahan" perlu catatan (temuan 9).
- **Penilaian.** Baik.

### Lampiran

- **Lampiran A** lengkap dan mencatat dengan jujur butir yang tidak dicentang satu per satu.
- **Lampiran B** menyatakan seluruh fakta disetujui pengawas, padahal satu baris tidak memiliki keterangan wawancara (temuan 46).
- **Lampiran C dan D** lengkap. Butir D14 bertentangan dengan PG-15 (temuan 9).
- **Lampiran E** lengkap. Dua gambar bukti kurang menunjukkan hal yang diklaim (temuan 37).

---

## D. Matriks Temuan Keseluruhan

Jenis: **F** = kesalahan faktual, **A** = kelemahan argumen atau metode, **G** = gaya atau format, **S** = saran.

### HIGH

| No | Lokasi | Temuan | Jenis | Status | Rekomendasi |
|---|---|---|---|---|---|
| 1 | Tabel 5.1; 5.1.2.1 baris 79; 6.4.3; Tabel 6.35; Abstrak; 7.1 butir 3 | CS ditulis tidak berhak atas foto sesudah perbaikan, tetapi sistem menerimanya. Rinciannya di bawah tabel | F | Terverifikasi | Pilih perbaikan kode atau perbaikan naskah |
| 2 | 5.2.3.4; 4.6.2; KF-10 | Tabel `audit_logs` lama masih ditulis dan masih memuat data pribadi sesudah pemusnahan. Rinciannya di bawah tabel | F | Terverifikasi | Hentikan atau kosongkan log lama, atau nyatakan sebagai keterbatasan |

**Rincian temuan 1.**
Status 20 Desember 2026: naskah sudah disesuaikan (pilihan 2) pada 5.1.2.1, 5.1.3.3, 5.1.5, 6.1.3.2, 6.4.3, 6.5, 7.1, dan 7.2. Kode tidak diubah.

Kutipan: "Satu-satunya perbedaan dengan Tabel 4.7 adalah foto sesudah perbaikan, yang kini hanya ditambahkan tim teknis sesuai keterangan A7.7."

- Pada `retention.routes.js`, peran yang memiliki hak ubah keluhan langsung diloloskan tanpa pemeriksaan hak foto sesudah perbaikan. CS memiliki hak tersebut secara bawaan.
- Gambar 5.5 juga menampilkan kedua sakelar itu tidak tercentang untuk CS. Dengan demikian, layar menyatakan "tidak boleh", sedangkan sistem menerima.
- Skrip perbandingan menggolongkan kedua aksi CS tersebut sebagai aksi yang diizinkan. Karena itu, jumlah aksi terlarang menjadi 43, bukan 45.
- Bila Tabel 5.1 dipakai apa adanya, hasilnya 43/45 = 95,6% dan kriteria lulus 100% tidak terpenuhi. Nilai pembandingnya pada sistem lama juga berubah dari 2/43 menjadi 2/45.

Pilihan perbaikan:

1. *Memperbaiki sistem (disarankan).* Periksa hak foto sesudah perbaikan juga bagi peran yang memiliki hak ubah keluhan, lalu jalankan ulang kasus uji dan perbandingan. Angka pada naskah disesuaikan dengan hasil yang baru.
2. *Memperbaiki naskah.* Nyatakan bahwa hak ubah keluhan mencakup foto sesudah perbaikan, lalu sesuaikan Tabel 5.1, 5.1.2.1, 6.1.3.2, dan 6.4.3. Cara ini melemahkan dasar A7.7.

**Rincian temuan 2.**
Kutipan: "Sebanyak 1.001 catatan *log* aktivitas lama pada tabel `audit_logs` dipertahankan apa adanya sesuai Tabel 4.11."

- Pengendali kepemilikan, akun, proyek, klaster, unit, perusahaan, hak peran, dan autentikasi masih memanggil pencatatan lama.
- Catatan kepemilikan dan pembayaran pada tabel tersebut memuat nama pembeli, nominal, dan catatan pembayaran.
- Pemusnahan hanya mengosongkan `activity_logs`. Tabel `audit_logs` tidak dikosongkan, tidak terkena masa simpan 30 hari, dan masih dapat dibaca pengawas melalui antarmuka pemrograman.
- Akibatnya, tujuan KF-10 dan alasan UU PDP pada 4.6.2 belum tercapai sepenuhnya.

### MEDIUM

| No | Lokasi | Temuan | Jenis | Status | Rekomendasi |
|---|---|---|---|---|---|
| 3 | 3.6.4; Tabel 3.7; 6.1.3.3; 6.2.3.1 | Bab 3 menjanjikan uji batas masa simpan. Yang diuji hanya batas isian 1–365 hari. Batas kedaluwarsa hanya diuji pada 31 hari, tanpa 29 dan 30 hari | A | Terverifikasi | Tambah kasus uji 29, 30, dan 31 hari |
| 4 | Tabel 6.30; 6.2.5 | Penghapusan otomatis log lebih dari 30 hari (KF-06) tidak diperiksa kasus uji mana pun, tetapi KF-05 sampai KF-10 dinyatakan terpenuhi. KU-60 menguji KF-08, tetapi dipetakan ke KF-10 | A | Terverifikasi | Tambah kasus uji dan perbaiki pemetaan |
| 5 | 6.1.3.2 baris 529 | Naskah menyatakan setiap kasus hanya mengubah satu sakelar. Pada foto sesudah perbaikan, hak ubah keluhan dimatikan lebih dahulu | F | Terverifikasi | Ungkapkan pengecualian; hilang dengan sendirinya bila temuan 1 diperbaiki di kode |
| 6 | 6.2.1 baris 663 | Pengujian ulang 19 Desember tidak memiliki log. Log terakhir bertanggal 17 Desember dan tangkapan terminal 18 Desember, sedangkan kode masih berubah pada 19 Desember dan belum dikomit | A | Terverifikasi | Jalankan ulang, simpan log, dan komit lokal |
| 7 | 5.2.2.4 baris 457; 7.2 | "akun dinonaktifkan, bukan dihapus" hanya benar untuk tim teknis, CS, dan `admin`. Akun pembeli, pengawas, direksi, dan *owner* dapat dihapus permanen. Celah akun pengawas baru disebut di Bab 7 | F | Terverifikasi | Perbaiki kalimat dan laporkan celahnya di Bab 5 atau 6 |
| 8 | 5.2.2.4 baris 457 | "Tidak ada rute aplikasi yang menyalakan pengecualian tersebut" keliru. Rute pemusnahan menyalakannya untuk mengosongkan nilai | F | Terverifikasi | Lihat revisi kalimat R12 |
| 9 | Tabel 5.11 D14; Tabel 6.33 PG-15; 5.2.5; 7.1 | Tanda perubahan kata sandi dinilai sesuai pada demo, tetapi tidak sesuai pada uji penerimaan di hari yang sama. Perbedaan ini tidak dijelaskan | A | Terverifikasi | Jelaskan bahwa demo memeriksa isi catatan, sedangkan PG-15 memeriksa tampilannya, bila memang demikian |
| 10 | 6.3.2 baris 1086; Tabel 3.4 | UT-01 menuntut sistem menolak penghapusan dan menampilkan pesan. CS-05 hanya memeriksa bahwa tombolnya tidak ada. Keduanya tidak setara | A | Terverifikasi | Ubah UT-01 atau tambahkan rujukan ke kasus uji penolakan |
| 11 | 2.1; 2.2.4 baris 184 | Nilai lama pada log disebut sebagai dasar pemulihan, dan hapus sementara disebut menandai data. Sistem memulihkan dari tabel arsip dan menghapus baris aslinya | F | Terverifikasi | Lihat revisi kalimat R3 dan R4 |
| 12 | 4.5; 5.1.2.1 | Pengawas disebut tidak dapat mengubah data operasional, padahal dapat membuat dan menghapus proyek, memulihkan dan memusnahkan data, mengubah masa simpan, serta mengatur hak | A | Terverifikasi | Batasi klaim pada pengisian data harian |
| 13 | Tabel 4.7; Tabel 4.11 baris 5 | Hak memusnahkan data (KF-10) dan mengubah masa simpan (KF-08) tidak tercantum. Catatan ² dan Tabel 4.11 hanya menyebut progres, foto, dan pembayaran, sedangkan KF-08 mencakup seluruh entitas yang dapat dipulihkan | F | Dari teks | Tambahkan hak dan perluas catatan |
| 15 | 2.1 baris 143 | Penelitian pada Tabel 2.1 disebut membahas pengendalian secara terpisah dan berlatar organisasi besar. Ayala-Rivera menggabungkan tiga kendali, sedangkan Moh dan Song berupa survei responden | F | Dari teks | Lihat revisi kalimat R2 |
| 16 | Gambar 4.6; Tabel 4.11 baris 6 | Notifikasi ulang ke pembeli tampak pada Gambar 4.3, tetapi hilang dari Gambar 4.6, padahal fungsinya dipertahankan | F | Terverifikasi | Tambahkan notifikasi dan *pool* Pembeli |
| 17 | Tabel 6.15, 6.18, 6.19, 6.30 | Hasil hanya ditulis "Lulus" tanpa masukan, hasil harapan, dan hasil aktual | A | Dari teks | Tambahkan kolom atau sajikan rinciannya di lampiran |
| 18 | Tabel 6.30; Tabel 6.38 | KNF-04 tidak memiliki baris kasus uji sendiri. KNF-01, KNF-03, KNF-04, dan KNF-05 tidak tercantum pada matriks penelusuran | A | Dari teks | Tambahkan baris rekapitulasi KNF |
| 19 | 3.4; 4.2 | F1 dan F5 dinyatakan dikonfirmasi kembali kepada pengawas, tetapi waktu dan hasil konfirmasinya tidak dilaporkan | A | Dari teks | Tambahkan satu kalimat hasil konfirmasi |
| 20 | 3.8; Tabel 6.37 | Penyebut cakupan log memuat 9 operasi pulihkan yang tidak ada di sistem lama. Tanpa operasi tersebut, nilai sistem lama 4/30 = 13,3% | A | Terverifikasi | Sebutkan angka pembanding ini di 6.4.3 |
| 21 | 3.8; 6.4 | Sistem lama dinilai dengan matriks hak yang baru dirancang. Keterlacakan hanya memakai 9 aksi dan pemulihan 2 penghapusan, masing-masing sekali jalan | A | Dari teks | Sudah diungkap sebagian; tambahkan alasan pemakaian matriks baru |
| 22 | 3.4; 6.3.3 | Satu pengawas menjadi narasumber, penilai, dan peserta uji. Peserta staf hanya dua orang dari satu perusahaan | A | Dari teks | Sudah diungkap; siapkan jawaban lisan |
| 23 | 5.2.1; riwayat kode | Wawancara kebutuhan berlangsung 15 Desember, sedangkan kode inkremen kedua dikomit 16 Desember malam. Penguji dapat menduga rancangan mendahului kebutuhan | A | Terverifikasi | Tegaskan bahan awal disusun lebih dahulu dan Tabel 5.6 memuat perubahannya |
| 24 | 4.6.2; 6.5; 7.2 | Bab 4 menyatakan pemeriksaan reaktif sudah cukup, sedangkan Bab 6 dan 7 menyatakan pemeriksaan berkala diperlukan | A | Dari teks | Lihat revisi kalimat R8 |
| 25 | 4.6.2; 2.2.4 | Log dihapus sesudah 30 hari, padahal Pasal 31 UU PDP dijadikan salah satu alasan masalah kedua | A | Dari teks | Sudah diakui di 6.5; rujuk pengakuan itu dari 4.6.2 |
| 26 | `Skripsi v2 - Lengkap.pdf` | PDF bertanggal 19 Desember 22.15, sedangkan `.md` berubah sampai 20 Desember 04.26. Isi abstraknya sudah berbeda | F | Terverifikasi | Rakit ulang sebelum dikirim |
| 27 | Prakata; pernyataan orisinalitas | Penanda `[SESUAIKAN]` untuk nama ketua departemen, pihak lain, tanggal, dan surel belum diisi | F | Terverifikasi | Diisi penulis |
| 28 | 5.2.3.4; 5.2.3.3; Tabel 5.9 | "rute dan kueri sistem lama tidak diubah" bertentangan dengan perubahan penghapusan progres dan foto | F | Terverifikasi | Lihat revisi kalimat R14 |
| 29 | 5.1.3.4 | KNF-05 dinyatakan terpenuhi, padahal 12 akun perorangan belum dibuat dan penonaktifan akun lama hanya didemonstrasikan | A | Dari teks | Batasi pernyataan pada jumlah baris, relasi, dan total pembayaran |
| 63 | Tabel E.4; Tabel 6.34 | Pertanyaan kepada pengawas bersifat mengarahkan, misalnya "Apakah … sudah memenuhi kebutuhan penelusuran?", dan seluruh jawabannya "Teratasi". F1 dinilai teratasi walaupun kebijakannya belum berjalan | A | Dari teks | Akui pada 6.3.3 sebagai keterbatasan; perlakukan jawaban sebagai bukti pendukung |

Nomor 14 digabungkan ke temuan 13. Nomor 63 sampai 71 ditambahkan sesudah validasi ulang sehingga tidak berurutan.

### LOW

| No | Lokasi | Temuan | Jenis | Status | Rekomendasi |
|---|---|---|---|---|---|
| 30 | Gambar 5.1 | Metode `updateUser` tidak ada di kode; namanya `modifyUser` | F | Terverifikasi | Perbaiki gambar |
| 31 | Gambar 5.3 | Gambar memakai "saklar", sedangkan naskah memakai "sakelar" | G | Terverifikasi | Samakan menjadi "sakelar" |
| 32 | Gambar 5.2 dan 5.8 | Fragmen `alt` dipakai untuk satu cabang tanpa pilihan lain | G | Terverifikasi | Ganti menjadi `opt` dan tambahkan simbolnya ke Tabel 2.8 |
| 33 | 5.1.2.3 | Aksi disebut ditolak "sebelum basis data diakses", tetapi Gambar 5.2 menunjukkan pembacaan tabel hak bila simpanan sementara kosong | F | Terverifikasi | Ubah menjadi "sebelum data operasional diakses" |
| 34 | Gambar 4.2 dan 4.5 | Panah berlabel "cocok" tidak memiliki *gateway* dan cabang tidak cocok | A | Terverifikasi | Tambahkan *gateway* atau jelaskan di narasi |
| 35 | Gambar 4.6 | Cabang ubah memuat aktivitas "Memeriksa hak peran", sedangkan cabang hapus langsung ke *gateway* | G | Terverifikasi | Samakan kedua cabang |
| 36 | Gambar 5.6 | Dua gambar bukti pembayaran tampil rusak | G | Terverifikasi | Ambil ulang tangkapan layar |
| 37 | Gambar E.5 dan E.6 | Gambar E.5 tidak menampilkan angka 45 dan 30 hari. Gambar E.6 tidak menampilkan jenis aksi yang diklaim tetap tersimpan | A | Terverifikasi | Tambahkan tangkapan rincian atau baris daftar |
| 38 | Tabel 4.15 | Skenario perbarui progres tidak menyebut notifikasi, padahal Tabel 4.11 menyatakan tetap dikirim | F | Dari teks | Tambahkan pada alur utama |
| 39 | Tabel 4.7 | Hak pengawas pada "Proyek baru" ditulis T (buat, ubah, dan hapus), tetapi pengawas tidak dapat mengubah data proyek | F | Dari teks | Tulis "buat dan hapus" |
| 40 | Tabel 4.4 baris 4 | Isu log dapat dibaca banyak peran tidak tercatat pada Tabel 4.2 dan 4.3 | A | Dari teks | Tambahkan pada bukti M2 |
| 41 | 6.1.3 | Berkas 433 kasus memuat dua kasus pemeriksa jumlah yang tidak dijelaskan (180 + 1 dan 225 + 1) | F | Terverifikasi | Tambahkan satu kalimat |
| 42 | 2.2.4; 3.8 | Enam unsur AU-3 dipetakan menjadi empat, tetapi padanan unsur "tempat" tidak dijelaskan | A | Dari teks | Sebutkan bahwa data yang dituju mewakili tempat kejadian |
| 43 | Tabel 5.5 D6; 6.1.3.5; Tabel E.1 | Istilah "penugasan" dipakai tanpa definisi; maksudnya tab kepemilikan unit | G | Dari teks | Tambahkan padanan saat pertama muncul |
| 44 | Tabel 4.7; Tabel 6.17 | Pembeli dapat menambah dan menghapus foto sesudah perbaikan, tetapi Tabel 4.7 tidak memuatnya | F | Terverifikasi | Tambahkan catatan |
| 45 | Tabel 6.34 F1; 5.2.5 | Pengawas menyebut akun perorangan berlaku bulan berikutnya, sedangkan waktu penerapan sistem belum pasti | A | Dari teks | Jelaskan bahwa rencana tersebut bergantung pada penerapan sistem |
| 46 | Lampiran B, paragraf akhir | "seluruh fakta … dinyatakan sesuai oleh pengawas", tetapi satu baris berisi "–" | F | Dari teks | Lihat revisi kalimat R22 |
| 47 | 6.1.3 baris 481 | "Pengujian *black box* pada subbab 2.2.15 terdiri atas lima kelompok" merujuk teori, bukan hasil | F | Dari teks | Lihat revisi kalimat R16 |
| 48 | Tabel 4.4, 4.11, dan 6.23 | Keterangan tidak sesuai isi tabel: ASVS 7.3.3 tidak dijelaskan; kode B dan KNF-06 dijelaskan walaupun tidak dipakai | G | Dari teks | Sesuaikan keterangan |
| 49 | Bab 3, 5, dan 6 | "penulis" dan "peneliti" dipakai bergantian untuk orang yang sama | G | Dari teks | Pilih "peneliti" untuk isi bab |
| 50 | 1.1, 2.2.1, 4.1.1; 2.2.1, 3.4 | Definisi admin ditulis tiga kali. Penyamaran nama perusahaan juga diulang | G | Dari teks | Pertahankan yang pertama, lalu rujuk |
| 51 | Tabel 4.13; 5.1.2.3 | Hak disebut berlaku pada aksi berikutnya, padahal bila ada lebih dari satu proses, selisihnya dapat mencapai 10 detik | F | Terverifikasi | Tambahkan syaratnya |
| 52 | 4.2 | Issue register diperkenalkan dua kali dengan isi yang sama | G | Dari teks | Lihat revisi kalimat R7 |
| 53 | Daftar Referensi | Format entri ISTQB janggal ("Version 2019. Certified tester…"), dan "Edisi 10" bercampur dengan "7th ed.". Metadata Crossref untuk Fedianto menyebut 3(3), hlm. 22–30, sedangkan PDF artikelnya menyebut 3(1), hlm. 213–221, seperti pada naskah | G | Terverifikasi | Rapikan format; entri Fedianto dipertahankan |
| 54 | Folder `Referensi/PDF` | PDF Braun dan Clarke serta McLeod dan Schell tidak tersedia | S | Terverifikasi | Siapkan sumbernya untuk sidang |
| 55 | 1.1; 3.4; 2.2.6; 5.1.1 | Beberapa kalimat melebihi 40 kata | G | Terverifikasi | Lihat bagian F |
| 56 | 6.3.3 | Pembahasan hasil dan keterbatasan mendahului Tabel 6.34 | G | Dari teks | Pindahkan tabel sesudah paragraf pertama |
| 57 | 5.2.5 | "sedikitnya tidak dilakukan pada bulan Desember 2026" tidak lazim | G | Dari teks | Lihat revisi kalimat R13 |
| 64 | 6.1.1 baris 36 | Pengujian akhir inkremen pertama ditulis 1 Desember 2026 (log pukul 21.17), sedangkan perincian hak menjadi 13 fitur baru dikomit 2 Desember pukul 00.56. Urutan pengujian dan komit dapat ditanyakan | A | Perlu Verifikasi | Pastikan kode yang diuji sama dengan kode yang dikomit |
| 65 | 6.2.4 butir 2 | Penyusunan ulang fungsi dihitung sebagai cacat, padahal naskah menyatakan perilakunya tidak berubah | A | Dari teks | Tulis "tiga cacat dan satu perbaikan struktur" |
| 66 | 6.1.3.3 baris 581 | Penjelasan *boundary value analysis* berada di subbab kelas peran berhak tetap | G | Dari teks | Pindahkan ke pengantar 6.1.3 |
| 67 | 3.7 | "Bila staf suatu peran tidak dapat hadir, pengawas menjalankan skenario peran tersebut" masih berupa rencana, padahal pelaksanaannya sudah selesai dan seluruh peran hadir | G | Dari teks | Hapus atau nyatakan bahwa keadaan tersebut tidak terjadi |
| 68 | 3.7 baris 189 | Kriteria uji disebut dikonfirmasi pengawas dan instrumen disebut ditelaah pembimbing, tetapi buktinya tidak dirujuk | A | Perlu Verifikasi | Rujuk catatan bimbingan atau lampiran |
| 69 | 2.2.4 | Log didefinisikan memuat hasil setiap kejadian, sedangkan catatan pada sistem tidak memuat hasil (Tabel 5.7) | A | Dari teks | Rujuk penjelasan pada 3.8 |
| 70 | 2.2.2 | "baru tampak setelah beberapa bidang menggunakannya" tidak disertai bukti | A | Dari teks | Tambahkan rujukan wawancara atau hapus |
| 71 | Gambar 5.4–5.6 | Antarmuka mencampur bahasa Indonesia dan Inggris, misalnya "Progress & Docs" dan "Penugasan (Assignment)" | G | Terverifikasi | Cukup dijelaskan bila ditanya; berasal dari sistem lama |

### SUGGESTION

| No | Lokasi | Saran | Rekomendasi |
|---|---|---|---|
| 58 | Judul | Judul berisi 16 kata, sedikit di atas anjuran Panduan 10–15 kata | Cukup dipertahankan karena sudah disepakati dengan pembimbing |
| 59 | 5.2.3.2 | Kelompok penghapusan memakai nomor transaksi basis data. Nomor ini dapat berulang bila data dipindahkan ke peladen basis data baru | Sebutkan sebagai catatan penerapan |
| 60 | 5.2.2.4 | Pengaman log berada di basis data, tetapi akun basis data aplikasi dapat menyalakan pengecualiannya | Nyatakan bahwa perlindungan berlaku terhadap pengguna aplikasi |
| 61 | 6.4 | Perbandingan hanya dijalankan sekali | Jalankan tiga kali dan laporkan hasilnya sama, bila waktu memungkinkan |
| 62 | Gambar 6.7, 6.8, 6.13, 6.14 | Terminal menampilkan jalur folder pribadi | Boleh dibiarkan; potong bila ingin lebih rapi |

**Jumlah temuan:** 0 CRITICAL, 2 HIGH, 27 MEDIUM, 36 LOW, dan 5 SUGGESTION.

---

### Status perbaikan naskah (20 Desember 2026)

| Status | Nomor temuan |
|---|---|
| Diselesaikan pada naskah atau gambar | 5, 7, 8, 10, 11, 12, 13, 15, 18, 20, 21, 24, 25, 26, 28, 29, 30, 31, 32, 33, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53 (format ISTQB), 55, 56, 57, 59, 60, 63, 65, 66, 67, 69, 70 |
| Diungkap sebagai keterbatasan; akarnya masih ada pada sistem, pengujian, atau bukti | 1, 2, 3, 4, 9 |
| Dijelaskan pada narasi; gambar tidak diubah | 16, 34 |
| Perlu bukti atau tindakan peneliti | 6, 19, 27, 64, 68 |
| Belum dikerjakan | 17, 35, 36, 37, 61 |
| Cukup disiapkan jawabannya atau dibiarkan | 22, 23, 54, 58, 62, 71 |

---

## E. Matriks Konsistensi Antar-Bab

| Komponen A | Komponen B | Status | Penjelasan | Perbaikan |
|---|---|---|---|---|
| Judul | Latar belakang | Konsisten | Modul, objek, dan model pada judul dijelaskan di 1.1 | – |
| Latar belakang | Identifikasi masalah | Konsisten | Dua masalah didukung angka dan wawancara | – |
| Identifikasi masalah | Rumusan masalah | Konsisten | RM 1 menggali penyebab, RM 2 mengembangkan, RM 3 mengukur | – |
| Rumusan masalah | Tujuan | Konsisten | Tiga tujuan berpasangan dengan tiga RM | – |
| Tujuan | Batasan | Konsisten | Batasan 7 dan 9 membatasi klaim efektivitas | – |
| Batasan | Lingkup implementasi | Sebagian besar konsisten | Implementasi sesuai batasan, tetapi log lama yang masih aktif tidak disebut | Temuan 2 |
| Teori | Metode | Sebagian besar konsisten | Definisi hapus sementara berbeda dari rancangan | Temuan 11 |
| Metode | Tahapan penelitian | Konsisten | Gambar 3.1 sesuai dengan subbab 3.2–3.9 | – |
| Tahapan | Implementasi | Sebagian besar konsisten | Hasil konfirmasi F1 dan F5 tidak dilaporkan | Temuan 19 |
| Implementasi | Hasil pengujian | **Tidak konsisten sebagian** | Tabel 5.1 berbeda dari perilaku sistem; sebagian KF-06 tidak diuji | Temuan 1, 3, dan 4 |
| Hasil pengujian | Pembahasan | Sebagian besar konsisten | D14 dan PG-15 bertentangan tanpa penjelasan | Temuan 9 |
| Pembahasan | Kesimpulan | Konsisten, kecuali satu angka | Batas klaim terbawa ke Bab 7; angka 100% perlu ditinjau | Temuan 1 |
| Kesimpulan | Tujuan | Konsisten | Setiap tujuan dijawab satu kesimpulan | – |
| Saran | Keterbatasan | Sebagian besar konsisten | Celah akun pengawas muncul di saran tanpa dibahas lebih dahulu | Temuan 7 |

---

## F. Daftar Revisi Kalimat

Revisi berikut hanya usulan. Naskah tidak diubah pada audit ini.

| No | Lokasi | Kalimat asli | Revisi | Alasan |
|---|---|---|---|---|
| R1 | 1.1, baris Kontribusi | Berdasarkan penelitian yang ditelaah, belum ditemukan penelitian sejenis yang sekaligus menerapkan akun per staf dengan hak per peran, *log* aktivitas yang memuat nilai lama dan nilai baru, serta pemulihan data pada sistem yang sudah berjalan. | Penelitian yang ditelaah belum menerapkan ketiga pengendalian berikut secara bersama pada sistem yang sudah berjalan, yaitu akun per staf dengan hak per peran, *log* aktivitas dengan nilai lama dan nilai baru, serta pemulihan data. | Kalimat terlalu panjang; subjek diperjelas |
| R2 | 2.1 | Penelitian pada Tabel 2.1 membahas setiap pengendalian secara terpisah dan berlatar organisasi besar, seperti institusi kesehatan dan perguruan tinggi. | Sebagian besar penelitian pada Tabel 2.1 membahas satu jenis pengendalian. Ayala-Rivera, Portillo-Dominguez dan Pasquale (2024) memadukan tiga kendali, tetapi tidak membahas pemulihan data terhapus pada perusahaan pengembang perumahan. | Pernyataan asli bertentangan dengan Tabel 2.1. Periksa artikelnya sebelum memakai bagian "tidak membahas" |
| R3 | 2.2.4 | Nilai lama yang tersimpan pada *log* aktivitas juga menjadi dasar pemulihan data yang terhapus. | Nilai lama pada *log* aktivitas dipakai untuk menelusuri dan mengisikan kembali data yang berubah, sedangkan data yang terhapus dipulihkan melalui penghapusan sementara. | Sesuai implementasi |
| R4 | 2.2.4 | Penghapusan sementara (*soft delete*) menandai data sebagai terhapus tanpa membuangnya dari basis data … | Penghapusan sementara (*soft delete*) membuat data tidak lagi tampil dan tidak dihitung, tetapi tetap menyimpannya di basis data, baik dengan penanda maupun dengan tabel arsip, … | Mencakup cara tabel arsip. Periksa kesesuaiannya dengan sumber |
| R5 | 3.4 | Pada wawancara tersebut, jadwal kunjungan kedua dan ketiga dinyatakan mundur dari rencana bulan November 2026 (Lampiran A, butir A7.13). | Pada wawancara tersebut, pengawas menyatakan bahwa kunjungan kedua dan ketiga mundur dari rencana bulan November 2026 (Lampiran A, butir A7.13). | Pelaku diperjelas |
| R6 | 4.2 | Beberapa pola pada basis data mengarah pada koreksi atau uji coba, tetapi tidak diperlakukan sebagai kesalahan karena penyebabnya tidak dapat dipastikan sebagai berikut. | Beberapa pola pada basis data mengarah pada koreksi atau uji coba, tetapi tidak diperlakukan sebagai kesalahan karena penyebabnya tidak dapat dipastikan. Pola tersebut adalah sebagai berikut. | "sebagai berikut" salah tempat |
| R7 | 4.2 | Masalah, bukti, penyebab, dan dampaknya dicatat dalam *issue register* (Dumas, et al., 2018) pada Tabel 4.3. Setiap masalah memuat bukti, penyebab, dan dampaknya terhadap pengendalian. | Setiap masalah beserta bukti, penyebab, dan dampaknya terhadap pengendalian dicatat dalam *issue register* (Dumas, et al., 2018) pada Tabel 4.3. | Pengulangan |
| R8 | 4.6.2 | Masa simpan 30 hari memberi waktu yang cukup bagi alur ini karena lebih panjang daripada jeda penyadaran kesalahan (A3.3) dan dapat diubah pengawas (KF-08). | Masa simpan 30 hari cukup bagi alur ini selama kesalahan disadari dalam rentang beberapa hari seperti keterangan pengawas (A3.3). Kesalahan yang disadari sesudah 30 hari tidak dapat ditelusuri sehingga pemeriksaan berkala tetap disarankan (subbab 7.2). | Selaras dengan 6.5 dan 7.2 |
| R9 | 4.5 | Dengan larangan ini, pihak yang membaca *log* dan memulihkan data tidak dapat mengubah data operasional, sedangkan … | Dengan larangan ini, pihak yang membaca *log* dan memulihkan data tidak dapat mengisi atau mengubah progres dan pembayaran, sedangkan … | Pengawas tetap mengelola proyek dan data terhapus |
| R10 | 5.1.2.1 | Pengawas, direksi, dan *owner* melihat seluruh data operasional tanpa mengubahnya, sedangkan pengawas juga mengelola akun pembeli. | Pengawas, direksi, dan *owner* melihat seluruh data operasional tanpa mengisi atau mengubahnya. Selain itu, pengawas membuat dan menghapus proyek, mengelola akun, serta mengatur hak akses. | Melengkapi hak pengawas |
| R11 | 5.2.2.4 | Tabel akun, hak peran, dan pengaturan dicatat tanpa salinan arsip karena akun dinonaktifkan, bukan dihapus, sedangkan hak peran dan pengaturan hanya diubah. | Tabel akun, hak peran, dan pengaturan dicatat tanpa salinan arsip. Akun tim teknis dan CS hanya dinonaktifkan, sedangkan hak peran dan pengaturan hanya diubah. Akun lain, seperti akun pembeli, dapat dihapus, tetapi tidak dapat dipulihkan. | Sesuai kode |
| R12 | 5.2.2.4 | Tidak ada rute aplikasi yang menyalakan pengecualian tersebut. | Melalui aplikasi, pengecualian tersebut hanya dinyalakan oleh layanan pemusnahan untuk mengosongkan nilai, bukan untuk mengubah atau menghapus catatan secara bebas. | Sesuai kode |
| R13 | 5.2.5 | Waktu penerapan kedua inkremen pada sistem yang dipakai perusahaan belum dapat dipastikan dan sedikitnya tidak dilakukan pada bulan Desember 2026. | Waktu penerapan kedua inkremen pada sistem yang dipakai perusahaan belum dapat dipastikan, tetapi tidak akan dilakukan pada Desember 2026. | Diksi |
| R14 | 5.2.3.4 | Kedua, rute dan kueri sistem lama tidak diubah karena pencatatan dan hapus sementara dijalankan oleh basis data, dan data terhapus sudah keluar dari tabel aslinya. | Kedua, kode sistem lama hampir tidak diubah karena pencatatan dan hapus sementara dijalankan oleh basis data. Perubahan hanya dilakukan pada penghapusan progres dan foto (subbab 5.2.3.3). | Selaras dengan 5.2.3.3 |
| R15 | 5.1.3.4 | Dengan demikian, migrasi inkremen pertama memenuhi KNF-05. | Dengan demikian, migrasi inkremen pertama memenuhi syarat keutuhan data pada KNF-05, sedangkan penggantian akun lama dilakukan saat modul diterapkan. | Membatasi klaim |
| R16 | 6.1.3 | Pengujian *black box* pada subbab 2.2.15 terdiri atas lima kelompok kasus uji, yaitu … | Pengujian *black box* inkremen pertama memakai teknik pada subbab 2.2.15 dan terdiri atas lima kelompok kasus uji, yaitu … | Rujukan salah sasaran |
| R17 | 6.1.3.2 | Setiap kasus dimulai dari pengaturan awal, lalu pengawas menyalakan atau mematikan satu sakelar … | Setiap kasus dimulai dari pengaturan awal, lalu satu sakelar dinyalakan atau dimatikan melalui antarmuka pengaturan hak akses. Pada fitur foto sesudah perbaikan, hak ubah keluhan dimatikan lebih dahulu karena hak tersebut mencakup seluruh isian keluhan. | Dipakai bila sistem tidak diubah |
| R18 | 6.1.4 | Contohnya, contoh isian tanggal tidak memakai format tanggal dan jam yang diminta skema, … | Misalnya, isian tanggal tidak memakai format tanggal dan jam yang diminta skema, … | Pengulangan kata |
| R19 | 6.2.5 | Kedua, setiap kebutuhan fungsional KF-05 sampai KF-10 terpenuhi, … | Kedua, kebutuhan fungsional KF-05 sampai KF-10 terpenuhi pada kasus yang diuji, … | Dipakai sampai uji penghapusan otomatis log ditambahkan |
| R20 | 2.2.6 | Model *incremental* juga sudah dipakai … oleh Suharso dan Rahman (2026), sedangkan Aprilisa dan Aulia (2024) memakai model *prototyping* karena …, keadaan yang berbeda dari kasus ini karena kebutuhan sudah relatif jelas (Tabel 2.3). | Model *incremental* juga sudah dipakai pada penelitian pemantauan penjualan dan konstruksi perumahan oleh Suharso dan Rahman (2026). Sebaliknya, Aprilisa dan Aulia (2024) memakai model *prototyping* karena kebutuhan pengguna perlu dipahami melalui evaluasi prototipe berulang. Keadaan tersebut berbeda dari kasus ini karena kebutuhan sudah relatif jelas (Tabel 2.3). | Kalimat terlalu panjang |
| R21 | 7.1 butir 2 | Kedua inkremen diterima pengawas tanpa perubahan. | Kedua inkremen diterima pengawas tanpa perubahan kebutuhan. Tampilan rincian *log* aktivitas diperbaiki sesudah pelaksanaan pertama uji penerimaan. | Selaras dengan 5.2.4 dan 6.3.2 |
| R22 | Lampiran B | Tabel di atas menunjukkan bahwa seluruh fakta dari basis data dan kode dinyatakan sesuai oleh pengawas. | Tabel di atas menunjukkan bahwa fakta yang dikonfirmasi pada wawancara dinyatakan sesuai oleh pengawas. | Satu baris tidak memiliki keterangan wawancara |

Kalimat lain yang dibaca tidak diusulkan untuk diubah karena sudah jelas atau hanya menyangkut selera gaya.

---

## G. Daftar Kesalahan Teknis dan Akademik

### Kebutuhan dan rancangan

- Hak memusnahkan data dan mengubah masa simpan belum ada pada matriks (temuan 13).
- Gambar 4.6 kehilangan notifikasi ulang (temuan 16).
- Nama metode pada Gambar 5.1 berbeda dari kode (temuan 30).
- Diagram *use case* sesuai dengan sembilan skenario dan narasinya.
- Gambar 5.7 dan 5.9 sesuai dengan narasi.

### Keamanan dan hak akses

- Hak foto sesudah perbaikan tidak ditegakkan bagi CS (temuan 1).
- Data pribadi masih ada pada log lama (temuan 2).
- Akun pengawas dapat dihapus permanen (temuan 7).
- Pengaman log dapat dinyalakan oleh akun basis data aplikasi (temuan 60).

### Pengujian

| Angka pada naskah | Hasil pemeriksaan |
|---|---|
| 509 kasus uji inkremen pertama (43 + 33 + 433) | Cocok dengan log |
| 598 kasus uji (22 + 26 + 41 + 509) | Cocok dengan log 17 Desember dan tangkapan 18 Desember |
| V(G) F1–F10 | Cocok pada kedua persamaan, graf, dan jumlah jalur |
| 24/33 = 72,7%; 75,0%; 88,9%; 62,5% | Benar |
| 4/39 = 10,3% dan 2/43 = 4,7% | Perhitungannya benar; penyebut 43 bermasalah (temuan 1) |
| 0/9 dan 9/9; 0/4 dan 2/2 | Cocok dengan log perbandingan |
| 31/37 = 83,8%; 236/410 = 58%; 988/1.001 = 99% | Benar |
| 34 berkas (+1.963/−110) dan 19 berkas (+522/−135) | Cocok dengan riwayat kode |
| 17 berkas (+2.025/−8) dan 20 berkas (+755/−6) | Cocok dengan kode kerja saat ini |

### Metodologi dan interpretasi

- Simpulan efektivitas sudah dibatasi pada skenario yang diuji. Batas ini tepat dan perlu dipertahankan.
- Evaluasi membuktikan kendali bekerja, bukan bahwa kesalahan operasional berkurang. Naskah sudah menyatakannya.
- Kelemahan ukuran dibahas pada temuan 20 dan 21.

### Referensi

- Tidak ditemukan referensi fiktif pada 26 DOI yang diperiksa.
- Tidak ada sitasi tanpa entri maupun entri tanpa sitasi.
- Sumber lama yang disitasi lewat Pressman ditulis sebagai sitasi sekunder dan sudah tepat.

---

## H. Potensi Pertanyaan Sidang

### Konseptual

| Pertanyaan | Alasan | Pemicu | Kesulitan | Yang perlu disiapkan |
|---|---|---|---|---|
| Mengapa pemulihan data termasuk pengelolaan aktivitas pengguna? | Menguji batas konsep modul | 1.1 | Sedang | Pemulihan membatalkan akibat aktivitas hapus; permintaan pengawas (A3.3) |
| Apa beda hak minimum dan pemisahan tugas pada sistem ini? | Menguji pemahaman teori | 2.2.3; 4.3 | Sedang | AC-6 membatasi hak; AC-5 membagi kewenangan; contoh tim teknis dan CS |
| Apa kebaruan penelitian ini bila RBAC dan log sudah umum? | Menguji kontribusi | 1.1; 2.1 | Sulit | Penerapan bersama pada sistem berjalan beserta pengukurannya, bukan teknologi baru |

### Metodologis

| Pertanyaan | Alasan | Pemicu | Kesulitan | Yang perlu disiapkan |
|---|---|---|---|---|
| Mengapa *incremental*, bukan *waterfall*, bila kebutuhan sudah jelas? | Pembanding terdekat menurut naskah | 2.2.6 | Sedang | Tabel 5.6 sebagai bukti kebutuhan berubah |
| Apakah kode inkremen kedua dibuat sebelum wawancara 15 Desember? | Jarak waktunya satu hari | 5.2.1 | Sulit | Jelaskan urutan sebenarnya, bahan awal, dan bagian yang berubah |
| Apakah satu narasumber cukup untuk analisis tematik? | Tema berasal dari satu orang | 3.4; 4.2 | Sulit | Triangulasi dengan data dan kode; status fakta dan indikasi |

### Teknis

| Pertanyaan | Alasan | Pemicu | Kesulitan | Yang perlu disiapkan |
|---|---|---|---|---|
| Mengapa pencatatan memakai *trigger*, bukan kode aplikasi? | Keputusan inti | 5.2.2.3 | Sedang | Tidak ada rute yang terlewat; identitas pelaku dikirim lewat transaksi |
| Apakah log benar-benar tidak dapat diubah? | Klaim kuat | 5.2.2.4 | Sulit | Berlaku bagi pengguna aplikasi; jelaskan pengecualian pemeliharaan |
| Apa yang terjadi bila pencatatan gagal? | Menguji KNF-02 | 5.2.2.3 | Mudah | Perubahan ikut batal; tunjukkan KU-64 |
| Apa yang terjadi bila data induk masih terhapus? | Kasus pengecualian | 5.2.3.3 | Sedang | Ditolak dengan kode 409; jalur 4 F10 |

### Validitas

| Pertanyaan | Alasan | Pemicu | Kesulitan | Yang perlu disiapkan |
|---|---|---|---|---|
| Bukankah nilai 100% sudah pasti karena sistem dirancang untuk itu? | Risiko tautologi | 3.8; 6.4 | Sulit | Akui; tujuannya membuktikan kendali bekerja; tunjukkan 55 aksi pengimbang |
| Mengapa penyebut sistem lama memuat operasi pulihkan? | Memengaruhi angka 10,3% | Tabel 6.37 | Sulit | Sebutkan angka tanpa operasi tersebut, yaitu 13,3% |
| Mengapa semua skenario ditandai lulus pada lembar, tetapi naskah menulis 72,7%? | Perbedaan dokumen | 6.3.1 | Sedang | Pencocokan dengan log dan rekaman layar |

### Keputusan desain

| Pertanyaan | Alasan | Pemicu | Kesulitan | Yang perlu disiapkan |
|---|---|---|---|---|
| Mengapa staf boleh menghapus data staf lain? | Tampak melemahkan kendali | 4.2 | Sedang | Permintaan perusahaan (A7.12); diimbangi log dan pemulihan |
| Mengapa log hanya disimpan 30 hari? | Bertentangan dengan kebutuhan bukti | 4.6.2; 6.5 | Sulit | Ditetapkan pengawas (B2.8); keterbatasan dan saran sudah ditulis |
| Siapa yang mengawasi pengawas? | Hak terpusat pada satu peran | 4.5; 6.5 | Sulit | Aksi pengawas tercatat; saran pemisahan pada 7.2 |

### Hasil dan kontribusi

| Pertanyaan | Alasan | Pemicu | Kesulitan | Yang perlu disiapkan |
|---|---|---|---|---|
| Apakah modul mengurangi kesalahan di perusahaan? | Batas klaim efektivitas | 7.1 | Sedang | Belum diukur; sudah dinyatakan pada naskah |
| Mengapa F1 tidak dinyatakan teratasi padahal pengawas menilainya teratasi? | Perbedaan penilaian | 6.3.3; 6.5 | Sedang | F1 bergantung pada kebijakan, bukan sistem |

### Pertanyaan sulit

| Pertanyaan | Alasan | Pemicu | Kesulitan | Yang perlu disiapkan |
|---|---|---|---|---|
| Coba masuk sebagai CS dan unggah foto sesudah perbaikan. Mengapa berhasil? | Temuan 1 | Tabel 5.1; Gambar 5.5 | Sangat sulit | Selesaikan sebelum sidang |
| Sesudah pembayaran dimusnahkan, apakah nama pembeli masih ada di basis data? | Temuan 2 | KF-10; 4.6.2 | Sangat sulit | Selesaikan atau nyatakan sebagai keterbatasan |
| Mana bukti 598 kasus lulus sesudah perbaikan terakhir? | Temuan 6 | 6.2.1 | Sulit | Simpan log eksekusi akhir |

---

## I. Prioritas Perbaikan

### Wajib diperbaiki

1. Temuan 1: selaraskan hak foto sesudah perbaikan antara sistem, Tabel 5.1, dan angka penolakan.
2. Temuan 2: tangani data pribadi pada log lama.
3. Temuan 7, 8, 11, dan 28: perbaiki pernyataan yang tidak sesuai kode.
4. Temuan 3, 4, dan 5: lengkapi pengujian atau sesuaikan janji dan klaimnya.
5. Temuan 6: jalankan ulang seluruh kasus uji dan simpan log. Kerjakan sesudah perubahan kode selesai.
6. Temuan 9 dan 10: jelaskan pertentangan hasil demo dan uji penerimaan serta kesetaraan UT-01.
7. Temuan 27, lalu temuan 26: isi penanda, kemudian rakit ulang Word dan PDF.

### Sangat disarankan

1. Temuan 12, 13, 15, 16, 18, 19, 24, dan 29: perbaiki konsistensi klaim, matriks, dan gambar.
2. Temuan 17: lengkapi rincian kasus uji, terutama di lampiran.
3. Temuan 20 dan 21: tambahkan angka 13,3% dan alasan pemakaian matriks baru.
4. Temuan 30 sampai 48, 51, 63, 64, 65, dan 68: perbaiki gambar, keterangan, serta rujukan.
5. Revisi kalimat pada bagian F.

### Opsional

1. Temuan 49, 50, dan 52 sampai 57 yang belum tercakup oleh revisi kalimat.
2. Temuan 58 sampai 62, 66, 67, 69, 70, dan 71.
3. Temuan 21, 22, 23, dan 25 sudah diungkap atau bersifat bawaan; cukup siapkan jawaban lisan.

---

## J. Penilaian Akhir

Skor merupakan pertimbangan reviewer, bukan hasil rumus atau rubrik resmi fakultas.

| Aspek | Skor | Dasar |
|---|---|---|
| Struktur | 88 | Lengkap dan runtut; penanda belum diisi dan sedikit pengulangan |
| Bahasa | 84 | Baku dan jelas; beberapa kalimat panjang dan istilah belum seragam |
| Substansi | 81 | Analisis kuat dan jujur; beberapa klaim terlalu luas |
| Landasan teori | 84 | Relevan dan dipakai; definisi hapus sementara dan simpulan 2.1 perlu dikoreksi |
| Metodologi | 78 | Jelas dan dapat diulang; narasumber tunggal serta ukuran sebagian tautologis |
| Implementasi | 79 | Rancangan beralasan dan data akurat; dua celah HIGH |
| Pengujian | 76 | Cakupan luas dan perhitungan benar; uji batas, uji log otomatis, dan bukti akhir belum lengkap |
| Konsistensi antarbab | 80 | Rantai utama konsisten; Tabel 5.1 dan hasil uji tidak selaras |
| **Kualitas keseluruhan** | **80** | Layak maju setelah revisi wajib. Nilai dapat naik bila temuan 1 sampai 11 selesai |
