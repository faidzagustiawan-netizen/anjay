# Bahan Demo dan Evaluasi Inkremen 1

**Penelitian:** Pengembangan lanjut PodoRukun Track (skripsi, Universitas Brawijaya)
**Peneliti:** Muhammad Faidz Agustiawan (235150400111013)
**Narasumber / jabatan:** ........................ **Tanggal:** ........................
**Tempat:** ........................ **Mulai–selesai:** ........................

Lembar ini dipakai pada tahap penyerahan dan evaluasi inkremen 1. Peneliti memperagakan hasil pengembangan di lingkungan uji, lalu pengawas menilai apakah hasilnya sesuai dengan kebutuhan perusahaan. Lingkungan uji memakai salinan data 12 Oktober 2026 yang nama, surel, dan nomor teleponnya sudah disamarkan. Sistem yang sedang dipakai perusahaan tidak diubah.

Hasil evaluasi ini dicatat sebagai bahan rencana inkremen 2. Inkremen 2 (catatan riwayat perubahan dan pemulihan data terhapus) baru dimulai sesudah evaluasi ini, diawali dengan wawancara kebutuhan tersendiri.

## 1. Apa yang berubah pada inkremen 1

| Sebelum | Sesudah inkremen 1 |
|---|---|
| Satu akun admin dipakai bersama oleh tim teknis dan CS di setiap perusahaan | Setiap staf memakai akun sendiri dengan peran tim teknis atau CS |
| Semua staf boleh mengubah dan menghapus semua data operasional | Tim teknis mengubah progres dan foto; CS mengubah pembayaran, kepemilikan unit, data proyek, serah terima, retensi, dan akun pembeli; data bidang lain hanya dapat dilihat |
| Pembagian hak hanya dapat diubah oleh pemrogram | Pengawas mengatur hak setiap peran melalui menu Hak Akses |
| Akun staf dapat dihapus | Akun staf dinonaktifkan, bukan dihapus |
| Direksi, owner, dan admin dapat membaca catatan riwayat | Catatan riwayat hanya dibaca pengawas |

Pembatasan per perusahaan yang sudah ada tetap berlaku: staf Perusahaan A tidak melihat data Perusahaan B dan C.

## 2. Hak setiap peran yang diperagakan

Lambang: **L** lihat, **K** kelola (tambah, ubah, hapus), **–** tidak boleh.

| Fitur | Tim teknis | CS | Pengawas | Direksi dan owner |
|---|---|---|---|---|
| Progres dan foto dokumentasi | L, K | L | L | L |
| Pembayaran dan kepemilikan unit | L | L, K | L | L |
| Klaster, unit, jadwal pembangunan, ubah data proyek | L | L, K | L | L |
| Serah terima dan retensi | L | L, K | L | L |
| Keluhan retensi: foto sesudah perbaikan | K | K | L | L |
| Akun pembeli | – | K | K | – |
| Proyek baru dan hapus proyek | – | – | K | – |
| Akun staf, peran, dan menu Hak Akses | – | – | K | – |
| Catatan riwayat perubahan | – | – | L | – |

Isi tabel ini sama dengan pengaturan awal di menu Hak Akses. Pengawas dapat mengubah hak tim teknis dan CS melalui menu tersebut.

## 3. Skenario demo

Kolom **Hasil** diisi saat demo: S (sesuai) atau TS (tidak sesuai). Kolom **Catatan** diisi tanggapan pengawas.

| Kode | Pelaku | Langkah | Yang diharapkan | Hasil | Catatan |
|---|---|---|---|---|---|
| D1 | Pengawas | Membuka menu Pengguna, lalu membuat akun baru berperan Tim Teknis untuk Perusahaan A | Akun tersimpan dan tampil di daftar dengan peran Tim Teknis | | |
| D2 | Pengawas | Membuat akun baru berperan CS untuk Perusahaan A | Akun tersimpan dengan peran CS | | |
| D3 | Pengawas | Membuat akun Tim Teknis tanpa memilih perusahaan | Ditolak: akun tim teknis dan CS wajib terikat ke satu perusahaan | | |
| D4 | Tim teknis | Masuk, lalu melihat menu | Menu hanya Dashboard dan Proyek | | |
| D5 | Tim teknis | Membuka satu unit, tab Progress & Docs | Bagian progres pembangunan memiliki tombol ubah dan hapus; bagian pembayaran hanya dapat dilihat | | |
| D6 | Tim teknis | Membuka tab Penugasan, Timelines, dan Serah Terima | Data tampil tanpa tombol tambah, ubah, atau hapus | | |
| D7 | CS | Masuk, lalu melihat menu | Menu Dashboard, Proyek, dan Pengguna (akun pembeli) | | |
| D8 | CS | Membuka unit yang sama, tab Progress & Docs | Bagian pembayaran memiliki tombol Catat Transaksi, ubah, dan hapus; bagian progres hanya dapat dilihat | | |
| D9 | Pengawas | Membuka menu Hak Akses, mencentang Tulis pada "Progres dan foto dokumentasi" untuk CS, lalu menyimpan | Perubahan tersimpan | | |
| D10 | CS | Memuat ulang halaman unit | Bagian progres kini memiliki tombol ubah dan hapus untuk CS | | |
| D11 | Pengawas | Mengembalikan centang D9, lalu menyimpan | CS kembali hanya dapat melihat progres | | |
| D12 | Pengawas | Melihat bagian "Hanya untuk pengawas" di menu Hak Akses | Membaca catatan riwayat, memulihkan data, mengelola akun staf, dan membuat proyek tidak dapat diberikan kepada tim teknis atau CS | | |
| D13 | Pengawas | Mengubah peran akun tim teknis dari D1 menjadi Super Admin | Ditolak: pengawas tidak boleh merangkap peran operasional pada akun yang sama | | |
| D14 | Pengawas | Menonaktifkan akun tim teknis dari D1 | Status akun menjadi Nonaktif; tombol hapus tidak tersedia untuk akun staf | | |
| D15 | Tim teknis (akun D1) | Mencoba masuk dengan akun yang sudah dinonaktifkan | Ditolak dengan pesan akun dinonaktifkan | | |
| D16 | Tim teknis (akun uji kedua) | Membuka unit yang memiliki keluhan retensi, lalu menyunting satu keluhan | Hanya bagian foto sesudah perbaikan yang dapat diubah; deskripsi, status, dan foto keluhan tidak dapat diubah | | |

## 4. Pertanyaan evaluasi

| Kode | Pertanyaan | Jawaban |
|---|---|---|
| E1 | Apakah pembagian hak pada bagian 2 sudah sesuai dengan tugas tim teknis dan CS? Bila tidak, sel mana yang perlu diubah? | |
| E2 | Tim teknis dapat melihat pembayaran dan CS dapat melihat progres, tetapi keduanya tidak dapat mengubahnya. Apakah data bidang lain cukup dapat dilihat, atau sebaiknya disembunyikan sama sekali? | |
| E3 | Pada keluhan retensi, tim teknis dapat menyunting keluhan untuk mengunggah foto sesudah perbaikan. Apakah tim teknis memang mengunggah foto tersebut, atau CS? | |
| E4 | Menghapus proyek kini hanya dapat dilakukan pengawas, sama seperti membuat proyek baru. Apakah hal ini sesuai? | |
| E5 | Direksi dan owner tidak lagi dapat membaca catatan riwayat dan daftar pengguna. Apakah hal ini sesuai? | |
| E6 | Apakah menu Hak Akses mudah dipahami? Apakah pengawas akan mengubah pengaturannya sendiri, atau cukup memakai pengaturan awal? | |
| E7 | Berapa akun perorangan yang perlu dibuat di setiap perusahaan, dan siapa saja pemegangnya (tanpa menyebut nama, cukup bidang)? | |
| E8 | Kelima akun admin bersama akan dinonaktifkan setelah akun perorangan dibuat. Apakah perusahaan setuju? | |
| E9 | Adakah kebutuhan lain terkait akun dan hak akses yang belum tercakup? | |

## 5. Kesimpulan evaluasi inkremen 1

| Pilihan | Centang |
|---|---|
| Diterima tanpa perubahan | ☐ |
| Diterima dengan perubahan (tuliskan pada catatan) | ☐ |
| Belum diterima (tuliskan alasannya pada catatan) | ☐ |

**Perubahan yang diminta (bahan rencana inkremen 2):**

...........................................................................................................

...........................................................................................................

...........................................................................................................

| Pengawas | Peneliti |
|---|---|
| <br><br><br>(........................) | <br><br><br>Muhammad Faidz Agustiawan |

---

## Lampiran peneliti (tidak dicetak untuk narasumber)

### Persiapan sebelum demo

1. Nyalakan Docker Desktop, lalu `.\lokal.ps1 start` di folder `Sistem`.
2. `.\lokal.ps1 reset` agar data kembali ke salinan 12 Oktober; migrasi 0004 dan akun uji dibuat otomatis. Kredensial ada di `Sistem/.local/akun-uji.txt`.
3. Jalankan backend (`npm run start` di `backend`) dan frontend (`npm run dev` di `frontend`), atau lewat konfigurasi `prtrack-backend` dan `prtrack-frontend`.
4. Jalankan `npx vitest run` di `backend`; pastikan seluruh 146 kasus uji *white box* dan *black box* lulus sebelum berangkat (rincian di `Pengujian/Hasil Pengujian Inkremen 1.md`).
5. Siapkan satu unit Perusahaan A yang memiliki progres dan pembayaran, misalnya Proyek A01, Blok A, Unit A-16. Untuk D16 siapkan unit Perusahaan A yang memiliki keluhan retensi, yaitu Proyek A02, Blok A, Unit A-11 (tab Retensi).
6. Untuk D1–D2 dan D15 siapkan surel uji (misalnya `demo.teknis@skripsi.test`) dan kata sandi yang dicatat di tempat aman. Jangan memakai data asli staf. D16 memakai akun `uji.teknis` karena akun D1 sudah dinonaktifkan pada D14.
7. Bila demo tidak dapat memakai laptop peneliti di lokasi, siapkan rekaman layar setiap skenario sebagai cadangan.

### Pemetaan skenario ke kebutuhan dan kasus uji

| Skenario | Kebutuhan | Kasus uji otomatis |
|---|---|---|
| D1, D2, D3 | KF-01 | KU-23, KU-24, KU-25 |
| D4–D8 | KF-04 | KU-01–KU-09, KU-13, KU-16 |
| D9–D12 | KF-03 | KU-17–KU-22 |
| D13 | KF-02 | KU-27, KU-28 |
| D14, D15 | KF-01 | KU-30, KU-31 |
| D16 | KF-04 | KU-32, KU-33 |

### Sesudah demo

- Salin jawaban E1–E9 dan kesimpulan ke berkas hasil evaluasi (kode jawaban E1.x) untuk dipakai sebagai bukti tahap penyerahan dan evaluasi inkremen 1 di Bab 5.
- Catat perubahan yang benar-benar terjadi akibat evaluasi, atau nyatakan tidak ada perubahan beserta alasannya.
- Perubahan pada pembagian hak (E1–E5) dikerjakan dan diuji ulang sebelum inkremen 2 dimulai.
- Bila inkremen 1 diterima, lanjutkan dengan `Panduan Wawancara Inkremen 2.md` pada kunjungan yang sama.
