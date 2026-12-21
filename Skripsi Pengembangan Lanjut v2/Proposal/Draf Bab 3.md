# BAB 3 METODOLOGI PENELITIAN

<!--
Draf 14, 20 Desember 2026: telaah revisi batch 3 (Bimbingan/Telaah Revisi Batch 1 dan 3.md).
Draf 13, 19 Desember 2026: 3.4, 3.7, dan 3.8 disesuaikan dengan pelaksanaan (peserta uji penerimaan dari Perusahaan A,
pencocokan dengan log dan rekaman layar, uji ulang dilaporkan terpisah, perbandingan lewat antarmuka pemrograman aplikasi).
Draf 16, 5 Desember 2026: disesuaikan dengan siklus inkremen utuh (arahan dosen 30 Nov). Gambar 3.1: kotak
Analisis Permasalahan (sekali, menjawab RM 1) ditambah; Analisis Kebutuhan masuk bingkai perulangan dan diawali
komunikasi dengan perusahaan pada setiap inkremen. 3.5 menjadi Analisis Permasalahan; 3.6.1 Analisis Kebutuhan
baru; Perancangan, Implementasi, Pengujian, Evaluasi menjadi 3.6.2-3.6.5. Tabel 3.3 diberi catatan fungsi kode.
3.6.5 memuat langkah penyerahan, kriteria selesai, dan perlakuan hasil evaluasi. Jadwal 3.10 memuat tanggal nyata
inkremen 1. Gambar lama di Gambar/Lama/Gambar 3.1 Alur penelitian - sebelum 5 Des.*.
Draf 15, 9 November 2026 (tinjauan): kasus uji per pasangan Tabel 4.9 (3.6.3); peserta UAT dan penanda hasil pengganti (3.7); protokol perbandingan dan status pengamatan pembeli (3.8); jadwal bimbingan.
Draf 14, 9 November 2026: 3.1 dipadatkan; definisi formatif dan sumatif dipindah ke subbab 2.2.5; rujukan 2.2.x disesuaikan dengan penomoran baru Bab 2.
Draf 13, 9 November 2026: paragraf penjelas Gambar 3.1 dipindah sebelum gambar agar halaman pembuka bab tidak setengah kosong (R18).
Draf 12, 8 November 2026: disusun ulang satu subbab per tahap Gambar 3.1 (pola skripsi Nabil, Panduan 3.4.3
membebaskan susunan subbab). Tipe dan strategi ke pembuka bab; subjek dan kunjungan ke 3.4; lingkungan uji dan
peralatan ke 3.6.2. Nomor tabel: peralatan 3.2, white box 3.3, uji penerimaan 3.4, ukuran 3.5, dasar ukuran 3.6.
Draf 11, 8 November 2026: dasar design science pada 3.2 (Peffers, et al., 2007, hlm. 52, 56; Venable, Pries-Heje dan
Baskerville, 2016, hlm. 78, 80-81); dasar sequence diagram untuk menyisipkan kendali pada 3.8.1 (Ayala-Rivera hlm. 2, 7).
Draf 10, 8 November 2026: penugasan staf per proyek dikeluarkan: 3.8, black box, Tabel 3.2, UT-02 lama dihapus
(UT-03/04 menjadi UT-02/03), Tabel 3.4 dan 3.5, skenario perbandingan menjadi empat, jadwal inkremen 1.
Draf 9, 8 November 2026: pemetaan RM baru (RM 1 kondisi dan faktor penyebab, RM 2 pengembangan, RM 3 efektivitas)
pada 3.8, 3.9, 3.10, dan 3.11. Penguatan unsur penelitian: analisis tematik data wawancara (3.6), issue register
dari hasil analisis tematik (3.7), konfirmasi akhir faktor penyebab kepada pengawas (3.9), dan penelusuran faktor
penyebab sampai bukti pengujian sebagai dasar menilai efektivitas (3.11).
Draf 8, 8 November 2026: judul baru; artefak (3.1) dan pengantar 3.8 menyebut modul pengelolaan aktivitas pengguna.
Draf 7, 4 November 2026: alasan platform tidak dipilih ulang (3.8.2); kriteria lulus 100% ditetapkan peneliti, bukan disepakati perusahaan (3.10).
Draf 6, 4 November 2026: dasar satu narasumber, kolom Tabel 3.4 menjadi kriteria lulus, catatan sifat perbandingan, jadwal inkremen 1 dua minggu.
Draf 5, 30 Oktober 2026: wawancara lanjutan 26 Oktober (A7.x). Pembatasan hapus data milik sendiri dibatalkan (A7.12); pengawas = super admin (A7.3).
Draf 4, 29 Oktober 2026. Subbab disusun ulang satu subbab per kotak Gambar 3.1 baru (satu kolom, label umum):
Identifikasi Masalah = 3.4; Studi Literatur = 3.5; Pengumpulan Data = 3.6; Analisis Kebutuhan = 3.7;
Perancangan, Implementasi, Pengujian, Evaluasi Inkremen = 3.8.1-3.8.4; Uji Penerimaan = 3.9;
Analisis Perbandingan = 3.10; Penarikan Kesimpulan = 3.11. Etika dilebur ke 3.6. Rujukan Bab 2 memakai nomor 2.2.x.
Draf 3: revisi teori Bu Faiz no. 4, 7-12; lingkup dua masalah dan dua inkremen sesuai hasil kunjungan 1.
-->

Bab ini menguraikan cara penelitian dilaksanakan, mulai dari identifikasi masalah sampai penarikan kesimpulan. Penelitian ini bertipe implementatif dengan pendekatan pengembangan lanjut pada bidang Pengembangan Sistem Informasi. Strateginya adalah pembuatan artefak teknologi informasi berupa modul pengelolaan aktivitas pengguna yang ditambahkan pada sistem yang sudah berjalan, yaitu PodoRukun Track. Tipe ini dipilih karena kasus penelitian memenuhi dua syarat pada Panduan Skripsi Filkom, yaitu sistem informasi berbasis perangkat lunak sudah dipakai dalam proses bisnis perusahaan dan terdapat sedikitnya dua masalah pada proses tersebut yang dapat diperbaiki (Tabel 1.1).

## 3.1 Tahapan Penelitian

Penelitian dilaksanakan dalam dua belas tahap yang urutannya ditunjukkan pada Gambar 3.1. Empat tahap pertama, yaitu identifikasi masalah, studi literatur, pengumpulan data, dan analisis permasalahan, dikerjakan satu kali karena menghasilkan kondisi dan faktor penyebab yang menjadi dasar kedua inkremen. Lima tahap di dalam bingkai putus-putus, yaitu analisis kebutuhan, perancangan, implementasi, pengujian, dan evaluasi inkremen, diulang untuk setiap inkremen sesuai model *incremental* pada subbab 2.2.7 dan pembagian inkremen pada Tabel 1.1. Dengan demikian, kebutuhan setiap inkremen dianalisis di dalam siklus inkremen tersebut.

Siklus inkremen memiliki dua titik keputusan. Titik keputusan pertama menentukan apakah hasil inkremen diterima pengawas. Inkremen yang belum diterima diperbaiki di dalam siklus yang sama, dimulai dari tahap yang terdampak, sesuai alur proses iteratif pada subbab 2.2.7. Pada Gambar 3.1, panah perbaikan diarahkan ke awal siklus, sedangkan tahap yang tidak terdampak dapat dilewati. Titik keputusan kedua menentukan apakah inkremen yang sudah diterima merupakan inkremen terakhir. Bila belum, penelitian beralih ke analisis kebutuhan inkremen berikutnya. Setelah inkremen terakhir diterima, penelitian berlanjut ke uji penerimaan, analisis perbandingan, dan penarikan kesimpulan. Setiap tahap diuraikan pada subbab 3.2 sampai 3.9.

Urutan tersebut mengikuti aktivitas *design science research* pada subbab 2.2.5 dengan titik awal berupa masalah. Identifikasi masalah, pengumpulan data, dan analisis permasalahan sejalan dengan identifikasi masalah, sedangkan analisis kebutuhan setiap inkremen sejalan dengan penetapan tujuan solusi. Pengembangan inkremen sejalan dengan perancangan, pengembangan, dan demonstrasi, sedangkan uji penerimaan dan analisis perbandingan sejalan dengan evaluasi. Aktivitas komunikasi diwujudkan dalam naskah skripsi ini. Sesuai pembagian evaluasi pada subbab 2.2.5, pengujian setiap inkremen berperan sebagai evaluasi formatif, sedangkan uji penerimaan dan analisis perbandingan berperan sebagai evaluasi sumatif. Seluruh evaluasi dilakukan di lingkungan uji sehingga bersifat artifisial, tetapi uji penerimaan melibatkan staf yang memakai sistem sehari-hari.

**Gambar 3.1 Alur penelitian**

![Alur penelitian](Gambar/Gambar 3.1 Alur penelitian.png){lebar=8.3cm}

## 3.2 Identifikasi Masalah

Masalah diidentifikasi dengan menelaah sistem yang sedang dipakai perusahaan melalui dua kegiatan berikut.

1. Penelaahan basis data dilakukan dengan menelusuri salinan basis data per 12 Oktober 2026 menggunakan skrip untuk mengukur pemakaian akun, cakupan catatan *log* aktivitas, perubahan progres, dan penghapusan data. Hasilnya disajikan sebagai angka agregat tanpa data pribadi pada Lampiran B.
2. Penelaahan dokumen dan kode sistem dilakukan atas dokumen skema basis data (DatabaseSchema.md), spesifikasi antarmuka pemrograman aplikasi (*application programming interface*, API; APISpecification.md), dan arsitektur sistem (SystemArchitecture.md) untuk memahami struktur data, antarmuka layanan, serta pengendalian akses dan pencatatan *log* aktivitas. Isinya dicocokkan dengan kode sumber dan salinan basis data untuk memastikan kondisi implementasi serta menentukan bagian sistem yang perlu diubah untuk fitur baru.

Setiap temuan dibedakan menjadi fakta, yaitu yang langsung terbaca dari data atau kode, dan indikasi, yaitu pola yang mengarah pada kesalahan tetapi belum membuktikannya. Keluaran tahap ini berupa temuan awal masalah dan daftar bagian sistem berjalan yang perlu diubah.

## 3.3 Studi Literatur

Studi literatur menelusuri buku, standar, dan artikel jurnal yang berkaitan dengan temuan awal masalah. Buku dipakai untuk model proses, penemuan proses, pemodelan, dan pengujian. Standar dipakai untuk kontrol identitas, hak akses, dan catatan *log* aktivitas, sedangkan artikel jurnal dipakai sebagai penelitian terdahulu pembanding. Keluaran tahap ini berupa penelitian terdahulu dan landasan teori pada Bab 2.

## 3.4 Pengumpulan Data

Data dikumpulkan dari subjek penelitian, yaitu PT PodoRukun beserta tiga anak perusahaannya yang bertindak langsung sebagai pengembang perumahan dan memakai PodoRukun Track. PT PodoRukun sebagai perusahaan induk mewakili ketiganya karena pengawasnya mengawasi ketiga anak perusahaan dan memantau catatan *log* aktivitas.

Penelitian melibatkan PT PodoRukun dalam tiga kunjungan. Kunjungan pertama pada 21 Oktober 2026 berisi wawancara konfirmasi proses bisnis yang berjalan dan kebutuhan. Kunjungan kedua pada 15 Desember 2026 berisi evaluasi inkremen pertama oleh pengawas, lalu wawancara kebutuhan inkremen kedua dilaksanakan sesudah evaluasi tersebut selesai. Kunjungan ketiga pada 19 Desember 2026 berisi evaluasi inkremen kedua oleh pengawas dan uji penerimaan oleh pengawas serta staf tim teknis dan CS dari Perusahaan A. Di antara kunjungan pertama dan kedua, rancangan usulan dibahas bersama pengawas dalam wawancara luring lanjutan pada 26 Oktober 2026. Pada wawancara tersebut, pengawas menyatakan bahwa kunjungan kedua dan ketiga mundur dari rencana bulan November 2026 (Lampiran A, butir A7.13).

Data dikumpulkan untuk mengonfirmasi temuan awal dan memperoleh keterangan proses bisnis yang tidak tercatat dalam sistem. Temuan penelaahan dipakai untuk menyusun draf BPMN *as-is* bagi tiga proses kunci, yaitu pelaporan progres, pencatatan pembayaran, serta koreksi dan penghapusan data. Draf matriks hak akses saat ini juga disusun dari kode pembatasan akses. Kedua draf dibawa ke kunjungan pertama untuk dikonfirmasi oleh pengawas PT PodoRukun.

Wawancara dilaksanakan dengan *interview-based discovery* (subbab 2.2.8). Narasumbernya adalah pengawas yang mewakili Perusahaan A, B, dan C karena pengawas mengetahui pembagian tugas pada ketiga perusahaan. Keterangan satu narasumber ditriangulasi dengan bukti yang tidak bergantung pada ingatan narasumber, yaitu penelaahan basis data dan kode sistem, sesuai anjuran pada subbab 2.2.8 untuk memadukan metode penemuan proses. Keterangan yang tidak dapat dicocokkan dengan bukti sistem diberi tanda dan dilaporkan sebagai keterbatasan. Instrumennya adalah lembar konfirmasi pada Lampiran A, yang memuat bagian terstruktur berupa daftar pertanyaan dan kolom catatan untuk keterangan di luar daftar pertanyaan. Alur pelaporan progres dan pencatatan pembayaran ditelusuri dengan arah maju, yaitu dari pekerjaan di lapangan atau bukti pembayaran sampai data tampil kepada pembeli. Pengelompokan pertanyaan beserta dasar penyusunannya ditunjukkan pada Tabel 3.1.

**Tabel 3.1 Kelompok pertanyaan wawancara kunjungan 1**

| Bagian | Isi pertanyaan | Dasar penyusunan |
|---|---|---|
| A.1 Pembagian tugas dan pemakaian akun | Pengguna akun admin, pengisi setiap jenis data, cara mengetahui pelaku salah isi, alasan akun dipakai bersama, dan alur pencocokan pembayaran | Pelaku dan pembagian tugas dalam penemuan proses |
| A.2 Pemeriksaan progres | Alur progres dari lapangan sampai tampil kepada pembeli, kebutuhan pemeriksaan orang kedua, alasan perubahan setelah tampil, dan kasus progres keliru | Penelusuran arah maju dan keadaan pengecualian |
| A.3 Perubahan dan penghapusan data | Kejadian data berubah atau terhapus, kewenangan menghapus, kebutuhan pemulihan dan masa simpan, pembaca catatan *log* aktivitas, dan penyebab penghapusan cepat | Keadaan pengecualian dan pertanyaan bebas konteks tentang pemahaman persoalan |
| A.4 Pernyataan atas masalah | Kesesuaian temuan basis data dengan keadaan perusahaan | Konfirmasi temuan berbasis bukti kepada pakar domain |
| A.5 Konfirmasi kondisi saat ini dan arah perbaikan | Kesesuaian draf BPMN *as-is* dan matriks hak akses saat ini, bidang yang memakai sistem, kewenangan menghapus dan memulihkan, serta pengelola akun | Konfirmasi model dalam daur wawancara dan pertanyaan bebas konteks tentang pemangku kepentingan |
| A.6 Kesediaan terlibat | Pembahasan rancangan usulan (dilaksanakan sebagai wawancara luring lanjutan, kode A7), kunjungan kedua dan ketiga, serta pemakaian salinan basis data | Kesepakatan pelaksanaan penelitian |

Keterangan: A.1 sampai A.6 = kode bagian pertanyaan pada lembar wawancara di Lampiran A.

Bagian A.5 diajukan setelah bagian A.1 sampai A.4 agar jawaban narasumber tidak dipengaruhi draf yang dibawa peneliti. Keluaran tahap ini berupa jawaban wawancara, konfirmasi draf *as-is*, arah perbaikan, dan kesediaan perusahaan untuk terlibat pada tahap berikutnya.

Jawaban wawancara dianalisis dengan analisis tematik (subbab 2.2.9) untuk menjawab rumusan masalah pertama. Catatan wawancara kunjungan pertama dan wawancara lanjutan dibaca berulang kali, lalu setiap keterangan tentang pemakaian akun, pembagian tugas, serta perubahan dan penghapusan data diberi kode. Kode awal disusun secara teoretis dari kendali pada subbab 2.2.3 dan 2.2.4, yaitu identitas unik, pemisahan tugas, hak minimum, dan pencatatan kejadian. Kode baru tetap ditambahkan bila keterangan narasumber tidak tercakup oleh kode awal. Kode yang serupa dikelompokkan menjadi tema kondisi dan tema faktor penyebab, lalu setiap tema dicocokkan dengan bukti dari penelaahan basis data dan kode sistem. Tema yang didukung bukti sistem dicatat sebagai fakta, sedangkan tema yang hanya bersumber dari keterangan narasumber dicatat sebagai indikasi. Tema dan rumusan faktor penyebab dikonfirmasi kembali kepada pengawas sebelum dituangkan ke dalam *issue register* pada Bab 4. Keluaran analisis ini berupa daftar kondisi dan faktor penyebab lemahnya pengelolaan aktivitas pengguna beserta kode jawaban wawancara dan bukti sistem yang mendukungnya.

Pengawas berperan ganda dalam penelitian ini. Pengawas menjadi satu-satunya narasumber, termasuk sumber keterangan tentang kebijakan akun dari atasan. Pada rancangan usulan, pengawas juga menjadi satu-satunya pemegang hak membaca *log* aktivitas dan memulihkan data. Selain itu, pengawas menilai hasil setiap inkremen, menjadi peserta uji penerimaan, dan menilai apakah faktor penyebab sudah teratasi. Peran ganda ini berisiko memengaruhi keterangan narasumber tentang faktor penyebab, arah rancangan, dan penilaian hasil. Risiko tersebut dikendalikan dengan empat cara. Pertama, keterangan narasumber ditriangulasi dengan penelaahan basis data dan kode sistem. Kedua, setiap tema diberi status fakta atau indikasi sehingga keterangan yang tidak didukung bukti sistem dapat dibedakan. Ketiga, masalah yang menjadi dasar rancangan harus tetap didukung oleh tema berstatus fakta, sedangkan tema berstatus indikasi hanya dipakai sebagai penjelas. Keempat, hasil pengembangan juga dibuktikan dengan kasus uji otomatis, pencocokan dengan *log* aktivitas dan rekaman layar, serta analisis perbandingan yang tidak bergantung pada penilaian pengawas. Ketergantungan pada satu narasumber tetap dilaporkan sebagai keterbatasan penelitian.

Pengumpulan data dilakukan dengan izin perusahaan. Salinan basis data diambil pada 12 Oktober 2026 dan dianonimkan sebelum dipakai untuk pengembangan dan pengujian. Salinan tersebut hanya dipakai di lingkungan lokal peneliti, tidak dibagikan kepada pihak lain, dan tidak disimpan di repositori publik. Anonimisasi dilakukan dengan skrip yang mengganti nama, surel, nomor telepon, kata sandi, token, serta identitas perusahaan dan proyek. Angka, tanggal, status, dan foto bangunan tidak diubah agar pola data tetap dapat dianalisis. Nama ketiga anak perusahaan disamarkan. Perlakuan ini mengikuti kewajiban pemrosesan data pribadi yang akurat, aman, dan dapat dipertanggungjawabkan dalam Undang-Undang Nomor 27 Tahun 2022.

## 3.5 Analisis Permasalahan

Analisis permasalahan disusun dari hasil penelaahan dan wawancara melalui empat langkah berikut.

1. Menetapkan model BPMN *as-is* berdasarkan konfirmasi pengawas.
2. Mencatat kondisi dan faktor penyebab hasil analisis tematik dalam *issue register* beserta bukti dan dampaknya.
3. Merumuskan solusi dengan *Heuristic Process Redesign* (subbab 2.2.11). Tujuan kinerja ditetapkan pada dimensi kualitas, lalu setiap isu dipasangkan dengan heuristik *split responsibilities* atau *control addition* dan dengan kontrol pada subbab 2.2.3 dan 2.2.4 yang belum terpenuhi.
4. Memodelkan proses bisnis usulan (*to-be*) dari solusi yang dirumuskan, lalu membagi solusi ke dalam inkremen.

Model *to-be* dibahas bersama pengawas dalam wawancara luring lanjutan. Pembahasan ini menjadi tahap *evaluate* atas skenario rancangan ulang. Keluaran tahap ini berupa kondisi dan faktor penyebab yang menjawab rumusan masalah pertama, model proses bisnis usulan, dan pembagian inkremen. Keluaran tersebut disajikan pada Bab 4 dan menjadi dasar analisis kebutuhan setiap inkremen.

## 3.6 Pengembangan Inkremen

Pengembangan modul pengelolaan aktivitas pengguna dibagi menjadi dua inkremen sesuai Tabel 1.1. Inkremen pertama mengerjakan akun per staf dan matriks hak akses. Inkremen kedua mengerjakan *log* aktivitas dengan nilai lama dan nilai baru, penghapusan yang dapat dipulihkan, dan tampilan catatan *log* aktivitas bagi pengawas. Setiap inkremen menjalankan lima tahap yang diuraikan pada subbab 3.6.1 sampai 3.6.5. Kelima tahap tersebut mewujudkan aktivitas model *incremental*, yaitu komunikasi dan perencanaan pada analisis kebutuhan, pemodelan pada analisis kebutuhan dan perancangan, konstruksi pada implementasi dan pengujian, serta penyerahan pada evaluasi inkremen. Hasil perancangan dan implementasi kedua inkremen menjawab rumusan masalah kedua.

### 3.6.1 Analisis Kebutuhan

Analisis kebutuhan setiap inkremen diawali komunikasi dengan perusahaan. Pada inkremen pertama, komunikasi dilakukan melalui kunjungan pertama dan wawancara lanjutan. Pada inkremen kedua, komunikasi dilakukan melalui wawancara kebutuhan sesudah inkremen pertama dievaluasi, sehingga kebutuhan inkremen kedua dapat diperbarui berdasarkan pengalaman pengawas memakai hasil inkremen pertama. Bab 4 memuat kebutuhan kedua inkremen secara menyeluruh, sedangkan perincian dan perubahannya pada setiap inkremen dimuat pada subbab 5.1.1 dan 5.2.1. Hasil komunikasi diolah melalui tiga langkah berikut.

1. Mengidentifikasi aktor dan peran yang terlibat pada inkremen tersebut, lalu menyusun atau memperbarui matriks hak akses.
2. Menyusun kebutuhan fungsional dan nonfungsional, termasuk perlakuan data lama yang tersentuh inkremen tersebut, seperti pemetaan akun admin ke peran baru.
3. Memodelkan kebutuhan dengan *use case diagram* dan *use case scenario* (subbab 2.2.12).

Perencanaan inkremen dilakukan pada tahap ini dengan menetapkan kebutuhan yang dikerjakan, kebutuhan yang ditunda ke inkremen berikutnya, dan skenario demo untuk tahap evaluasi. Keluaran tahap ini berupa kebutuhan inkremen yang disepakati dengan pengawas.

### 3.6.2 Perancangan

Rancangan disusun dengan pendekatan berorientasi objek melalui *class diagram* dan *sequence diagram* untuk alur utama (subbab 2.2.12), serta rancangan skema data beserta migrasinya. *Sequence diagram* juga dipakai untuk menentukan titik pemeriksaan hak akses dan pencatatan *log* aktivitas pada alur yang sudah ada, sebagaimana kendali keamanan disisipkan ke rancangan sistem berjalan pada penelitian terdahulu (subbab 2.1). Rancangan harus menjaga kompatibilitas dengan data dan antarmuka pemrograman yang sudah ada. Keluaran tahap ini berupa dokumen rancangan inkremen.

### 3.6.3 Implementasi

Kode ditulis dengan teknologi yang sudah dipakai sistem, yaitu Fastify dan Drizzle ORM pada *backend*, PostgreSQL sebagai basis data, serta React pada panel admin. Platform ini tidak dipilih ulang karena kedua fitur dibangun di dalam sistem yang sedang berjalan. Pemeriksaan hak akses dan pencatatan *log* aktivitas harus berada pada layanan dan basis data yang sama dengan data yang dilindunginya sehingga teknologi lain justru akan memisahkan fitur dari data dan kode lama. Keutuhan data dan fungsi lama dibuktikan dengan menjalankan migrasi skema pada salinan data lama, lalu membandingkan jumlah baris, relasi antartabel, dan total pembayaran per kepemilikan sebelum dan sesudah migrasi.

Hasil pengembangan tidak dipasang pada sistem produksi perusahaan. Implementasi, pengujian, uji penerimaan, dan analisis perbandingan dilakukan di lingkungan uji (*staging*) yang menjalankan salinan kode sistem dan salinan basis data per 12 Oktober 2026 yang telah dianonimkan. Keputusan penerapan pada sistem produksi berada di luar lingkup penelitian (subbab 1.5).

Implementasi dan pengujian dikerjakan pada satu komputer pengembang dengan teknologi aplikasi yang sama dengan sistem yang berjalan agar hasil pengembangan dapat dipasang pada sistem yang berjalan tanpa mengganti teknologi. Perangkat keras dan perangkat lunak yang dipakai ditunjukkan pada Tabel 3.2.

**Tabel 3.2 Peralatan penelitian**

| Jenis | Spesifikasi |
|---|---|
| Perangkat keras | Lenovo LOQ 15APH8, AMD Ryzen 5 7640HS, RAM 16 GB |
| Sistem operasi | Windows 11 Home 64-bit |
| *Backend* | Node.js 25.5.0, Fastify 5.8.5, Drizzle ORM 0.45.2, BullMQ 5.79.0 |
| Basis data | PostgreSQL 18.4 |
| Antrean tugas | Redis 7.4 (dijalankan dengan Docker) |
| Panel admin | React 19.2.6, Vite 8.0.16 |
| Pengujian | Vitest 3.2.6 |
| Pemodelan | Camunda Modeler (BPMN 2.0), PlantUML (UML 2.5), draw.io |
| Pengelolaan kode | Git 2.52.0 |

Versi teknologi aplikasi pada Tabel 3.2 mengikuti versi yang dipakai sistem saat penelitian dimulai dan dicocokkan ulang ketika implementasi inkremen pertama dilaksanakan. Keluaran tahap ini berupa kode yang terpasang di lingkungan uji.

### 3.6.4 Pengujian

Pengujian setiap inkremen terdiri atas pengujian *white box* dan pengujian *black box*.

1. Pengujian *white box* (subbab 2.2.14) dilakukan dengan teknik jalur dasar pada tiga fungsi yang menentukan boleh tidaknya suatu tindakan dan terekam tidaknya tindakan tersebut. Ketiga fungsi tersebut beserta keputusan yang diuji ditunjukkan pada Tabel 3.3. Untuk setiap fungsi, peneliti menggambar graf alir dari kode hasil implementasi, menghitung kompleksitas siklomatis dengan Persamaan 2.1 dan memeriksanya dengan Persamaan 2.2, menentukan jalur independen, dan menyusun satu kasus uji untuk setiap jalur.
2. Pengujian *black box* (subbab 2.2.15) dilakukan sebagai satu pengujian atas seluruh kebutuhan fungsional. Kasus ujinya disusun untuk setiap kebutuhan fungsional dengan *equivalence partitioning* untuk kombinasi peran dan aksi, serta *boundary value analysis* untuk batas masa simpan data terhapus. Kasus uji mencakup aksi di luar hak, penghapusan data di luar bidang, upaya mengubah atau menghapus catatan *log* aktivitas, dan pemulihan data. Setiap pasangan entitas dan operasi pada Tabel 4.9 diuji dengan sedikitnya satu kasus uji yang memeriksa kelengkapan catatan *log* aktivitasnya. Kasus uji *black box* juga mencakup pengujian regresi, yaitu pengujian ulang atas fungsi yang sudah ada sebelum pengembangan, termasuk antarmuka pemrograman yang dibaca aplikasi pembeli, serta fungsi hasil inkremen sebelumnya. Pengujian regresi memastikan penambahan modul tidak mengubah perilaku fungsi tersebut sesuai KNF-03. Salah satu fungsi lama tersebut adalah pembatasan data per perusahaan, yang harus tetap berlaku sesudah hak setiap peran ditambahkan. Pada inkremen kedua, seluruh kasus uji inkremen pertama dijalankan kembali.

**Tabel 3.3 Fungsi yang diuji dengan pengujian *white box***

| Fungsi | Inkremen | Keputusan yang diuji | Akibat bila keputusan keliru |
|---|---|---|---|
| Pemeriksaan hak akses | 1 | Peran pengguna memiliki hak atas aksi pada modul data; data berada pada perusahaan pengguna | Staf menjalankan aksi di luar haknya atau mengakses data perusahaan lain |
| Pembentukan catatan *log* aktivitas | 2 | Jenis operasi; entitas termasuk yang dicatat dalam *log* aktivitas; terdapat nilai yang berubah | Perubahan tidak tercatat atau nilai lama hilang |
| Pemulihan data terhapus | 2 | Data terhapus ditemukan; data masih dalam masa simpan; pengguna berhak memulihkan | Data hilang permanen atau dipulihkan oleh pengguna yang tidak berhak |

Ketiga fungsi tersebut dipilih karena keputusan di dalamnya, terutama cabang penolakan, jarang terpicu pada pemakaian biasa sehingga dapat lolos dari pengujian yang hanya melihat masukan dan keluaran. Pengujian jalur dasar memastikan setiap cabang tersebut dijalankan sedikitnya satu kali. Keputusan pada Tabel 3.3 diturunkan dari kriteria uji pada Tabel 1.1 dan dapat bertambah sesuai kebutuhan yang ditetapkan pada analisis kebutuhan setiap inkremen. Satu fungsi pada Tabel 3.3 dapat diwujudkan oleh beberapa fungsi pada kode hasil implementasi. Bila demikian, setiap fungsi kode yang menjalankan keputusan tersebut diuji dengan teknik yang sama. Graf alir dan perhitungannya disajikan pada Bab 6.

Seluruh kasus uji dijalankan otomatis dengan Vitest sehingga status lulus atau gagal dihasilkan oleh penjalan uji (*test runner*), bukan oleh penilaian peneliti. Inkremen dinyatakan lulus bila seluruh kasus uji *white box* dan *black box* lulus. Bila ada kasus uji yang gagal, kode diperbaiki, lalu kasus uji tersebut dijalankan ulang sampai lulus. Cacat yang ditemukan beserta perbaikannya dilaporkan pada Bab 6. Keluaran tahap ini berupa tabel hasil pengujian dan tangkapan layar hasil eksekusi Vitest di terminal sebagai bukti bahwa pengujian benar-benar dijalankan.

### 3.6.5 Evaluasi Inkremen

Evaluasi inkremen merupakan tahap penyerahan hasil inkremen kepada perusahaan. Inkremen pertama dievaluasi pengawas pada kunjungan kedua karena inkremen tersebut menjadi produk inti bagi inkremen berikutnya. Inkremen kedua dievaluasi pengawas pada kunjungan ketiga sebelum uji penerimaan. Evaluasi ini berupa peragaan dan bersifat formatif, sedangkan pemakaian langsung oleh pengguna dinilai pada uji penerimaan (subbab 3.7). Evaluasi dilaksanakan melalui tiga langkah berikut.

1. Peneliti memperagakan skenario demo yang disusun dari kebutuhan inkremen di lingkungan uji, lalu pengawas menilai setiap skenario sebagai sesuai atau tidak sesuai.
2. Pengawas menjawab pertanyaan evaluasi tentang kesesuaian hasil inkremen dengan kebutuhan perusahaan.
3. Pengawas memberikan kesimpulan berupa diterima, diterima dengan perubahan, atau belum diterima.

Inkremen dinyatakan diterima bila seluruh skenario dinilai sesuai, seluruh kasus uji lulus, dan pengawas menerima hasilnya. Bila pengawas meminta perubahan, perubahan tersebut dikerjakan dan dikonfirmasi sebelum inkremen dinyatakan diterima. Hasil evaluasi menentukan tahap yang diulang sebagai berikut.

1. Bila sistem tidak sesuai dengan kebutuhan yang disepakati, sistem diperbaiki pada inkremen yang sama, lalu diuji ulang dan didemonstrasikan ulang pada skenario terkait.
2. Bila pengawas meminta perubahan dalam lingkup kebutuhan inkremen, perubahan dikerjakan pada inkremen yang sama, lalu dikonfirmasi kepada pengawas. Perubahan tersebut dapat menyangkut isi matriks hak akses, daftar pasangan entitas dan operasi yang dicatat, tampilan *log* aktivitas, atau masa simpan.
3. Bila pengawas menyampaikan kebutuhan baru di luar lingkup inkremen, kebutuhan tersebut dicatat sebagai bahan analisis kebutuhan inkremen berikutnya.
4. Bila kebutuhan inkremen ternyata keliru dipahami, inkremen diulang dari tahap analisis kebutuhan.

Perubahan yang benar-benar terjadi setelah evaluasi, atau pernyataan bahwa tidak ada perubahan beserta alasannya, dilaporkan pada Bab 5. Setiap inkremen juga ditelaah pembimbing, dan masukannya dicatat pada lembar bimbingan. Inkremen yang belum diterima tidak diteruskan ke inkremen berikutnya sebelum perbaikan pada butir 1, 2, atau 4 selesai dan pengawas menerima hasilnya. Inkremen yang sudah diterima dan belum merupakan inkremen terakhir dilanjutkan ke analisis kebutuhan inkremen berikutnya. Setelah inkremen terakhir diterima, penelitian berlanjut ke uji penerimaan.

## 3.7 Uji Penerimaan

Uji penerimaan menjadi bagian dari jawaban rumusan masalah ketiga dan dilaksanakan pada kunjungan ketiga. Pesertanya adalah satu staf tim teknis dan satu staf CS dari Perusahaan A serta pengawas yang mewakili ketiga perusahaan. Staf dari satu perusahaan dipakai karena ketiga perusahaan menggunakan sistem, peran, dan matriks hak akses yang sama, sedangkan perbedaan antarperusahaan hanya terletak pada data yang dapat dilihat. Pembatasan data per perusahaan tersebut diperiksa dengan kasus uji *black box* dan satu skenario pada setiap peran staf. Tidak terlibatnya staf Perusahaan B dan C dilaporkan sebagai keterbatasan uji penerimaan. Setiap peserta menjalankan skenario sesuai tugasnya di lingkungan uji dan menilai kesesuaian perilaku sistem dengan kebutuhan. Setiap skenario berisi aksi yang menjadi hak peran tersebut dan aksi yang harus ditolak.

Instrumen uji penerimaan disusun dengan menghubungkan setiap kebutuhan pada Bab 4 ke kriteria penerimaan dan skenario per peran (subbab 2.2.16). Cakupannya meliputi alur utama, alur alternatif, aksi yang diizinkan, dan aksi yang harus ditolak pada BPMN *to-be* dan matriks hak akses. Setiap skenario memuat kode kebutuhan, kode skenario, peran, prasyarat, langkah, hasil yang diharapkan, hasil aktual, status lulus atau gagal, serta catatan pengguna. Kriteria dan cakupan dikonfirmasi pengawas sebelum pelaksanaan, dan instrumen ditelaah pembimbing. Bentuk instrumen beserta tiga contoh skenario ditunjukkan pada Tabel 3.4, sedangkan seluruh skenario yang dijalankan dimuat pada Lampiran E.

**Tabel 3.4 Bentuk instrumen uji penerimaan**

| Kode | Kebutuhan | Peran | Skenario | Hasil yang diharapkan | Hasil aktual | Status |
|---|---|---|---|---|---|---|
| UT-01 | Pembatasan aksi menurut bidang | CS Perusahaan A | Menghapus progres unit | Sistem menolak penghapusan dan menampilkan pesan tidak berhak | | Lulus/Gagal |
| UT-02 | *Log* aktivitas nilai lama dan nilai baru | Tim teknis Perusahaan A | Mengubah persentase progres unit | Perubahan tersimpan dan catatan *log* aktivitas memuat pelaku, waktu, nilai lama, dan nilai baru | | Lulus/Gagal |
| UT-03 | Pemulihan data terhapus | Pengawas | Memulihkan pembayaran yang terhapus dalam masa simpan | Pembayaran tampil kembali dengan nilai semula | | Lulus/Gagal |

Keterangan: UT-01 sampai UT-03 = kode contoh skenario uji penerimaan; kode yang dipakai saat pelaksanaan diawali singkatan peran pada Lampiran E.

Tingkat penerimaan dihitung sebagai jumlah skenario yang lulus dibandingkan dengan jumlah skenario pada setiap peran, disertai catatan staf atas skenario yang tidak sesuai. Hasil pengembangan dinyatakan diterima bila seluruh skenario setiap peran berjalan sesuai harapan. Status setiap skenario dicocokkan peneliti dengan catatan *log* aktivitas dan rekaman layar agar skenario yang langkahnya belum terlaksana penuh tidak dihitung lulus. Skenario yang tidak sesuai, belum terlaksana penuh, atau belum teruji dicatat beserta alasannya, diperbaiki bila diperlukan, dan dijalankan ulang oleh peran yang sama sebelum analisis perbandingan. Hasil uji ulang dilaporkan terpisah dan tidak menggantikan hasil pelaksanaan pertama. Bila staf suatu peran tidak dapat hadir, pengawas menjalankan skenario peran tersebut. Hasilnya ditandai terpisah dari skenario yang dijalankan pengguna peran tersebut dan dilaporkan sebagai keterbatasan uji penerimaan. Ketentuan ini tidak terpakai karena setiap peran dijalankan oleh penggunanya sendiri (subbab 6.3.1). Peneliti merangkap sebagai pengembang dan penguji. Untuk membatasi subjektivitas, pengujian dijalankan otomatis dan pelaksanaan uji penerimaan direkam.

Setelah seluruh skenario dijalankan, pengawas diwawancarai secara singkat untuk menilai apakah setiap faktor penyebab pada *issue register* Bab 4 sudah teratasi oleh modul. Penilaian ini memakai daftar faktor penyebab yang sama dengan hasil analisis tematik sehingga penggalian masalah dan validasi memakai acuan yang sama. Jawaban pengawas dilaporkan bersama hasil uji penerimaan sebagai bukti kualitatif dan tidak menggantikan kriteria penerimaan setiap skenario.

## 3.8 Analisis Perbandingan

Analisis perbandingan melengkapi jawaban rumusan masalah ketiga. Skenario dengan tujuan bisnis yang sama dijalankan pada salinan sistem sebelum dan sesudah pengembangan di lingkungan uji. Data awal, tujuan bisnis, dan akun staf disetarakan, dan data dikembalikan ke kondisi awal sebelum setiap skenario. Penilaian pada setiap versi memakai metode penelaahan dan pengujian (subbab 2.2.4). Penelaahan memeriksa matriks hak akses dan struktur catatan *log* aktivitas, sedangkan pengujian menjalankan skenario dan mencocokkan respons, perubahan data, serta catatan *log* aktivitas dengan kriteria yang ditetapkan. Model BPMN *as-is* dan *to-be* juga dibandingkan untuk menunjukkan perubahan pembagian tugas. Hasil setiap skenario diukur dengan empat ukuran seperti yang ditunjukkan pada Tabel 3.5.

**Tabel 3.5 Definisi ukuran perbandingan**

| Ukuran | Unit pengamatan | Rumus | Bukti | Kriteria lulus |
|---|---|---|---|---|
| Keterlacakan tindakan ke orang | Setiap aksi tulis, hapus, dan pulihkan dalam skenario | Persamaan 3.1 | Catatan *log* aktivitas | 100% |
| Penolakan aksi di luar hak | Kombinasi peran dan aksi yang dilarang matriks hak akses | Persamaan 3.2 | Respons sistem | 100% |
| Cakupan *log* aktivitas | Pasangan entitas dan operasi yang ditetapkan pada Bab 4 | Persamaan 3.3 | Catatan *log* aktivitas | 100% |
| Pemulihan penghapusan | Setiap penghapusan dalam skenario yang masih dalam masa simpan | Persamaan 3.4 | Data sebelum dan sesudah pemulihan | 100% |

Setiap ukuran pada Tabel 3.5 dinyatakan dalam persen dan dihitung pada setiap versi sistem. Keterlacakan tindakan ke orang dihitung dengan Persamaan 3.1.

$$K_T = \frac{A_P}{A} \times 100\%$$

Keterangan:

$K_T$ = keterlacakan tindakan ke orang

$A_P$ = jumlah aksi tulis, hapus, dan pulihkan yang tercatat atas identitas perorangan

$A$ = jumlah seluruh aksi tulis, hapus, dan pulihkan dalam skenario

Ukuran ini mengasumsikan setiap akun perorangan hanya dipakai oleh staf pemiliknya. Dengan demikian, nilai keterlacakan menunjukkan bahwa tindakan tercatat atas akun perorangan, tetapi tidak membuktikan bahwa akun tersebut tidak dipinjamkan kepada staf lain (subbab 1.5).

Penolakan aksi di luar hak dihitung dengan Persamaan 3.2.

$$P_A = \frac{T_D}{T} \times 100\%$$

Keterangan:

$P_A$ = penolakan aksi di luar hak

$T_D$ = jumlah aksi terlarang yang ditolak sistem

$T$ = jumlah seluruh aksi terlarang yang dicoba menurut matriks hak akses

Cakupan *log* aktivitas dihitung dengan Persamaan 3.3.

$$C_A = \frac{O_L}{O} \times 100\%$$

Keterangan:

$C_A$ = cakupan *log* aktivitas

$O_L$ = jumlah pasangan entitas dan operasi yang menghasilkan catatan *log* aktivitas lengkap

$O$ = jumlah seluruh pasangan entitas dan operasi yang ditetapkan pada Bab 4

Catatan *log* aktivitas dinyatakan lengkap bila berisi pelaku dan waktu, ditambah nilai baru untuk pembuatan, nilai lama dan nilai baru untuk perubahan, nilai lama untuk penghapusan, serta identitas data untuk pemulihan. Definisi ini memakai empat unsur kontrol AU-3, yaitu jenis kejadian, waktu, tempat kejadian yang diwakili oleh data yang dituju, dan identitas pelaku. Dua unsur lain, yaitu sumber dan hasil kejadian, tidak dicatat. Hasil kejadian tidak dicatat karena *log* aktivitas hanya memuat aksi yang berhasil. Aksi yang ditolak tidak dicatat sesuai keterangan pengawas pada wawancara kebutuhan inkremen kedua (B2.6) sehingga persyaratan ASVS 7.1.3 tidak diterapkan. Karena itu, ukuran ini tidak dimaknai sebagai pemenuhan seluruh unsur AU-3 dan ASVS.

Pemulihan penghapusan dihitung dengan Persamaan 3.4.

$$P_H = \frac{H_P}{H} \times 100\%$$

Keterangan:

$P_H$ = pemulihan penghapusan

$H_P$ = jumlah penghapusan yang dapat dipulihkan dengan isi dan relasi utuh

$H$ = jumlah seluruh penghapusan dalam skenario yang masih dalam masa simpan

Definisi, rumus, dan kriteria lulus pada Tabel 3.5 dan Persamaan 3.1 sampai Persamaan 3.4 merupakan operasionalisasi peneliti untuk kasus ini. Kriteria lulus ditetapkan peneliti sebagai batas keberhasilan penelitian, bukan angka baku yang ditetapkan NIST. Angka 100% dipakai karena setiap unit pengamatan yang tidak memenuhi kriteria berarti kendali yang dirancang tidak bekerja pada kasus tersebut. Untuk ukuran penolakan aksi di luar hak, aksi yang diizinkan juga diuji sebagai pengimbang agar penolakan seluruh aksi tidak dianggap keberhasilan. Setiap ukuran diturunkan dari tujuan kontrol pada Bab 2 dan kebutuhan bisnis hasil wawancara, seperti yang ditunjukkan pada Tabel 3.6.

**Tabel 3.6 Dasar penurunan ukuran perbandingan**

| Ukuran | Dasar | Penurunan menjadi kriteria |
|---|---|---|
| Keterlacakan tindakan ke orang | Identitas unik (NIST IA-2) dan identitas pelaku kejadian (AU-3) pada subbab 2.2.3 dan 2.2.4 | Aksi dapat dikaitkan dengan akun perorangan dan staf pemiliknya, bukan hanya akun bersama, dengan asumsi satu akun dipakai oleh satu staf |
| Penolakan aksi di luar hak | Hak minimum (NIST AC-6), OWASP ASVS 4.1.3 dan 4.2.1 pada subbab 2.2.3 | Aksi terlarang menurut kombinasi peran dan aksi ditolak |
| Cakupan *log* aktivitas | Isi catatan *log* aktivitas (NIST AU-3) dan keterlacakan kejadian (OWASP ASVS 7.1.4) pada subbab 2.2.4 | Cakupan dihitung atas pasangan entitas dan operasi yang ditetapkan, dengan kelengkapan sesuai jenis operasi pada Tabel 3.5 |
| Pemulihan penghapusan | Penghapusan sementara pada subbab 2.2.4 dan kebutuhan pemulihan yang disampaikan pengawas | Data yang dihapus dalam masa simpan dapat dipulihkan dengan isi dan relasi utuh |

Keterangan: IA-2, AC-6, dan AU-3 = kode kontrol pada katalog NIST SP 800-53 (subbab 2.2.3 dan 2.2.4); ASVS 4.1.3, 4.2.1, dan 7.1.4 = nomor butir OWASP ASVS (subbab 2.2.3 dan 2.2.4).

Tabel 3.6 menunjukkan bahwa setiap ukuran memiliki dasar kontrol yang jelas dan kriteria yang dapat diperiksa dari bukti sistem. Untuk menguji kemampuan sistem dalam menangani kesalahan, perbandingan memakai empat skenario kesalahan yang disusun dari pola pada basis data dan keterangan pengawas. Setiap skenario dijalankan pada kedua sistem dengan tujuan bisnis dan kondisi awal yang setara, sedangkan langkah pengoperasiannya boleh berbeda sesuai kemampuan setiap sistem. Pada sistem lama, aksi setiap peran dijalankan dengan akun admin bersama sesuai praktik yang berjalan, sedangkan pada sistem baru dijalankan dengan akun perorangan peran tersebut. Skenario dijalankan melalui antarmuka pemrograman aplikasi dengan skrip yang sama untuk kedua versi sehingga hasilnya tidak bergantung pada perbedaan tampilan. Skrip tersebut hanya menjalankan langkah pengembalian atau pemulihan bila versi sistem yang diuji menyediakan nilai lama atau fitur pemulihan. Setiap skenario dijalankan satu kali pada setiap versi dan hasilnya direkam dalam berkas *log* eksekusi. Pelaksanaan satu kali dipilih karena masukan, data awal, dan kode setiap versi ditetapkan sebelum pengujian. Jumlah aksi yang kecil pada sebagian ukuran dilaporkan sebagai keterbatasan. Keempat skenario tersebut adalah sebagai berikut.

1. Staf tim teknis memperbarui progres dengan persentase atau foto yang keliru, lalu nilai sebelumnya ditelusuri pada *log* aktivitas dan diisikan kembali oleh staf tim teknis. Foto yang dihapus dipulihkan oleh pengawas.
2. Staf mengubah atau menghapus data di luar bidangnya, misalnya staf tim teknis menghapus pembayaran.
3. Staf CS mengubah nominal pembayaran, lalu perubahan tersebut ditelusuri pada *log* aktivitas dan nominal sebelumnya diisikan kembali oleh staf CS.
4. Staf CS menghapus pembayaran secara keliru, lalu data tersebut dipulihkan oleh pengawas.

Untuk setiap skenario dicatat tiga hal, yaitu sampai tidaknya kesalahan kepada pembeli, keterlacakan tindakan ke orang beserta nilai lama dan nilai barunya, serta keberhasilan pemulihan data. Sampai tidaknya kesalahan kepada pembeli merupakan pengamatan pendukung dan tidak dihitung sebagai ukuran pada Tabel 3.5. Data historis pada Bab 4 hanya menggambarkan kondisi awal dan tidak dibandingkan langsung dengan hasil skenario. Hasil perbandingan menjelaskan perubahan kemampuan pada skenario yang diuji dan tidak digunakan untuk menyimpulkan penurunan tingkat kesalahan operasional perusahaan.

Nilai rendah sistem lama pada keempat ukuran sudah dapat diperkirakan dari strukturnya, karena akun bersama tidak dapat menunjuk orang dan penghapusan permanen tidak dapat dipulihkan. Oleh karena itu, perbandingan tidak dimaksudkan untuk menunjukkan keunggulan sistem baru, melainkan untuk membuktikan bahwa kemampuan pengendalian yang dirancang benar-benar bekerja pada skenario yang setara, termasuk tidak menolak aksi yang diizinkan.

Pemulihan pembayaran yang terhapus diperiksa oleh tiga kegiatan, yaitu kasus uji *black box* pemulihan, skenario UT-03 pada uji penerimaan, dan skenario kesalahan keempat pada analisis perbandingan. Ketiganya tidak tumpang tindih karena berbeda pelaksana, cakupan, dan hal yang dibuktikan, seperti yang ditunjukkan pada Tabel 3.7. Dari ketiganya, hanya skenario perbandingan yang dijalankan pada kedua versi sistem. Ukuran lain juga diperiksa oleh beberapa kegiatan dengan pembagian tujuan yang sama.

**Tabel 3.7 Pembeda tiga pemeriksaan pemulihan pembayaran**

| Aspek | Kasus uji *black box* pemulihan | Skenario UT-03 | Skenario perbandingan keempat |
|---|---|---|---|
| Pelaksana | Vitest, dijalankan otomatis | Pengawas | Peneliti |
| Versi sistem | Sistem baru | Sistem baru | Sistem lama dan sistem baru |
| Cakupan | Kelas masukan dan batas masa simpan pada fungsi pemulihan | Alur normal pemulihan oleh peran yang berhak | Alur kesalahan utuh, dari penghapusan keliru sampai data kembali |
| Hal yang dibuktikan | Fungsi berjalan sesuai rancangan | Hasil diterima pengguna | Penghapusan permanen tidak terjadi lagi pada skenario yang setara |
| Jenis evaluasi (subbab 2.2.5) | Formatif | Sumatif | Sumatif |

Keterangan: UT-03 = skenario uji penerimaan ketiga pada Tabel 3.4.

Skenario perbandingan juga memeriksa hal yang tidak tercakup kasus uji per fungsi. Ukuran pemulihan penghapusan pada Persamaan 3.4 menuntut isi dan relasi yang utuh sehingga total pembayaran kepemilikan unit yang dihitung *trigger* `update_total_dibayar` ikut diperiksa setelah data dipulihkan.

## 3.9 Penarikan Kesimpulan

Efektivitas modul pengelolaan aktivitas pengguna dinilai dengan menelusuri faktor penyebab pada *issue register* Bab 4 menurut jenisnya. Faktor penyebab berjenis sistem dan prosedur yang dapat ditopang sistem ditelusuri sampai ke bukti pengujiannya. Setiap faktor tersebut dihubungkan dengan kebutuhan, kasus uji *white box* dan *black box*, skenario uji penerimaan, ukuran perbandingan pada Tabel 3.5, dan penilaian pengawas. Modul dinyatakan efektif bila kebutuhannya lulus pengujian, skenario uji penerimaannya diterima, dan ukuran perbandingannya memenuhi kriteria lulus. Faktor penyebab yang bergantung pada keputusan atasan atau sikap organisasi tidak dapat diatasi oleh perangkat lunak sehingga dijawab dengan rekomendasi kebijakan kepada perusahaan. Kesediaan pengawas menerapkan rekomendasi tersebut dicatat pada uji penerimaan, tetapi tidak dihitung sebagai bukti efektivitas modul. Penelusuran ini memperluas matriks penelusuran awal pada subbab 4.8.

Kesimpulan menjawab ketiga rumusan masalah secara berurutan. Rumusan masalah pertama dijawab oleh kondisi dan faktor penyebab pada Bab 4. Rumusan masalah kedua dijawab oleh hasil perancangan dan implementasi pada Bab 5. Rumusan masalah ketiga dijawab oleh hasil pengujian *white box* dan *black box*, uji penerimaan, dan analisis perbandingan pada Bab 6. Saran disusun dari keterbatasan yang ditemui selama penelitian dan fitur yang berada di luar lingkup penelitian.
