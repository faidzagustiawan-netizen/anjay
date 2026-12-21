# BAB 1 PENDAHULUAN

<!--
Draf revisi mayor 21 Desember 2026: SDLC incremental, DSR dan FURPS dikeluarkan sesuai arahan terbaru; perincian perubahan pada cabang revisi.
Draf 14, 20 Desember 2026: telaah revisi batch 1 (Bimbingan/Telaah Revisi Batch 1 dan 3.md).
Draf 13, 19 Desember 2026: batasan 1 menyebut staf peserta uji penerimaan berasal dari Perusahaan A.
Draf 12, 6 Desember 2026: sistematika Bab 4 dan Bab 5 disesuaikan dengan siklus inkremen utuh (cek R18 saat dirakit).
Draf 11, 9 November 2026: sistematika pembahasan dipadatkan agar akhir bab tidak menyisakan halaman setengah kosong (R18).
Draf 10, 8 November 2026: penugasan staf per proyek dikeluarkan dari lingkup (keputusan penulis); pembatasan
hanya pada pemakaian fitur per bidang melalui peran. Paragraf masalah pertama, definisi operasional, Tabel 1.1,
manfaat, sistematika Bab 5 disesuaikan; batasan masalah no. 4 menyebut alasan (A7.8).
Draf 9, 8 November 2026: RM dan tujuan ditulis ulang mengikuti Panduan 3.4.1.2 dan alur penelitian
penggalian masalah kualitatif -> pengembangan -> validasi: RM 1 kondisi dan faktor penyebab (dijawab Bab 4),
RM 2 pengembangan yang kompatibel (Bab 5), RM 3 efektivitas berdasarkan pengujian dan perbandingan (Bab 6).
Draf 8, 8 November 2026: judul menjadi "Pengembangan Lanjut Modul Pengelolaan Aktivitas Pengguna ..." karena "*log* aktivitas"
hanya mewakili satu fitur; nama modul kini mencakup pengendalian akses, *log* aktivitas, dan pemulihan. Paragraf
penutup 1.1 memuat definisi operasional modul; RM 1, RM 3, tujuan 1, dan tujuan 3 menyebut pembatasan aksi sesuai peran
dan proyek; manfaat keilmuan dan sistematika Bab 5 memakai nama modul. Paragraf pembuka 1.1 ditulis ulang dengan
bahasa sederhana dan klaim yang sesuai sumber: IA-2 (hlm. 132), AC-2(9) (hlm. 22), AC-5 (hlm. 36), AU-2 (hlm. 66),
AU-3 (hlm. 67); "mensyaratkan/mewajibkan" dan "setiap kejadian" dibuang karena melebihi isi sumber.
Draf 7, 4 November 2026: revisi dosen pembimbing. Judul menjadi "Pengembangan Lanjut Modul Pengelolaan *Log* Aktivitas ...";
istilah audit diganti *log* aktivitas; rumusan masalah analisis kebutuhan dihapus (cukup di Bab 3) dan RM ditulis ulang
menjadi tiga pertanyaan penelitian (pengembangan, tingkat penerimaan, sejauh mana peningkatan kemampuan).
Draf 6, 4 November 2026: pembuka langsung dari kerangka NIST (Kim dipindah ke subbab 2.2.3); paragraf UU PDP diringkas ke masalah kedua;
sebaran akun admin dipisah: tiga akun operasional (satu per anak perusahaan) dan akun penguji (salinan 12 Oktober, Alat/analisis akun);
PodoRukun Track disamakan dengan nama pada judul; admin ditegaskan sebagai peran akun.
Draf 5, 30 Oktober 2026: wawancara lanjutan 26 Oktober (A7.x). Pembatasan hapus data milik sendiri dibatalkan (A7.12); pengawas = super admin (A7.3).
Draf 4, 29 Oktober 2026. Revisi Bu Faiz (penulisan dan teori) dan hasil kunjungan 1 (Lembar Konfirmasi Perusahaan.docx).
Lingkup diubah menjadi dua masalah: perusahaan menolak pemeriksaan progres oleh orang kedua (A2.2, A2.3, A4.2, A5.5),
sehingga masalah verifikasi progres, inkremen verifikasi, dan ukuran "progres terbit tanpa persetujuan" dikeluarkan.
Sitasi tanpa nomor halaman (revisi penulisan no. 10). Halaman sumber tetap tercatat di komentar draf sebelumnya:
Kim, et al. (2020) hlm. 165-166; NIST (2020) hlm. 22, 36, 66, 67, 132; Moh, et al. (2024) hlm. 219-220;
UU 27/2022 Pasal 31; Majid, Santoso dan Siswanto (2026) hlm. 1142, 1144, 1148-1149.
-->

## 1.1 Latar Belakang

Katalog kontrol keamanan dan privasi *Special Publication* (SP) 800-53 dari National Institute of Standards and Technology (NIST) menetapkan bahwa setiap pengguna sistem informasi memiliki identitas sendiri agar setiap tindakan dapat dikaitkan dengan orang yang melakukannya (NIST, 2020). Katalog tersebut hanya membolehkan akun bersama dengan syarat tertentu karena tindakan melalui akun tersebut sulit dikaitkan dengan pelakunya. Katalog yang sama menganjurkan pembagian tugas kepada orang atau peran yang berbeda untuk mengurangi risiko penyalahgunaan hak, serta pencatatan kejadian yang dianggap penting oleh organisasi, termasuk jenis kejadian, waktu, hasil, dan orang yang melakukannya.

Sistem Informasi Progres Konstruksi PT PodoRukun, yang selanjutnya disebut PodoRukun Track, adalah sistem informasi berbasis *website* dan aplikasi bergerak yang dipakai oleh tiga anak perusahaan PT PodoRukun. Ketiga anak perusahaan tersebut bertindak langsung sebagai pengembang perumahan. Melalui panel admin, tim teknis mencatat progres pembangunan dan foto dokumentasi, sedangkan bagian layanan pelanggan (*customer service*, CS) mencatat pembayaran dan penjualan unit. Pembayaran baru dicatat setelah bagian keuangan mencocokkannya dengan mutasi rekening di luar sistem. Progres yang sudah disimpan langsung tampil pada aplikasi pembeli dan memicu notifikasi aplikasi kepada pembeli unit yang bersangkutan.

Masalah pada sistem tersebut diidentifikasi dari dua sumber. Sumber pertama adalah salinan basis data PodoRukun Track per 12 Oktober 2026 beserta kode sumber sistem. Sumber kedua adalah wawancara dengan pengawas PT PodoRukun, yang mewakili ketiga anak perusahaan, pada kunjungan pertama 21 Oktober 2026 dan pada wawancara lanjutan 26 Oktober 2026 (Lampiran A). Kedua sumber menunjukkan dua masalah.

Masalah pertama adalah akun admin yang dipakai bersama. Seluruh staf operasional memakai satu peran yang sama, yaitu admin. Peran ini dapat memakai semua fitur pengisian data, termasuk mengubah dan menghapus progres, foto, dan pembayaran, tanpa membedakan bidang tim teknis dan CS. Dalam naskah ini, admin adalah nama peran akun pada sistem, bukan jabatan pegawai. Menurut pengawas, di setiap anak perusahaan satu akun admin dipakai bersama oleh empat orang, yaitu satu CS dan tiga anggota tim teknis, karena atasan tidak mewajibkan akun per orang. Basis data menunjukkan satu akun admin operasional untuk setiap anak perusahaan, sedangkan jumlah pemakainya berasal dari keterangan pengawas (Lampiran B). Moh, et al. (2024) mencatat bahwa banyak sistem dibangun dengan anggapan satu akun dipakai satu pengguna, padahal berbagi akun lazim terjadi. Pengawas juga menyatakan bahwa orang yang mengisi data secara keliru tidak dapat diketahui. Selain itu, data dapat diisi oleh staf dari bidang lain. Akibatnya, sistem tidak menegakkan pembagian tugas antarbidang dan tidak dapat menelusuri tindakan ke pelakunya. Akun per orang saja tidak menyelesaikan masalah ini selama setiap akun memegang hak yang sama.

Masalah kedua adalah perubahan dan penghapusan data yang tidak dapat ditelusuri maupun dipulihkan. *Log* aktivitas yang mulai berjalan pada Agustus 2026 hanya memuat catatan pembayaran, penjualan, dan pengguna. Perubahan progres dan foto tidak tercatat, sedangkan menurut pengawas pembaruan progres dilakukan dengan mengubah catatan progres yang sama. Perbandingan waktu pembuatan dan waktu perubahan terakhir menunjukkan bahwa 236 dari 410 catatan progres pernah diubah (Lampiran B). Nilai sebelumnya pada catatan tersebut tidak dapat diketahui lagi. Perubahan pembayaran dicatat tanpa nilai lama, dan 74 penghapusan pembayaran berlangsung permanen tanpa pencatatan nominal yang dihapus. Dari 74 penghapusan tersebut, 37 memiliki catatan pembuatan pada *log* aktivitas, dan 31 di antaranya (83,8%) terjadi kurang dari sehari setelah pembayaran dicatat. Pengawas menjelaskan bahwa penghapusan tersebut kemungkinan besar berasal dari uji coba atau salah input, tetapi jejaknya sulit ditelusuri ulang.

Catatan pembayaran terhubung dengan identitas pembeli sehingga termasuk data pribadi. Ketiadaan nilai lama dan nominal yang dihapus menyulitkan perusahaan membuktikan perekaman pemrosesan data pribadi yang diwajibkan Pasal 31 Undang-Undang Nomor 27 Tahun 2022 tentang Pelindungan Data Pribadi. Perusahaan belum pernah menerima keluhan pembeli. Menurut pengawas, penghapusan yang disengaja tidak pernah terjadi, tetapi keterangan ini tidak dapat dipastikan dari sistem karena pelakunya tidak dapat diketahui. Karena itu, masalah kedua diperlakukan sebagai risiko pengendalian. Pengawas menghendaki data yang terhapus dapat dipulihkan karena kesalahan sering baru disadari beberapa hari kemudian.

Penelitian terdahulu tentang sistem pemantauan pembangunan perumahan umumnya membangun sistem baru untuk menggantikan pelaporan manual atau pelaporan melalui aplikasi pesan (Wanita, et al., 2023; Herdiansah, et al., 2025; Suharso dan Rahman, 2026). Penelitian yang paling dekat dengan penelitian ini, yaitu Majid, Santoso dan Siswanto (2026), menerapkan kendali akses berbasis peran untuk mandor, staf konstruksi, dan pimpinan serta menyimpan riwayat laporan. Artikel tersebut tidak menjelaskan pencatatan nilai lama dan nilai baru pada setiap perubahan maupun pemulihan data terhapus. Penelitian yang ditelaah belum menerapkan ketiga pengendalian berikut secara bersama pada sistem yang sudah berjalan, yaitu akun per staf dengan hak per peran, *log* aktivitas dengan nilai lama dan nilai baru, serta pemulihan data. Kontribusi penelitian ini terletak pada penerapan ketiga pengendalian tersebut secara bersama pada sistem yang sudah berjalan beserta pengukurannya.

Berdasarkan kedua masalah, penelitian ini melakukan pengembangan lanjut modul pengelolaan aktivitas pengguna pada PodoRukun Track. Dalam penelitian ini, pengelolaan aktivitas pengguna meliputi tiga hal. Pertama, sistem membatasi fitur yang dapat dipakai setiap staf sesuai perannya melalui akun per staf dan matriks hak akses. Kedua, sistem mencatat setiap perubahan dan penghapusan data beserta pelaku, waktu, nilai lama, dan nilai baru dalam *log* aktivitas untuk entitas dan operasi yang ditetapkan pada analisis kebutuhan, seperti progres, foto, pembayaran, kepemilikan unit, dan akun staf. Ketiga, sistem memulihkan data yang terhapus. Pemulihan termasuk pengelolaan aktivitas pengguna karena membatalkan akibat penghapusan yang keliru, dan kebutuhan ini disampaikan oleh pengawas. Pembatasan aktivitas menjadi prasyarat pencatatan karena setiap catatan *log* aktivitas harus menunjuk orang, bukan akun bersama. Pengembangan dilakukan dengan model proses *incremental* dan dievaluasi di lingkungan uji. Keterkaitan setiap masalah dengan fitur, inkremen, kriteria uji, dan ukuran perbandingan dirangkum pada Tabel 1.1.

**Tabel 1.1 Keterkaitan masalah, fitur, dan ukuran keberhasilan**

| Masalah | Fitur | Inkremen | Kriteria uji | Ukuran perbandingan |
|---|---|---|---|---|
| Akun admin dipakai bersama sehingga pembagian tugas tidak tercermin dan tindakan tidak dapat ditelusuri ke orang | Akun per staf dan matriks hak akses | 1 | Setiap peran hanya menjalankan aksi sesuai matriks; aksi di luar bidang peran ditolak | Keterlacakan tindakan ke orang; penolakan aksi di luar hak |
| Perubahan dan penghapusan data tidak dapat ditelusuri maupun dipulihkan | *Log* aktivitas dengan nilai lama dan nilai baru untuk entitas dan operasi yang ditetapkan pada analisis kebutuhan; penghapusan yang dapat dipulihkan; *log* aktivitas hanya dapat dibaca pengawas | 2 | Setiap pasangan entitas dan operasi menghasilkan catatan *log* aktivitas yang lengkap; catatan *log* aktivitas tidak dapat diubah atau dihapus pengguna; data terhapus dapat dipulihkan selama masa simpan | Cakupan *log* aktivitas; pemulihan penghapusan |

Tabel 1.1 menunjukkan bahwa setiap masalah ditangani oleh satu inkremen. Inkremen pertama dikerjakan lebih dahulu karena *log* aktivitas pada inkremen kedua membutuhkan identitas perorangan dari akun per staf. Ukuran perbandingan pada kolom terakhir dipakai untuk menilai efektivitas pengelolaan aktivitas pengguna sebelum dan sesudah pengembangan.

## 1.2 Rumusan Masalah

Berdasarkan latar belakang tersebut, rumusan masalah penelitian ini adalah sebagai berikut.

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

1. Bagi PT PodoRukun, penelitian ini menghasilkan modul pengelolaan aktivitas pengguna yang sudah diuji. Pengawas dapat mengetahui staf yang mengubah atau menghapus data beserta nilai sebelum dan sesudahnya, serta memulihkan data yang terhapus secara keliru.
2. Bagi staf tim teknis dan CS, setiap staf memiliki akun sendiri dengan hak sesuai bidangnya sehingga tanggung jawab atas setiap data menjadi jelas.
3. Bagi keilmuan sistem informasi dan peneliti selanjutnya, penelitian ini menjadi rujukan pengembangan lanjut pengelolaan aktivitas pengguna pada sistem yang sudah berjalan, beserta ukuran efektivitas yang diturunkan dari kerangka pengendalian keamanan sistem informasi.

## 1.5 Batasan Masalah

Batasan masalah pada penelitian ini adalah sebagai berikut.

1. Penelitian dilakukan pada Sistem Informasi Progres Konstruksi PT PodoRukun yang dipakai tiga anak perusahaan. Data kebutuhan diperoleh dari pengawas yang mewakili ketiganya, sedangkan staf tim teknis dan CS yang dilibatkan pada uji penerimaan berasal dari Perusahaan A.
2. Pengembangan dan pengujian dilakukan di lingkungan uji dengan salinan basis data yang dianonimkan. Penerapan pada sistem produksi berada di luar lingkup penelitian.
3. Pengembangan hanya mencakup panel admin berbasis *website* dan layanan *backend*-nya. Aplikasi bergerak pembeli tidak diubah.
4. Pembatasan hak diterapkan pada fitur yang dapat dipakai peran tim teknis, CS, dan pengawas. Hak staf dibatasi menurut fitur, bukan menurut proyek, karena satu staf dapat memegang banyak proyek. Hak peran direksi dan *owner* untuk melihat data operasional tidak diubah, tetapi hak keduanya untuk membaca *log* aktivitas dan daftar akun dicabut dengan persetujuan pengawas. Hak peran pembeli tidak diubah.
5. *Log* aktivitas hanya mencakup entitas dan operasi yang ditetapkan pada analisis kebutuhan. Pemulihan hanya berlaku bagi data yang ditetapkan pada analisis kebutuhan dan dihapus dalam masa simpan. Data sebelum pengembangan tidak direkonstruksi.
6. Pengujian *white box* dibatasi pada fungsi pemeriksaan hak akses, pencatatan *log* aktivitas, dan pemulihan data. Pengujian kinerja dan uji penetrasi tidak dilakukan.
7. Efektivitas diukur pada skenario yang diuji, bukan pada efisiensi operasional perusahaan.
8. Undang-Undang Nomor 27 Tahun 2022 hanya dirujuk untuk pencatatan dan penghapusan data pribadi pembeli, bukan untuk menilai kepatuhan perusahaan secara menyeluruh.
9. Modul menyediakan akun perorangan bagi setiap staf. Kepatuhan staf untuk tidak memakai akun secara bersama pada sistem produksi bergantung pada kebijakan perusahaan dan berada di luar lingkup penelitian.

## 1.6 Sistematika Pembahasan

Naskah skripsi ini disusun dalam tujuh bab sebagai berikut.

1. Bab 1 Pendahuluan memuat latar belakang penelitian, rumusan masalah, tujuan, manfaat, batasan masalah sebagai ruang lingkup penelitian, dan sistematika pembahasan.
2. Bab 2 Landasan Kepustakaan memuat penelitian terdahulu beserta celah yang belum dikerjakan dan landasan teori yang menjadi acuan analisis, perancangan, dan pengujian, yaitu profil perusahaan dan PodoRukun Track, pengembangan lanjut sistem informasi, RBAC, *log* aktivitas, SDLC dan model *incremental*, *interview-based discovery* dan analisis tematik, BPMN, UML, kebutuhan nonfungsional berupa keamanan, keandalan, dan kompatibilitas, serta pengujian *white box*, *black box*, dan uji penerimaan.
3. Bab 3 Metodologi Penelitian menjelaskan tipe dan strategi penelitian, serta tahapan dan pelaksanaan setiap tahap penelitian.
4. Bab 4 Analisis Kebutuhan menyajikan model proses bisnis *as-is*, analisis awal dan pembagian inkremen, serta hasil analisis kebutuhan masing-masing inkremen, termasuk kebutuhan fungsional, nonfungsional, dan pemodelan kebutuhan. Hasil analisis permasalahan menjawab rumusan masalah pertama.
5. Bab 5 Perancangan dan Implementasi menyajikan rancangan, implementasi, dan evaluasi setiap inkremen. Rancangan memuat *class diagram*, *sequence diagram*, dan skema data, sedangkan hasil implementasi memuat fitur yang terpasang di lingkungan uji dan bukti bahwa data lama tetap terbaca. Hasil bab ini menjawab rumusan masalah kedua.
6. Bab 6 Pengujian dan Analisis Perbandingan menyajikan hasil pengujian *white box* dan *black box* setiap inkremen, termasuk pengujian ulang fungsi lama, hasil uji penerimaan oleh staf setiap peran, dan hasil perbandingan sistem sebelum dan sesudah pengembangan pada empat ukuran. Ketiga hasil tersebut menjawab rumusan masalah ketiga.
7. Bab 7 Penutup memuat kesimpulan atas ketiga rumusan masalah serta saran.

