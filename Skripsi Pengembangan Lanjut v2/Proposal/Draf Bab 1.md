# BAB 1 PENDAHULUAN

<!--
Draf 10, 8 November 2026: penugasan staf per proyek dikeluarkan dari lingkup (keputusan penulis); pembatasan
hanya pada pemakaian fitur per bidang melalui peran. Paragraf masalah pertama, definisi operasional, Tabel 1.1,
manfaat, sistematika Bab 5 disesuaikan; batasan masalah no. 4 menyebut alasan (A7.8).
Draf 9, 8 November 2026: RM dan tujuan ditulis ulang mengikuti Panduan 3.4.1.2 dan alur penelitian
penggalian masalah kualitatif -> pengembangan -> validasi: RM 1 kondisi dan faktor penyebab (dijawab Bab 4),
RM 2 pengembangan yang kompatibel (Bab 5), RM 3 efektivitas berdasarkan pengujian dan perbandingan (Bab 6).
Draf 8, 8 November 2026: judul menjadi "Pengembangan Lanjut Modul Pengelolaan Aktivitas Pengguna ..." karena "log aktivitas"
hanya mewakili satu fitur; nama modul kini mencakup pengendalian akses, log aktivitas, dan pemulihan. Paragraf
penutup 1.1 memuat definisi operasional modul; RM 1, RM 3, tujuan 1, dan tujuan 3 menyebut pembatasan aksi sesuai peran
dan proyek; manfaat keilmuan dan sistematika Bab 5 memakai nama modul. Paragraf pembuka 1.1 ditulis ulang dengan
bahasa sederhana dan klaim yang sesuai sumber: IA-2 (hlm. 132), AC-2(9) (hlm. 22), AC-5 (hlm. 36), AU-2 (hlm. 66),
AU-3 (hlm. 67); "mensyaratkan/mewajibkan" dan "setiap kejadian" dibuang karena melebihi isi sumber.
Draf 7, 4 November 2026: revisi dosen pembimbing. Judul menjadi "Pengembangan Lanjut Modul Pengelolaan Log Aktivitas ...";
istilah audit diganti log aktivitas; rumusan masalah analisis kebutuhan dihapus (cukup di Bab 3) dan RM ditulis ulang
menjadi tiga pertanyaan penelitian (pengembangan, tingkat penerimaan, sejauh mana peningkatan kemampuan).
Draf 6, 4 November 2026: pembuka langsung dari kerangka NIST (Kim dipindah ke subbab 2.2.3); paragraf UU PDP diringkas ke masalah kedua;
sebaran akun admin dipisah: tiga akun operasional (satu per anak perusahaan) dan akun penguji (salinan 12 Oktober, Alat/analisis akun);
PodoRukun Track disamakan dengan nama pada judul; admin ditegaskan sebagai peran akun.
Draf 5, 30 Oktober 2026: wawancara lanjutan 26 Oktober (A7.x). Pembatasan hapus data milik sendiri dibatalkan (A7.12); pengawas = super admin (A7.3).
Draf 4, 29 Oktober 2026. Revisi Bu Faiz (penulisan dan teori) dan hasil kunjungan 1 (Lembar Konfirmasi Perusahaan.docx).
Lingkup diubah menjadi dua masalah: perusahaan menolak pemeriksaan progres oleh orang kedua (A2.2, A2.3, A4.2, A5.5),
sehingga masalah verifikasi progres, inkremen verifikasi, dan ukuran "progres terbit tanpa persetujuan" dikeluarkan.
Sitasi tanpa nomor halaman (revisi penulisan no. 10). Halaman sumber tetap tercatat di komentar draf sebelumnya:
Kim, et al. (2020) hlm. 165-166; Joint Task Force (2020) hlm. 22, 36, 66, 67, 132; Moh, et al. (2024) hlm. 219-220;
UU 27/2022 Pasal 31; Majid, Santoso dan Siswanto (2026) hlm. 1142, 1144, 1148-1149.
-->

## 1.1 Latar Belakang

Setiap pengguna sistem informasi sebaiknya memiliki identitas sendiri agar setiap tindakan dapat dikaitkan dengan orang yang melakukannya. Akun yang dipakai bersama hanya boleh digunakan dengan syarat tertentu karena tindakan melalui akun tersebut sulit dikaitkan dengan pelakunya. Tugas juga sebaiknya dibagi kepada orang atau peran yang berbeda untuk mengurangi risiko penyalahgunaan hak. Selain itu, sistem perlu mencatat kejadian yang dianggap penting oleh organisasi, termasuk jenis kejadian, waktu, hasil, dan orang yang melakukannya (Joint Task Force, 2020).

PodoRukun Track, yang pada judul penelitian ini disebut Sistem Informasi Progres Konstruksi PT PodoRukun, adalah sistem informasi berbasis *website* dan aplikasi bergerak yang dipakai oleh tiga anak perusahaan PT PodoRukun. Ketiga anak perusahaan tersebut bertindak langsung sebagai pengembang perumahan. Melalui panel admin, tim teknis mencatat progres pembangunan dan foto dokumentasi, sedangkan bagian layanan pelanggan (*customer service*, CS) mencatat pembayaran dan penjualan unit. Pembayaran baru dicatat setelah bagian keuangan mencocokkannya dengan mutasi rekening di luar sistem. Progres yang sudah disimpan langsung tampil pada aplikasi pembeli dan memicu notifikasi aplikasi kepada pembeli unit yang bersangkutan.

Masalah pada sistem tersebut diidentifikasi dari dua sumber. Sumber pertama adalah salinan basis data PodoRukun Track per 12 Oktober 2026 beserta kode sumber sistem. Sumber kedua adalah wawancara dengan pengawas PT PodoRukun, yang mewakili ketiga anak perusahaan, pada kunjungan pertama dan pada wawancara lanjutan 26 Oktober 2026 (Lampiran A). Kedua sumber menunjukkan dua masalah.

Masalah pertama adalah akun admin yang dipakai bersama. Seluruh staf operasional memakai satu peran yang sama, yaitu admin. Peran ini dapat memakai semua fitur pengisian data, termasuk mengubah dan menghapus progres, foto, dan pembayaran, tanpa membedakan bidang tim teknis dan CS. Dalam naskah ini, admin adalah nama peran akun pada sistem, bukan jabatan pegawai. Basis data mencatat tiga akun admin yang dipakai sehari-hari, satu untuk setiap anak perusahaan. Melalui ketiga akun tersebut diisi 398 dari 410 catatan progres, 2.292 dari 2.324 foto, dan 1.469 dari 1.488 pembayaran, sedangkan sisanya berasal dari akun penguji (*tester*). Sebanyak 99% catatan log aktivitas yang sudah ada juga tercatat atas nama akun admin. Menurut pengawas, di setiap anak perusahaan satu akun admin dipakai bersamaan oleh empat orang, yaitu satu CS dan tiga anggota tim teknis, karena atasan tidak mewajibkan akun per orang. Moh, et al. (2024) mencatat bahwa banyak sistem dibangun dengan anggapan satu akun dipakai satu pengguna, padahal berbagi akun lazim terjadi. Pengawas juga menyatakan bahwa orang yang mengisi data secara keliru tidak dapat diketahui. Bahkan, data dapat diisi oleh staf dari bidang lain. Akibatnya, sistem tidak menegakkan pembagian tugas antarbidang dan tidak dapat menelusuri tindakan ke pelakunya. Akun per orang saja tidak menyelesaikan masalah ini selama setiap akun memegang hak yang sama.

Masalah kedua adalah perubahan dan penghapusan data yang tidak tertelusur dan tidak dapat dipulihkan. Log aktivitas yang mulai berjalan pada Agustus 2026 hanya mencakup pembayaran, penjualan, dan pengguna. Perubahan progres dan foto tidak tercatat, padahal menurut pengawas pembaruan progres dilakukan dengan mengubah catatan progres yang sama. Karena itu, nilai sebelumnya pada 236 catatan progres yang pernah diubah, dari total 410 catatan, tidak dapat diketahui lagi. Perubahan pembayaran dicatat tanpa nilai lama, dan 74 penghapusan pembayaran berlangsung permanen tanpa pencatatan nominal yang dihapus. Karena pembayaran termasuk data pribadi pembeli, kedua keadaan tersebut menyulitkan perusahaan membuktikan perekaman pemrosesan data pribadi yang diwajibkan Undang-Undang Nomor 27 Tahun 2022 tentang Pelindungan Data Pribadi. Dari 37 penghapusan yang waktu pembuatannya tercatat, 31 terjadi kurang dari sehari setelah pembayaran dicatat. Pengawas menjelaskan bahwa penghapusan tersebut kemungkinan besar berasal dari uji coba atau salah input, tetapi jejaknya sulit ditelusuri ulang. Perusahaan belum pernah menerima keluhan pembeli dan tidak menemukan penghapusan yang disengaja. Karena itu, masalah kedua diperlakukan sebagai risiko pengendalian. Pengawas menghendaki data yang terhapus dapat dipulihkan karena kesalahan sering baru disadari beberapa hari kemudian.

Penelitian terdahulu tentang sistem pemantauan pembangunan perumahan umumnya membangun sistem baru untuk menggantikan pelaporan manual atau pelaporan melalui aplikasi pesan (Wanita, et al., 2023; Herdiansah, et al., 2025; Suharso dan Rahman, 2026). Penelitian yang paling dekat dengan penelitian ini, yaitu Majid, Santoso dan Siswanto (2026), menerapkan kendali akses berbasis peran untuk mandor, staf konstruksi, dan pimpinan serta menyimpan riwayat laporan. Artikel tersebut tidak menjelaskan pencatatan nilai lama dan nilai baru pada setiap perubahan maupun pemulihan data terhapus. Belum ditemukan penelitian sejenis yang sekaligus menerapkan akun per staf dengan hak per peran, log aktivitas yang memuat nilai lama dan nilai baru, serta pemulihan data pada sistem yang sudah berjalan.

Berdasarkan kedua masalah, penelitian ini melakukan pengembangan lanjut modul pengelolaan aktivitas pengguna pada PodoRukun Track. Dalam penelitian ini, pengelolaan aktivitas pengguna meliputi tiga hal. Pertama, sistem membatasi fitur yang dapat dipakai setiap staf sesuai perannya melalui akun per staf dan matriks hak akses. Kedua, sistem mencatat setiap perubahan dan penghapusan data beserta pelaku, waktu, nilai lama, dan nilai baru dalam log aktivitas untuk entitas dan operasi yang ditetapkan pada analisis kebutuhan. Ketiga, sistem memakai catatan tersebut untuk memulihkan data yang terhapus. Pembatasan aktivitas menjadi prasyarat pencatatan karena setiap catatan log aktivitas harus menunjuk orang, bukan akun bersama. Pengembangan dilakukan dengan model proses *incremental* dan dievaluasi di lingkungan uji. Keterkaitan setiap masalah dengan fitur, inkremen, kriteria uji, dan ukuran perbandingan dirangkum pada Tabel 1.1.

**Tabel 1.1 Keterkaitan masalah, fitur, dan ukuran keberhasilan**

| Masalah | Fitur | Inkremen | Kriteria uji | Ukuran perbandingan |
|---|---|---|---|---|
| Akun admin dipakai bersama sehingga pembagian tugas tidak tercermin dan tindakan tidak tertelusur ke orang | Akun per staf dan matriks hak akses | 1 | Setiap peran hanya menjalankan aksi sesuai matriks; aksi di luar bidang peran ditolak | Keterlacakan tindakan ke orang; penolakan aksi di luar hak |
| Perubahan dan penghapusan data tidak tertelusur dan tidak dapat dipulihkan | Log aktivitas dengan nilai lama dan nilai baru untuk entitas dan operasi yang ditetapkan pada analisis kebutuhan, termasuk riwayat progres; penghapusan yang dapat dipulihkan; log aktivitas hanya dapat dibaca pengawas | 2 | Setiap pasangan entitas dan operasi menghasilkan catatan log aktivitas yang lengkap; catatan log aktivitas tidak dapat diubah atau dihapus pengguna; data terhapus dapat dipulihkan selama masa simpan | Cakupan log aktivitas; pemulihan penghapusan |

Tabel 1.1 menunjukkan bahwa setiap masalah diselesaikan oleh satu inkremen. Inkremen pertama dikerjakan lebih dahulu karena log aktivitas pada inkremen kedua membutuhkan identitas perorangan dari akun per staf. Ukuran perbandingan pada kolom terakhir dipakai untuk menilai efektivitas pengelolaan aktivitas pengguna sebelum dan sesudah pengembangan.

## 1.2 Rumusan Masalah

1. Bagaimana kondisi dan faktor penyebab lemahnya pengelolaan aktivitas pengguna pada Sistem Informasi Progres Konstruksi PT PodoRukun yang sedang berjalan?
2. Bagaimana modul pengelolaan aktivitas pengguna dikembangkan berdasarkan faktor penyebab yang ditemukan agar kompatibel dengan data dan fungsi yang sudah ada pada Sistem Informasi Progres Konstruksi PT PodoRukun?
3. Bagaimana efektivitas modul pengelolaan aktivitas pengguna dalam mengatasi lemahnya pengelolaan aktivitas pengguna pada Sistem Informasi Progres Konstruksi PT PodoRukun berdasarkan hasil pengujian dan perbandingan sebelum dan sesudah pengembangan?

## 1.3 Tujuan

Tujuan penelitian ini adalah sebagai berikut.

1. Mengidentifikasi kondisi dan faktor penyebab lemahnya pengelolaan aktivitas pengguna pada Sistem Informasi Progres Konstruksi PT PodoRukun yang sedang berjalan.
2. Mengembangkan modul pengelolaan aktivitas pengguna berdasarkan faktor penyebab yang ditemukan agar kompatibel dengan data dan fungsi yang sudah ada pada Sistem Informasi Progres Konstruksi PT PodoRukun.
3. Mengukur efektivitas modul pengelolaan aktivitas pengguna dalam mengatasi lemahnya pengelolaan aktivitas pengguna pada Sistem Informasi Progres Konstruksi PT PodoRukun berdasarkan hasil pengujian dan perbandingan sebelum dan sesudah pengembangan.

## 1.4 Manfaat

Penelitian ini diharapkan memberikan manfaat sebagai berikut.

1. Bagi PT PodoRukun, penelitian ini menghasilkan modul pengelolaan aktivitas pengguna yang sudah teruji di lingkungan uji, beserta matriks hak akses, model proses bisnis usulan, dan perlakuan data lama. Apabila hasil pengembangan diterapkan, pengawas dapat mengetahui staf yang mengubah atau menghapus setiap data beserta nilai sebelum dan sesudahnya, serta memulihkan data yang terhapus secara keliru selama masa simpan. Hasil pengujian dan perbandingan juga dapat menjadi bahan pertimbangan perusahaan dalam memutuskan penerapan pada sistem produksi.
2. Bagi staf tim teknis dan CS, setiap staf memiliki akun sendiri dengan hak sesuai bidangnya. Dengan demikian, tanggung jawab atas setiap data menjadi jelas, dan staf tidak dapat mengubah data di luar bidangnya secara tidak sengaja.
3. Bagi pembeli, apabila hasil pengembangan diterapkan, progres dan pembayaran yang keliru dapat ditelusuri dan dikembalikan ke nilai sebelumnya. Perubahan dan penghapusan data pembayaran pembeli juga terekam sehingga perusahaan lebih mudah membuktikan perekaman pemrosesan data pribadi.
4. Bagi keilmuan sistem informasi, penelitian ini memberi contoh pengelolaan aktivitas pengguna yang menggabungkan pembatasan aktivitas per peran, log aktivitas dengan nilai lama dan nilai baru, serta pemulihan data melalui pengembangan lanjut pada sistem informasi perusahaan pengembang perumahan yang sudah berjalan, bukan dengan membangun sistem baru. Penelitian ini juga menyajikan ukuran keterlacakan tindakan ke orang, penolakan aksi di luar hak, cakupan log aktivitas, dan pemulihan penghapusan yang diturunkan dari kerangka pengendalian keamanan sistem informasi untuk membandingkan sistem sebelum dan sesudah pengembangan.
5. Bagi peneliti selanjutnya, penelitian ini dapat menjadi rujukan pengembangan lanjut pada sistem yang sudah dipakai perusahaan, terutama cara menambahkan fitur baru pada sistem berjalan tanpa kehilangan data lama dan cara menguji fungsi pengendalian akses dan pencatatan log aktivitas dengan pengujian jalur dasar.

## 1.5 Batasan Masalah

1. Penelitian dilakukan pada PodoRukun Track yang dipakai tiga anak perusahaan PT PodoRukun. Keterangan proses bisnis dan kebutuhan diperoleh dari pengawas yang mewakili ketiga anak perusahaan, sedangkan staf tim teknis dan CS dilibatkan pada uji terima.
2. Hasil pengembangan diimplementasikan dan dievaluasi di lingkungan uji yang memakai salinan basis data yang dianonimkan. Keputusan penerapan pada sistem produksi berada di luar lingkup penelitian.
3. Pengembangan mencakup panel admin berbasis *website* beserta layanan *backend*-nya. Aplikasi bergerak untuk pembeli tidak diubah, tetapi antarmuka pemrograman yang dibacanya tetap diuji agar data progres, dokumentasi, dan pembayaran tampil dengan benar.
4. Pembagian hak akses baru diterapkan pada peran tim teknis, CS, dan pengawas. Hak peran direksi, *owner*, dan pembeli tidak diubah. Pembatasan dilakukan pada fitur yang dapat dipakai setiap peran, bukan pada proyek yang dapat diakses, karena staf dapat memegang proyek mana pun sesuai kebutuhan perusahaan saat itu (A7.8). Pembatasan data per perusahaan yang sudah ada tetap dipertahankan.
5. Log aktivitas hanya mencakup pasangan entitas dan operasi yang ditetapkan pada analisis kebutuhan, dan pemulihan hanya berlaku bagi progres, foto dokumentasi, dan pembayaran yang dihapus dalam masa simpan. Nilai data sebelum pengembangan, termasuk riwayat progres dan nilai lama pada catatan log aktivitas lama, tidak direkonstruksi.
6. Pencocokan pembayaran dengan mutasi rekening tetap dilakukan bagian keuangan di luar sistem. Penelitian tidak mencakup integrasi dengan bank atau penyedia layanan pembayaran, dan notifikasi progres kepada pembeli tetap berjalan seperti sebelumnya.
7. Model *incremental* dijalankan dengan dua inkremen yang cakupannya ditetapkan sejak awal. Model tersebut dipakai sebagai cara pengembangan dan tidak dievaluasi.
8. Pengujian *white box* dibatasi pada fungsi pemeriksaan hak akses, pembentukan catatan log aktivitas, dan pemulihan data terhapus. Pengujian kinerja dan uji penetrasi keamanan tidak dilakukan.
9. Perbandingan mengukur efektivitas pengelolaan aktivitas pengguna pada skenario yang diuji, bukan efisiensi operasional perusahaan maupun penurunan tingkat kesalahan operasional.
10. Penelitian tidak menilai kepatuhan perusahaan terhadap Undang-Undang Nomor 27 Tahun 2022 secara menyeluruh. Undang-undang tersebut hanya dirujuk untuk pencatatan dan penghapusan data pribadi pembeli.
11. Pemeriksaan progres oleh orang kedua sebelum progres tampil kepada pembeli tidak dikembangkan karena perusahaan menilai pemeriksaan tersebut tidak diperlukan.

## 1.6 Sistematika Pembahasan

Naskah skripsi ini disusun dalam tujuh bab sebagai berikut.

1. Bab 1 Pendahuluan memuat latar belakang penelitian, yaitu akun admin yang dipakai bersama serta perubahan dan penghapusan data yang tidak tertelusur dan tidak dapat dipulihkan pada PodoRukun Track. Bab ini juga memuat rumusan masalah, tujuan, manfaat, batasan masalah sebagai ruang lingkup penelitian, dan sistematika pembahasan.
2. Bab 2 Landasan Kepustakaan memuat penelitian terdahulu beserta kegunaannya bagi penelitian ini dan celah yang belum dikerjakan. Landasan teori meliputi profil perusahaan dan PodoRukun Track, pengembangan lanjut sistem informasi, RBAC, log aktivitas, SDLC dan model *incremental*, *interview-based discovery* dan analisis tematik, BPMN, *Heuristic Process Redesign*, UML, serta pengujian *white box*, *black box*, dan uji terima. Teori tersebut menjadi acuan analisis, perancangan, dan pengujian pada bab berikutnya.
3. Bab 3 Metodologi Penelitian menjelaskan tipe dan strategi penelitian, alur penelitian, serta subjek, lokasi, dan lingkungan penelitian. Bab ini juga menguraikan pelaksanaan setiap tahap, mulai dari identifikasi masalah, studi literatur, pengumpulan data, analisis kebutuhan, pengembangan inkremen, uji terima, dan analisis perbandingan sampai penarikan kesimpulan, beserta peralatan dan jadwal penelitian.
4. Bab 4 Analisis Kebutuhan menyajikan gambaran PodoRukun Track, model proses bisnis *as-is*, analisis permasalahan, rancangan ulang proses, dan proses bisnis usulan. Bab ini juga menetapkan aktor, peran, dan matriks hak akses, kebutuhan fungsional dan nonfungsional, pemodelan kebutuhan dengan *use case diagram* dan *use case scenario*, serta pembagian kebutuhan ke dalam dua inkremen. Hasil analisis permasalahan menjawab rumusan masalah pertama, dan seluruh hasil bab ini menjadi dasar perancangan pada Bab 5.
5. Bab 5 Perancangan dan Implementasi menyajikan rancangan dan hasil implementasi modul pengelolaan aktivitas pengguna per inkremen secara berurutan. Inkremen pertama mencakup akun per staf dan matriks hak akses, sedangkan inkremen kedua mencakup log aktivitas dan penghapusan yang dapat dipulihkan. Rancangan setiap inkremen memuat *class diagram*, *sequence diagram*, serta skema data beserta migrasinya, sedangkan hasil implementasinya memuat fitur yang terpasang di lingkungan uji dan bukti bahwa data lama tetap terbaca. Hasil bab ini menjawab rumusan masalah kedua.
6. Bab 6 Pengujian dan Analisis Perbandingan menyajikan hasil pengujian *white box* dan pengujian *black box* pada setiap inkremen, termasuk pengujian ulang fungsi lama, beserta hasil evaluasi inkremen. Bab ini juga menyajikan hasil uji terima oleh staf setiap peran dan hasil perbandingan sistem sebelum dan sesudah pengembangan berdasarkan ukuran keterlacakan tindakan ke orang, penolakan aksi di luar hak, cakupan log aktivitas, dan pemulihan penghapusan. Hasil pengujian, uji terima, dan perbandingan bersama-sama menjawab rumusan masalah ketiga.
7. Bab 7 Penutup memuat kesimpulan yang menjawab ketiga rumusan masalah secara berurutan serta saran yang disusun dari keterbatasan penelitian dan fitur yang berada di luar lingkup penelitian.
