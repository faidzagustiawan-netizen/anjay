# BAB 4 ANALISIS KEBUTUHAN

<!--
Draf revisi mayor 21 Desember 2026: SDLC incremental, DSR dan FURPS dikeluarkan sesuai arahan terbaru; perincian perubahan pada cabang revisi.
Draf 16 Desember 2026: Tabel 4.8 diberi kolom Sumber (kode jawaban Lampiran A) atas pertanyaan dosen tentang KF yang
tidak tertelusur ke wawancara; turunan peneliti (KF-01 penonaktifan, KF-02, menu KF-03) ditandai dan dijelaskan;
"di sisi peladen" dipindah dari KF-04 ke perancangan 5.1.2.1. Baris inkremen 2, Tabel 4.9 (39 pasangan),
masa simpan, UC02-UC06, dan proses usulan disesuaikan dengan wawancara inkremen 2 (Kunjungan Perusahaan/Hasil Wawancara
Inkremen 2.md bagian E): pencatatan penolakan dan riwayat progres per unit dihapus; pemusnahan oleh pengawas ditambahkan.
Draf 6 Desember 2026: disesuaikan dengan siklus inkremen utuh. Pengantar merujuk 3.5 (analisis permasalahan) dan 3.6.1
(analisis kebutuhan inkremen 1); catatan perincian Tabel 4.7 pada inkremen 1 (subbab 5.1.2.1); kebutuhan inkremen 2
(KF-05..10, Tabel 4.9, UC05, UC06) dinyatakan sebagai kebutuhan awal. Keputusan 17 Desember 2026: kebutuhan inkremen 2 tetap di Bab 4, perinciannya di 5.2.1.
Draf (9 November 2026, tinjauan): Tabel 4.9 dipecah per entitas (30 pasangan), hapus akun = penonaktifan; KNF-02 satu transaksi; KNF-06 minimasi isi log; masa simpan log dan berkas foto.
Draf (9 November 2026, lanjutan): KF-03 baru pengaturan hak peran atas fitur oleh pengawas; KF lama 03-09 menjadi 04-10; Tabel 4.9 ditambah hak peran (21 pasangan); UC01 dan 4.5 disesuaikan.
Draf (9 November 2026): Gambar 4.1-4.6 dirujuk dari teks (Panduan 3.6.3.3); rujukan 2.2.x disesuaikan dengan penomoran baru Bab 2.
Draf 6, 8 November 2026: penugasan staf per proyek dikeluarkan (keputusan penulis; alasan A7.8 di Bab 1.5).
KF-04/KF-05 dan UC02 dihapus; KF-04..KF-09 menjadi KF-04..KF-07, UC02..UC06 menjadi UC02..UC05, tabel skenario
dan tabel sesudahnya bergeser satu (Tabel 4.20 menjadi 4.19). Catatan kaki ¹ matriks kini pembatasan per perusahaan.
Draf 5, 8 November 2026: 4.2 dinyatakan menjawab RM 1 (kondisi dan faktor penyebab). Tambah Tabel 4.2 hasil analisis
tematik (kode awal dari kendali NIST, tiga kode baru, tema kondisi T1-T4 dan faktor penyebab F1-F5, status fakta/indikasi);
issue register menjadi Tabel 4.3 dan nomor tabel sesudahnya bergeser satu. F1 dan F5 berstatus indikasi dan perlu
dikonfirmasi ulang kepada pengawas sebelum Bab 4 ditetapkan.
Draf 4, 8 November 2026: judul baru; pengantar bab dan 4.8 menyebut modul pengelolaan aktivitas pengguna.
Draf 3, 30 Oktober 2026. Hasil wawancara lanjutan 26 Oktober (Kunjungan Perusahaan/Hasil Wawancara Lanjutan 26 Oktober.md, kode A7.x):
pengawas = pemegang super admin dan satu-satunya pembaca *log* serta pemulih (A7.1, A7.3, A7.9); direksi dan owner hanya melihat data (A7.2);
CS mengisi semua data kecuali progres dan dokumentasi (A7.6, A7.7); proyek baru dibuat super admin (A7.5); penugasan banyak-ke-banyak (A7.8);
masa simpan 30 hari (A7.10); staf boleh mengubah dan menghapus data staf lain dan data lama dalam bidang yang sama (A7.11, A7.12),
sehingga pembatasan "hapus hanya data milik sendiri" dari draf 2 dibatalkan. Tidak ada lagi penanda [konfirmasi].
Draf 2 (30 Oktober) ditulis ulang setelah kunjungan 1: dua masalah dan dua inkremen tanpa verifikasi atasan.
Tidak ada sitasi baru; yang dipakai sudah ada di Bab 2-3. Sitasi tanpa nomor halaman (revisi penulisan no. 10).
Draf (20 Desember 2026): telaah revisi batch 4 (Bimbingan/Telaah Revisi Batch 4.md). UC08 menjadi "Kelola data terhapus";
"atasan" = pihak selain pengawas (penegasan penulis).
Draf (16 Desember 2026): UC01-UC03 dipecah atas revisi dosen 20 Nov (R31: satu use case satu tujuan):
UC01 Kelola akun staf, UC02 Atur hak peran, UC03 Catat progres, UC04 Perbarui progres, UC05 Catat pembayaran,
UC06 Ubah pembayaran, UC07 Hapus data, UC08 Pulihkan data terhapus, UC09 Lihat log aktivitas. Tabel 4.13-4.20;
pembagian inkremen dan matriks penelusuran menjadi Tabel 4.22 dan 4.22. "Mencatat penolakan" dihapus (B2.6).
-->

Bab ini menyajikan analisis awal terhadap sistem berjalan dan hasil analisis kebutuhan masing-masing inkremen. Analisis awal bersumber dari kode sistem, salinan basis data per 12 Oktober 2026, dan wawancara dengan pengawas. Hasilnya menjadi dasar pembagian inkremen. Kebutuhan inkremen pertama ditetapkan melalui komunikasi pada 21 dan 26 Oktober 2026, sedangkan kebutuhan inkremen kedua ditetapkan setelah evaluasi inkremen pertama dan wawancara pada 15 Desember 2026. Kode jawaban wawancara merujuk pada Lampiran A.

## 4.1 Sistem dan Proses Bisnis yang Berjalan

### 4.1.1 Gambaran PodoRukun Track

PT PodoRukun adalah perusahaan induk dari tiga anak perusahaan pengembang perumahan yang disamarkan menjadi Perusahaan A, B, dan C. Setiap perusahaan memiliki tim teknis dan bagian layanan pelanggan (*customer service*, CS), sedangkan pengawas di perusahaan induk memantau ketiganya. Layanan *backend* dibangun menggunakan Fastify dan PostgreSQL, panel admin menggunakan React, dan aplikasi bergerak digunakan pembeli.

PodoRukun Track terdiri atas panel admin berbasis *website*, layanan *backend*, dan aplikasi bergerak untuk pembeli. Panel admin mengelola proyek, klaster, unit, jadwal pembangunan, progres dan foto dokumentasi, kepemilikan unit dan pembayaran, serah terima, retensi bangunan, serta akun pengguna. Sistem dipakai tiga perusahaan, dan data setiap perusahaan dipisahkan berdasarkan identitas perusahaan.

Aplikasi menyediakan lima peran, yaitu `super_admin`, `owner`, `direksi`, `admin`, dan `customer` (pembeli). Istilah admin pada naskah ini merujuk pada peran akun, bukan jabatan pegawai. Pada salinan basis data 12 Oktober 2026 terdapat 5 akun `admin`, 9 akun `direksi`, 3 akun `owner`, dan 1 akun `super_admin`. Kelima akun `admin` terdiri atas tiga akun operasional, satu untuk setiap perusahaan, dan dua akun penguji. Menurut pengawas, sistem hanya dipakai oleh tim teknis dan CS (A5.3). Di setiap perusahaan, satu akun `admin` dipakai bersama oleh empat orang, yaitu satu CS dan tiga anggota tim teknis (A1.1, A4.1). Tim teknis mengisi progres dan foto, sedangkan CS mengisi pembayaran serta data penjualan dan unit (A1.2). Tabel 4.1 merangkum hak setiap peran. Isi tabel diturunkan dari kode dan telah dinyatakan sesuai oleh pengawas (A5.2).

**Tabel 4.1 Hak akses saat ini**

| Modul | super_admin | owner | direksi | admin | customer (pembeli) |
|---|---|---|---|---|---|
| Proyek, klaster | B | B | B | T | – |
| Unit | B | B | B | T | B (unit miliknya) |
| Progres | B | B | B | T | B (unit miliknya) |
| Dokumentasi (foto) | B | B | B | T | B (unit miliknya) |
| Kepemilikan unit dan pembayaran | B | B | B | T | B (miliknya) |
| Jadwal pembangunan, serah terima, retensi | B | B | B | T | B; menanggapi serah terima |
| Akun pembeli | T | B | B | T | – |
| Akun staf dan peran | T | B | B | – | – |
| Catatan *log* aktivitas | B | B | B | B | – |
| Perusahaan, *banner* | T | B | B | B | – |

Keterangan: B = baca; T = tulis (buat, ubah, hapus); – = tidak boleh. Peran `admin` dan `direksi` dibatasi pada data perusahaannya, sedangkan `super_admin` dan `owner` melihat data lintas perusahaan. Tidak ada pembatasan per bidang maupun per pembuat data.

Pengendalian yang sudah ada adalah autentikasi per akun, pembatasan aksi per peran di sisi peladen, dan pemisahan data per perusahaan. Fungsi pencatatan *log* aktivitas mulai berjalan pada Agustus 2026 dan dipanggil pada modul kepemilikan, autentikasi, klaster, perusahaan, proyek, unit, dan pengguna, tetapi tidak pada progres dan dokumentasi. Pada modul proyek, klaster, dan unit, fungsi tersebut hanya dipanggil saat data dihapus sehingga pembuatan dan perubahannya tidak tercatat. Pencatatannya bersifat upaya terbaik (*best effort*), yaitu bila pencatatan gagal, kegagalan itu diabaikan dan operasi tetap berjalan. Pada salinan basis data, catatan *log* aktivitas hanya memuat entitas pembayaran, penjualan (kepemilikan unit), dan pengguna. Catatan untuk modul lain tidak ditemukan.

### 4.1.2 Model Proses Bisnis *As-Is*

Tiga proses kunci dimodelkan dengan BPMN, yaitu pelaporan progres, pencatatan pembayaran, serta koreksi dan penghapusan data. Ketiganya dipilih karena memuat titik terjadinya kedua masalah pada Bab 1. Model disusun dari kode dan basis data, lalu dinyatakan sesuai oleh pengawas pada kunjungan pertama (A5.1). Ketiga model ditunjukkan pada Gambar 4.1 sampai Gambar 4.3.

**Gambar 4.1 BPMN *as-is* pelaporan progres**

![AS-IS 1](Gambar/BPMN/AS-IS-1-Pelaporan-Progres.png)

Tim teknis memeriksa lapangan dan memotret, lalu masuk ke panel admin dengan akun admin bersama dan mengisi tahap, persentase, tanggal, serta catatan. Sistem menyimpan progres dan saat itu juga mengirim notifikasi kepada pembeli unit sehingga menyimpan sama dengan menerbitkan. Tidak ada pemeriksaan oleh orang kedua, baik di dalam maupun di luar sistem, karena tim teknis dan CS langsung mengerjakan sesuai pembagian tugasnya (A2.1). Pembaruan rutin dilakukan dengan mengubah catatan progres yang sama dan menambah foto (A2.4), sehingga nilai sebelumnya tertimpa.

**Gambar 4.2 BPMN *as-is* pencatatan pembayaran**

![AS-IS 2](Gambar/BPMN/AS-IS-2-Pencatatan-Pembayaran.png)

Pembeli membayar dan mengirim bukti pembayaran kepada CS. CS meneruskan bukti kepada bagian keuangan, yang mencocokkannya dengan mutasi rekening di luar sistem. Setelah bukti cocok, CS masuk dengan akun admin bersama dan mencatat nominal, tanggal, catatan, dan bukti (A1.5). Gambar 4.2 hanya memuat alur bukti yang cocok. Sistem menyimpan pembayaran, menghitung ulang total dibayar, dan mencatat *log* aktivitas atas nama akun admin, bukan atas nama orang.

**Gambar 4.3 BPMN *as-is* koreksi dan penghapusan data**

![AS-IS 3](Gambar/BPMN/AS-IS-3-Koreksi-Penghapusan.png)

Ketika kesalahan data diketahui, staf dari bidang mana pun dapat mengubah atau menghapus progres, foto, maupun pembayaran karena semua memakai peran admin yang sama. Perubahan menimpa nilai lama. Untuk pembayaran, *log* aktivitas mencatat nilai baru tanpa nilai lama. Untuk progres, perubahan tidak dicatat dalam *log* aktivitas, dan bila tahap atau persentase berubah, notifikasi dikirim ulang kepada pembeli. Penghapusan membuang baris secara permanen; untuk pembayaran, *log* aktivitas hanya mencatat identitas kepemilikan tanpa nominal yang dihapus.

## 4.2 Analisis Awal dan Pembagian Inkremen

Dari 74 penghapusan pembayaran, 37 memiliki catatan pembuatan pada *log* aktivitas, dan 31 di antaranya (83,8%) terjadi kurang dari sehari setelah pembayaran dicatat (Lampiran B). Pola ini merupakan indikasi, bukan bukti bahwa penghapusan terjadi karena kesalahan.

Subbab ini menjawab rumusan masalah pertama, yaitu kondisi dan faktor penyebab lemahnya pengelolaan aktivitas pengguna. Bahan analisis adalah jawaban pengawas pada wawancara kunjungan pertama dan wawancara lanjutan yang dimuat dalam Lampiran A. Setiap jawaban dirujuk dengan kode pertanyaannya. Kode A1.3, misalnya, menunjuk pertanyaan ketiga pada bagian A.1 Lampiran A.

Jawaban dianalisis dengan analisis tematik sesuai subbab 3.4. Kode awal diturunkan dari empat kendali pada subbab 2.2.2 dan 2.2.3, yaitu identitas unik, pemisahan tugas, hak minimum, dan pencatatan kejadian. Selama pengodean muncul tiga kode baru, yaitu kebijakan akun dari atasan, kebutuhan pemulihan karena kesalahan baru disadari belakangan, dan pengutamaan fleksibilitas kerja. Tidak semua jawaban dikodekan. Jawaban tentang pemeriksaan progres sebelum tampil kepada pembeli tidak dikodekan karena pemeriksaan tersebut tidak dikehendaki perusahaan, tetapi A2.2 dipakai sebagai batas rancangan pada subbab 4.2.1. Sementara itu, jawaban tentang pencocokan pembayaran, pola data uji coba, dan jadwal kunjungan tidak berkaitan dengan pengelolaan aktivitas pengguna. Jawaban tentang rancangan usulan, seperti hak membaca *log*, penugasan, dan pemulih data, dipakai sebagai masukan kebutuhan pada subbab 4.3 dan 4.4.

Hasil pengelompokan kode ditunjukkan pada Tabel 4.2. Tema berkode T menggambarkan kondisi yang terjadi, sedangkan tema berkode F menggambarkan faktor penyebabnya. Kolom sumber memuat kode pertanyaan Lampiran A yang menjadi dasar setiap tema.

**Tabel 4.2 Hasil analisis tematik**

| Kode | Tema | Jenis | Kode analisis (asal) | Sumber (Lampiran A) | Bukti sistem | Status |
|---|---|---|---|---|---|---|
| T1 | Tindakan tidak dapat dikaitkan dengan orang | Kondisi | Akun dipakai bersama; pelaku salah isi tidak diketahui (identitas unik, pencatatan kejadian) | A1.1, A1.3, A1.4, A3.1, A4.1 | Tiga akun admin operasional mengisi 398 dari 410 progres; 99% catatan *log* aktivitas atas nama akun admin | Fakta untuk akun dan catatannya; keterangan narasumber untuk jumlah pemakai |
| T2 | Pembagian tugas antarbidang tidak ditegakkan sistem | Kondisi | Tugas terbagi dalam praktik; data dapat diisi staf di luar bidangnya (pemisahan tugas, hak minimum) | A1.2, A1.3, A5.2, A5.3, A7.6 | Satu peran admin memegang hak tulis di semua modul operasional (Tabel 4.1) | Fakta |
| T3 | Riwayat perubahan dan penghapusan data hilang | Kondisi | Pembaruan menimpa catatan; perubahan dan penghapusan tanpa nilai lama (pencatatan kejadian) | A2.4, A3.5, A4.3 | 236 dari 410 progres pernah diubah tanpa catatan *log* aktivitas; 261 perubahan pembayaran tanpa nilai lama; 74 penghapusan permanen | Fakta |
| T4 | Kesalahan baru disadari beberapa hari kemudian, sedangkan data terhapus tidak dapat dikembalikan | Kondisi | Kebutuhan pemulihan (kode baru) | A3.3, A7.10 | Penghapusan membuang baris secara permanen | Fakta untuk penghapusan permanen; indikasi untuk waktu penyadaran kesalahan |
| F1 | Atasan tidak mewajibkan akun per orang | Faktor penyebab (prosedur) | Kebijakan akun dari atasan (kode baru) | A1.4 | Tidak dapat diverifikasi dari sistem | Indikasi |
| F2 | Rancangan hak akses hanya mengenal satu peran operasional | Faktor penyebab (sistem) | Identitas unik, pemisahan tugas, hak minimum | A5.2 | Hak tulis seluruh modul operasional pada peran admin; pembatasan hanya per perusahaan (Tabel 4.1) | Fakta |
| F3 | *Log* aktivitas belum lengkap dan penghapusan bersifat permanen | Faktor penyebab (sistem) | Pencatatan kejadian | A4.3 | *Log* aktivitas hanya memuat catatan pembayaran, penjualan, dan pengguna, tanpa nilai lama; tidak ada penghapusan sementara | Fakta |
| F4 | Progres diperbarui dengan mengubah catatan yang sama | Faktor penyebab (prosedur) | Pencatatan kejadian | A2.4 | 58% progres pernah diubah setelah dibuat | Fakta |
| F5 | Perusahaan mengutamakan fleksibilitas kerja dan belum merasakan kerugian | Faktor penyebab (organisasi) | Pengutamaan fleksibilitas kerja (kode baru) | A2.5, A3.1, A7.11, A7.12 | Tidak ada keluhan pembeli maupun penghapusan disengaja yang diketahui | Indikasi |

Keterangan: T1 sampai T4 = tema kondisi; F1 sampai F5 = faktor penyebab; kode A = jawaban wawancara pada Lampiran A, misalnya A7.4 = butir 4 bagian A.7; atasan pada F1 = pihak selain pengawas yang menjadi narasumber.

Tema T1 dan T2 beserta faktor F1 dan F2 membentuk masalah M1, yaitu akun dipakai bersama sehingga pembagian tugas tidak ditegakkan dan tindakan tidak dapat ditelusuri ke orang. Tema T3 dan T4 beserta faktor F3 dan F4 membentuk masalah M2, yaitu perubahan dan penghapusan data tidak dapat ditelusuri maupun dipulihkan. Faktor F5 tidak dijadikan masalah tersendiri, tetapi menjelaskan mengapa kelemahan tersebut bertahan. Faktor ini juga menjadi pertimbangan rancangan. Perusahaan menghendaki staf tetap leluasa mengubah dan menghapus data dalam bidangnya, termasuk data staf lain, sehingga modul menekankan pencatatan dan pemulihan, bukan pembatasan ketat di dalam bidang yang sama (A7.12). Faktor F1 dan F5 berstatus indikasi karena tidak dapat dibuktikan dari sistem, sehingga keduanya dikonfirmasi kembali kepada pengawas sebelum Bab 4 ditetapkan. Penilaian akhirnya disajikan pada Tabel 6.15.

Rumusan kedua masalah tidak bergantung pada tema berstatus indikasi. Masalah M1 tetap didukung oleh T2, F2, dan bagian T1 yang terbaca dari data, sedangkan masalah M2 tetap didukung oleh T3, F3, dan F4. Seluruh dukungan tersebut berstatus fakta. Dengan demikian, rancangan modul tidak bertumpu pada keterangan pengawas yang tidak dapat dibuktikan dari sistem (subbab 3.4).

Setiap masalah beserta bukti, penyebab, dan dampaknya terhadap pengendalian dicatat dalam *issue register* (Dumas, et al., 2018) pada Tabel 4.3. Penyebab dibedakan menjadi keterbatasan sistem yang terverifikasi dari kode dan prosedur yang diperoleh dari wawancara.

**Tabel 4.3 *Issue register***

| Kode | Masalah | Bukti (salinan 12 Oktober 2026, kode, dan wawancara) | Penyebab | Dampak pengendalian |
|---|---|---|---|---|
| M1 | Akun admin dipakai bersama sehingga pembagian tugas antarbidang tidak tercermin dan tindakan tidak dapat ditelusuri ke orang | Sebanyak 410 progres, 2.324 foto, dan 1.488 pembayaran diisi melalui akun admin, 398 progres, 2.292 foto, dan 1.469 pembayaran di antaranya melalui tiga akun operasional; 988 dari 1.001 catatan *log* aktivitas (99%) atas nama akun admin. Pengisi data yang keliru tidak dapat diketahui, dan data dapat diisi staf yang bukan bidangnya (A1.3) | Sistem: hanya satu peran operasional dengan hak tulis di semua modul; pembatasan hanya per perusahaan. Prosedur: atasan tidak mewajibkan akun per orang (A1.4) | Tim teknis dapat mengubah atau menghapus pembayaran, sedangkan CS dapat mengubah progres. Akun per orang saja tidak menyelesaikan masalah selama haknya sama |
| M2 | Perubahan dan penghapusan data tidak dapat ditelusuri maupun dipulihkan | Progres dan dokumentasi: 0 catatan *log* aktivitas, padahal 236 dari 410 progres (58%) pernah diubah setelah dibuat. Sebanyak 261 perubahan pembayaran tercatat tanpa nilai lama. Sebanyak 74 penghapusan pembayaran bersifat permanen tanpa nominal yang dihapus. Pelaku perubahan dan penghapusan tidak pernah dapat diketahui (A3.1, A4.3). Catatan *log* aktivitas dapat dibaca semua peran selain pembeli (Tabel 4.1) | Sistem: *log* aktivitas belum mencakup progres dan dokumentasi, tidak menyimpan nilai lama, bersifat upaya terbaik, dan tidak ada hapus sementara. Prosedur: pembaruan progres dilakukan dengan mengubah catatan yang sama (A2.4) | Nilai sebelum perubahan hilang; kesalahan ubah atau hapus tidak dapat ditelusuri maupun dikembalikan; kewajiban merekam pemrosesan data pribadi pembeli, khususnya data pembayaran dan kepemilikan (UU Nomor 27 Tahun 2022 Pasal 31), sulit dibuktikan |

Keterangan: M1 dan M2 = masalah pada *issue register* Tabel 4.3; kode A = jawaban wawancara pada Lampiran A, misalnya A7.4 = butir 4 bagian A.7.

Beberapa pola pada basis data mengarah pada koreksi atau uji coba, tetapi tidak diperlakukan sebagai kesalahan karena penyebabnya tidak dapat dipastikan. Pola tersebut adalah sebagai berikut.

1. Dari 37 penghapusan pembayaran yang waktu pembuatannya tercatat, 31 terjadi kurang dari sehari setelah dicatat, dan 18 di antaranya diikuti pembayaran baru untuk kepemilikan yang sama dalam 24 jam. Menurut pengawas, penghapusan tersebut kemungkinan besar berasal dari uji coba atau salah input, tetapi jejaknya sulit ditelusuri ulang (A3.5).
2. Sebanyak 53 progres bertanggal lebih dari sehari setelah tanggal input, dan 10 berkas foto identik dipakai pada unit di proyek berbeda. Menurut pengawas, tanggal yang maju berasal dari uji coba atau salah input, sedangkan foto yang sama memang dapat dipakai beberapa unit (A2.6).
3. Nama tahap ditulis dalam 19 variasi untuk sekitar empat tahap karena diisi bebas tanpa validasi. Temuan ini adalah masalah kualitas data di luar kedua masalah utama dan tidak ditangani dalam penelitian ini.

Perusahaan belum pernah menerima keluhan pembeli atas progres yang keliru karena kesalahan dapat langsung diubah (A2.5). Menurut pengawas, penghapusan yang disengaja tidak pernah terjadi, tetapi keterangan ini tidak dapat dipastikan dari sistem karena pelakunya tidak dapat diketahui (A3.1). Karena itu, urgensi perbaikan tidak bertumpu pada bukti kerugian, tetapi pada kemampuan pengendalian. Sistem belum menegakkan identitas unik, pemisahan tugas, dan hak minimum (subbab 2.2.2), serta belum memenuhi isi minimum catatan *log* aktivitas (subbab 2.2.3). Bukti untuk menelusuri kesalahan juga hilang setiap kali data diubah atau dihapus, dan jumlah kejadiannya bertambah. Berdasarkan waktu pada catatan *log* aktivitas, penghapusan pembayaran permanen bertambah dari 43 pada 29 Agustus 2026 menjadi 74 pada 12 Oktober 2026. Pada rentang yang sama, perubahan pembayaran tanpa nilai lama bertambah dari 141 menjadi 261.

Seluruh 74 penghapusan pembayaran dan 236 progres yang pernah diubah berasal dari akun operasional, bukan akun penguji. Dari 261 perubahan pembayaran, hanya satu yang berasal dari akun penguji. Uji coba yang dilakukan melalui akun operasional tidak dapat dipisahkan (A3.5). Karena itu, angka tersebut menunjukkan banyaknya kejadian yang tidak dapat ditelusuri, bukan banyaknya kesalahan. Pengawas menyatakan kedua masalah sesuai dengan kondisi perusahaan (A4.1, A4.3).

### 4.2.1 Arah Pengembangan

Arah solusi dirumuskan dari kedua masalah, bukti sistem, dan keterangan pengawas. Perubahan yang diusulkan ditunjukkan pada Tabel 4.4.

**Tabel 4.4 Hubungan masalah, kontrol, dan arah solusi**

| Isu | Kontrol yang belum terpenuhi | Perubahan proses |
|---|---|---|
| M1: satu akun dan satu peran dipakai bersama oleh tim teknis dan CS | Identitas unik (IA-2); pemisahan tugas (AC-5); hak minimum (AC-6) | Setiap staf memakai akun perorangan dengan peran sesuai bidangnya |
| M2: perubahan dan penghapusan tidak tercatat dan nilai lama hilang | Isi catatan *log* aktivitas (AU-3); keterlacakan kejadian (ASVS 7.1.4) | Sistem mencatat setiap pembuatan, perubahan, penghapusan, dan pemulihan beserta pelaku, nilai lama, dan nilai baru |
| M2: data yang terhapus tidak dapat dikembalikan | Penghapusan sementara (subbab 2.2.3) | Penghapusan bersifat sementara; data terhapus dapat dipulihkan pengawas selama masa simpan 30 hari (A3.3, A7.9, A7.10) |
| M2: catatan *log* aktivitas dapat dibaca semua peran selain pembeli | Perlindungan catatan *log* aktivitas (ASVS 7.3.3) | Catatan *log* aktivitas hanya dibaca pengawas dan tidak dapat diubah atau dihapus oleh pengguna (A3.4, A7.1) |

Keterangan: M1 dan M2 = masalah pada Tabel 4.3; IA-2, AC-5, AC-6, dan AU-3 = kode kontrol pada katalog NIST SP 800-53 (subbab 2.2.2 dan 2.2.3); ASVS 7.1.4 dan ASVS 7.3.3 = nomor butir OWASP ASVS; kode A = jawaban wawancara pada Lampiran A.

Arah solusi dikonfirmasi dalam wawancara lanjutan bersama pengawas pada 26 Oktober 2026 (subbab 3.4, Lampiran A bagian A.7). Penilaian dilakukan oleh satu pengawas, bukan oleh panel pakar, sehingga hasilnya mencerminkan pertimbangan perusahaan. Pengawas memberikan tanggapan sesudah melihat rancangan. Dalam wawancara tersebut, perusahaan memilih fleksibilitas antarstaf dalam satu bidang. Staf boleh mengubah dan menghapus data yang dibuat staf lain maupun data lama, selama data tersebut berada dalam bidangnya (A7.11, A7.12). Pilihan ini memperbarui keterangan kunjungan pertama bahwa staf hanya menghapus data yang diinputnya sendiri (A3.2, A5.6). Karena itu, pembatasan menurut pembuat data tidak dipakai. Satu staf juga dapat memegang proyek mana pun sesuai kebutuhan perusahaan saat itu (A7.8), sehingga pembatasan per proyek tidak dipakai. Pencegahan tetap diberikan oleh pembatasan bidang, sedangkan kesalahan antarstaf dalam satu bidang ditangani dengan *log* aktivitas dan penghapusan yang dapat dipulihkan.

Dengan pilihan ini, pemisahan tugas dan hak minimum diterapkan pada tingkat bidang, bukan pada tingkat staf. Kontrol hak minimum (AC-6) membatasi hak pada akses yang diperlukan untuk tugas (subbab 2.2.2). Tugas di dalam satu bidang dikerjakan bersama oleh staf bidang tersebut, misalnya progres suatu unit dapat diperbarui oleh tim teknis mana pun yang sedang memegang proyeknya (A7.8, A7.12). Di dalam bidang, pembatasan yang mencegah kesalahan diganti dengan dua kendali yang bekerja sesudah kesalahan terjadi. *Log* aktivitas dengan nilai lama dan nilai baru dipakai untuk menemukan kesalahan, sedangkan pemulihan dalam masa simpan 30 hari dipakai untuk memperbaikinya. Kedua kendali tersebut dijalankan oleh pengawas. Pilihan ini mempertahankan fleksibilitas kerja dalam satu bidang sekaligus memungkinkan kesalahan ditelusuri dan diperbaiki.

### 4.2.2 Pembagian Inkremen

Kebutuhan dibagi menjadi dua inkremen sesuai ketergantungannya, seperti yang ditunjukkan pada Tabel 4.5. Inkremen pertama mengerjakan pembatasan aktivitas pengguna dan dikerjakan lebih dahulu karena *log* aktivitas pada inkremen kedua membutuhkan identitas perorangan.

**Tabel 4.5 Pembagian inkremen**

| Inkremen | Fitur | Kebutuhan | Bergantung pada |
|---|---|---|---|
| 1 | Akun per staf dan matriks hak akses | KF-01 s.d. KF-04; prasyarat KNF-01; KNF-03, KNF-04 (fungsi lama), dan KNF-05 (Tabel 4.24 baris 1-2) | – |
| 2 | *Log* aktivitas dengan nilai lama dan nilai baru; penghapusan yang dapat dipulihkan | KF-05 s.d. KF-10; KNF-01 s.d. KNF-06 (perlakuan data lama pada Tabel 4.24 baris 3-5) | Identitas perorangan (inkremen 1) |

Keterangan: KF = kebutuhan fungsional pada Tabel 4.8 dan Tabel 4.13; KNF = kebutuhan nonfungsional pada Tabel 4.23; s.d. = sampai dengan.

## 4.3 Analisis Kebutuhan Inkremen 1: Akun per Staf dan Matriks Hak Akses

Komunikasi inkremen pertama dilakukan melalui kunjungan pertama dan wawancara lanjutan. Pengembangan mencakup akun per staf, pemisahan peran, serta pemeriksaan hak akses. Inkremen ini menyediakan prasyarat KNF-01 berupa identitas perorangan; KNF-03, KNF-04 mengenai fungsi lama, dan KNF-05 diperiksa pada hasil inkremen pertama.

### 4.3.1 Aktor, Peran, dan Matriks Hak Akses

Peran operasional `admin` dipecah menurut bidang yang mengisi data, yaitu tim teknis dan CS (A1.2, A5.3). Tim teknis mengisi progres dan dokumentasinya, sedangkan CS mengisi data lainnya (A7.6, A7.7). Pengawas mewakili ketiga perusahaan dan memegang akun `super_admin` (A5.7, A7.3) sehingga pengelolaan akun, pembacaan *log*, dan pemulihan data berada pada satu peran. Tabel 4.6 memuat peran usulan.

**Tabel 4.6 Peran usulan**

| Peran | Dipegang oleh | Asal |
|---|---|---|
| Tim teknis | Staf lapangan, tiga orang per perusahaan (A7.4) | Baru, menggantikan `admin` |
| CS | Staf layanan pelanggan, satu orang per perusahaan (A7.4) | Baru, menggantikan `admin` |
| Pengawas | Kepala yang mewakili ketiga perusahaan (A7.3) | Peran `super_admin` yang mengelola akun, peran, hak peran atas fitur, dan proyek baru serta menjadi satu-satunya pembaca *log*; hak pemulihan ditambahkan pada inkremen kedua |
| Direksi dan *owner* | Pemegang peran `direksi` dan `owner` | Hak melihat data operasional tetap; hak membaca *log* (A7.2) dan daftar akun dicabut |
| Pembeli | Pemegang peran `customer` | Tetap |

Keterangan: kode A = jawaban wawancara pada Lampiran A, misalnya A7.4 = butir 4 bagian A.7.

Tabel 4.7 memuat matriks hak akses usulan inkremen pertama. Matriks ini menetapkan pembagian bidang, pemeriksaan hak, dan pembatasan pembaca catatan *log* yang sudah ada. Pemulihan dan pencatatan lengkap belum menjadi kemampuan inkremen pertama. Perubahan pada inkremen kedua ditunjukkan pada Tabel 4.12.

**Tabel 4.7 Matriks hak akses inkremen 1**

| Modul dan aksi | Tim teknis | CS | Pengawas | Direksi dan *owner* | Pembeli |
|---|---|---|---|---|---|
| Progres dan foto dokumentasi | B, T¹ ² | B¹ | B | B | B (unit miliknya) |
| Pembayaran dan kepemilikan unit | B¹ | B, T¹ ² | B | B | B (miliknya) |
| Klaster, unit, jadwal pembangunan, ubah data proyek | B¹ | B, T¹ | B | B | B (unit miliknya) |
| Serah terima dan retensi | B¹; T¹ foto sesudah perbaikan | B, T¹ | B | B | B (miliknya); mengajukan keluhan⁴ dan menanggapi serah terima |
| Proyek baru | – | – | Buat dan hapus | – | – |
| Akun pembeli | – | T | T | – | – |
| Akun staf dan peran | – | – | T³ | – | – |
| *Log* aktivitas: baca | – | – | B | – | – |
| *Log* aktivitas: ubah atau hapus | – | – | – | – | – |

Keterangan: B = baca; T = buat, ubah, dan hapus; – = tidak boleh; kode A = jawaban wawancara pada Lampiran A.

¹ Hanya pada data perusahaan tempat staf tersebut bekerja; staf dapat memegang proyek mana pun di perusahaannya (A7.8).
² Hak hapus berlaku pula atas data yang dibuat staf lain maupun data lama (A7.11, A7.12). Penghapusan masih mengikuti perilaku sistem lama pada inkremen pertama; mekanisme penghapusan sementara ditambahkan pada inkremen kedua.
³ Pengawas tidak boleh merangkap peran operasional.
⁴ Hak pembeli atas isian keluhan, termasuk foto sesudah perbaikan, dipertahankan seperti pada sistem lama (subbab 6.1.3.3).
Dibandingkan dengan Tabel 4.1, direksi dan *owner* tidak lagi dapat membaca *log* aktivitas, akun pembeli, dan akun staf. Hak membaca *log* dicabut karena *log* hanya dibaca pengawas (A7.1, A7.2). Pencabutan hak membaca daftar akun merupakan keputusan rancangan peneliti untuk menerapkan hak minimum dan dinilai sesuai oleh pengawas pada evaluasi inkremen pertama (subbab 5.1.4).

Pembagian bidang pada Tabel 4.7 menjadi pengaturan awal hak akses inkremen pertama. Pada perancangan inkremen pertama, Tabel 4.7 diperinci menjadi 13 fitur dengan aksi lihat, tambah, ubah, dan hapus tanpa mengubah pembagian bidang (subbab 5.1.1.1). Pengawas dapat mengubah hak setiap peran operasional atas fitur dan aksi melalui menu pengaturan hak akses (KF-03) sehingga pembagian tugas dapat disesuaikan tanpa mengubah kode. Matriks ini menerapkan kontrol pada subbab 2.2.2 melalui peran. Peran membatasi fitur dan aksi menurut bidang, sedangkan pembatasan data per perusahaan yang sudah ada tetap berlaku. Pemisahan tugas statis diterapkan dengan melarang pengawas merangkap peran tim teknis atau CS, serta dengan menutup kemungkinan memberikan hak membaca *log* kepada peran operasional melalui pengaturan hak akses. Pengawas tidak mengisi atau mengubah data harian, seperti progres dan pembayaran, sedangkan staf yang mengubah data tidak dapat membaca catatan *log*. Pembatasan hak pemulihan ditetapkan untuk inkremen kedua.

### 4.3.2 Kebutuhan Fungsional

Kebutuhan inkremen pertama ditetapkan berdasarkan wawancara 21 dan 26 Oktober 2026. Kebutuhan pencatatan nilai lama dan nilai baru serta pemulihan data belum diimplementasikan pada inkremen ini.

**Tabel 4.8 Kebutuhan fungsional inkremen 1**

| Kode | Kebutuhan | Sumber | Masalah |
|---|---|---|---|
| KF-01 | Pengawas dapat membuat dan mengubah akun staf perorangan, menetapkan perannya sebagai tim teknis atau CS pada satu perusahaan, serta menonaktifkan akun yang tidak dipakai lagi | A1.1, A1.4, A7.4 (akun perorangan); A5.7 (pengelola akun); A1.2, A7.6 (peran); penonaktifan¹ | M1 |
| KF-02 | Sistem menolak penetapan peran pengawas bersama peran operasional pada akun yang sama | Turunan¹ dari A7.1, A7.6, A7.9 | M1 |
| KF-03 | Pengawas dapat mengatur hak setiap peran operasional atas fitur dan aksi melalui menu pengaturan hak akses, dengan Tabel 4.7 sebagai pengaturan awal; hak membaca *log* aktivitas dan memulihkan data tidak dapat diberikan kepada peran operasional | A7.1, A7.9 (hak khusus pengawas); turunan¹ dari A5.4, A7.6, A7.12 (menu pengaturan) | M1 |
| KF-04 | Sistem memeriksa hak akses yang berlaku (awalnya Tabel 4.7) pada setiap aksi dan menolak aksi staf di luar hak perannya | A1.3, A3.2 | M1 |

Keterangan: kode A = jawaban wawancara Lampiran A; M1 = masalah pada Tabel 4.3; ¹ = keputusan peneliti berdasarkan kebutuhan narasumber.

Kolom Sumber menunjukkan kode jawaban wawancara pada Lampiran A yang menjadi dasar setiap kebutuhan. Sebagian isi kebutuhan inkremen pertama merupakan keputusan peneliti yang diturunkan dari jawaban tersebut. Larangan rangkap peran pada KF-02 diturunkan dari pemisahan tugas statis (subbab 2.2.2) atas pembagian tugas yang dinyatakan narasumber. Menurut pembagian itu, pengawas membaca *log* dan memulihkan data (A7.1, A7.9), sedangkan staf operasional mengisi data (A7.6). Menu pengaturan hak akses pada KF-03 diturunkan dari pembagian pengelola data yang berubah antara kunjungan pertama (A5.4) dan wawancara lanjutan (A7.6) serta dari permintaan fleksibilitas (A7.12) sehingga pembagian hak perlu dapat disesuaikan tanpa mengubah kode. Penonaktifan akun pada KF-01 dipilih sebagai pengganti penghapusan agar catatan *log* aktivitas lama tetap menunjuk akun pelakunya. Ketiga keputusan tersebut diperagakan kepada pengawas pada evaluasi inkremen pertama dan dinilai sesuai (subbab 5.1.4).

### 4.3.3 Kebutuhan Nonfungsional

Pada inkremen pertama, identitas akun perorangan mendukung keterlacakan (KNF-01), tetapi cakupan pencatatan belum lengkap. Kompatibilitas fungsi lama (KNF-03), termasuk antarmuka pemrograman aplikasi pembeli yang tidak diubah (KNF-04), diperiksa melalui pengujian regresi. Keutuhan data lama (KNF-05) diperiksa dengan membandingkan jumlah baris, relasi, dan total pembayaran sebelum serta sesudah migrasi. Kriteria lengkapnya disajikan pada subbab 4.5.

### 4.3.4 Pemodelan Kebutuhan

Gambar 4.4 memodelkan lingkup akun per staf dan penegakan hak akses pada inkremen pertama. UC01 dan UC02 merupakan fungsi baru, sedangkan UC03 sampai UC07 adalah fungsi yang sudah ada dan dibatasi melalui KF-04. Pada kelima fungsi lama tersebut, sistem memeriksa peran dan hak aksi sebelum menyimpan, mengubah, atau menghapus data. Aksi tanpa hak ditolak. Perilaku pencatatan dan penghapusan masih mengikuti sistem lama.

**Gambar 4.4 Diagram *use case* inkremen 1**

![Use case inkremen 1](Gambar/UML/Diagram use case inkremen 1.png){lebar=10.5cm}

Skenario fungsi baru UC01 dan UC02 dijelaskan pada Tabel 4.9 dan Tabel 4.10. Penambahan perilaku pencatatan dan pemulihan pada UC03 sampai UC07 diuraikan pada pemodelan kumulatif inkremen kedua.

**Tabel 4.9 Skenario UC01 Kelola akun staf**

| Bagian | Isi |
|---|---|
| Aktor | Pengawas |
| Prasyarat | Aktor masuk dengan akun perorangan berperan pengawas |
| Alur utama | 1. Aktor membuka daftar akun staf. 2. Aktor membuat akun baru atau memilih akun yang ada, lalu mengisi data, peran tim teknis atau CS, dan perusahaan. 3. Sistem memeriksa peran aktor dan kombinasi peran yang ditetapkan. 4. Sistem menyimpan akun; pencatatan *log* yang sudah ada tetap berjalan seperti sistem lama |
| Alur alternatif | 2a. Bila aktor menonaktifkan akun, sistem menolak akun tersebut masuk tanpa menghapus catatan *log* aktivitas atas namanya. 3a. Bila peran pengawas digabung dengan peran operasional pada akun yang sama, sistem menolak. 3b. Bila akun tim teknis atau CS tidak terikat ke satu perusahaan, sistem menolak. 3c. Bila aktor bukan pengawas, sistem menolak |
| Pascakondisi | Setiap staf memiliki akun perorangan dengan satu peran operasional |

**Tabel 4.10 Skenario UC02 Atur hak peran**

| Bagian | Isi |
|---|---|
| Aktor | Pengawas |
| Prasyarat | Aktor masuk dengan akun perorangan berperan pengawas |
| Alur utama | 1. Aktor membuka menu Hak Akses. 2. Aktor mengubah hak lihat, tambah, ubah, atau hapus suatu peran operasional atas fitur. 3. Sistem memeriksa peran aktor dan aturan ketergantungan antarfitur. 4. Sistem menyimpan perubahan hak peran |
| Alur alternatif | 2a. Hak membaca *log* aktivitas, memulihkan data, mengelola akun staf, dan membuat proyek tidak tersedia untuk peran operasional. 3a. Bila aktor bukan pengawas, sistem menolak |
| Pascakondisi | Hak setiap peran operasional sesuai pengaturan terakhir dan berlaku pada aksi berikutnya, atau paling lambat 10 detik kemudian bila peladen berjalan pada lebih dari satu proses |

## 4.4 Analisis Kebutuhan Inkremen 2: *Log* Aktivitas dan Pemulihan Data

### 4.4.1 Penggalian Kebutuhan

Komunikasi inkremen kedua dilakukan melalui wawancara dengan pengawas pada 15 Desember 2026 di kantor perusahaan, sesudah evaluasi inkremen pertama selesai. Wawancara ini mengonfirmasi bahan awal kebutuhan inkremen kedua yang disusun sebelum inkremen pertama. Hasil akhir komunikasi menjadi dasar KF-05 sampai KF-10. Inkremen ini menangani faktor penyebab masalah kedua, yaitu perubahan dan penghapusan data yang tidak dapat ditelusuri maupun dipulihkan.

Wawancara mengubah sebagian bahan awal. Perubahan tersebut ditunjukkan pada Tabel 4.11.

**Tabel 4.11 Perubahan kebutuhan inkremen 2 atas bahan awal**

| Bahan awal | Perubahan | Kebutuhan akhir | Sumber |
|---|---|---|---|
| Pencatatan *log* aktivitas pada 10 entitas dan 30 pasangan entitas dan operasi | Diperluas menjadi 11 entitas dan 39 pasangan sesuai daftar yang disetujui pengawas | KF-05, Tabel 4.14 | B2.1, B2.2, B6 |
| Pencatatan aksi yang ditolak | Dihapus karena pengawas menyatakan tidak perlu; penolakan aksi tetap dijalankan oleh KF-04 | – | B2.6 |
| *Log* aktivitas tidak dapat diubah atau dihapus selama data perusahaan masih disimpan | Masa simpan *log* aktivitas ditetapkan 30 hari | KF-06 | B2.7, B2.8 |
| Pembacaan *log* aktivitas dengan saringan entitas, pelaku, dan rentang waktu serta halaman riwayat progres per unit | Kebutuhan utama menjadi pencarian per unit; halaman riwayat progres dihapus | KF-07 | B2.3, B2.4, B2.5 |
| Hapus sementara pada progres, foto, dan pembayaran | Berlaku pada seluruh entitas yang dapat dihapus pada Tabel 4.14 | KF-08 | B3.1, B3.2, B3.3, B3.5 |
| Pemulihan data terhapus beserta relasinya | Relasi mencakup foto progres | KF-09 | B3.3, B3.4 |
| – | Kebutuhan baru berupa pemusnahan data terhapus oleh pengawas sebelum masa simpan berakhir | KF-10 | B3.6, B4.1 |

Keterangan: KF = kebutuhan fungsional inkremen kedua; kode B = jawaban wawancara kebutuhan inkremen kedua, misalnya B2.8 = butir 8 bagian B.2.

Karena pencatatan aksi yang ditolak dihapus, nomor kebutuhan sesudahnya bergeser satu dan pemusnahan data menjadi KF-10. Pengawas juga menyatakan tidak memerlukan pemberitahuan kepada staf saat datanya dipulihkan (B3.7). Urutan pengerjaan mengikuti permintaan pengawas, yaitu *log* aktivitas lebih dahulu, kemudian hapus sementara, pemulihan, dan pemusnahan (B5.1).


Pembagian bidang pada Tabel 4.7 tetap berlaku. Perubahan hak dan perilaku yang ditetapkan untuk inkremen kedua dirangkum pada Tabel 4.12. Tabel ini melengkapi matriks inkremen pertama tanpa mengulang hak yang tidak berubah.

**Tabel 4.12 Perubahan hak akses dan perilaku inkremen 2**

| Modul dan aksi | Perubahan dari inkremen 1 | Sumber |
|---|---|---|
| Penghapusan data dalam bidang | Hak hapus tetap mengikuti Tabel 4.7; penghapusan pada entitas yang dapat dipulihkan menjadi sementara | A7.11, A7.12, B3.1–B3.5 |
| Data terhapus | Pengawas dapat melihat, memulihkan, memusnahkan, dan mengubah masa simpan; peran lain tidak memiliki hak tersebut | A7.9, B3.3, B3.5, B3.6 |
| *Log* aktivitas | Hak baca tetap hanya untuk pengawas; pencatatan diperluas dan pencarian per unit ditambahkan; pengguna tidak dapat mengubah atau menghapus catatan | A7.1, B2.1–B2.8 |

### 4.4.2 Kebutuhan Fungsional

**Tabel 4.13 Kebutuhan fungsional inkremen 2**

| Kode | Kebutuhan | Sumber | Masalah |
|---|---|---|---|
| KF-05 | Sistem mencatat *log* aktivitas untuk setiap pasangan entitas dan operasi pada Tabel 4.14; untuk perubahan, catatan memuat isi sebelum dan sesudah diubah, sedangkan untuk penghapusan, catatan memuat isi data yang dihapus | B2.1, B2.2, B6² | M2 |
| KF-06 | Catatan *log* aktivitas tidak dapat diubah atau dihapus oleh pengguna, termasuk pengawas; pengecualian hanya dijalankan sistem, yaitu penghapusan catatan yang melewati masa simpan 30 hari dan pengosongan nilai pada KF-10 | B2.7, B2.8² | M2 |
| KF-07 | Pengawas dapat membaca *log* aktivitas dan mencarinya per unit; peran lain tidak dapat membaca *log* aktivitas | A3.4, A7.1, B2.3, B2.5² | M2 |
| KF-08 | Penghapusan data pada Tabel 4.14 yang dapat dipulihkan bersifat sementara, yaitu data tidak tampil bagi staf dan pembeli serta tidak dihitung, tetapi tetap tersimpan selama masa simpan 30 hari yang dapat diubah pengawas, lalu dimusnahkan otomatis | A3.3, A7.10, B3.1, B3.2, B3.3, B3.5² | M2 |
| KF-09 | Pengawas dapat memulihkan data terhapus beserta relasinya, termasuk foto progres, selama masa simpan | A7.9, B3.3, B3.4² | M2 |
| KF-10 | Pengawas dapat memusnahkan data terhapus sebelum masa simpan berakhir; bila data tersebut memuat data pribadi pembeli, nilai lama dan nilai baru pada catatan *log* aktivitasnya dikosongkan, sedangkan pelaku, waktu, dan aksi tetap disimpan | B3.6, B4.1² | M2 |

Keterangan: kode B = jawaban wawancara kebutuhan inkremen kedua pada 15 Desember 2026; M2 = masalah pada Tabel 4.3; ² = kebutuhan yang ditetapkan atau dikonfirmasi pada wawancara tersebut.

Tabel 4.14 menetapkan pasangan entitas dan operasi yang wajib dicatat dalam *log* aktivitas. Pasangan ini menjadi unit pengamatan ukuran cakupan *log* aktivitas pada Tabel 3.5.

**Tabel 4.14 Pasangan entitas dan operasi yang dicatat dalam *log* aktivitas**

| Entitas | Buat | Ubah | Hapus | Pulihkan |
|---|---|---|---|---|
| Progres | ✓ | ✓ | ✓ | ✓ |
| Foto dokumentasi | ✓ | – | ✓ | ✓ |
| Pembayaran | ✓ | ✓ | ✓ | ✓ |
| Kepemilikan unit | ✓ | ✓ | ✓ | ✓ |
| Proyek | ✓ | ✓ | ✓ | ✓ |
| Klaster | ✓ | ✓ | ✓ | ✓ |
| Unit | ✓ | ✓ | ✓ | ✓ |
| Jadwal pembangunan | ✓ | ✓ | ✓ | ✓ |
| Serah terima dan retensi | ✓ | ✓ | ✓ | ✓ |
| Akun staf | ✓ | ✓ | ✓¹ | – |
| Hak peran atas fitur | – | ✓ | – | – |

Keterangan: ✓ = pasangan entitas dan operasi dicatat dalam *log* aktivitas; – = operasi tidak tersedia pada entitas tersebut; KF-01 = kebutuhan fungsional pada Tabel 4.8.

¹ Berupa penonaktifan akun (KF-01), bukan penghapusan, agar catatan *log* aktivitas lama tetap menunjuk akun tersebut.

Setiap baris pada Tabel 4.14 adalah satu entitas data yang dikelola melalui panel admin sehingga tabel ini memuat 39 pasangan. Daftar ini mengikuti daftar data yang disetujui pengawas pada wawancara kebutuhan inkremen kedua (B6). Penetapan peran pada akun dicatat sebagai perubahan akun staf. Isi catatan mengikuti definisi catatan lengkap pada subbab 3.7. Foto tidak diubah, melainkan dihapus dan diunggah ulang, sehingga operasi ubah tidak berlaku. Operasi pulihkan berlaku pada seluruh entitas yang dihapus sementara, yaitu seluruh data yang perlu dapat dikembalikan menurut pengawas (B3.1). Hak peran atas fitur hanya diubah, tidak dibuat atau dihapus, karena daftar peran dan fitur ditetapkan sistem. Serah terima dan retensi dicatat sebagai satu baris sesuai daftar tersebut. Pemusnahan data dan perubahan masa simpan juga dicatat sebagai keputusan perancangan (subbab 5.2.1), tetapi tidak dihitung sebagai pasangan karena tidak termasuk daftar yang disetujui pengawas.

Akun pembeli tidak termasuk 39 pasangan karena tidak tercantum pada daftar B6. Meskipun demikian, pembuatan, perubahan, dan penghapusannya tetap dicatat karena akun pembeli tersimpan pada tabel yang sama dengan akun staf. Akun pembeli yang dihapus tidak dapat dipulihkan, dan hal ini dinilai sesuai oleh pengawas (subbab 5.2.4). Data perusahaan dan *banner* tidak dicatat karena tidak termasuk data operasional pada daftar tersebut.

Karena staf boleh mengubah dan menghapus data staf lain, catatan *log* aktivitas menjadi satu-satunya sarana untuk mengetahui siapa yang mengubah atau menghapus suatu data.

### 4.4.3 Kebutuhan Nonfungsional

Inkremen kedua melengkapi KNF-01, menerapkan KNF-02 dan KNF-06, serta menjaga kompatibilitas KNF-03 sampai KNF-05. Spesifikasi dan cara pembuktian setiap kebutuhan disajikan pada subbab 4.5.

### 4.4.4 Model Proses Bisnis Usulan

Model *to-be* berikut menggambarkan hasil kumulatif kedua inkremen, bukan kemampuan inkremen pertama saja. Model tersebut diturunkan dari perubahan pada Tabel 4.4 tanpa mengubah urutan kerja lapangan. Tabel 4.15 merangkum letak perubahannya, sedangkan model *to-be* ketiga proses ditunjukkan pada Gambar 4.5 sampai Gambar 4.7.

**Tabel 4.15 Letak perubahan proses *as-is* ke *to-be***

| Proses | *As-is* | *To-be* | Masalah |
|---|---|---|---|
| Semua proses | Staf masuk dengan akun admin bersama | Setiap staf masuk dengan akun perorangan; sistem memeriksa hak peran pada setiap aksi, lalu menolak aksi di luar hak | M1 |
| Pelaporan progres | Progres diperbarui dengan menimpa catatan yang sama tanpa *log* aktivitas | Progres tetap diperbarui dengan mengubah catatan yang sama, tetapi setiap perubahan tercatat dengan nilai lama dan nilai baru pada *log* aktivitas; progres tetap langsung terbit | M1, M2 |
| Pencatatan pembayaran | Dicatat melalui akun admin bersama; *log* aktivitas atas nama akun tanpa nilai lama | Dicatat CS setelah dicocokkan keuangan; *log* aktivitas mencatat orang, nilai lama, dan nilai baru | M1, M2 |
| Koreksi dan penghapusan | Staf mana pun mengubah atau menghapus secara permanen | Staf mengubah atau menghapus data dalam bidangnya, termasuk data staf lain; perubahan tercatat dengan nilai lama dan baru; penghapusan bersifat sementara dan dapat dipulihkan pengawas selama 30 hari | M1, M2 |

Keterangan: M1 dan M2 = masalah pada Tabel 4.3.

**Gambar 4.5 BPMN *to-be* pelaporan progres**

![TO-BE 1](Gambar/BPMN/TO-BE-1-Pelaporan-Progres.png)

Tim teknis masuk dengan akun perorangan, lalu mengisi atau memperbarui progres dan mengunggah foto. Sistem memeriksa bahwa pengguna berperan tim teknis. Bila pengguna berhak, sistem menyimpan progres beserta catatan *log* aktivitas, lalu mengirim notifikasi kepada pembeli seperti sebelumnya. Bila pengguna tidak berhak, aksi ditolak. Tidak ada pemeriksaan oleh orang kedua sesuai keterangan pengawas (A2.2, A5.5).

**Gambar 4.6 BPMN *to-be* pencatatan pembayaran**

![TO-BE 2](Gambar/BPMN/TO-BE-2-Pencatatan-Pembayaran.png)

Urutan kerja CS dan keuangan tidak berubah, dan Gambar 4.6 juga hanya memuat alur bukti yang cocok. Perbedaannya terletak pada akun perorangan, pemeriksaan hak peran, serta catatan *log* aktivitas yang menunjuk CS pencatat. Perubahan pembayaran mencatat nilai lama dan nilai baru, sedangkan penghapusan mengikuti alur koreksi pada Gambar 4.7.

**Gambar 4.7 BPMN *to-be* koreksi dan penghapusan data**

![TO-BE 3](Gambar/BPMN/TO-BE-3-Koreksi-Penghapusan.png)

Koreksi dibedakan menurut jenisnya. Untuk perubahan, sistem memeriksa hak peran. Bila staf berhak, sistem menyimpan perubahan beserta nilai lama dan nilai baru; bila tidak, perubahan ditolak. Untuk penghapusan, sistem memeriksa bahwa data berada dalam bidang staf, tanpa memandang siapa pembuat datanya (A7.12). Bila syarat terpenuhi, data dihapus sementara sehingga tidak tampil dan tidak dihitung, tetapi tetap tersimpan selama masa simpan. Bila kekeliruan penghapusan diketahui, pengawas memilih data terhapus dan memulihkannya (A7.9). Bila masa simpan belum berakhir, sistem mengembalikan data beserta relasinya dan mencatat pemulihan tersebut. Notifikasi kepada pembeli ketika tahap atau persentase progres berubah tetap dikirim seperti pada Gambar 4.3 (Tabel 4.24). Notifikasi tersebut tidak digambarkan pada Gambar 4.7 karena tidak mengalami perubahan.


### 4.4.5 Pemodelan Kebutuhan Kumulatif

Aktor pada diagram *use case* adalah peran pada Tabel 4.6 yang menjalankan fungsi baru atau fungsi lama yang perilakunya berubah. Direksi, *owner*, dan pembeli tidak digambarkan karena hanya membaca data seperti pada sistem lama, dan aplikasi pembeli berada di luar lingkup (subbab 1.5). Diagram *use case* kumulatif kedua inkremen ditunjukkan pada Gambar 4.8.

**Gambar 4.8 Diagram *use case* pengembangan lanjut**

![Use case](Gambar/UML/Gambar 4.7 Diagram use case.png){lebar=10.5cm}

<!-- Sumber: Gambar/UML/Gambar 4.7 Diagram use case.drawio (draw.io). Ekspor PNG dengan nama yang sama; lihat Gambar/SUMBER GAMBAR.md. -->

Gambar 4.8 memuat tiga aktor dan sembilan *use case*, masing-masing dengan satu tujuan utama. Pengawas mengelola akun staf (UC01) dan mengatur hak peran operasional atas fitur (UC02). Tim teknis mencatat progres (UC03) dan memperbarui progres (UC04), sedangkan CS mencatat pembayaran (UC05) dan mengubah pembayaran (UC06). Tim teknis dan CS dapat menghapus data dalam bidangnya (UC07). Pengawas juga mengelola data terhapus (UC08) dan melihat *log* aktivitas (UC09). Tujuan utama UC08 adalah memulihkan data, sedangkan pemusnahan dan pengubahan masa simpan menjadi alur alternatifnya. Fungsi lama yang tidak tergambar, seperti pengelolaan klaster, unit, kepemilikan, serah terima, dan retensi, tetap berjalan seperti sebelumnya, tetapi dibatasi hak peran dan dicatat pada *log* aktivitas (KF-04, KF-05).

Pada inkremen kedua, perubahan akun staf dan hak peran pada UC01 serta UC02 juga dicatat sesuai KF-05 dengan nilai lama dan nilai baru untuk operasi perubahan. UC03 sampai UC09 berikut memodelkan perilaku terkait pencatatan, penghapusan, pemulihan, serta pemanfaatan hak akses yang telah dibangun.

**Tabel 4.16 Skenario UC03 Catat progres**

| Bagian | Isi |
|---|---|
| Aktor | Tim teknis |
| Prasyarat | Aktor masuk dengan akun perorangan yang memiliki hak tambah progres |
| Alur utama | 1. Aktor memilih unit. 2. Aktor mengisi tahap, persentase, tanggal, dan catatan, lalu mengunggah foto. 3. Sistem memeriksa hak aktor. 4. Sistem menyimpan progres, menghitung ulang persentase unit, mencatat *log* aktivitas beserta nilai baru, lalu mengirim notifikasi kepada pembeli unit |
| Alur alternatif | 3a. Bila aktor tidak memiliki hak tambah progres, sistem menolak. 4a. Bila pencatatan *log* aktivitas gagal, sistem membatalkan penyimpanan |
| Pascakondisi | Progres baru tampil kepada pembeli dan tercatat pada *log* aktivitas |

**Tabel 4.17 Skenario UC04 Perbarui progres**

| Bagian | Isi |
|---|---|
| Aktor | Tim teknis |
| Prasyarat | Aktor masuk dengan akun perorangan yang memiliki hak ubah progres; progres unit sudah ada |
| Alur utama | 1. Aktor memilih progres pada suatu unit. 2. Aktor mengubah tahap, persentase, tanggal, catatan, atau foto. 3. Sistem memeriksa hak aktor. 4. Sistem menyimpan perubahan, menghitung ulang persentase unit, dan mencatat *log* aktivitas beserta nilai lama dan nilai baru. 5. Sistem mengirim notifikasi kepada pembeli unit bila tahap atau persentase berubah |
| Alur alternatif | 3a. Bila aktor tidak memiliki hak ubah progres, sistem menolak. 4a. Bila pencatatan *log* aktivitas gagal, sistem membatalkan perubahan |
| Pascakondisi | Progres yang diperbarui tampil kepada pembeli, dan nilai sebelum perubahan tercatat pada *log* aktivitas |

**Tabel 4.18 Skenario UC05 Catat pembayaran**

| Bagian | Isi |
|---|---|
| Aktor | CS |
| Prasyarat | Aktor masuk dengan akun perorangan yang memiliki hak tambah pembayaran; bukti pembayaran sudah dicocokkan bagian keuangan di luar sistem |
| Alur utama | 1. Aktor memilih kepemilikan unit. 2. Aktor mengisi nominal, tanggal, catatan, dan bukti pembayaran. 3. Sistem memeriksa hak aktor. 4. Sistem menyimpan pembayaran, menghitung ulang total dibayar, lalu mencatat *log* aktivitas beserta nilai baru |
| Alur alternatif | 3a. Bila aktor tidak memiliki hak tambah pembayaran, sistem menolak. 4a. Bila pencatatan *log* aktivitas gagal, sistem membatalkan penyimpanan |
| Pascakondisi | Pembayaran dan total dibayar tampil kepada pembeli |

**Tabel 4.19 Skenario UC06 Ubah pembayaran**

| Bagian | Isi |
|---|---|
| Aktor | CS |
| Prasyarat | Aktor masuk dengan akun perorangan yang memiliki hak ubah pembayaran; pembayaran sudah tercatat |
| Alur utama | 1. Aktor memilih pembayaran pada suatu kepemilikan unit. 2. Aktor mengubah nominal, tanggal, catatan, atau bukti pembayaran. 3. Sistem memeriksa hak aktor. 4. Sistem menyimpan perubahan, menghitung ulang total dibayar, dan mencatat *log* aktivitas beserta nilai lama dan nilai baru |
| Alur alternatif | 3a. Bila aktor tidak memiliki hak ubah pembayaran, sistem menolak. 4a. Bila pencatatan *log* aktivitas gagal, sistem membatalkan perubahan |
| Pascakondisi | Total dibayar yang baru tampil kepada pembeli, dan nominal sebelum perubahan dapat ditelusuri |

**Tabel 4.20 Skenario UC07 Hapus data**

| Bagian | Isi |
|---|---|
| Aktor | Tim teknis atau CS sesuai bidang data, misalnya tim teknis untuk progres dan foto serta CS untuk pembayaran |
| Prasyarat | Aktor masuk dengan akun perorangan; data berada pada perusahaan aktor |
| Alur utama | 1. Aktor memilih data dan memilih hapus. 2. Sistem memeriksa hak hapus aktor tanpa memandang pembuat data. 3. Sistem menyimpan data ke tempat penyimpanan data terhapus, mengecualikannya dari tampilan dan perhitungan, lalu mencatat *log* aktivitas beserta nilai lama |
| Alur alternatif | 2a. Bila aktor tidak memiliki hak hapus atas data tersebut, misalnya tim teknis menghapus pembayaran, sistem menolak penghapusan |
| Pascakondisi | Data tidak tampil dan tidak dihitung, tetapi tetap tersimpan selama masa simpan |

**Tabel 4.21 Skenario UC08 Kelola data terhapus**

| Bagian | Isi |
|---|---|
| Aktor | Pengawas |
| Prasyarat | Aktor masuk dengan akun perorangan berperan pengawas; terdapat data yang dihapus sementara |
| Alur utama | 1. Aktor membuka daftar data terhapus beserta pelaku dan waktu penghapusannya. 2. Aktor memilih data dan memilih pulihkan. 3. Sistem memeriksa masa simpan. 4. Sistem mengembalikan data beserta relasinya, menghitung ulang total pembayaran atau persentase progres bila perlu, dan mencatat *log* aktivitas |
| Alur alternatif | 1a. Aktor dapat mengubah masa simpan data terhapus. 2a. Bila aktor bukan pengawas, sistem menolak. 2b. Bila aktor memilih musnahkan, sistem menghapus data secara permanen, mengosongkan nilai yang memuat data pribadi pembeli pada catatan *log* aktivitasnya, dan mencatat pemusnahan tersebut. 3a. Bila masa simpan berakhir, data tidak dapat dipulihkan |
| Pascakondisi | Data yang dipulihkan tampil kembali dengan nilai semula |

**Tabel 4.22 Skenario UC09 Lihat *log* aktivitas**

| Bagian | Isi |
|---|---|
| Aktor | Pengawas |
| Prasyarat | Aktor masuk dengan akun perorangan berperan pengawas |
| Alur utama | 1. Aktor membuka *log* aktivitas. 2. Aktor mencari catatan suatu unit. 3. Sistem menampilkan pelaku, waktu, aksi, serta nilai lama dan nilai baru setiap catatan |
| Alur alternatif | 1a. Bila aktor bukan pengawas, sistem menolak. 3a. Bila aktor mencoba mengubah atau menghapus catatan, aplikasi tidak menyediakan aksi tersebut |
| Pascakondisi | Setiap perubahan, penghapusan, dan pemulihan selama masa simpan *log* dapat ditelusuri ke orangnya |

## 4.5 Kebutuhan Nonfungsional dan Perlakuan Data Lama

Kebutuhan nonfungsional ditetapkan berdasarkan risiko pengembangan, yaitu keamanan, keandalan, dan kompatibilitas sebagaimana dijelaskan pada subbab 2.2.10. Setiap kebutuhan memiliki alasan dan cara pembuktian. Inkremen pertama menyediakan identitas perorangan sebagai prasyarat KNF-01 serta memeriksa KNF-03, KNF-04 untuk fungsi lama, dan KNF-05. Inkremen kedua membuktikan keterlacakan pada cakupan yang ditetapkan (KNF-01), menambahkan KNF-02 dan KNF-06, serta memeriksa kembali KNF-03 sampai KNF-05 termasuk perilaku aplikasi pembeli terhadap data terhapus.

**Tabel 4.23 Kebutuhan nonfungsional**

| Kode | Sifat yang dibutuhkan | Kebutuhan | Cara pembuktian |
|---|---|---|---|
| KNF-01 | Keamanan | Keterlacakan untuk mengetahui pelaku kesalahan: setiap aksi pada Tabel 4.14 tercatat atas akun perorangan | Persamaan 3.1 dan pemeriksaan isi catatan; seluruh aksi pada skenario yang berhasil dijalankan tercatat atas akun perorangan |
| KNF-02 | Keandalan | Aman saat galat untuk mencegah perubahan tanpa catatan: perubahan data dan catatan *log* aktivitasnya disimpan dalam satu transaksi basis data sehingga bila pemeriksaan hak atau pencatatan *log* aktivitas gagal, aksi dibatalkan, bukan diteruskan | Kasus uji *black box* |
| KNF-03 | Kompatibilitas | Tanpa regresi untuk menjaga kelangsungan kerja: fungsi lama tetap berjalan setelah setiap inkremen, kecuali perubahan perilaku dan hak yang telah disepakati pada Tabel 4.7 dan Tabel 4.12 | Kasus uji *black box* fungsi lama |
| KNF-04 | Kompatibilitas | Kompatibilitas aplikasi pembeli agar layanan lama tetap berjalan: antarmuka pemrograman yang dibaca aplikasi pembeli tetap kompatibel dan tidak mengembalikan data terhapus | Kasus uji antarmuka pemrograman |
| KNF-05 | Kompatibilitas | Kompatibilitas data lama untuk menjaga keutuhan riwayat dan pembayaran sesuai Tabel 4.24; migrasi dinyatakan aman bila jumlah baris, relasi antartabel, dan total pembayaran per kepemilikan sama sebelum dan sesudah migrasi | Pembandingan sebelum dan sesudah migrasi (subbab 3.5.3) |
| KNF-06 | Keamanan | Minimasi isi *log* untuk mencegah paparan kredensial: catatan *log* aktivitas tidak memuat kata sandi, token, atau atribut lain yang tidak diperlukan untuk menelusuri perubahan; perubahan kata sandi dicatat tanpa nilainya | Kasus uji *black box* |

Keterangan: KNF-01 sampai KNF-06 = kode kebutuhan nonfungsional.

KNF-02 mengubah sifat *log* aktivitas yang ada. Saat ini kegagalan pencatatan *log* aktivitas diabaikan agar operasi tetap berjalan, sedangkan pada sistem usulan, operasi dan catatan *log* aktivitasnya berhasil atau gagal bersama. Perlakuan data lama ditetapkan pada Tabel 4.24.

**Tabel 4.24 Keputusan perlakuan data lama**

| No | Data lama | Perlakuan |
|---|---|---|
| 1 | 5 akun `admin`, yaitu 3 akun operasional yang dipakai bersama dan 2 akun penguji | Dinonaktifkan, bukan dihapus, setelah 12 akun perorangan dibuat (3 tim teknis dan 1 CS per perusahaan, A7.4), agar catatan lama tetap menunjuk akun tersebut |
| 2 | Progres, foto, dan pembayaran lama | Tetap dapat diubah dan dihapus staf sesuai bidangnya (A7.11) |
| 3 | 410 progres | Riwayat progres dimulai dari nilai saat migrasi; nilai sebelum migrasi tidak dapat direkonstruksi |
| 4 | 1.001 catatan *log* aktivitas lama | Dipertahankan apa adanya; nilai lama kosong |
| 5 | Penghapusan permanen pada data yang dapat dipulihkan menurut Tabel 4.14 | Diganti hapus sementara; *trigger* `update_total_dibayar` mengabaikan baris terhapus |
| 6 | Notifikasi progres | Tetap dikirim saat progres disimpan atau tahap dan persentasenya diubah |

Keterangan: kode A = jawaban wawancara pada Lampiran A, misalnya A7.4 = butir 4 bagian A.7.

Masa simpan data terhapus ditetapkan 30 hari (A7.10) dan dikonfirmasi ulang pada wawancara kebutuhan inkremen kedua (B3.3). Pengawas menghendaki data terhapus dapat dipulihkan karena kesalahan sering baru disadari beberapa hari kemudian (A3.3). Perusahaan juga menimbang masa 90 hari, tetapi memilih 30 hari agar data yang disimpan tidak terlalu banyak. Masa simpan dapat diubah pengawas (B3.5, KF-08) dalam batas pada subbab 5.2.2.3 dan berlaku bagi seluruh data yang dihapus sementara. Berkas foto pada penyimpanan berkas tidak dihapus selama masa simpan sehingga foto dapat dipulihkan bersama datanya (B3.4). Setelah masa simpan berakhir, data terhapus beserta berkasnya dimusnahkan. Pengawas juga dapat memusnahkan data terhapus sebelum masa simpan berakhir, misalnya untuk data yang salah total (B3.6, KF-10). *Log* aktivitas disimpan selama 30 hari (B2.8), lalu catatan yang melewati masa tersebut dihapus otomatis oleh sistem. Sesudah itu, pelaku dan nilai lama suatu perubahan tidak dapat ditelusuri lagi (subbab 6.5). Masa ini sama dengan masa simpan data terhapus dan lebih panjang daripada jeda penyadaran kesalahan yang disampaikan pengawas (A3.3, B1.4). Isi *log* aktivitas dibatasi pada atribut yang diperlukan untuk penelusuran (KNF-06). Untuk data yang memuat data pribadi pembeli, seperti pembayaran, pemusnahan mengikuti ketentuan penghapusan dan pemusnahan data pribadi pada UU Nomor 27 Tahun 2022 Pasal 43 dan 44 (subbab 2.2.3). Ketika data tersebut dimusnahkan, nilai lama dan nilai baru yang memuat data pribadinya pada *log* aktivitas ikut dikosongkan (B4.1), sedangkan pelaku, waktu, dan jenis aksi tetap disimpan.

Pemeriksaan *log* aktivitas bersifat reaktif. Pemeriksaan dimulai ketika kesalahan disadari staf atau dilaporkan pembeli. Pengawas lalu menelusuri perubahan pada unit terkait melalui pencarian per unit (KF-07) dan memulihkan data yang terhapus (KF-09). Data yang tidak terikat pada unit dicari melalui saringan lain (subbab 5.2.1). Masa simpan 30 hari cukup bagi alur ini selama kesalahan disadari dalam beberapa hari seperti keterangan pengawas (A3.3). Kesalahan yang disadari sesudah 30 hari tidak dapat ditelusuri lagi sehingga pemeriksaan berkala tetap disarankan (subbab 7.2). Pemeriksaan berkala tidak dirancang sebagai fitur karena frekuensinya merupakan kebijakan perusahaan.

## 4.6 Penelusuran Kebutuhan

Identitas perorangan dari inkremen pertama merupakan prasyarat KNF-01. Pemenuhan KNF-01 pada cakupan pasangan entitas dan operasi di Tabel 4.14 dinilai setelah inkremen kedua. KNF-03 sampai KNF-05 diperiksa sesuai perubahan pada masing-masing inkremen. Tabel 4.25 menghubungkan masalah, kebutuhan, dan ukuran perbandingan.

**Tabel 4.25 Matriks penelusuran awal**

| Masalah | Kebutuhan | Ukuran perbandingan (Tabel 3.5) |
|---|---|---|
| M1 | KF-01 s.d. KF-04, KNF-01 | Keterlacakan tindakan ke orang; penolakan aksi di luar hak |
| M2 | KF-05 s.d. KF-10, KNF-02, KNF-06 | Cakupan *log* aktivitas; pemulihan penghapusan |
| Kompatibilitas | KNF-03 s.d. KNF-05 | – (kasus uji fungsi lama dan pembandingan migrasi) |

Keterangan: M1 dan M2 = masalah pada Tabel 4.3; KF = kebutuhan fungsional pada Tabel 4.8 dan Tabel 4.13; KNF = kebutuhan nonfungsional pada Tabel 4.23; s.d. = sampai dengan.

Kebutuhan KF-06 dan KF-07 tidak diukur langsung oleh ukuran perbandingan. Keduanya dibuktikan dengan pengujian *black box* dan uji penerimaan.

Faktor penyebab pada Tabel 4.2 ditelusuri menurut jenisnya sesuai subbab 3.8. Faktor F2 dan F3 berjenis sistem sehingga dijawab langsung oleh kebutuhan inkremen pertama dan kedua. Faktor F4 berjenis prosedur, tetapi dapat ditopang sistem. Pembaruan progres dengan mengubah catatan yang sama tidak lagi menghilangkan nilai sebelumnya karena *log* aktivitas menyimpan nilai lama (KF-05). Faktor F1 dan F5 tidak dapat diatasi oleh modul karena bergantung pada kebijakan atasan dan sikap organisasi. Keduanya dijawab dengan rekomendasi kebijakan pada Bab 7, misalnya kewajiban satu akun untuk satu staf.

<!--
Hal yang perlu dicek: jumlah 39 pasangan pada Tabel 4.14 bila entitas berubah; subbab 1.5 memuat aplikasi pembeli di luar lingkup.
-->

