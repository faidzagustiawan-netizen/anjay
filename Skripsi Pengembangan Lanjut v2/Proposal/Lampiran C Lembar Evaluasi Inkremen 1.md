# LAMPIRAN C LEMBAR EVALUASI INKREMEN 1

Lampiran ini memuat lembar demo dan evaluasi inkremen pertama yang diisi pada 15 Desember 2026 di kantor perusahaan. Narasumber adalah pengawas yang mewakili Perusahaan A, B, dan C. Peneliti memperagakan setiap skenario di lingkungan uji yang memakai salinan data 12 Oktober 2026 dengan nama, surel, dan nomor telepon yang sudah disamarkan. Kolom Hasil dan Catatan pada Tabel C.1, jawaban pada Tabel C.2, dan kesimpulan pada bagian C.3 ditulis sesuai isian narasumber dengan penyesuaian ejaan. Ringkasan hasilnya disajikan pada subbab 5.1.5.

## C.1 Hasil skenario demo

**Tabel C.1 Hasil skenario demo inkremen 1**

| Kode | Pelaku | Langkah | Yang diharapkan | Hasil | Catatan |
|---|---|---|---|---|---|
| D1 | Pengawas | Membuka menu Pengguna, lalu membuat akun baru berperan tim teknis untuk Perusahaan A | Akun tersimpan dan tampil di daftar dengan peran tim teknis | S | Sesuai |
| D2 | Pengawas | Membuat akun baru berperan CS untuk Perusahaan A | Akun tersimpan dengan peran CS | S | Sesuai |
| D3 | Pengawas | Membuat akun tim teknis tanpa memilih perusahaan | Ditolak karena akun tim teknis dan CS wajib terikat ke satu perusahaan | S | Sesuai |
| D4 | Tim teknis | Masuk, lalu melihat menu | Menu hanya Dashboard dan Proyek | S | Sesuai |
| D5 | Tim teknis | Membuka satu unit pada tab Progress & Docs | Bagian progres pembangunan memiliki tombol ubah dan hapus; bagian pembayaran hanya dapat dilihat | S | Sesuai |
| D6 | Tim teknis | Membuka tab Penugasan, Timelines, dan Serah Terima | Data tampil tanpa tombol tambah, ubah, atau hapus | S | Sesuai |
| D7 | CS | Masuk, lalu melihat menu | Menu Dashboard, Proyek, dan Pengguna (akun pembeli) | S | Sesuai |
| D8 | CS | Membuka unit yang sama pada tab Progress & Docs, lalu mencatat satu transaksi beserta foto bukti pembayaran | Bagian pembayaran memiliki tombol Catat Transaksi, ubah, dan hapus; bukti pembayaran terunggah; bagian progres hanya dapat dilihat | S | Sesuai |
| D9 | Pengawas | Membuka menu Hak Akses, mencentang hanya Hapus pada Progres pembangunan untuk CS, lalu menyimpan | Perubahan tersimpan; Lihat tetap menyala, sedangkan Tambah dan Ubah tetap mati | S | Sesuai |
| D10 | CS | Memuat ulang halaman unit pada tab Progress & Docs | Bagian progres memiliki tombol hapus, tetapi tidak memiliki tombol ubah dan tambah tahap | S | Sesuai |
| D11 | Pengawas, lalu tim teknis | Pengawas mengembalikan centang D9 dan mematikan Lihat Pembayaran untuk tim teknis, lalu tim teknis membuka daftar unit dan tab Progress & Docs | Daftar unit tetap lengkap dengan status terjual; bagian pembayaran tidak tampil, sedangkan bagian progres tetap tampil | S | – |
| D12 | Pengawas | Melihat bagian Hanya untuk pengawas di menu Hak Akses | Hak membaca catatan riwayat, memulihkan data, mengelola akun staf, dan membuat proyek tidak dapat diberikan kepada tim teknis atau CS | S | Sesuai |
| D13 | Pengawas | Mengubah peran akun tim teknis dari D1 menjadi pengawas | Ditolak karena pengawas tidak boleh merangkap peran operasional pada akun yang sama | S | Sesuai |
| D14 | Pengawas | Menonaktifkan akun tim teknis dari D1 | Status akun menjadi nonaktif dan tombol hapus tidak tersedia untuk akun staf | S | Sesuai |
| D15 | Tim teknis (akun D1) | Mencoba masuk dengan akun yang sudah dinonaktifkan | Ditolak dengan pesan akun dinonaktifkan | S | Sesuai |
| D16 | Tim teknis (akun uji kedua) | Membuka unit yang memiliki keluhan retensi, lalu menyunting satu keluhan | Hanya bagian foto sesudah perbaikan yang dapat diubah; deskripsi, status, dan foto keluhan tidak dapat diubah | S | Sesuai |

Keterangan: D1 sampai D16 = kode skenario demo; S = sesuai; TS = tidak sesuai; – = catatan tidak diisi narasumber.

## C.2 Jawaban pertanyaan evaluasi

**Tabel C.2 Jawaban pertanyaan evaluasi inkremen 1**

| Kode | Pertanyaan | Jawaban |
|---|---|---|
| E1 | Apakah pembagian hak setiap peran sudah sesuai dengan tugas tim teknis dan CS? Bila tidak, fitur dan aksi mana yang perlu diubah? | Sudah sesuai, tetapi halaman hak akses terlalu rumit karena datanya begitu banyak. Lebih baik diberikan contoh dampak bila hak akses tertentu diubah. |
| E2 | Secara bawaan tim teknis dapat melihat pembayaran dan CS dapat melihat progres, tetapi keduanya tidak dapat mengubahnya. Apakah data bidang lain cukup dapat dilihat, atau sebaiknya Lihat dimatikan? | Boleh dilihat. |
| E3 | Secara bawaan hanya tim teknis yang menambah dan menghapus foto sesudah perbaikan, sedangkan CS mengelola deskripsi, status, dan foto keluhan. Apakah pembagian ini sudah tepat? | Tepat. |
| E4 | Menghapus proyek kini hanya dapat dilakukan pengawas, sama seperti membuat proyek baru. Apakah hal ini sesuai? | Sesuai. |
| E5 | Direksi dan *owner* tidak lagi dapat membaca catatan riwayat dan daftar pengguna. Apakah hal ini sesuai? | Sesuai. |
| E6 | Apakah menu Hak Akses dengan empat pilihan (lihat, tambah, ubah, hapus) untuk setiap fitur mudah dipahami? Apakah pengawas akan mengubah pengaturannya sendiri, atau cukup memakai pengaturan awal? | Empat pilihannya tidak masalah, hanya saja jumlah hak aksesnya terlalu banyak. |
| E7 | Berapa akun perorangan yang perlu dibuat di setiap perusahaan, dan siapa saja pemegangnya menurut bidangnya? | Setiap perusahaan membutuhkan empat akun, yaitu satu CS dan tiga tim teknis. Karena ada tiga perusahaan, totalnya 12 akun. |
| E8 | Kelima akun admin bersama akan dinonaktifkan setelah akun perorangan dibuat. Apakah perusahaan setuju? | Setuju. |
| E9 | Adakah kebutuhan lain terkait akun dan hak akses yang belum tercakup? | Sudah mencakup semua. |

Keterangan: E1 sampai E9 = kode pertanyaan evaluasi.

## C.3 Kesimpulan evaluasi

Pengawas memilih kesimpulan diterima tanpa perubahan. Pengawas tidak meminta perubahan sebelum inkremen kedua dimulai. Masukan agar menu Hak Akses disederhanakan dan diberi contoh dampak perubahan hak (E1 dan E6) dicatat sebagai saran. Lembar evaluasi ditandatangani oleh pengawas dan peneliti.
