# Rancangan Matriks Hak Akses Rinci (Inkremen 1, revisi)

<!-- Rancangan 1 Desember 2026. Menggantikan pembagian 6 fitur x (baca, tulis) pada migrasi 0004
dan Tabel 4.7. Masih dalam lingkup KF-03 dan KF-04 inkremen 1.
Status: SUDAH DIIMPLEMENTASIKAN (migrasi 0005_role_permissions_rinci.sql) dan lulus 509 kasus uji.
Keputusan penulis dan catatan implementasi ada di bagian 10. -->

## 1. Masalah pada rancangan saat ini

Rancangan saat ini memiliki 6 fitur dengan dua saklar, yaitu Baca dan Tulis. Pemeriksaan kode dan uji coba menunjukkan lima masalah.

1. **Mematikan satu saklar Baca dapat merusak halaman lain.** Daftar unit memuat data unit dan data kepemilikan sekaligus (`UnitList.jsx` baris 30–33, `Promise.all`). Bila Baca Pembayaran dimatikan, permintaan data kepemilikan ditolak, seluruh muatan gagal, dan daftar unit tampil kosong (0 unit). Pola yang sama terjadi pada:
   1. Baca Data proyek: daftar proyek ditolak sehingga staf tidak dapat masuk ke unit mana pun.
   2. Baca Pembayaran: tab Timelines dan Progress nonaktif karena menunggu data kepemilikan.
   3. Baca Progres untuk CS: tab Progress & Docs hilang, padahal pencatatan pembayaran berada di tab tersebut.
2. **Tulis tidak dapat dipecah.** Tulis selalu berarti tambah, ubah, dan hapus sekaligus. Pengawas tidak dapat mengizinkan CS mencatat pembayaran tanpa boleh menghapusnya, padahal penghapusan pembayaran adalah kejadian yang paling sering (A3.5).
3. **Satu fitur menggabungkan beberapa jenis data.** Fitur Data proyek mencakup proyek, klaster, unit, dan jadwal pembangunan. Fitur Pembayaran mencakup kepemilikan unit dan transaksi. Fitur Serah terima mencakup serah terima, retensi, dan keluhan.
4. **Saklar Baca Foto perbaikan tidak berpengaruh.** Foto sesudah perbaikan dibaca bersama data retensi, sehingga saklar ini tidak mengubah apa pun.
5. **Unggah berkas terikat ke hak Tulis Progres.** Semua unggahan berkas (`POST /documentations/documentation/upload`) memeriksa `progres` tulis, padahal titik akhir ini juga dipakai untuk bukti pembayaran, foto serah terima, foto unit, logo proyek, dan foto keluhan. Akibatnya CS dengan pengaturan awal tidak dapat mengunggah bukti pembayaran atau foto serah terima. Cacat ini belum tertangkap uji karena kasus uji pembayaran tidak menyertakan berkas.

## 2. Prinsip rancangan

1. **Satu fitur untuk satu jenis data.** Setiap fitur memetakan ke satu tabel atau satu bagian layar.
2. **Empat aksi: Lihat, Tambah, Ubah, Hapus.** Aksi yang tidak berlaku pada suatu fitur tidak ditampilkan, misalnya foto tidak dapat diubah.
3. **Data dasar navigasi selalu dapat dilihat staf.** Proyek, klaster, unit, dan status unit (tersedia atau terjual) dibutuhkan untuk berpindah halaman, sehingga tidak diatur oleh saklar. Status terjual diambil dari data unit, bukan dari data kepemilikan, agar mematikan Lihat Kepemilikan tidak mengosongkan daftar unit.
4. **Mematikan Lihat hanya menyembunyikan bagian itu sendiri.** Bagian lain tetap tampil dan berfungsi. Setiap bagian dimuat secara terpisah sehingga satu penolakan tidak menggagalkan muatan lain.
5. **Setiap saklar benar-benar ditegakkan di peladen** dan dibuktikan dengan kasus uji saat saklar menyala dan saat saklar mati.
6. **Aturan yang tidak dapat diatur tetap berlaku**: membaca *log* aktivitas, memulihkan data, mengelola akun staf, membuat dan menghapus proyek, serta mengatur hak akses hanya milik pengawas (KF-03). Pembatasan per perusahaan tetap berlaku.

## 3. Daftar fitur dan aksi

Lambang: L lihat, T tambah, U ubah, H hapus, – aksi tidak berlaku.

| No | Kelompok | Fitur | Cakupan | Aksi yang dapat diatur |
|---|---|---|---|---|
| 1 | Pembangunan | Progres pembangunan | Tahap dan persentase progres unit | L, T, U, H |
| 2 | Pembangunan | Foto dokumentasi progres | Foto dan berkas yang melekat pada progres | L, T, U, H |
| 3 | Pembangunan | Jadwal pembangunan | Rencana tahap dan tanggal (timelines) | L, T, U, H |
| 4 | Penjualan | Kepemilikan unit | Penetapan pembeli pada unit, data KPR | L, T, U, H |
| 5 | Penjualan | Pembayaran | Transaksi pembayaran beserta bukti | L, T, U, H |
| 6 | Data proyek | Data proyek | Ubah nama, alamat, dan logo proyek | U |
| 7 | Data proyek | Klaster | Klaster dalam proyek | T, U, H |
| 8 | Data proyek | Unit | Unit dalam klaster beserta foto unit | T, U, H |
| 9 | Purna jual | Serah terima | Jadwal, konfirmasi, foto, dan dokumen serah terima | L, T, U, H |
| 10 | Purna jual | Retensi | Masa garansi dan dana retensi | L, T, U, H |
| 11 | Purna jual | Keluhan retensi | Deskripsi, status, dan foto sebelum perbaikan | L, T, U, H |
| 12 | Purna jual | Foto sesudah perbaikan | Foto hasil perbaikan pada keluhan | T, H |
| 13 | Akun | Akun pembeli | Daftar, buat, ubah, dan nonaktifkan akun pembeli | L, T, U, H |

Lihat untuk Data proyek, Klaster, dan Unit tidak diatur karena termasuk data dasar navigasi. Lihat Foto sesudah perbaikan mengikuti Lihat Keluhan retensi. Jumlah saklar adalah 45 untuk setiap peran operasional, atau 90 untuk tim teknis dan CS.

## 4. Pengaturan awal

Pengaturan awal diturunkan dari keterangan pengawas dan Tabel 4.7 yang sudah dikonfirmasi.

| Fitur | Tim teknis | CS | Sumber |
|---|---|---|---|
| Progres pembangunan | L, T, U, H | L | A1.2, A7.6 |
| Foto dokumentasi progres | L, T, U, H | L | A1.2 |
| Jadwal pembangunan | L | L, T, U, H | A7.6 |
| Kepemilikan unit | L | L, T, U, H | A1.2, A7.6 |
| Pembayaran | L | L, T, U, H | A1.2, A1.5; Tabel 4.7 (tim teknis membaca, A5.2) |
| Data proyek | – | U | A7.6 |
| Klaster | – | T, U, H | A7.6 |
| Unit | – | T, U, H | A7.6 |
| Serah terima | L | L, T, U, H | A7.7 |
| Retensi | L | L, T, U, H | A7.7 |
| Keluhan retensi | L | L, T, U, H | A7.7 (foto sebelum oleh CS) |
| Foto sesudah perbaikan | T, H | – | A7.7 (foto sesudah oleh tim teknis) |
| Akun pembeli | – | L, T, U, H | A5.7, Tabel 4.7 |

Perbedaan dengan pengaturan awal sebelumnya hanya satu: CS tidak lagi mengunggah foto sesudah perbaikan, sesuai A7.7. Pengawas dapat menyalakannya kembali bila diperlukan.

Peran dengan hak tetap tidak berubah. Pengawas, direksi, dan owner melihat seluruh data operasional tanpa mengubahnya; pengawas tetap mengelola akun pembeli. Pembeli melihat data unit miliknya, mengajukan keluhan, dan menanggapi serah terima. Peran lama `admin` tetap memegang seluruh hak selama masa peralihan.

## 5. Aturan ketergantungan

Aturan berikut diterapkan otomatis saat pengawas menyimpan pengaturan, dan ditampilkan sebagai keterangan di menu Hak Akses.

1. Tambah, Ubah, atau Hapus menyalakan Lihat pada fitur yang sama.
2. Mematikan Lihat mematikan Tambah, Ubah, dan Hapus pada fitur yang sama.
3. Foto dokumentasi progres hanya dapat dilihat bila Progres pembangunan dapat dilihat, karena foto melekat pada progres.
4. Pembayaran hanya dapat dilihat bila Kepemilikan unit dapat dilihat, karena transaksi melekat pada kepemilikan.
5. Keluhan retensi hanya dapat dilihat bila Retensi dapat dilihat. Foto sesudah perbaikan hanya dapat ditambah bila Keluhan retensi dapat dilihat.
6. Foto sesudah perbaikan dibatasi pada isian foto sesudah. Peran yang memiliki Ubah Keluhan retensi dapat mengubah seluruh isian keluhan.

## 6. Pengaruh setiap saklar Lihat pada tampilan

| Saklar Lihat dimatikan | Yang hilang | Yang tetap tampil |
|---|---|---|
| Progres pembangunan | Bagian progres pada tab Progress & Docs beserta fotonya | Bagian pembayaran, tab lain, daftar unit |
| Foto dokumentasi progres | Foto dan berkas pada setiap progres | Nilai dan tahap progres |
| Jadwal pembangunan | Tab Timelines | Tab lain |
| Kepemilikan unit | Nama pembeli dan data KPR pada tab Penugasan; bagian pembayaran ikut tersembunyi (aturan 4) | Status unit tersedia atau terjual, tab Timelines dan Progress |
| Pembayaran | Bagian pembayaran pada tab Progress & Docs | Bagian progres, tab Penugasan |
| Serah terima | Tab Serah Terima | Tab Retensi tetap dapat dibuka bila serah terima sudah selesai |
| Retensi | Tab Garansi / Retensi beserta keluhannya | Tab lain |
| Keluhan retensi | Daftar keluhan pada tab Retensi | Data retensi |
| Akun pembeli | Menu Pengguna | Pemilihan pembeli saat menambah kepemilikan tetap tersedia bagi pemegang Tambah Kepemilikan unit |

Syarat tab yang selama ini bergantung pada data lain diganti dengan penanda dari data unit, misalnya "unit sudah terjual", "progres 100%", dan "serah terima selesai", sehingga tidak bergantung pada hak membaca fitur lain.

## 7. Pemetaan ke titik akhir API

| Fitur | Lihat | Tambah | Ubah | Hapus |
|---|---|---|---|---|
| Progres pembangunan | `GET /progress`, `/progress/:id`, `/progress/unit/:id` | `POST /progress` | `PATCH /progress/:id` | `DELETE /progress/:id` |
| Foto dokumentasi progres | `GET /documentations`, `/documentations/units/:id/documentation` | `POST /documentations`, unggah berjenis progres | `PATCH /documentations/:id`, putar gambar | `DELETE /documentations/:id` |
| Jadwal pembangunan | `GET /timelines` | `POST /timelines` | `PATCH /timelines/:id` | `DELETE /timelines/:id` |
| Kepemilikan unit | `GET /assignments`, `/assignments/:id` | `POST /assignments`, daftar calon pembeli | `PATCH /assignments/:id` | `DELETE /assignments/:id` |
| Pembayaran | `GET /assignments/:id/payments`, `GET /payments` | `POST /assignments/:id/payments`, unggah bukti | `PATCH /assignments/:id/payments/:pid` | `DELETE /assignments/:id/payments/:pid` |
| Data proyek | (dasar) | (pengawas) | `PATCH /projects/:id`, unggah logo | (pengawas) |
| Klaster | (dasar) | `POST /clusters` | `PATCH /clusters/:id` | `DELETE /clusters/:id` |
| Unit | (dasar) | `POST /units`, unggah foto unit | `PATCH /units/:id` | `DELETE /units/:id` |
| Serah terima | `GET /handovers` | `POST /handovers` | `PATCH /handovers/:id`, `/:id/confirm`, unggah foto dan dokumen | `DELETE /handovers/:id` |
| Retensi | `GET /retentions`, `/retentions/:id` | `POST /retentions` | `PATCH /retentions/:id` | `DELETE /retentions/:id` |
| Keluhan retensi | `GET /retentions/:id/complaints` | `POST …/complaints` | `PATCH …/complaints/:cid` seluruh isian | `DELETE …/complaints/:cid` |
| Foto sesudah perbaikan | (ikut keluhan) | `PATCH …/complaints/:cid` isian foto sesudah, unggah foto keluhan | – | `PATCH …/complaints/:cid` menghapus foto sesudah |
| Akun pembeli | `GET /users` | `POST /users` | `PATCH /users/:id` | `DELETE /users/:id` (pembeli) |

Unggah berkas diperiksa menurut tujuan unggahan (jenis berkas), bukan selalu menurut progres. Perubahan ini sekaligus memperbaiki masalah 5.

## 8. Dampak perubahan

1. **Basis data.** Migrasi baru mengganti kolom `baca` dan `tulis` menjadi `lihat`, `tambah`, `ubah`, dan `hapus`, memperbarui daftar fitur, dan mengisi pengaturan awal bagian 4. Pengaturan lama yang sudah diubah pengawas dipetakan ke fitur baru.
2. **Peladen.** Pemeriksaan hak memakai aksi baru pada setiap titik akhir sesuai bagian 7, termasuk unggah berkas menurut jenisnya.
3. **Tampilan.** Menu Hak Akses dikelompokkan per kelompok fitur dengan empat kolom aksi. Setiap bagian layar dimuat terpisah, dan syarat tab memakai penanda dari data unit.
4. **Pengujian.**
   1. *White box*: graf alir dan jalur dasar F1 dan F2 dihitung ulang, ditambah fungsi validasi aturan ketergantungan.
   2. *Black box*: setiap saklar diuji saat menyala dan saat mati (90 saklar, 180 kasus), ditambah kelas peran dengan hak tetap, pembatasan per perusahaan, dan regresi.
   3. Pemeriksaan tampilan: mematikan setiap saklar Lihat tidak mengosongkan bagian lain.
5. **Naskah dan bahan demo.** Tabel 4.7, rumusan KF-03 dan KF-04, matriks pada Bahan Demo bagian 2, skenario D9–D11, serta pertanyaan E1, E2, dan E6 disesuaikan.

## 9. Keputusan yang perlu dikonfirmasi penulis (sudah dijawab, lihat bagian 10)

1. Apakah empat aksi (Lihat, Tambah, Ubah, Hapus) dan 13 fitur pada bagian 3 sudah cukup rinci, atau ada fitur yang perlu dipecah atau digabung?
2. Apakah CS tidak lagi mengunggah foto sesudah perbaikan secara bawaan (sesuai A7.7), atau tetap diizinkan seperti sebelumnya?
3. Apakah tim teknis tetap dapat melihat nominal pembayaran secara bawaan (Tabel 4.7, A5.2), atau sebaiknya disembunyikan dan diserahkan kepada pengawas untuk dinyalakan?
4. Apakah Hapus akun pembeli berarti menonaktifkan akun, seperti akun staf, atau tetap menghapus akun pembeli seperti sistem lama?

## 10. Keputusan penulis dan catatan implementasi

**Keputusan (1 Desember 2026)**

1. Empat aksi dan 13 fitur pada bagian 3 disetujui.
2. CS tidak mengunggah foto sesudah perbaikan secara bawaan. Foto sesudah perbaikan CS hanya Lihat, mengikuti keluhan.
3. Tim teknis tetap melihat pembayaran secara bawaan, sesuai Tabel 4.7.
4. Hapus akun pembeli tetap memakai perilaku sistem lama (akun pembeli dihapus). Penonaktifan akun pembeli tidak dikerjakan pada inkremen 1.

**Catatan implementasi**

1. Migrasi `0005_role_permissions_rinci.sql` membuat ulang tabel hak peran dengan kolom `lihat`, `tambah`, `ubah`, dan `hapus`. Pengaturan lama di lingkungan uji diganti dengan pengaturan awal bagian 4, bukan dipetakan, karena belum ada pengaturan yang dibuat pengawas perusahaan.
2. Aturan ketergantungan ditegakkan dua kali: di peladen saat menyimpan dan memuat hak (`normalizeFeature`, `applyParentRule`), dan di menu Hak Akses dengan saklar anak yang dinonaktifkan bila Lihat induk mati.
3. Masalah 5 (unggah berkas) ternyata lebih parah: rute unggah memiliki skema isian sehingga setiap unggahan multipart ditolak "must be object". Skema dihapus, dan hak unggah diperiksa menurut jenis unggahan sebelum berkas dibaca.
4. Daftar unit dan detail unit kini membawa penanda `terjual` dan `serah_terima_selesai`, sehingga daftar unit dan syarat tab tidak lagi bergantung pada data kepemilikan.

**Keterbatasan yang diketahui**

1. Melampirkan bukti pada pembayaran yang sudah tercatat memakai `PATCH` pembayaran, sehingga membutuhkan Ubah Pembayaran, bukan hanya Tambah.
2. Unggah gambar sungguhan melalui peramban belum diperiksa. Sisi peladen sudah dicakup KU-44.
