# BAB 7 PENUTUP

<!--
Draf revisi mayor 21 Desember 2026: SDLC incremental, DSR dan FURPS dikeluarkan sesuai arahan terbaru; perincian perubahan pada cabang revisi.
Draf 2, 20 Desember 2026: telaah revisi batch 1-3 (keterbatasan hasil, narasumber tunggal, pemisahan tugas pengawas).
Draf 1, 19 Desember 2026. Kesimpulan mengikuti urutan RM 1-3 (3.9); angka dari Bab 4, 5.2.3.4, 6.1-6.5.
Saran dari Daftar Perubahan Berikutnya.md bagian "Bahan saran Bab 7" dan keterbatasan 6.3-6.5.
-->

## 7.1 Kesimpulan

Berdasarkan hasil penelitian, kesimpulan atas ketiga rumusan masalah adalah sebagai berikut.

1. Pengelolaan aktivitas pengguna pada Sistem Informasi Progres Konstruksi PT PodoRukun yang sedang berjalan lemah pada empat kondisi. Tindakan tidak dapat dikaitkan dengan orang, pembagian tugas antarbidang tidak ditegakkan sistem, riwayat perubahan dan penghapusan data hilang, serta data terhapus tidak dapat dikembalikan ketika kesalahan disadari. Kondisi tersebut disebabkan oleh lima faktor. Dua faktor berasal dari sistem, yaitu satu peran operasional yang memegang seluruh hak dan *log* aktivitas yang belum lengkap dengan penghapusan permanen. Dua faktor berasal dari prosedur, yaitu tidak adanya kewajiban akun per orang dan pembaruan progres dengan mengubah catatan yang sama. Satu faktor lain berasal dari organisasi, yaitu pengutamaan fleksibilitas kerja.
2. Modul pengelolaan aktivitas pengguna dikembangkan dalam dua inkremen yang diturunkan dari faktor penyebab tersebut. Inkremen pertama menghasilkan akun per staf dan matriks hak akses yang dapat diatur pengawas. Inkremen kedua menghasilkan *log* aktivitas dengan nilai lama dan nilai baru untuk 39 pasangan entitas dan operasi, penghapusan sementara, serta pemulihan data. Kompatibilitas dijaga dengan menambah tabel, fungsi, dan *trigger* tanpa mengubah data operasional. Sesudah migrasi, 13.478 baris data dan total pembayaran pada 309 kepemilikan unit tetap sama, sedangkan kasus uji fungsi lama dan antarmuka yang dibaca aplikasi pembeli tetap lulus. Kedua inkremen diterima pengawas tanpa perubahan kebutuhan. Tampilan rincian *log* aktivitas diperbaiki sesudah pelaksanaan pertama uji penerimaan.
3. Modul pengelolaan aktivitas pengguna efektif mengatasi faktor penyebab yang berjenis sistem dan faktor prosedur yang dapat ditopang sistem pada skenario yang diuji. Seluruh 598 kasus uji lulus sesudah cacat yang ditemukan diperbaiki. Pada uji penerimaan, 33 dari 33 skenario (100%) lulus pada pelaksanaan uji penerimaan terhadap sistem baru. Dibandingkan dengan sistem lama, keterlacakan tindakan ke orang meningkat dari 0% menjadi 100%, penolakan aksi di luar hak dari 4,7% menjadi 100%, cakupan *log* aktivitas dari 10,3% menjadi 100%, dan pemulihan penghapusan dari 0% menjadi 100%. Nilai penolakan tersebut dihitung terhadap matriks hak akses usulan, sedangkan pembatasan CS atas foto sesudah perbaikan belum ditegakkan sistem. Pemusnahan data pribadi juga belum mencakup *log* aktivitas sistem lama. Nilai rendah sistem lama berasal dari strukturnya, dan hasil ini belum mengukur penurunan kesalahan operasional. Faktor prosedur yang bergantung pada keputusan atasan dan faktor organisasi tidak dapat diatasi oleh modul sehingga memerlukan tindak lanjut perusahaan.

## 7.2 Saran

Saran bagi PT PodoRukun adalah sebagai berikut.

1. Perusahaan perlu mewajibkan satu akun untuk satu staf, melarang peminjaman akun, dan menonaktifkan akun admin bersama segera setelah modul diterapkan. Tanpa kebijakan ini, *log* aktivitas hanya menunjukkan akun, bukan orang yang melakukan tindakan.
2. Perusahaan perlu menetapkan jadwal pemeriksaan *log* aktivitas dan data terhapus yang lebih pendek daripada masa simpan 30 hari agar kesalahan ditemukan sebelum data tidak dapat dipulihkan lagi. Masa simpan *log* aktivitas juga perlu dipertimbangkan lebih panjang daripada 30 hari, terutama untuk data pembayaran, karena catatan yang melewati masa simpan tidak dapat ditelusuri lagi.
3. Penerapan pada sistem produksi perlu didahului pencadangan basis data dan pengarahan kepada staf ketiga perusahaan.

Saran bagi pengembangan dan penelitian selanjutnya adalah sebagai berikut.

1. Akun pengawas perlu dilindungi seperti akun staf. Saat ini, akun pengawas masih dapat dihapus permanen, dan pengawas aktif terakhir masih dapat menonaktifkan akunnya sendiri. Sistem sebaiknya hanya mengizinkan penonaktifan akun pengawas dan mempertahankan sedikitnya satu pengawas aktif.
2. Menu Hak Akses perlu disederhanakan, misalnya dengan mengelompokkan fitur dan menampilkan contoh dampak setiap perubahan hak, sesuai masukan pengawas.
3. Dua cacat bawaan sistem lama perlu diperbaiki. Pembuatan kepemilikan unit tanpa tanggal pembelian seharusnya menghasilkan pesan validasi, dan pengubahan sebagian isian progres seharusnya tidak mengembalikan tahap dan persentase ke nilai bawaan.
4. Hak atas foto sesudah perbaikan perlu dipisahkan dari hak ubah keluhan retensi agar foto tersebut hanya dapat diisi tim teknis.
5. Pencatatan ke tabel *log* aktivitas sistem lama perlu dihentikan, dan data pribadi di dalamnya perlu ikut dimusnahkan.
6. Kasus uji perlu ditambah untuk batas berakhirnya masa simpan pada 29, 30, dan 31 hari serta untuk penghapusan otomatis catatan *log* aktivitas.
7. Uji penerimaan perlu diperluas kepada staf Perusahaan B dan C serta lebih dari satu staf pada setiap peran. Wawancara juga perlu melibatkan staf karena keterangan pada penelitian ini hanya berasal dari satu pengawas, yang sekaligus menilai hasil pengembangan.
8. Efektivitas modul perlu diukur kembali sesudah diterapkan pada sistem produksi, misalnya dengan membandingkan jumlah koreksi data, waktu penelusuran kesalahan, dan jumlah pemulihan data selama beberapa bulan. Pengukuran tersebut dapat dilengkapi pengujian kinerja dan uji penetrasi.
9. Pengelolaan hak akses dan pemeriksaan *log* aktivitas perlu dipisahkan kepada orang yang berbeda bila perusahaan memiliki lebih dari satu pengawas. Pencatatan aksi yang ditolak juga dapat dipertimbangkan.

