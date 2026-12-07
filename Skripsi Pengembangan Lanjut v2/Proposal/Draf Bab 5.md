# BAB 5 PERANCANGAN DAN IMPLEMENTASI

<!--
Draf 2, 6 Desember 2026: subbab disamakan dengan tahap 3.6 (5.1.1 Analisis Kebutuhan, 5.1.5 Evaluasi Inkremen).
Draf 1, 5 Desember 2026. Ditulis sesudah konstruksi dan pengujian inkremen 1 selesai (arahan dosen 30 Nov:
kerjakan inkremen dulu, baru tulis). Sumber: Analisis/Rancangan Matriks Hak Akses Rinci.md, kode cabang
skripsi-v2 (Sistem/backend 1f337f0, Sistem/frontend 108236f), Pengujian/Hasil Pengujian Inkremen 1.md,
Bimbingan/Bahan Bimbingan - Urutan Kerja dan Hasil Inkremen 1.md.
Belum dapat ditulis: 5.1.5 Evaluasi Inkremen (menunggu kunjungan pengawas), 5.2 Inkremen 2 (menunggu
komunikasi inkremen 2).
Penanda: [MENUNGGU EVALUASI], [GAMBAR TANGKAPAN LAYAR], [VERIFIKASI KNF-05], [SESUAIKAN BAB 4].
Gambar UML: Gambar/UML/*.puml (PlantUML, java -jar Alat/plantuml.jar -tpng).
-->

Bab ini menguraikan pengembangan modul pengelolaan aktivitas pengguna untuk menjawab rumusan masalah kedua. Pengembangan mengikuti tahap pengembangan inkremen pada subbab 3.6 sehingga setiap inkremen diuraikan menurut tahapnya, yaitu analisis kebutuhan, perancangan, implementasi, dan evaluasi inkremen. Hasil pengujian setiap inkremen disajikan pada Bab 6.

## 5.1 Inkremen 1: Akun per Staf dan Matriks Hak Akses

### 5.1.1 Analisis Kebutuhan

Komunikasi inkremen pertama dilakukan melalui kunjungan pertama pada 21–23 Oktober 2026 dan wawancara lanjutan pada 26 Oktober 2026. Hasil analisis kebutuhannya disajikan pada Bab 4, yaitu kebutuhan KF-01 sampai KF-04 pada Tabel 4.8, matriks hak akses usulan pada Tabel 4.7, dan skenario UC01 pada Tabel 4.12. Inkremen ini menangani faktor penyebab masalah pertama, yaitu satu akun admin yang dipakai bersama dan satu peran yang memegang seluruh hak pengisian data.

Lingkup inkremen pertama ditetapkan sebagai berikut.

1. Peran `admin` dipecah menjadi peran tim teknis dan CS, dan setiap staf memakai akun sendiri (KF-01).
2. Pengawas tidak dapat merangkap peran operasional (KF-02).
3. Pengawas dapat mengatur hak setiap peran operasional melalui menu Hak Akses tanpa mengubah kode (KF-03).
4. Setiap aksi diperiksa di sisi peladen berdasarkan hak yang berlaku (KF-04).

*Log* aktivitas dengan nilai lama dan nilai baru serta pemulihan data terhapus tidak termasuk lingkup ini dan dikerjakan pada inkremen kedua. Pada inkremen pertama, pencatatan *log* aktivitas yang sudah ada tetap berjalan seperti sistem lama.

<!-- [SESUAIKAN BAB 4] Bila arahan dosen atas pertanyaan 2 bahan bimbingan inkremen 1 diterima, KF-05..10
dipindah dari Bab 4 ke 5.2.1 dan paragraf ini merujuk subbab baru tersebut. -->

### 5.1.2 Perancangan

#### 5.1.2.1 Rancangan Matriks Hak Akses Rinci

Tabel 4.7 membagi hak menjadi enam modul dengan dua aksi, yaitu baca dan tulis. Pembagian ini diimplementasikan lebih dahulu, tetapi uji coba menu Hak Akses oleh penulis menunjukkan tiga kekurangan. Pertama, mematikan hak baca pembayaran membuat daftar unit tampil kosong karena daftar unit dan data kepemilikan dimuat dalam satu permintaan. Kedua, hak tulis tidak dapat dipecah sehingga pengawas tidak dapat mengizinkan CS mencatat pembayaran tanpa sekaligus mengizinkan penghapusannya, padahal penghapusan pembayaran merupakan kejadian yang paling sering (A3.5). Ketiga, satu modul menggabungkan beberapa jenis data, misalnya modul pembayaran mencakup kepemilikan unit dan transaksi pembayaran.

Oleh karena itu, matriks diperinci tanpa mengubah pembagian bidang pada Tabel 4.7. Perincian ini masih berada dalam lingkup KF-03 dan KF-04. Rancangan rinci mengikuti enam prinsip berikut.

1. Satu fitur mewakili satu jenis data atau satu bagian layar.
2. Setiap fitur memiliki sampai empat aksi, yaitu lihat, tambah, ubah, dan hapus. Aksi yang tidak berlaku pada suatu fitur tidak ditampilkan.
3. Proyek, klaster, unit, dan status unit terjual merupakan data dasar navigasi yang selalu dapat dilihat staf.
4. Mematikan hak lihat suatu fitur hanya menyembunyikan bagian layar fitur tersebut.
5. Setiap saklar ditegakkan di sisi peladen.
6. Hak membaca *log* aktivitas, memulihkan data, mengelola akun staf, membuat dan menghapus proyek, serta mengatur hak akses hanya dimiliki pengawas dan tidak dapat diberikan kepada peran operasional.

Daftar fitur dan pengaturan awal hasil perincian ditunjukkan pada Tabel 5.1. Pengaturan awal diturunkan dari Tabel 4.7 dan keterangan pengawas.

**Tabel 5.1 Fitur, aksi, dan pengaturan awal hak peran operasional**

| Kelompok | Fitur | Aksi yang dapat diatur | Tim teknis | CS | Dasar |
|---|---|---|---|---|---|
| Pembangunan | Progres pembangunan | L, T, U, H | L, T, U, H | L | A1.2, A7.6 |
| Pembangunan | Foto dokumentasi progres | L, T, U, H | L, T, U, H | L | A1.2 |
| Pembangunan | Jadwal pembangunan | L, T, U, H | L | L, T, U, H | A7.6 |
| Penjualan | Kepemilikan unit | L, T, U, H | L | L, T, U, H | A1.2, A7.6 |
| Penjualan | Pembayaran | L, T, U, H | L | L, T, U, H | A1.2, A1.5, A5.2 |
| Data proyek | Data proyek | U | – | U | A7.6 |
| Data proyek | Klaster | T, U, H | – | T, U, H | A7.6 |
| Data proyek | Unit | T, U, H | – | T, U, H | A7.6 |
| Purna jual | Serah terima | L, T, U, H | L | L, T, U, H | A7.7 |
| Purna jual | Retensi | L, T, U, H | L | L, T, U, H | A7.7 |
| Purna jual | Keluhan retensi | L, T, U, H | L | L, T, U, H | A7.7 |
| Purna jual | Foto sesudah perbaikan | T, H | T, H | – | A7.7 |
| Akun | Akun pembeli | L, T, U, H | – | L, T, U, H | A5.7 |

Keterangan: L lihat, T tambah, U ubah, H hapus, – tidak ada hak.

Tabel 5.1 memuat 13 fitur dengan 45 saklar untuk setiap peran operasional. Satu-satunya perbedaan dengan Tabel 4.7 adalah foto sesudah perbaikan, yang kini hanya ditambahkan tim teknis sesuai keterangan A7.7. Pengawas, direksi, owner, dan pembeli memiliki hak tetap yang tidak diatur melalui menu Hak Akses. Pengawas, direksi, dan owner melihat seluruh data operasional tanpa mengubahnya, sedangkan pengawas juga mengelola akun pembeli. Pembeli melihat data unit miliknya, mengajukan keluhan, dan menanggapi serah terima.

Sebagian fitur bergantung pada data fitur lain, misalnya pembayaran melekat pada kepemilikan unit. Karena itu, sistem menerapkan aturan ketergantungan berikut secara otomatis.

1. Hak tambah, ubah, atau hapus menyalakan hak lihat pada fitur yang sama.
2. Mematikan hak lihat mematikan hak tambah, ubah, dan hapus pada fitur yang sama.
3. Foto dokumentasi progres hanya dapat dilihat bila progres pembangunan dapat dilihat.
4. Pembayaran hanya dapat dilihat bila kepemilikan unit dapat dilihat.
5. Keluhan retensi hanya dapat dilihat bila retensi dapat dilihat, dan foto sesudah perbaikan hanya dapat ditambah bila keluhan retensi dapat dilihat.

#### 5.1.2.2 Rancangan Kelas

Struktur rancangan inkremen pertama ditunjukkan dengan *class diagram* pada Gambar 5.1. Kelas berstereotip «baru» ditambahkan pada inkremen ini, sedangkan kelas berstereotip «diubah» sudah ada pada sistem lama dan disesuaikan. Sistem ditulis dalam JavaScript dengan pola modul, sehingga setiap kelas pada gambar mewakili satu tabel basis data atau satu modul layanan.

Kelas HakPeran menyimpan hak satu peran operasional atas satu fitur dalam empat atribut aksi, sedangkan kelas Fitur menyimpan daftar fitur, aksi yang dapat diatur, penanda data dasar, dan fitur induk untuk aturan ketergantungan. Daftar fitur ditetapkan di dalam kode karena setiap fitur harus dipasangkan dengan titik akhir antarmuka pemrograman. Sebaliknya, nilai hak disimpan di basis data agar dapat diubah pengawas tanpa mengubah kode. Kelas LayananHakAkses memuat, menormalkan, menyimpan, dan memeriksa hak tersebut. Kelas RuteOperasional mewakili rute yang sudah ada, seperti progres dan pembayaran, yang pemeriksaan perannya diganti dengan pemanggilan `authorizeFeature`. Kelas LayananLingkupPerusahaan berasal dari sistem lama dan tetap membatasi data menurut perusahaan pengguna.

**Gambar 5.1 Diagram kelas inkremen 1**

![Diagram kelas inkremen 1](Gambar/UML/Gambar 5.1 Diagram kelas inkremen 1.png){lebar=12cm}

#### 5.1.2.3 Rancangan Perilaku

Titik pemeriksaan hak pada alur yang sudah ada ditentukan dengan *sequence diagram*, seperti yang ditunjukkan pada Gambar 5.2. Pemeriksaan hak disisipkan sesudah autentikasi dan sebelum pembatasan per perusahaan. Dengan urutan ini, aksi yang tidak menjadi hak peran ditolak sebelum basis data diakses, sedangkan aksi yang diizinkan tetap dibatasi pada data perusahaan staf.

**Gambar 5.2 Diagram sekuens pemeriksaan hak aksi**

![Diagram sekuens pemeriksaan hak aksi](Gambar/UML/Gambar 5.2 Diagram sekuens pemeriksaan hak aksi.png)

Hak peran disimpan sementara di memori selama 10 detik agar setiap permintaan tidak membaca tabel hak. Masa simpan yang singkat membatasi selisih hak bila peladen berjalan pada lebih dari satu proses. Alur pengaturan hak oleh pengawas ditunjukkan pada Gambar 5.3.

**Gambar 5.3 Diagram sekuens pengaturan hak peran**

![Diagram sekuens pengaturan hak peran](Gambar/UML/Gambar 5.3 Diagram sekuens pengaturan hak peran.png)

Aturan ketergantungan dijalankan dua kali, yaitu pada menu Hak Akses agar pengawas langsung melihat akibat perubahannya, dan pada peladen saat hak disimpan dan dimuat. Penegakan di peladen menjadi penentu, sedangkan penegakan pada tampilan hanya membantu pengawas. Seluruh perubahan hak disimpan dalam satu transaksi basis data, lalu dicatat pada *log* aktivitas yang sudah ada beserta hak sebelum dan sesudah perubahan.

#### 5.1.2.4 Rancangan Data

Rancangan data inkremen pertama hanya menambah struktur baru dan tidak mengubah tabel data operasional. Perubahan tersebut ditunjukkan pada Tabel 5.2.

**Tabel 5.2 Perubahan skema basis data inkremen 1**

| Objek | Perubahan | Kebutuhan |
|---|---|---|
| Tipe `user_role` | Ditambah nilai `tim_teknis` dan `cs`; nilai lama tetap ada | KF-01 |
| Tabel `role_permissions` (baru) | Kolom `role`, `fitur`, `lihat`, `tambah`, `ubah`, `hapus`, `updated_by`, `updated_at`; kunci primer (`role`, `fitur`) | KF-03 |
| Batasan `role_permissions_role_check` | Hanya peran `tim_teknis` dan `cs` yang dapat disimpan | KF-03 |
| Batasan `role_permissions_fitur_check` | Hanya 13 fitur pada Tabel 5.1 yang dapat disimpan, sehingga fitur khusus pengawas tidak dapat diberikan melalui basis data | KF-03 |

Batasan pada tabel `role_permissions` menjadi lapis kedua dari larangan pemberian hak khusus pengawas. Lapis pertama berada pada validasi masukan di peladen. Hak peran tetap, seperti hak pengawas dan pembeli, tidak disimpan di tabel ini karena tidak dapat diatur.

### 5.1.3 Implementasi

#### 5.1.3.1 Bagian Sistem yang Diubah

Implementasi dikerjakan pada cabang kode `skripsi-v2` yang dibuat dari kode sistem yang berjalan per 12 Oktober 2026. Perubahan dibandingkan dengan kode awal yang ditandai `baseline-existing`. Bagian sistem yang diubah ditunjukkan pada Tabel 5.3.

**Tabel 5.3 Bagian sistem yang diubah pada inkremen 1**

| Bagian | Berkas | Perubahan | Kebutuhan |
|---|---|---|---|
| Migrasi | `drizzle/0004_role_permissions.sql`, `0005_role_permissions_rinci.sql` | Nilai peran baru dan tabel hak peran dengan pengaturan awal Tabel 5.1 | KF-01, KF-03 |
| Layanan hak akses | `src/shared/utils/permissions.js` (baru) | Daftar fitur, aturan ketergantungan, pemuatan dan penyimpanan hak, pemeriksaan hak, dan hak unggah berkas | KF-03, KF-04 |
| Rute hak akses | `src/modules/role-permissions/role-permission.routes.js` (baru) | Hak efektif pengguna, pembacaan matriks, dan penyimpanan perubahan oleh pengawas | KF-03 |
| Layanan pengguna | `src/modules/users/user.service.js` dan berkas pendukungnya | Pengelolaan akun staf hanya oleh pengawas, larangan peran admin baru, larangan rangkap pengawas, akun staf wajib terikat perusahaan, dan penonaktifan akun staf | KF-01, KF-02 |
| Rute operasional | 15 berkas rute (progres, dokumentasi, jadwal, kepemilikan, pembayaran, proyek, klaster, unit, serah terima, retensi, dan lainnya) | Pemeriksaan daftar peran diganti `authorizeFeature(fitur, aksi)` | KF-04 |
| Data unit | `src/modules/units/unit.repository.js` | Penanda `terjual` dan `serah_terima_selesai` diambil dari data unit | KF-04 |
| Tampilan | 19 berkas pada panel admin, termasuk `RolePermissionsPage.jsx` (baru) | Menu Hak Akses, menu dan tombol yang menyesuaikan hak, serta pemuatan setiap bagian layar secara terpisah | KF-03, KF-04 |
| Pengujian | `tests/inkremen1-*.test.js` (baru) | Kasus uji *white box* dan *black box* | Bab 6 |

Secara keseluruhan, peladen berubah pada 34 berkas dengan 1.963 baris tambahan dan 110 baris yang dihapus, sedangkan panel admin berubah pada 19 berkas dengan 522 baris tambahan dan 135 baris yang dihapus. Lebih dari separuh tambahan baris pada peladen merupakan kode pengujian.

#### 5.1.3.2 Pengelolaan Akun Staf

Pengelolaan akun staf memakai menu Pengguna yang sudah ada, dengan aturan baru pada layanan pengguna. Hanya pengawas yang dapat membuat dan mengubah akun staf. Akun tim teknis, CS, dan direksi wajib terikat ke satu perusahaan sehingga pembatasan per perusahaan pada sistem lama tetap berlaku. Peran `admin` tidak dapat diberikan lagi kepada akun baru maupun akun yang diubah perannya. Akun tim teknis dan CS tidak dapat dihapus, melainkan dinonaktifkan, agar catatan *log* aktivitas lama tetap menunjuk akun tersebut. Akun yang dinonaktifkan tidak dapat masuk, dan halaman masuk menampilkan keterangan bahwa akun telah dinonaktifkan.

KF-02 diwujudkan dengan menolak perpindahan akun dari peran pengawas ke peran operasional dan sebaliknya. Satu akun hanya memegang satu peran sehingga rangkap peran hanya dapat terjadi melalui perpindahan tersebut. Dengan penolakan ini, akun yang pernah mengubah data operasional tidak dapat menjadi akun pembaca *log* aktivitas. Perpindahan antara tim teknis dan CS tetap diizinkan karena keduanya merupakan peran operasional.

<!-- [GAMBAR TANGKAPAN LAYAR] Gambar 5.4 Menu Pengguna saat pengawas membuat akun tim teknis (D1) dan
pesan penolakan rangkap peran (D4/D5). Ambil dari rekaman demo. -->

#### 5.1.3.3 Menu Hak Akses dan Penegakan Hak

Menu Hak Akses hanya muncul bagi pengawas. Menu ini menampilkan 13 fitur dalam lima kelompok dengan saklar lihat, tambah, ubah, dan hapus untuk tim teknis dan CS. Saklar fitur anak dinonaktifkan bila hak lihat fitur induknya mati, dan aturan ketergantungan ditampilkan sebagai keterangan di bawah tabel. Fitur khusus pengawas ditampilkan terpisah tanpa saklar.

<!-- [GAMBAR TANGKAPAN LAYAR] Gambar 5.5 Menu Hak Akses dengan pengaturan awal (Tabel 5.1). -->

Penegakan hak di peladen dipasang pada setiap rute operasional. Sebagai contoh, rute progres memasang `authorizeFeature('progres', 'hapus')` pada penghapusan progres, sedangkan pembacaan progres memasang `authorizeFeature('progres', 'lihat', 'super_admin', 'owner', 'direksi', 'customer')` sehingga peran berhak tetap tidak bergantung pada tabel hak. Bila hak tidak ada, peladen membalas kode 403 dengan pesan yang menyebut aksi dan fitur yang ditolak, misalnya "Peran Anda tidak memiliki hak menghapus progres pembangunan."

Unggah berkas memerlukan perlakuan khusus karena satu titik akhir unggah dipakai untuk bukti pembayaran, foto progres, foto dan dokumen serah terima, foto unit, logo proyek, dan foto keluhan. Pada sistem lama, seluruh unggahan hanya memeriksa peran. Pada implementasi ini, hak unggah diperiksa menurut jenis unggahan, misalnya bukti pembayaran memerlukan hak tambah atau ubah pembayaran, sedangkan foto yang melekat pada progres memerlukan hak tambah foto dokumentasi progres. Pemeriksaan dilakukan sebelum isi berkas dibaca.

Tampilan menyesuaikan hak efektif yang dikirim peladen. Tombol tambah, ubah, dan hapus tidak tampil pada fitur yang tidak menjadi hak peran, tetapi datanya tetap dapat dibaca bila hak lihat ada. Penyesuaian tampilan hanya memudahkan pengguna, sedangkan penentu boleh tidaknya aksi tetap pemeriksaan di peladen. Setiap bagian layar dimuat dengan permintaan terpisah, dan status terjual serta status serah terima diambil dari data unit. Dengan demikian, mematikan hak lihat kepemilikan unit hanya menyembunyikan nama pembeli dan pembayaran, sedangkan daftar unit tetap lengkap.

<!-- [GAMBAR TANGKAPAN LAYAR] Gambar 5.6 Detail unit dilihat CS: tombol progres tidak tampil, tombol pembayaran tampil. -->

#### 5.1.3.4 Kompatibilitas dengan Data dan Fungsi Lama

Kompatibilitas dijaga dengan tiga cara. Pertama, migrasi hanya menambah nilai peran dan tabel baru tanpa mengubah, memindahkan, atau menghapus baris data operasional. Kedua, peran `admin` lama tetap memegang seluruh hak selama masa peralihan sehingga akun lama tetap dapat dipakai sampai akun perorangan dibuat dan akun lama dinonaktifkan sesuai Tabel 4.11. Ketiga, hak peran yang dibaca aplikasi pembeli tidak diubah, sehingga aplikasi pembeli tetap membaca data unitnya, mengajukan keluhan, dan menanggapi serah terima. Ketiga hal ini diuji sebagai regresi pada subbab 6.1.3.

<!-- [VERIFIKASI KNF-05] Jalankan pembandingan jumlah baris, relasi, dan total pembayaran per kepemilikan
antara podorukuntrack_20261012 dan podorukuntrack_dev sesudah migrasi 0004-0005 (abaikan 3 akun uji),
lalu isi kalimat: "Pembandingan sebelum dan sesudah migrasi menunjukkan jumlah baris ... sama." -->

Pembuatan 12 akun perorangan dan penonaktifan lima akun `admin` bersama pada Tabel 4.11 baris 1 tidak dilakukan di lingkungan uji karena nama dan surel staf perusahaan belum diperoleh. Di lingkungan uji, peran tim teknis dan CS diwakili akun uji, dan langkah penonaktifan akun lama didemokan kepada pengawas pada tahap evaluasi inkremen.

### 5.1.4 Perubahan Rancangan selama Inkremen

Selama inkremen pertama terjadi satu perubahan rancangan, yaitu perincian matriks hak akses dari enam modul dengan dua aksi menjadi 13 fitur dengan empat aksi (subbab 5.1.2.1). Perubahan ini dipicu temuan pada uji coba, bukan permintaan perusahaan, dan tidak mengubah pembagian bidang yang sudah dikonfirmasi pengawas. Selain itu, gladi demo menemukan tiga kekurangan yang diperbaiki sebelum pengujian akhir, yaitu hak tim teknis atas isian keluhan retensi, pesan bagi akun nonaktif, dan dialog perubahan peran yang tetap terbuka setelah ditolak. Rincian temuan tersebut disajikan pada subbab 6.1.4.

### 5.1.5 Evaluasi Inkremen

<!-- [MENUNGGU EVALUASI] Diisi sesudah kunjungan pengawas. Isi yang direncanakan:
1. Tanggal, tempat atau media (luring/daring), peserta.
2. Hasil 16 skenario demo D1-D16 (S/TS) dalam satu tabel ringkas; rincian di lampiran.
3. Jawaban E1-E9 (ringkas) dan kesimpulan pengawas: diterima / diterima dengan perubahan / belum diterima.
4. Perubahan yang benar-benar terjadi sesudah evaluasi, atau pernyataan tidak ada perubahan beserta
   alasannya (Daftar Perubahan Berikutnya butir 13), dikelompokkan menurut tabel perlakuan hasil evaluasi.
5. Masukan di luar lingkup yang dicatat sebagai bahan komunikasi inkremen 2.
6. Pernyataan inkremen 1 selesai menurut tiga kriteria (S semua, uji lulus, diterima). -->

Evaluasi inkremen pertama dilakukan dengan memperagakan 16 skenario demo di lingkungan uji kepada pengawas. Pengawas menilai setiap skenario sebagai sesuai atau tidak sesuai, menjawab sembilan pertanyaan evaluasi tentang pembagian hak, kemudahan menu Hak Akses, dan jumlah akun yang dibutuhkan, lalu memberikan kesimpulan penerimaan. Inkremen pertama dinyatakan selesai bila seluruh skenario dinilai sesuai, seluruh kasus uji lulus, dan pengawas menerima hasilnya.

[MENUNGGU EVALUASI]

## 5.2 Inkremen 2: *Log* Aktivitas dan Pemulihan Data

<!-- Ditulis sesudah komunikasi inkremen 2 dengan perusahaan (Kunjungan Perusahaan/Panduan Wawancara
Inkremen 2.md). Susunan sama dengan 5.1: analisis kebutuhan (hasil wawancara inkremen 2 dan perubahannya atas KF-05..10 Bab 4), perancangan (rancangan isi log
dan hapus sementara, class diagram, sequence diagram ubah data + catat log dalam satu transaksi,
sequence diagram pemulihan, perubahan skema), implementasi, perubahan rancangan, evaluasi inkremen. -->

[MENUNGGU KOMUNIKASI INKREMEN 2]
