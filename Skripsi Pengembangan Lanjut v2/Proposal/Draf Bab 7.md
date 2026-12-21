# BAB 7 PENUTUP

<!--
Draf revisi mayor 21 Desember 2026: SDLC incremental, DSR dan FURPS dikeluarkan sesuai arahan terbaru; perincian perubahan pada cabang revisi.
Draf 2, 20 Desember 2026: telaah revisi batch 1-3 (keterbatasan hasil, narasumber tunggal, pemisahan tugas pengawas).
Draf 1, 19 Desember 2026. Kesimpulan mengikuti urutan RM 1-3 (3.9); angka dari Bab 4, 5.2.3.4, 6.1-6.5.
Saran dari Daftar Perubahan Berikutnya.md bagian "Bahan saran Bab 7" dan keterbatasan 6.3-6.5.
-->

## 7.1 Kesimpulan

Berdasarkan hasil penelitian, kesimpulan atas ketiga rumusan masalah adalah sebagai berikut.

1. Pengelolaan aktivitas pengguna pada PodoRukun Track lemah karena tindakan tidak dapat dikaitkan dengan orang, pembagian tugas antarbidang tidak ditegakkan, riwayat perubahan dan penghapusan hilang, serta data terhapus tidak dapat dipulihkan. Kelima faktor penyebabnya berasal dari sistem (peran operasional tunggal serta pencatatan tidak lengkap dan penghapusan permanen), prosedur (akun bersama dan pembaruan catatan yang sama), dan organisasi (pengutamaan fleksibilitas kerja).
2. Modul dikembangkan dalam dua inkremen. Inkremen pertama menghasilkan akun per staf dan matriks hak akses, sedangkan inkremen kedua menghasilkan *log* aktivitas, penghapusan sementara, dan pemulihan data. Kompatibilitas dibuktikan melalui migrasi yang mempertahankan 13.478 baris data dan total pembayaran pada 309 kepemilikan unit serta melalui pengujian regresi fungsi lama. Kedua inkremen diterima pengawas tanpa perubahan kebutuhan.
3. Modul menangani faktor sistem dan faktor prosedur yang dapat ditopang sistem pada skenario yang diuji. Sebanyak 598 kasus uji otomatis dan 33 skenario uji penerimaan lulus. Keterlacakan tindakan, penolakan aksi di luar hak, cakupan *log* aktivitas, dan pemulihan penghapusan mencapai 100% dalam cakupan pengukuran. Hasil tersebut belum membuktikan penurunan kesalahan operasional pada sistem produksi, pemenuhan seluruh perilaku kebutuhan, atau perubahan kebijakan akun dan organisasi. Keterbatasan terkait hak foto sesudah perbaikan, masa simpan, dan pemusnahan catatan lama masih memerlukan tindak lanjut.

## 7.2 Saran

Saran berdasarkan hasil dan keterbatasan penelitian adalah sebagai berikut.

1. Kebijakan perusahaan. PT PodoRukun perlu mewajibkan akun perorangan, melarang peminjaman akun, menonaktifkan akun bersama, serta melakukan pencadangan dan pengarahan sebelum penerapan. Jadwal pemeriksaan catatan aktivitas perlu lebih pendek daripada masa simpan 30 hari; masa simpan untuk data pembayaran dapat dipertimbangkan kembali. Bila tersedia lebih dari satu pengawas, pengelolaan hak akses dan pemeriksaan catatan aktivitas sebaiknya dipisahkan.
2. Penyempurnaan sistem. Akun pengawas terakhir perlu dilindungi, menu Hak Akses perlu disederhanakan, dan pembatasan foto sesudah perbaikan perlu dipisahkan dari hak ubah keluhan. Dua cacat bawaan sistem lama terkait validasi tanggal pembelian dan pengubahan sebagian progres perlu diperbaiki. Pencatatan ke tabel *log* lama perlu dihentikan dan pemusnahan data pribadi perlu mencakup catatan lama. Pencatatan aksi yang ditolak dapat dipertimbangkan.
3. Penelitian selanjutnya. Pengujian perlu diperluas pada batas masa simpan 29, 30, dan 31 hari, penghapusan otomatis *log*, pengujian kinerja, serta uji penetrasi. Wawancara dan uji penerimaan perlu melibatkan lebih banyak staf dari ketiga perusahaan. Efektivitas operasional perlu dinilai setelah penerapan, misalnya berdasarkan jumlah koreksi data, waktu penelusuran kesalahan, dan jumlah pemulihan data selama beberapa bulan.
