# Ringkasan Temuan Awal Basis Data dan Kode

<!-- Diringkas dari Analisis/Temuan Basis Data.md bagian 6 (salinan 12 Oktober 2026). Hanya angka agregat; tanpa data pribadi.
29 Oktober 2026: disesuaikan dengan dua masalah dan hasil wawancara kunjungan 1 (Lampiran A). -->

Angka pada subbab 1.1 diperoleh dari penelaahan sistem berjalan dan dikonfirmasi melalui wawancara. Salinan basis data PodoRukun Track per 12 Oktober 2026 ditelaah dengan skrip, dan hasilnya disajikan dalam bentuk angka agregat tanpa mencantumkan data pribadi. Catatan *log* aktivitas pada salinan tersebut mencakup 4 Agustus sampai 12 Oktober 2026. Kode sumber sistem ditelaah untuk mengetahui pengendalian akses, pencatatan *log* aktivitas, dan cara penghapusan data. Temuan dibedakan menjadi fakta, yaitu yang langsung terbaca dari data atau kode, dan indikasi, yaitu pola yang mengarah pada kesalahan tetapi belum membuktikannya. Kolom keterangan wawancara merujuk butir pada Lampiran A.

## Temuan

| Masalah | Temuan | Cara memperoleh | Jenis | Keterangan wawancara |
|---|---|---|---|---|
| Akun admin dipakai bersama | Peran operasional staf hanya admin; pembatasan data hanya per perusahaan | Penelaahan kode pembatasan akses dan otorisasi rute | Fakta | Sesuai (A4.1, A5.2) |
| Akun admin dipakai bersama | 410 progres, 2.324 foto, dan 1.488 pembayaran diisi melalui akun admin; 398 progres, 2.292 foto, dan 1.469 pembayaran di antaranya melalui tiga akun operasional, satu per perusahaan, dan sisanya melalui akun penguji | Penghitungan pengisi pada tabel progres, dokumentasi, dan pembayaran | Fakta | Satu akun per PT dipakai empat orang (A1.1, A1.4) |
| Akun admin dipakai bersama | 988 dari 1.001 catatan *log* aktivitas (99%) tercatat atas nama akun admin | Penghitungan pelaku pada tabel catatan *log* aktivitas | Fakta | Pelaku salah isi tidak dapat diketahui (A1.3) |
| Perubahan dan penghapusan tidak dapat ditelusuri | Catatan *log* aktivitas hanya memuat pembayaran, penjualan, dan pengguna; progres dan foto tidak tercatat | Penghitungan jenis entitas pada tabel catatan *log* aktivitas dan penelaahan kode | Fakta | Sesuai (A4.3) |
| Perubahan dan penghapusan tidak dapat ditelusuri | 236 dari 410 progres pernah diubah setelah dibuat, dan nilai sebelumnya tidak tersimpan | Perbandingan waktu pembuatan dan waktu perubahan terakhir; progres dihitung pernah diubah bila selisihnya lebih dari 60 detik | Fakta | Pembaruan rutin dilakukan dengan mengubah progres yang sama (A2.4) |
| Perubahan dan penghapusan tidak dapat ditelusuri | 261 perubahan pembayaran tercatat tanpa nilai lama; 74 penghapusan pembayaran tanpa nominal yang dihapus | Penelaahan isi catatan *log* aktivitas | Fakta | Data yang ditimpa atau dihapus tidak diketahui lagi (A4.3) |
| Perubahan dan penghapusan tidak dapat ditelusuri | Antara 29 Agustus dan 12 Oktober 2026, penghapusan pembayaran bertambah dari 43 menjadi 74, dan perubahan pembayaran tanpa nilai lama bertambah dari 141 menjadi 261 | Penghitungan menurut waktu pada catatan *log* aktivitas | Fakta | – |
| Perubahan dan penghapusan tidak dapat ditelusuri | Seluruh 74 penghapusan pembayaran, 236 progres yang pernah diubah, dan 260 dari 261 perubahan pembayaran berasal dari akun operasional; satu perubahan pembayaran berasal dari akun penguji | Pencocokan pelaku *log* aktivitas dan pengisi progres dengan daftar akun | Fakta | Uji coba melalui akun operasional tidak dapat dipisahkan (A3.5) |
| Perubahan dan penghapusan tidak dapat ditelusuri | Dari 74 penghapusan pembayaran, 37 memiliki catatan pembuatan pada *log* aktivitas, dan 31 di antaranya terjadi kurang dari sehari setelah dicatat | Perbandingan waktu input dan waktu penghapusan pada catatan *log* aktivitas | Indikasi | Kemungkinan pengujian atau salah input; sulit ditelusuri (A3.5) |
| Perubahan dan penghapusan tidak dapat ditelusuri | Penghapusan progres, foto, dan pembayaran bersifat permanen | Penelaahan kode penghapusan | Fakta | Data terhapus sebaiknya dapat dipulihkan (A3.3) |

Keterangan: kode A = jawaban wawancara pada Lampiran A, misalnya A4.1 = butir 1 bagian A.4.

Tabel di atas menunjukkan bahwa fakta yang dikonfirmasi pada wawancara dinyatakan sesuai oleh pengawas. Satu-satunya indikasi, yaitu penghapusan cepat setelah pencatatan, dijelaskan pengawas sebagai akibat pengujian atau salah input sehingga diperlakukan sebagai risiko pengendalian.
