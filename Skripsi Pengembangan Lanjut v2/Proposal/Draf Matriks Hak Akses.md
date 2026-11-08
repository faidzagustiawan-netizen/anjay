# Draf Matriks Hak Akses

Draf 3, 30 Oktober 2026 (setelah wawancara lanjutan 26 Oktober, kode A7.x). Bagian A diturunkan dari kode (salinan `D:\PodoRukun\Podorukuntrack\backend`, berkas terakhir diubah 5 Oktober 2026) dan dikonfirmasi pengawas pada kunjungan 1 (A5.2: sesuai). Bagian B disusun ulang dari jawaban kunjungan 1 (Hasil Wawancara Kunjungan 1.md) dan menjadi Tabel 4.6–4.7 pada Bab 4. Seluruh sel sudah dikonfirmasi; tidak ada penanda tersisa.

Singkatan aksi: **B** baca, **T** tulis (buat, ubah, hapus), **–** tidak boleh.

## A. Matriks saat ini (as-is)

| Modul | super_admin | owner | direksi | admin | customer (pembeli) | Sumber |
|---|---|---|---|---|---|---|
| Proyek, klaster | B | B | B | T | – | `project.routes.js`, `cluster.routes.js` |
| Unit | B | B | B | T | B (unit miliknya) | `unit.routes.js:67-68` |
| Progres | B | B | B | T | B (unit miliknya) | `progress.routes.js:9-10` |
| Dokumentasi (foto) | B | B | B | T | B (unit miliknya) | `documentation.routes.js` |
| Kepemilikan unit dan pembayaran | B | B | B | T | B (miliknya) | `assignment.routes.js` |
| Jadwal pembangunan, serah terima, retensi | B | B | B | T | B; menanggapi serah terima | `timeline`, `handover`, `retention.routes.js` |
| Akun pembeli | T | B | B | T | – | `user.routes.js`, `user.service.js` |
| Akun staf dan peran | T | B | B | – (hanya super_admin) | – | `user.service.js` (`assertCanManageStaff`) |
| Catatan *log* aktivitas | B | B | B | B | – | `audit.routes.js:50, 72` |
| Perusahaan, banner | T | B | B | B | – | `company.routes.js`, `banners.routes.js` |

Cakupan data: `admin` dan `direksi` dibatasi per perusahaan; `super_admin` dan `owner` lintas perusahaan (`scopes.js`). Tidak ada pembatasan per bidang.

Keterangan pemakaian (basis data 12 Oktober 2026): 5 akun `admin`, 9 `direksi`, 3 `owner`, 1 `super_admin`. Menurut pengawas, setiap perusahaan memakai satu akun `admin` secara bersamaan oleh 1 CS dan 3 tim teknis (A1.1, A4.1). Aplikasi menerima lima peran (`user.routes.js`); `customer_service` hanya tersisa pada tipe enum basis data dan tidak dipakai.

**Masalah yang tampak dari matriks:** satu kolom `admin` memegang hak tulis atas seluruh modul operasional. Membuat akun `admin` per orang tidak mengubah kolom ini, sehingga tim teknis tetap dapat menghapus pembayaran dan CS tetap dapat mengubah progres.

## B. Usulan matriks (to-be)

Dasar: kunjungan 1 (A1.2, A2.2, A3.4, A5.3, A5.5, A5.7) dan wawancara lanjutan 26 Oktober (A7.1–A7.12). A7.11 dan A7.12 memperbarui A3.2 dan A5.6: staf boleh mengubah dan menghapus data staf lain dan data lama dalam bidang dan proyek yang sama, karena setiap tindakan tercatat di *log* aktivitas. Isi bagian ini sama dengan Tabel 4.6 dan 4.7 di Draf Bab 4.

### Peran usulan

| Peran | Dipegang oleh | Asal |
|---|---|---|
| Tim teknis | Staf lapangan, tiga orang per perusahaan (A7.4) | Baru, menggantikan `admin` |
| CS | Staf layanan pelanggan, satu orang per perusahaan (A7.4) | Baru, menggantikan `admin` |
| Pengawas | Kepala yang mewakili ketiga perusahaan (A7.3) | Peran `super_admin`, ditambah hak membaca *log* dan memulihkan data; mengelola akun, peran, dan proyek baru |
| Direksi dan owner | Pemegang peran `direksi` dan `owner` | Tetap, hanya melihat data operasional tanpa *log* (A7.2) |
| Pembeli | Pemegang peran `customer` | Tetap |

Lambang: **B** baca, **T** buat, ubah, dan hapus, **P** pulihkan, **–** tidak boleh.

### Matriks

| Modul dan aksi | Tim teknis | CS | Pengawas | Direksi dan owner | Pembeli |
|---|---|---|---|---|---|
| Progres dan foto dokumentasi | B, T¹ ² | B¹ | B | B | B (unit miliknya) |
| Pembayaran dan kepemilikan unit | B¹ | B, T¹ ² | B | B | B (miliknya) |
| Klaster, unit, jadwal pembangunan, ubah data proyek | B¹ | B, T¹ | B | B | B (unit miliknya) |
| Serah terima dan retensi | B¹; T¹ foto sesudah perbaikan | B, T¹ | B | B | B (miliknya) |
| Proyek baru | – | – | T | – | – |
| Data terhapus: pulihkan | – | – | P | – | – |
| Akun pembeli | – | T | T | – | – |
| Akun staf dan peran | – | – | T³ | – | – |
| *Log* aktivitas: baca | – | – | B | – | – |
| *Log* aktivitas: ubah atau hapus | – | – | – | – | – |

¹ Hanya pada data perusahaan tempat staf tersebut bekerja; staf dapat memegang proyek mana pun di perusahaannya (A7.8). Penugasan staf per proyek dikeluarkan dari lingkup (8 November 2026).
² Penghapusan progres, foto, dan pembayaran bersifat sementara dan berlaku pula atas data yang dibuat staf lain maupun data lama (A7.11, A7.12).
³ Pengawas tidak boleh merangkap peran operasional.

### Aturan yang menyertai

1. Setiap aksi buat, ubah, hapus, dan pulihkan dicatat di *log* aktivitas beserta pelaku, waktu, nilai lama, dan nilai baru. Aksi yang ditolak juga dicatat.
2. Pembaruan progres tetap dilakukan dengan mengubah catatan progres (A2.4); nilai sebelumnya tersimpan di *log* sebagai riwayat progres.
3. Data terhapus disimpan 30 hari (A7.10), dan nilainya dapat diubah pengawas. Hanya pengawas yang memulihkan (A7.9).
4. Lima akun `admin` bersama dinonaktifkan, bukan dihapus, setelah 12 akun perorangan dibuat.
