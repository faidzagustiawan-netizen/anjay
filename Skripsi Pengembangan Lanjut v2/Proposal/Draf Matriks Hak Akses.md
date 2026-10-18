# Draf Matriks Hak Akses

Draf 12 Oktober 2026 untuk validasi pada kunjungan 1 (butir A5.2), lalu menjadi bahan Bab 4.4. Bagian A diturunkan dari kode (salinan `D:\PodoRukun\Podorukuntrack\backend`, berkas terakhir diubah 5 Oktober 2026). Bagian B adalah **hipotesis peneliti** untuk mengarahkan pertanyaan, **tidak dibawa sebagai bahan validasi** pada kunjungan 1; matriks usulan yang sebenarnya disusun setelah kunjungan dan ditinjau pengawas secara daring (lembar konfirmasi A6.1).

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

Keterangan pemakaian (basis data 12 Oktober 2026): 5 akun `admin` dipakai bersama oleh staf teknis, keuangan, dan pemasaran [konfirmasi A1.1–A1.2]; 9 akun `direksi`, 3 `owner`, 1 `super_admin`; peran `customer_service` tersedia tetapi tidak dipakai. Komposisi akun sama dengan salinan 29 Agustus 2026.

**Masalah yang tampak dari matriks:** satu kolom `admin` memegang hak tulis atas seluruh modul operasional. Membuat akun `admin` per orang tidak mengubah kolom ini, sehingga staf teknis tetap dapat menghapus pembayaran dan staf keuangan tetap dapat mengubah progres.

## B. Usulan matriks (to-be)

### Peran usulan

| Peran | Dipegang oleh | Status |
|---|---|---|
| Tim teknis | staf lapangan/teknik | [konfirmasi A1.2] |
| Keuangan | staf keuangan | [konfirmasi A1.2] |
| Pemasaran | staf pemasaran/penjualan | [konfirmasi A1.2] |
| Pemeriksa | pengawas perusahaan utama | [konfirmasi A2.2] |
| Direksi/owner | peran `direksi` dan `owner` yang ada | tetap, hanya baca |
| Admin sistem | peran `super_admin` yang ada | tetap; mengelola akun, peran, dan penugasan |
| Pembeli | peran `customer` yang ada | tetap |

Selain **B** dan **T**, isi sel memakai lambang aksi: **A** ajukan, **S** setujui atau kembalikan, **P** pulihkan.

### Matriks

| Modul dan aksi | Tim teknis | Keuangan | Pemasaran | Pemeriksa | Direksi/owner | Admin sistem | Pembeli | Fitur |
|---|---|---|---|---|---|---|---|---|
| Progres: ajukan baru atau revisi | A¹ | – | – | – | – | – | – | Alur verifikasi progres |
| Progres: setujui atau kembalikan (terbit saat disetujui) | – | – | – | S² | – | – | – | Alur verifikasi progres |
| Progres: baca | B¹ | – | B¹ | B | B | B | B (terbit, unit miliknya) | Alur verifikasi progres |
| Foto dokumentasi: unggah sebagai bagian ajuan progres | A¹ | – | – | – | – | – | – | Alur verifikasi progres |
| Pembayaran: catat dan ubah | – | T¹ | – | – | – | – | – | Akun per staf dan matriks hak akses; jejak audit |
| Pembayaran, progres, foto: hapus (hapus sementara) | A¹ | A¹ | – | S | – | – | – | Penghapusan yang dapat dipulihkan [konfirmasi A3.2] |
| Data terhapus: pulihkan | – | – | – | P | – | P | – | Penghapusan yang dapat dipulihkan [konfirmasi A3.3] |
| Kepemilikan unit, serah terima, retensi | – | – | T¹ | – | B | – | B (miliknya) | Akun per staf dan matriks hak akses |
| Akun pembeli | – | – | T | – | – | T | – | Akun per staf dan matriks hak akses |
| Proyek, klaster, unit, jadwal pembangunan | T¹ | – | – | – | B | T | – | Akun per staf dan matriks hak akses [konfirmasi A1.2] |
| Akun staf, peran, penugasan proyek | – | – | – | – | – | T³ | – | Akun per staf dan matriks hak akses; penugasan staf per proyek |
| Catatan audit: baca | – | – | – | B | B | B | – | Jejak audit [konfirmasi A3.4] |
| Catatan audit: ubah atau hapus | – | – | – | – | – | – | – | Jejak audit |

¹ Hanya untuk proyek yang ditugaskan kepada staf tersebut (penugasan staf per proyek).
² Ditolak bila pemeriksa adalah pengaju ajuan yang sama (pemisahan tugas dinamis, 2.3). Seseorang boleh memegang peran tim teknis dan pemeriksa sekaligus, tetapi tidak dapat menyetujui ajuannya sendiri.
³ Admin sistem tidak boleh merangkap peran operasional (pemisahan tugas statis, 2.3), agar pengelola akun tidak dapat memberi dirinya hak mengubah data.

### Aturan yang menyertai

1. Setiap aksi tulis, hapus, setujui, kembalikan, dan pulihkan dicatat di jejak audit beserta pelaku, waktu, nilai lama, dan nilai baru (jejak audit).
2. Progres yang sudah terbit tidak diubah langsung; perubahan diajukan sebagai revisi dan melewati pemeriksaan lagi. Notifikasi dikirim hanya saat ajuan disetujui.
3. Lima akun `admin` bersama dinonaktifkan setelah akun per staf dibuat (keputusan data lama, Kerangka 4.5).

## C. Pertanyaan untuk kunjungan 1 (sudah dipindah ke lembar konfirmasi A5.3–A5.7)

1. Apakah pembagian peran tim teknis, keuangan, pemasaran, dan pemeriksa sesuai bidang yang ada? Adakah bidang lain?
2. Siapa yang mengelola data proyek, klaster, unit, dan jadwal pembangunan?
3. Apakah pemeriksa memeriksa seluruh proyek di ketiga perusahaan, atau perlu pemeriksa per perusahaan?
4. Apakah penghapusan oleh staf perlu disetujui pemeriksa, dan siapa yang boleh memulihkan?
5. Siapa yang memegang akun admin sistem (`super_admin`) saat ini?
