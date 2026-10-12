# Draf Matriks Hak Akses

Draf 12 Oktober 2026 untuk validasi pada kunjungan 1 (butir E3), lalu menjadi bahan Bab 4.4. Bagian A diturunkan dari kode (salinan `D:\PodoRukun\Podorukuntrack\backend`, berkas terakhir diubah 5 Oktober 2026). Bagian B adalah **hipotesis peneliti** untuk mengarahkan pertanyaan, **tidak dibawa sebagai bahan validasi** pada kunjungan 1; matriks usulan yang sebenarnya disusun setelah kunjungan dan ditinjau pengawas secara daring (lembar konfirmasi F4).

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

Keterangan pemakaian (basis data 12 Oktober 2026): 5 akun `admin` dipakai bersama oleh staf teknis, keuangan, dan pemasaran [konfirmasi A1-A2]; 9 akun `direksi`, 3 `owner`, 1 `super_admin`; peran `customer_service` tersedia tetapi tidak dipakai. Komposisi akun sama dengan salinan 29 Agustus 2026.

**Masalah yang tampak dari matriks:** satu kolom `admin` memegang hak tulis atas seluruh modul operasional. Membuat akun `admin` per orang tidak mengubah kolom ini, sehingga staf teknis tetap dapat menghapus pembayaran dan staf keuangan tetap dapat mengubah progres.

## B. Usulan matriks (to-be)

### Peran usulan

| Kode | Peran | Dipegang oleh | Status |
|---|---|---|---|
| TT | Tim teknis | staf lapangan/teknik | [konfirmasi A2] |
| KEU | Keuangan | staf keuangan | [konfirmasi A2] |
| PMS | Pemasaran | staf pemasaran/penjualan | [konfirmasi A2] |
| PRK | Pemeriksa | pengawas perusahaan utama | [konfirmasi B2] |
| DIR | Direksi/owner | peran `direksi` dan `owner` yang ada | tetap, hanya baca |
| ADM | Admin sistem | peran `super_admin` yang ada | tetap; mengelola akun, peran, dan penugasan |
| PB | Pembeli | peran `customer` yang ada | tetap |

Aksi pada kolom diberi kode: **A** ajukan, **S** setujui atau kembalikan, **P** pulihkan.

### Matriks

| Modul dan aksi | TT | KEU | PMS | PRK | DIR | ADM | PB | Fitur |
|---|---|---|---|---|---|---|---|---|
| Progres: ajukan baru atau revisi | A¹ | – | – | – | – | – | – | F3 |
| Progres: setujui atau kembalikan (terbit saat disetujui) | – | – | – | S² | – | – | – | F3 |
| Progres: baca | B¹ | – | B¹ | B | B | B | B (terbit, unit miliknya) | F3 |
| Foto dokumentasi: unggah sebagai bagian ajuan progres | A¹ | – | – | – | – | – | – | F3 |
| Pembayaran: catat dan ubah | – | T¹ | – | – | – | – | – | F1, F5 |
| Pembayaran, progres, foto: hapus (hapus sementara) | A¹ | A¹ | – | S | – | – | – | F4 [konfirmasi C2] |
| Data terhapus: pulihkan | – | – | – | P | – | P | – | F4 [konfirmasi C3] |
| Kepemilikan unit, serah terima, retensi | – | – | T¹ | – | B | – | B (miliknya) | F1 |
| Akun pembeli | – | – | T | – | – | T | – | F1 |
| Proyek, klaster, unit, jadwal pembangunan | T¹ | – | – | – | B | T | – | F1 [konfirmasi A2] |
| Akun staf, peran, penugasan proyek | – | – | – | – | – | T³ | – | F1, F2 |
| Catatan audit: baca | – | – | – | B | B | B | – | F5 [konfirmasi C4] |
| Catatan audit: ubah atau hapus | – | – | – | – | – | – | – | F5 |

¹ Hanya untuk proyek yang ditugaskan kepada staf tersebut (F2).
² Ditolak bila pemeriksa adalah pengaju ajuan yang sama (pemisahan tugas dinamis, 2.3). Seseorang boleh memegang TT dan PRK sekaligus, tetapi tidak dapat menyetujui ajuannya sendiri.
³ ADM tidak boleh merangkap peran operasional (pemisahan tugas statis, 2.3), agar pengelola akun tidak dapat memberi dirinya hak mengubah data.

### Aturan yang menyertai

1. Setiap aksi tulis, hapus, setujui, kembalikan, dan pulihkan dicatat di jejak audit beserta pelaku, waktu, nilai lama, dan nilai baru (F5).
2. Progres yang sudah terbit tidak diubah langsung; perubahan diajukan sebagai revisi dan melewati pemeriksaan lagi. Notifikasi dikirim hanya saat ajuan disetujui.
3. Lima akun `admin` bersama dinonaktifkan setelah akun per staf dibuat (keputusan data lama, Kerangka 4.5).

## C. Pertanyaan untuk kunjungan 1 (sudah dipindah ke lembar konfirmasi E3-E6)

1. Apakah pembagian peran TT, KEU, PMS, dan PRK sesuai bidang yang ada? Adakah bidang lain?
2. Siapa yang mengelola data proyek, klaster, unit, dan jadwal pembangunan?
3. Apakah pemeriksa memeriksa seluruh proyek di ketiga perusahaan, atau perlu pemeriksa per perusahaan?
4. Apakah penghapusan oleh staf perlu disetujui pemeriksa, dan siapa yang boleh memulihkan?
5. Siapa yang memegang akun admin sistem (`super_admin`) saat ini?
