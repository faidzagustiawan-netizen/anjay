# Draf Matriks Hak Akses

Draf 2, 30 Oktober 2026. Bagian A diturunkan dari kode (salinan `D:\PodoRukun\Podorukuntrack\backend`, berkas terakhir diubah 5 Oktober 2026) dan dikonfirmasi pengawas pada kunjungan 1 (A5.2: sesuai). Bagian B disusun ulang dari jawaban kunjungan 1 (Hasil Wawancara Kunjungan 1.md) dan menjadi Tabel 4.4–4.5 pada Bab 4. Sel bertanda [konfirmasi] ditanyakan pada tinjauan daring atau kunjungan 2.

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
| Catatan audit | B | B | B | B | – | `audit.routes.js:50, 72` |
| Perusahaan, banner | T | B | B | B | – | `company.routes.js`, `banners.routes.js` |

Cakupan data: `admin` dan `direksi` dibatasi per perusahaan; `super_admin` dan `owner` lintas perusahaan (`scopes.js`). Tidak ada pembatasan per proyek dan tidak ada pembatasan per bidang.

Keterangan pemakaian (basis data 12 Oktober 2026): 5 akun `admin`, 9 `direksi`, 3 `owner`, 1 `super_admin`. Menurut pengawas, setiap perusahaan memakai satu akun `admin` secara bersamaan oleh 1 CS dan 3 tim teknis (A1.1, A4.1). Aplikasi menerima lima peran (`user.routes.js`); `customer_service` hanya tersisa pada tipe enum basis data dan tidak dipakai.

**Masalah yang tampak dari matriks:** satu kolom `admin` memegang hak tulis atas seluruh modul operasional. Membuat akun `admin` per orang tidak mengubah kolom ini, sehingga tim teknis tetap dapat menghapus pembayaran dan CS tetap dapat mengubah progres.

## B. Usulan matriks (to-be)

Dasar dari kunjungan 1: sistem hanya dipakai tim teknis dan CS (A5.3); progres dan foto diisi tim teknis, pembayaran dan data penjualan diisi CS (A1.2); proyek, klaster, unit, dan jadwal dikelola tim teknis dan CS (A5.4); tidak ada pemeriksa progres (A2.2, A5.5); staf hanya boleh menghapus data yang diinputnya sendiri (A3.2, A5.6); catatan audit hanya dibaca atasan yang mewakili ketiga perusahaan (A3.4); akun pengelola sistem dipegang kepala (A5.7).

### Peran usulan

| Peran | Dipegang oleh | Asal |
|---|---|---|
| Tim teknis | Staf lapangan, 3 orang per perusahaan | Baru, menggantikan `admin` (A1.1, A1.2) |
| CS | Staf layanan pelanggan, 1 orang per perusahaan | Baru, menggantikan `admin` (A1.1, A1.2) |
| Pengawas | Atasan yang mewakili ketiga perusahaan | Peran `owner` yang ada, ditambah hak baca audit dan pemulihan (A3.4) [konfirmasi pemulih] |
| Direksi | Pemegang peran `direksi` | Tetap, hanya baca data operasional; tidak membaca audit (A3.4) |
| Admin sistem | Kepala, pemegang `super_admin` | Tetap; mengelola akun, peran, dan penugasan (A5.7) |
| Pembeli | Pemegang peran `customer` | Tetap |

Lambang: **B** baca, **T** buat dan ubah, **H** hapus (hapus sementara), **P** pulihkan, **–** tidak boleh.

### Matriks

| Modul dan aksi | Tim teknis | CS | Pengawas | Direksi | Admin sistem | Pembeli |
|---|---|---|---|---|---|---|
| Progres dan foto dokumentasi | B, T¹ | B¹ | B | B | – | B (unit miliknya) |
| Pembayaran | B¹ | B, T¹ | B | B | – | B (miliknya) |
| Kepemilikan unit, serah terima, retensi | B¹ | B, T¹ | B | B | – | B (miliknya) |
| Unit dan jadwal pembangunan | B, T¹ | B, T¹ | B | B | – | B (unit miliknya) |
| Proyek dan klaster: ubah | T¹ | T¹ | B | B | T | – |
| Proyek baru | – | – | – | – | T⁴ | – |
| Progres, foto, pembayaran: hapus | H¹ ² | H¹ ² | – | – | – | – |
| Data terhapus: pulihkan | – | – | P [konfirmasi] | – | – | – |
| Akun pembeli | – | T | – | – | T | – |
| Akun staf, peran, penugasan proyek | – | – | – | – | T³ | – |
| Catatan audit: baca | – | – | B | – | – | – |
| Catatan audit: ubah atau hapus | – | – | – | – | – | – |

¹ Hanya pada proyek yang ditugaskan kepada staf tersebut.
² Hanya data yang dibuat staf itu sendiri. Data lama dibuat melalui akun `admin` bersama sehingga tidak memiliki pemilik perorangan; perlakuannya [konfirmasi kunjungan 2].
³ Admin sistem tidak boleh merangkap peran operasional (pemisahan tugas statis, subbab 2.2.3).
⁴ Proyek baru dibuat admin sistem karena penugasan staf melekat pada proyek; pengisian datanya dilanjutkan staf yang ditugaskan [konfirmasi].

### Aturan yang menyertai

1. Setiap aksi buat, ubah, hapus, dan pulihkan dicatat di jejak audit beserta pelaku, waktu, nilai lama, dan nilai baru. Aksi yang ditolak juga dicatat.
2. Pembaruan progres tetap dilakukan dengan mengubah catatan progres (A2.4); nilai sebelumnya tersimpan di jejak audit sebagai riwayat progres.
3. Lima akun `admin` bersama dinonaktifkan, bukan dihapus, setelah akun per staf dibuat, agar catatan lama tetap menunjuk akun tersebut.

## C. Pertanyaan tersisa (tinjauan daring atau kunjungan 2)

1. Apakah pengawas yang memulihkan data terhapus, atau staf pembuat data juga boleh memulihkan datanya sendiri?
2. Berapa masa simpan data terhapus? Usulan awal 90 hari (A3.3: "semakin lama semakin baik").
3. Siapa yang boleh menghapus data lama yang dibuat melalui akun `admin` bersama?
4. Apakah proyek baru dibuat admin sistem, atau tim teknis dan CS perlu dapat membuat proyek sendiri?
5. Apakah serah terima dan retensi diisi CS atau tim teknis?
