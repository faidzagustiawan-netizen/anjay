# Temuan Basis Data

Naskah memakai salinan **12 Oktober 2026** (bagian 6). Bagian 1-5 adalah analisis awal 12 Oktober 2026 atas salinan `database-backups_podorukuntrack_backup_20260829_045224.sql` (arsip v1, tidak di-commit). Hanya angka agregat; tidak ada data pribadi. Skrip: `Alat/analisis_basis_data.py`, `Alat/analisis_basis_data_lanjut.py`, dan `Alat/analisis_pasangan_pembayaran.py` (argumen: path berkas SQL). Bahan Bab 4.2 dan Lampiran B.

Keterangan kekuatan bukti: **Fakta** = langsung terbaca dari data atau kode; **Indikasi** = pola yang mengarah pada kesalahan tetapi belum membuktikannya; **Perlu konfirmasi** = pola yang bisa punya penjelasan sah. Indikasi dan perlu konfirmasi tidak boleh ditulis sebagai kesalahan di naskah sebelum dikonfirmasi perusahaan.

Direvisi 12 Oktober 2026 setelah telaah: label diperketat, pemasangan pembayaran terhapus dengan penggantinya dihitung ulang, dan bagian 5 memisahkan temuan kondisi awal dari hasil pengujian.

## 1. Peran dan akun (M1)

| Temuan | Angka | Kekuatan |
|---|---|---|
| Peran yang tersedia di sistem (enum `user_role`) | super_admin, admin, customer_service, customer, direksi, owner | Fakta |
| Peran operasional untuk staf | hanya `admin`; tidak ada peran teknis, keuangan, atau pemasaran; `customer_service` 0 akun | Fakta |
| Akun admin | 5 (satu perusahaan 2 akun, tiga perusahaan masing-masing 1) | Fakta |
| Pengisi progres | 382 progres oleh 4 akun admin; satu akun mengisi 188 (49%) | Fakta |
| Pelaku pada `audit_logs` | 562 dari 572 catatan (98%) oleh peran admin; satu akun admin tercatat 310 kali (54%) | Fakta |
| Tabel penugasan staf ke proyek | tidak ada (`property_assignments` adalah kepemilikan unit oleh pembeli) | Fakta |

Makna: sistem sudah mendukung banyak akun, tetapi semua staf berperan `admin` dengan hak yang sama di seluruh modul. Membuat akun per orang tidak membatasi staf teknis mengubah pembayaran atau sebaliknya, dan tidak membatasi akses per proyek. Catatan audit yang ada pun hanya menunjuk akun, bukan orang. **Verifikasi ke kode**: hak peran `admin` per modul (`scopes.js`).

## 2. Progres dan foto (M2, M3)

| Temuan | Angka | Kekuatan |
|---|---|---|
| Progres yang diubah setelah dibuat (`updated_at` > `created_at` + 1 menit) | 198 dari 382 (52%); selang dari pembuatan ke **perubahan terakhir**: median 309 jam (±13 hari), maksimum 916 jam | Fakta bahwa baris berubah. **Bukan bukti informasi awal keliru**: bisa pembaruan rutin. Kolom yang berubah, waktu perubahan pertama, alasan, dan pelakunya tidak dapat diketahui karena progres tidak diaudit. Ketidaktahuan inilah temuannya |
| Progres dengan `tanggal_update` lebih dari 1 hari setelah tanggal input | 53 | Perlu konfirmasi (tanggal belum terjadi saat diinput) |
| Progres dengan `tanggal_update` lebih dari 7 hari sebelum tanggal input | 121 | Perlu konfirmasi (input terlambat) |
| Penulisan nama tahap | 19 variasi untuk ±4 tahap ("Tahap 1", "TAHAP 1", "Tahap 1 ", "tahap ke 1", "Revisi finishing ...") | Fakta (isian bebas tanpa validasi) |
| Berkas foto identik (nama dan ukuran sama) dipakai di lebih dari satu unit | 134 berkas, 493 foto; 55 berkas terkait catatan progres; **9 berkas melintasi proyek berbeda** | Perlu konfirmasi; isi foto belum dilihat. Bisa gambar contoh atau dokumentasi bersama yang sah (68 kelompok diunggah dalam jam yang sama). Jangan disebut "foto unit lain" sebelum diverifikasi |
| Foto identik diunggah ulang pada unit yang sama | 113 | Perlu konfirmasi |
| Catatan audit untuk progres dan dokumentasi | 0 (entitas teraudit hanya payment, assignment, user) | Fakta |

Dibatalkan setelah dicek: penurunan persentase antarcatatan (71 kasus) **bukan kesalahan**, karena seluruhnya terjadi saat berganti tahap (persentase dihitung per tahap). Selisih `units.progress_percentage` dengan catatan progres juga tidak dipakai karena rumus sinkronisasinya belum diketahui.

## 3. Pembayaran (M3)

| Temuan | Angka | Kekuatan |
|---|---|---|
| Penghapusan pembayaran (permanen) | 43 | Fakta |
| Dihapus ≤1 hari setelah dibuat | 30 dari 43 (70%) | Fakta waktu; **indikasi** koreksi |
| Pemasangan dengan pengganti (dihitung ulang): penghapusan yang pembuatannya tercatat di audit | 32 dari 43 (11 dibuat sebelum audit berjalan) | Fakta |
| Dari 32 itu, ada pembayaran baru untuk kepemilikan yang sama ≤24 jam setelah penghapusan | 13: nominal sama 3, nominal berbeda 10; 19 tanpa pengganti | **Indikasi** koreksi nominal; kedekatan waktu belum membuktikan pembayaran baru adalah pengganti. Perlu konfirmasi A3.5 |
| Nominal pembayaran yang dihapus tercatat di audit | 0 dari 43 | Fakta: nilai yang dihapus tidak dapat diketahui atau dipulihkan |
| Perubahan pembayaran yang tercatat | 141, hanya memuat `jumlah_bayar_baru`, **tanpa nilai lama** | Fakta |
| Pembayaran kembar (kepemilikan, nominal, dan tanggal sama) | 7 | Perlu konfirmasi (dobel input atau cicilan sah) |
| Konsistensi `total_dibayar` dengan riwayat pembayaran | 285 dari 285 sesuai (dijaga trigger) | Fakta; hanya membuktikan konsistensi perhitungan total pembayaran, bukan seluruh fungsi berjalan baik |

## 4a. Pemeriksaan kode (12 Oktober 2026)

Salinan kode di `D:\PodoRukun\Podorukuntrack\backend` (tanpa git; berkas terakhir diubah 5 Oktober 2026). Semua temuan **Fakta** untuk salinan ini; pastikan salinan ini sama dengan yang berjalan di produksi.

| Temuan | Letak |
|---|---|
| Pembatasan data untuk `admin` dan `direksi` hanya per perusahaan (`company_id`); tidak ada pembatasan per proyek | `src/shared/utils/scopes.js` (`getTenantScope`, cabang ADMIN & DIREKSI) |
| Seluruh aksi tulis memakai satu peran `admin`: progres, dokumentasi, unit, proyek, klaster, kepemilikan dan pembayaran, pengguna | `authorize('admin')` di `progress.routes.js:10`, `documentation.routes.js:82-245`, `unit.routes.js:68`, `project.routes.js:100-259`, `cluster.routes.js:103-255`, `assignment.routes.js:188-414`; pengguna `user.routes.js:167-334` (`super_admin`, `admin`) |
| Audit hanya dipanggil di controller kepemilikan, autentikasi, klaster, perusahaan, proyek, unit, dan pengguna; **tidak di progres dan dokumentasi** | pemanggil `recordAudit` (`src/shared/utils/audit.js`) |
| Audit bersifat upaya-terbaik: kegagalan pencatatan ditelan agar operasi tetap jalan | komentar kepala `audit.js` |
| Perubahan pembayaran hanya mencatat nilai baru; penghapusan hanya mencatat `assignment_id` | `assignment.controller.js:120-147` |
| Penghapusan fisik (`DELETE FROM`) untuk progres, dokumentasi, pembayaran, dan kepemilikan; komentar pengembang sendiri menyebut "tidak ada soft delete maupun audit log untuk memulihkannya" | `progress.repository.js:267`, `documentation.repository.js:185`, `assignment.repository.js:262-268, 351, 635, 694` |
| Notifikasi dikirim saat progres dibuat **dan** saat tahap atau persentasenya diubah | `progress.service.js:45, 58-81` |

Jadi sistem belum dapat membatasi tindakan berdasarkan bidang dan proyek, belum mewajibkan dan merekam pemeriksaan sebelum publikasi, dan belum menelusuri perubahan progres dan foto. Akun per orang tetap berguna untuk identifikasi, tetapi dengan peran yang ada tidak membatasi hak ubah dan hapus antarbidang. Mengapa perusahaan berbagi akun tidak dapat disimpulkan dari kode; ditanyakan pada butir A1.4.

## 4. Implikasi untuk naskah

1. **Rumusan urgensi yang dipertahankan:** sistem telah mendukung kegiatan operasional, tetapi mekanisme pengendaliannya belum memadai untuk membatasi tindakan berdasarkan tanggung jawab, mewajibkan pemeriksaan sebelum publikasi, dan menelusuri perubahan data. Pengembangan diarahkan untuk menegakkan dan merekam kontrol tersebut melalui sistem. Urgensi tidak bergantung pada bukti kerugian; indikasi koreksi pembayaran dan perubahan progres pascaterbit hanya dipakai sebagai konteks operasional, dengan kata "indikasi".
2. **Penyebab M1 (aspek 4-5):** keterbatasan sistem terverifikasi dari kode (satu peran operasional, tanpa penugasan per proyek). Alasan perusahaan berbagi akun harus dari wawancara (A4), bukan disimpulkan.
3. **M3:** audit yang ada tidak menyimpan nilai lama maupun nominal yang dihapus, dan tidak mencakup progres serta foto (fakta).
4. **M2:** tulis "sistem belum mewajibkan dan merekam pemeriksaan sebelum publikasi", bukan "100% progres tidak diperiksa", sampai butir A2.1 memastikan tidak ada pemeriksaan di luar sistem.
5. **Klaim hukum:** peraturan dipakai sebagai konteks kewajiban (informasi kemajuan pembangunan, perekaman pemrosesan data pribadi) dengan pasal yang tepat, bukan sebagai dasar bahwa fitur tertentu diwajibkan.
6. Pertanyaan tambahan untuk kunjungan 1: apa yang biasanya diubah pada progres yang sudah terbit; arti tanggal progres yang lebih maju dari tanggal input; apakah satu foto memang dipakai untuk beberapa unit; penyebab pembayaran dihapus lalu diinput ulang.

## 5. Pemisahan kondisi awal dan hasil pengujian

Data historis di atas hanya menggambarkan **kondisi awal**. Data itu tidak dibandingkan langsung dengan hasil sistem baru (misalnya "0 dari 43 penghapusan lama dapat dipulihkan" tidak sebanding dengan "penghapusan baru dapat dipulihkan"). Perbandingan sebelum-sesudah hanya memakai **skenario uji yang sama** yang dijalankan pada salinan sistem lama dan sistem baru (Bab 3.9); hasil keduanya diisi setelah pengujian, tidak diasumsikan.

Batas klaim hasil:
- Verifikasi progres berlaku untuk progres yang diajukan setelah fitur aktif. Progres lama yang dimigrasi berstatus terbit **tanpa riwayat pemeriksaan**, bukan "disetujui".
- Pemulihan berlaku untuk penghapusan yang terjadi setelah fitur aktif dan masih dalam masa simpan. Data yang dulu dihapus fisik tidak kembali.
- Alur verifikasi menjamin adanya langkah pemeriksaan, bukan bahwa pemeriksa menemukan setiap kesalahan isi.
- Migrasi dinyatakan aman bila jumlah baris, relasi antartabel, dan total pembayaran per kepemilikan sama sebelum dan sesudah, serta fungsi lama lulus uji regresi.

## 6. Salinan 12 Oktober 2026 (dipakai naskah)

Salinan `database-backups_podorukuntrack_backup_20261012_032452.sql` (folder `Analisis/`, tidak di-commit). Skrip yang sama; hanya angka agregat. Catatan audit pada salinan ini mencakup 4 Agustus sampai 12 Oktober 2026.

| Temuan | 29 Agustus | 12 Oktober | Jenis |
|---|---|---|---|
| Progres / foto / pembayaran | 382 / 1.712 / 1.332 | 410 / 2.324 / 1.488 | Fakta |
| Akun pengisi progres | 4 akun admin (satu akun 188) | 4 akun admin (satu akun 214, 52%) | Fakta |
| Akun staf | 5 admin, 9 direksi, 3 owner, 1 super_admin | sama | Fakta |
| Catatan audit atas nama peran admin | 562 dari 572 (98%) | 988 dari 1.001 (99%) | Fakta |
| Progres pernah diubah setelah dibuat (lebih dari 1 menit) | 198 dari 382 (52%) | 236 dari 410 (58%); median selang ke perubahan terakhir 472 jam | Fakta; alasan belum diketahui |
| Catatan audit untuk progres dan dokumentasi | 0 | 0 | Fakta |
| Perubahan pembayaran tanpa nilai lama | 141 | 261 | Fakta |
| Penghapusan pembayaran permanen, tanpa nominal | 43 | 74 | Fakta |
| Penghapusan yang pembuatannya tercatat di audit | 32 | 37 | Fakta |
| Dari itu, dihapus kurang dari sehari setelah dibuat | 30 | 31 | Indikasi koreksi |
| Diikuti pembayaran baru untuk kepemilikan sama dalam 24 jam (nominal sama / beda) | 13 (3 / 10) | 18 (4 / 14) | Indikasi koreksi nominal |
| Variasi penulisan nama tahap | 19 | 19 | Fakta |
| Berkas foto identik lintas proyek terkait progres | 9 | 10 | Perlu konfirmasi |
| Pembayaran kembar | 7 | 8 | Perlu konfirmasi |

Semua pola pada salinan 29 Agustus masih berlanjut pada 12 Oktober dengan jumlah lebih besar; progres dan foto tetap tidak diaudit. Catatan koreksi: Lampiran B versi sebelumnya menulis "30 dari 43"; yang tepat "30 dari 32 penghapusan yang pembuatannya tercatat".

