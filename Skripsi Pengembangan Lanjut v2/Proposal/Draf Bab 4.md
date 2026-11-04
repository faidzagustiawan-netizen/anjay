# BAB 4 ANALISIS KEBUTUHAN

<!--
Draf 3, 30 Oktober 2026. Hasil wawancara lanjutan 26 Oktober (Kunjungan Perusahaan/Hasil Wawancara Lanjutan 26 Oktober.md, kode A7.x):
pengawas = pemegang super admin dan satu-satunya pembaca log serta pemulih (A7.1, A7.3, A7.9); direksi dan owner hanya melihat data (A7.2);
CS mengisi semua data kecuali progres dan dokumentasi (A7.6, A7.7); proyek baru dibuat super admin (A7.5); penugasan banyak-ke-banyak (A7.8);
masa simpan 30 hari (A7.10); staf boleh mengubah dan menghapus data staf lain dan data lama dalam bidang dan proyek yang sama (A7.11, A7.12),
sehingga pembatasan "hapus hanya data milik sendiri" dari draf 2 dibatalkan. Tidak ada lagi penanda [konfirmasi].
Draf 2 (30 Oktober) ditulis ulang setelah kunjungan 1: dua masalah dan dua inkremen tanpa verifikasi atasan.
Tidak ada sitasi baru; yang dipakai sudah ada di Bab 2-3. Sitasi tanpa nomor halaman (revisi penulisan no. 10).
-->

Bab ini menyajikan hasil analisis kebutuhan sesuai langkah pada subbab 3.7, yaitu model proses bisnis yang berjalan, analisis masalah, rancangan ulang proses, model proses usulan, peran dan matriks hak akses, kebutuhan fungsional dan nonfungsional, pemodelan kebutuhan, serta pembagian inkremen. Sumber datanya adalah kode sistem, salinan basis data per 12 Oktober 2026, serta wawancara dengan pengawas PT PodoRukun pada kunjungan pertama dan wawancara lanjutan 26 Oktober 2026 (Lampiran A). Kode jawaban wawancara, misalnya A1.2, merujuk butir pada Lampiran A.

## 4.1 Sistem dan Proses Bisnis yang Berjalan

### 4.1.1 Gambaran PodoRukun Track

PodoRukun Track terdiri atas panel admin berbasis web, layanan *backend*, dan aplikasi bergerak untuk pembeli. Panel admin mengelola proyek, klaster, unit, jadwal pembangunan, progres dan foto dokumentasi, kepemilikan unit dan pembayaran, serah terima, retensi bangunan, serta akun pengguna. Sistem dipakai tiga perusahaan, dan data setiap perusahaan dipisahkan berdasarkan identitas perusahaan.

Aplikasi menyediakan lima peran, yaitu `super_admin`, `owner`, `direksi`, `admin`, dan `customer` (pembeli). Istilah admin pada naskah ini merujuk pada peran akun, bukan jabatan pegawai. Pada salinan basis data 12 Oktober 2026 terdapat 5 akun `admin`, 9 akun `direksi`, 3 akun `owner`, dan 1 akun `super_admin`. Kelima akun `admin` terdiri atas tiga akun operasional, satu untuk setiap perusahaan, dan dua akun penguji. Menurut pengawas, sistem hanya dipakai oleh tim teknis dan CS (A5.3). Di setiap perusahaan, satu akun `admin` dipakai bersamaan oleh empat orang, yaitu satu CS dan tiga anggota tim teknis (A1.1, A4.1). Tim teknis mengisi progres dan foto, sedangkan CS mengisi pembayaran serta data penjualan dan unit (A1.2). Tabel 4.1 merangkum hak setiap peran. Isi tabel diturunkan dari kode dan telah dinyatakan sesuai oleh pengawas (A5.2).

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
| Catatan log aktivitas | B | B | B | B | – |
| Perusahaan, banner | T | B | B | B | – |

Keterangan: B = baca; T = tulis (buat, ubah, hapus); – = tidak boleh. Peran `admin` dan `direksi` dibatasi pada data perusahaannya, sedangkan `super_admin` dan `owner` melihat data lintas perusahaan. Tidak ada pembatasan per proyek, per bidang, maupun per pembuat data.

Pengendalian yang sudah ada adalah autentikasi per akun, pembatasan aksi per peran di sisi peladen, dan pemisahan data per perusahaan. Fungsi pencatatan log aktivitas mulai berjalan pada Agustus 2026 dan dipanggil pada modul kepemilikan, autentikasi, klaster, perusahaan, proyek, unit, dan pengguna, tetapi tidak pada progres dan dokumentasi. Pencatatannya bersifat upaya terbaik (*best effort*), yaitu bila pencatatan gagal, kegagalan itu diabaikan dan operasi tetap berjalan. Pada salinan basis data, catatan log aktivitas hanya memuat entitas pembayaran, penjualan (kepemilikan unit), dan pengguna.

### 4.1.2 Model Proses Bisnis *As-Is*

Tiga proses kunci dimodelkan dengan BPMN, yaitu pelaporan progres, pencatatan pembayaran, serta koreksi dan penghapusan data. Ketiganya dipilih karena memuat titik terjadinya kedua masalah pada Bab 1. Model disusun dari kode dan basis data, lalu dinyatakan sesuai oleh pengawas pada kunjungan pertama (A5.1).

**Gambar 4.1 BPMN *as-is* pelaporan progres**

![AS-IS 1](Gambar/BPMN/AS-IS-1-Pelaporan-Progres.png)

Tim teknis memeriksa lapangan dan memotret, lalu masuk ke panel admin dengan akun admin bersama dan mengisi tahap, persentase, tanggal, serta catatan. Sistem menyimpan progres dan saat itu juga mengirim notifikasi kepada pembeli unit sehingga menyimpan sama dengan menerbitkan. Tidak ada pemeriksaan oleh orang kedua, baik di dalam maupun di luar sistem, karena tim teknis dan CS langsung mengerjakan sesuai pembagian tugasnya (A2.1). Pembaruan rutin dilakukan dengan mengubah catatan progres yang sama dan menambah foto (A2.4), sehingga nilai sebelumnya tertimpa.

**Gambar 4.2 BPMN *as-is* pencatatan pembayaran**

![AS-IS 2](Gambar/BPMN/AS-IS-2-Pencatatan-Pembayaran.png)

Pembeli membayar dan mengirim bukti pembayaran kepada CS. CS meneruskan bukti kepada bagian keuangan, yang mencocokkannya dengan mutasi rekening di luar sistem. Setelah bukti cocok, CS masuk dengan akun admin bersama dan mencatat nominal, tanggal, catatan, dan bukti (A1.5). Sistem menyimpan pembayaran, menghitung ulang total dibayar, dan mencatat log aktivitas atas nama akun admin, bukan atas nama orang.

**Gambar 4.3 BPMN *as-is* koreksi dan penghapusan data**

![AS-IS 3](Gambar/BPMN/AS-IS-3-Koreksi-Penghapusan.png)

Ketika kesalahan data diketahui, staf dari bidang mana pun dapat mengubah atau menghapus progres, foto, maupun pembayaran karena semua memakai peran admin yang sama. Perubahan menimpa nilai lama. Untuk pembayaran, log aktivitas mencatat nilai baru tanpa nilai lama. Untuk progres, perubahan tidak dicatat dalam log aktivitas, dan bila tahap atau persentase berubah, notifikasi dikirim ulang kepada pembeli. Penghapusan membuang baris secara permanen; untuk pembayaran, log aktivitas hanya mencatat identitas kepemilikan tanpa nominal yang dihapus.

## 4.2 Analisis Permasalahan

Masalah dicatat dalam *issue register* (Dumas, et al., 2018) pada Tabel 4.2. Setiap masalah memuat bukti, penyebab, dan dampaknya terhadap pengendalian. Penyebab dibedakan menjadi keterbatasan sistem yang terverifikasi dari kode dan prosedur yang diperoleh dari wawancara.

**Tabel 4.2 *Issue register***

| Kode | Masalah | Bukti (salinan 12 Oktober 2026, kode, dan wawancara) | Penyebab | Dampak pengendalian |
|---|---|---|---|---|
| M1 | Akun admin dipakai bersama sehingga pembagian tugas antarbidang tidak tercermin dan tindakan tidak tertelusur ke orang | Sebanyak 410 progres, 2.324 foto, dan 1.488 pembayaran diisi melalui akun admin, 398 progres, 2.292 foto, dan 1.469 pembayaran di antaranya melalui tiga akun operasional; 988 dari 1.001 catatan log aktivitas (99%) atas nama akun admin. Pengisi data yang keliru tidak dapat diketahui, dan data dapat diisi staf yang bukan bidangnya (A1.3) | Sistem: hanya satu peran operasional dengan hak tulis di semua modul; pembatasan hanya per perusahaan; tidak ada penugasan staf ke proyek. Prosedur: atasan tidak mewajibkan akun per orang (A1.4) | Tim teknis dapat mengubah atau menghapus pembayaran, CS dapat mengubah progres, dan setiap staf dapat membuka data seluruh proyek perusahaannya. Akun per orang saja tidak menyelesaikan masalah selama haknya sama |
| M2 | Perubahan dan penghapusan data tidak tertelusur dan tidak dapat dipulihkan | Progres dan dokumentasi: 0 catatan log aktivitas, padahal 236 dari 410 progres (58%) pernah diubah setelah dibuat. Sebanyak 261 perubahan pembayaran tercatat tanpa nilai lama. Sebanyak 74 penghapusan pembayaran bersifat permanen tanpa nominal yang dihapus. Pelaku perubahan dan penghapusan tidak pernah dapat diketahui (A3.1, A4.3) | Sistem: log aktivitas belum mencakup progres dan dokumentasi, tidak menyimpan nilai lama, bersifat upaya terbaik, dan tidak ada hapus sementara. Prosedur: pembaruan progres dilakukan dengan mengubah catatan yang sama (A2.4) | Nilai sebelum perubahan hilang; kesalahan ubah atau hapus tidak dapat ditelusuri maupun dikembalikan; kewajiban merekam pemrosesan data pribadi pembeli, khususnya data pembayaran dan kepemilikan (UU Nomor 27 Tahun 2022 Pasal 31), sulit dibuktikan |

Beberapa pola pada basis data mengarah pada koreksi atau uji coba, tetapi tidak diperlakukan sebagai kesalahan karena penyebabnya tidak dapat dipastikan:

1. Dari 37 penghapusan pembayaran yang waktu pembuatannya tercatat, 31 terjadi kurang dari sehari setelah dicatat, dan 18 di antaranya diikuti pembayaran baru untuk kepemilikan yang sama dalam 24 jam. Menurut pengawas, penghapusan tersebut kemungkinan besar berasal dari uji coba atau salah input, tetapi jejaknya sulit ditelusuri ulang (A3.5).
2. Sebanyak 53 progres bertanggal lebih dari sehari setelah tanggal input, dan 10 berkas foto identik dipakai pada unit di proyek berbeda. Menurut pengawas, tanggal yang maju berasal dari uji coba atau salah input, sedangkan foto yang sama memang dapat dipakai beberapa unit (A2.6).
3. Nama tahap ditulis dalam 19 variasi untuk sekitar empat tahap karena diisi bebas tanpa validasi. Temuan ini adalah masalah kualitas data di luar kedua masalah utama dan tidak ditangani dalam penelitian ini.

Perusahaan belum pernah menerima keluhan pembeli atas progres yang keliru karena kesalahan dapat langsung diubah (A2.5). Perusahaan juga tidak menemukan penghapusan yang disengaja (A3.1). Karena itu, urgensi perbaikan tidak bertumpu pada bukti kerugian, tetapi pada kemampuan pengendalian. Sistem belum menegakkan identitas unik, pemisahan tugas, dan hak minimum (subbab 2.2.3), serta belum memenuhi isi minimum catatan log aktivitas (subbab 2.2.4). Bukti untuk menelusuri kesalahan juga hilang setiap kali data diubah atau dihapus, dan jumlah kejadiannya terus bertambah. Antara 29 Agustus dan 12 Oktober 2026, penghapusan pembayaran permanen naik dari 43 menjadi 74, sedangkan perubahan pembayaran tanpa nilai lama naik dari 141 menjadi 261. Pengawas menyatakan kedua masalah sesuai dengan kondisi perusahaan (A4.1, A4.3).

## 4.3 Rancangan Ulang Proses

Proses usulan dirumuskan dengan *Heuristic Process Redesign* (subbab 2.2.9). Pada tahap *initiate*, tujuan kinerja ditetapkan pada dimensi kualitas, yaitu setiap tindakan atas data dibatasi sesuai tanggung jawab dan dapat ditelusuri ke pelakunya. Tujuan ini dibatasi oleh keterangan pengawas bahwa perusahaan tidak menghendaki pemeriksaan oleh orang kedua karena menambah waktu dan sumber daya (A2.2). Karena itu, kendali yang ditambahkan dijalankan oleh sistem dan tidak menambah langkah kerja manusia. Pada tahap *design*, setiap isu dipasangkan dengan heuristik dan kontrol yang belum terpenuhi, seperti yang ditunjukkan pada Tabel 4.3.

**Tabel 4.3 Pemasangan isu, heuristik, dan kontrol**

| Isu | Heuristik | Kontrol yang belum terpenuhi | Perubahan proses |
|---|---|---|---|
| M1: satu akun dan satu peran dipakai bersama oleh tim teknis dan CS | *Split responsibilities* | Identitas unik (IA-2); pemisahan tugas (AC-5); hak minimum (AC-6) | Setiap staf memakai akun perorangan dengan peran sesuai bidangnya dan hanya mengakses proyek yang ditugaskan |
| M1: setiap staf dapat membuka data seluruh proyek | *Split responsibilities* | Hak minimum (AC-6); perlindungan data di luar kewenangan (ASVS 4.2.1) | Staf hanya mengakses proyek yang ditugaskan kepadanya; satu staf dapat memegang banyak proyek (A7.8) |
| M2: perubahan dan penghapusan tidak tercatat dan nilai lama hilang | *Control addition* | Isi catatan log aktivitas (AU-3); pencatatan kegagalan kendali akses dan keterlacakan kejadian (ASVS 7.1.3, 7.1.4) | Sistem mencatat setiap pembuatan, perubahan, penghapusan, pemulihan, dan penolakan aksi beserta pelaku, nilai lama, dan nilai baru |
| M2: data yang terhapus tidak dapat dikembalikan | *Control addition* | Penghapusan sementara (subbab 2.2.4) | Penghapusan bersifat sementara; data terhapus dapat dipulihkan pengawas selama masa simpan 30 hari (A3.3, A7.9, A7.10) |
| M2: catatan log aktivitas dapat dibaca semua peran operasional | *Control addition* | Perlindungan catatan log aktivitas (ASVS 7.3.3) | Catatan log aktivitas hanya dibaca pengawas dan tidak dapat diubah atau dihapus melalui aplikasi (A3.4, A7.1) |

Kedua heuristik dipilih karena menargetkan dimensi kualitas. *Control addition* biasanya menambah waktu atau biaya proses (Dumas, et al., 2018). Pada rancangan ini, tambahan tersebut ditanggung sistem dalam bentuk pemeriksaan hak dan pencatatan otomatis sehingga urutan kerja staf tidak bertambah panjang.

Tahap *evaluate* dilakukan secara kualitatif dalam wawancara lanjutan bersama pengawas pada 26 Oktober 2026 (subbab 3.7, Lampiran A bagian A.7). Pada tahap ini, perusahaan memilih fleksibilitas antarstaf dalam satu bidang. Staf boleh mengubah dan menghapus data yang dibuat staf lain maupun data lama, selama data tersebut berada dalam bidang dan proyek yang ditugaskan kepadanya (A7.11, A7.12). Pilihan ini memperbarui keterangan kunjungan pertama bahwa staf hanya menghapus data yang diinputnya sendiri (A3.2, A5.6). Karena itu, pembatasan menurut pembuat data tidak dipakai. Pencegahan tetap diberikan oleh pembatasan bidang dan penugasan proyek, sedangkan kesalahan antarstaf dalam satu bidang ditangani dengan log aktivitas dan penghapusan yang dapat dipulihkan.

## 4.4 Proses Bisnis Usulan

Model *to-be* diturunkan dari perubahan pada Tabel 4.3 tanpa mengubah urutan kerja lapangan. Tabel 4.4 merangkum letak perubahannya.

**Tabel 4.4 Letak perubahan proses *as-is* ke *to-be***

| Proses | *As-is* | *To-be* | Masalah |
|---|---|---|---|
| Semua proses | Staf masuk dengan akun admin bersama | Setiap staf masuk dengan akun perorangan; sistem memeriksa hak peran dan penugasan proyek pada setiap aksi, lalu menolak dan mencatat aksi di luar hak | M1 |
| Pelaporan progres | Progres diperbarui dengan menimpa catatan yang sama tanpa log aktivitas | Progres tetap diperbarui dengan mengubah catatan yang sama, tetapi setiap perubahan tercatat dengan nilai lama dan nilai baru sebagai riwayat progres; progres tetap langsung terbit | M1, M2 |
| Pencatatan pembayaran | Dicatat melalui akun admin bersama; log aktivitas atas nama akun tanpa nilai lama | Dicatat CS pada proyek yang ditugaskan setelah dicocokkan keuangan; log aktivitas mencatat orang, nilai lama, dan nilai baru | M1, M2 |
| Koreksi dan penghapusan | Staf mana pun mengubah atau menghapus secara permanen | Staf mengubah atau menghapus data dalam bidang dan proyeknya, termasuk data staf lain; perubahan tercatat dengan nilai lama dan baru; penghapusan bersifat sementara dan dapat dipulihkan pengawas selama 30 hari | M1, M2 |

**Gambar 4.4 BPMN *to-be* pelaporan progres**

![TO-BE 1](Gambar/BPMN/TO-BE-1-Pelaporan-Progres.png)

Tim teknis masuk dengan akun perorangan, lalu mengisi atau memperbarui progres dan mengunggah foto. Sistem memeriksa bahwa pengguna berperan tim teknis dan ditugaskan pada proyek unit tersebut. Bila pengguna berhak, sistem menyimpan progres beserta catatan log aktivitas, lalu mengirim notifikasi kepada pembeli seperti sebelumnya. Bila pengguna tidak berhak, aksi ditolak dan penolakannya dicatat. Tidak ada pemeriksaan oleh orang kedua sesuai keterangan pengawas (A2.2, A5.5).

**Gambar 4.5 BPMN *to-be* pencatatan pembayaran**

![TO-BE 2](Gambar/BPMN/TO-BE-2-Pencatatan-Pembayaran.png)

Urutan kerja CS dan keuangan tidak berubah. Perbedaannya terletak pada akun perorangan, pemeriksaan hak peran dan penugasan proyek, serta catatan log aktivitas yang menunjuk CS pencatat. Perubahan pembayaran mencatat nilai lama dan nilai baru, sedangkan penghapusan mengikuti alur koreksi pada Gambar 4.6.

**Gambar 4.6 BPMN *to-be* koreksi dan penghapusan data**

![TO-BE 3](Gambar/BPMN/TO-BE-3-Koreksi-Penghapusan.png)

Koreksi dibedakan menurut jenisnya. Untuk perubahan, sistem memeriksa hak peran dan penugasan proyek. Bila staf berhak, sistem menyimpan perubahan beserta nilai lama dan nilai baru; bila tidak, perubahan ditolak dan penolakan dicatat. Untuk penghapusan, sistem memeriksa bahwa data berada dalam bidang dan proyek yang ditugaskan kepada staf, tanpa memandang siapa pembuat datanya (A7.12). Bila syarat terpenuhi, data dihapus sementara sehingga tidak tampil dan tidak dihitung, tetapi tetap tersimpan selama masa simpan. Bila kekeliruan penghapusan diketahui, pengawas memilih data terhapus dan memulihkannya (A7.9). Bila masa simpan belum berakhir, sistem mengembalikan data beserta relasinya dan mencatat pemulihan tersebut.

## 4.5 Aktor, Peran, dan Matriks Hak Akses

Peran operasional `admin` dipecah menurut bidang yang mengisi data, yaitu tim teknis dan CS (A1.2, A5.3). Tim teknis mengisi progres dan dokumentasinya, sedangkan CS mengisi data lainnya (A7.6, A7.7). Pengawas adalah atasan yang mewakili ketiga perusahaan dan memegang akun `super_admin` (A5.7, A7.3) sehingga pengelolaan akun, pembacaan log, dan pemulihan data berada pada satu peran. Tabel 4.5 memuat peran usulan.

**Tabel 4.5 Peran usulan**

| Peran | Dipegang oleh | Asal |
|---|---|---|
| Tim teknis | Staf lapangan, tiga orang per perusahaan (A7.4) | Baru, menggantikan `admin` |
| CS | Staf layanan pelanggan, satu orang per perusahaan (A7.4) | Baru, menggantikan `admin` |
| Pengawas | Kepala yang mewakili ketiga perusahaan (A7.3) | Peran `super_admin`, ditambah hak membaca log dan memulihkan data; mengelola akun, peran, penugasan, dan proyek baru |
| Direksi dan owner | Pemegang peran `direksi` dan `owner` | Tetap, hanya melihat data operasional tanpa log (A7.2) |
| Pembeli | Pemegang peran `customer` | Tetap |

Tabel 4.6 memuat matriks hak akses usulan. Lambang yang dipakai adalah B (baca), T (buat, ubah, dan hapus), P (pulihkan), dan – (tidak boleh).

**Tabel 4.6 Matriks hak akses usulan**

| Modul dan aksi | Tim teknis | CS | Pengawas | Direksi dan owner | Pembeli |
|---|---|---|---|---|---|
| Progres dan foto dokumentasi | B, T¹ ² | B¹ | B | B | B (unit miliknya) |
| Pembayaran dan kepemilikan unit | B¹ | B, T¹ ² | B | B | B (miliknya) |
| Klaster, unit, jadwal pembangunan, ubah data proyek | B¹ | B, T¹ | B | B | B (unit miliknya) |
| Serah terima dan retensi | B¹; T¹ foto sesudah perbaikan | B, T¹ | B | B | B (miliknya) |
| Proyek baru | – | – | T | – | – |
| Data terhapus: pulihkan | – | – | P | – | – |
| Akun pembeli | – | T | T | – | – |
| Akun staf, peran, penugasan proyek | – | – | T³ | – | – |
| Log aktivitas: baca | – | – | B | – | – |
| Log aktivitas: ubah atau hapus | – | – | – | – | – |

¹ Hanya pada proyek yang ditugaskan kepada staf tersebut (A7.8).
² Penghapusan progres, foto, dan pembayaran bersifat sementara dan berlaku pula atas data yang dibuat staf lain maupun data lama (A7.11, A7.12).
³ Pengawas tidak boleh merangkap peran operasional.

Matriks ini menerapkan kontrol pada subbab 2.2.3 dalam dua lapis. Peran membatasi aksi menurut bidang, dan penugasan membatasi proyek yang dapat diakses. Pemisahan tugas statis diterapkan dengan melarang pengawas merangkap peran tim teknis atau CS. Dengan larangan ini, pihak yang membaca log dan memulihkan data tidak dapat mengubah data operasional, sedangkan staf yang mengubah data tidak dapat membaca maupun menghapus log yang merekam tindakannya.

## 4.6 Kebutuhan Fungsional dan Nonfungsional

### 4.6.1 Kebutuhan Fungsional

Kebutuhan fungsional (KF) dikelompokkan per inkremen sesuai Tabel 1.1, seperti yang ditunjukkan pada Tabel 4.7.

**Tabel 4.7 Kebutuhan fungsional**

| Kode | Kebutuhan | Masalah |
|---|---|---|
| **Inkremen 1** | | |
| KF-01 | Pengawas dapat membuat, mengubah, dan menonaktifkan akun staf perorangan serta menetapkan perannya | M1 |
| KF-02 | Sistem menolak penetapan peran pengawas bersama peran operasional pada akun yang sama | M1 |
| KF-03 | Sistem menegakkan matriks hak akses (Tabel 4.6) di sisi peladen pada setiap aksi dan menolak aksi di luar hak peran | M1 |
| KF-04 | Pengawas dapat membuat proyek serta menugaskan dan mencabut penugasan staf pada proyek; satu staf dapat ditugaskan pada banyak proyek dan satu proyek dapat dipegang banyak staf | M1 |
| KF-05 | Sistem membatasi tim teknis dan CS pada data proyek yang ditugaskan kepadanya | M1 |
| **Inkremen 2** | | |
| KF-06 | Sistem mencatat log aktivitas untuk setiap pasangan entitas dan operasi pada Tabel 4.8, berisi pelaku, waktu, serta nilai sesuai jenis operasi | M2 |
| KF-07 | Sistem mencatat setiap aksi yang ditolak beserta pelaku, aksi, dan data yang dituju | M2 |
| KF-08 | Catatan log aktivitas tidak dapat diubah atau dihapus melalui aplikasi | M2 |
| KF-09 | Pengawas dapat membaca log aktivitas, menyaringnya menurut entitas, pelaku, dan rentang waktu, serta melihat riwayat perubahan progres per unit | M2 |
| KF-10 | Penghapusan progres, foto, dan pembayaran bersifat sementara, yaitu data tidak tampil dan tidak dihitung, tetapi tetap tersimpan selama masa simpan 30 hari yang dapat diubah pengawas | M2 |
| KF-11 | Pengawas dapat memulihkan data terhapus beserta relasinya selama masa simpan | M2 |

Tabel 4.8 menetapkan pasangan entitas dan operasi yang wajib dicatat dalam log aktivitas. Pasangan ini menjadi unit pengamatan ukuran cakupan log aktivitas pada Tabel 3.4.

**Tabel 4.8 Pasangan entitas dan operasi yang dicatat dalam log aktivitas**

| Entitas | Buat | Ubah | Hapus | Pulihkan |
|---|---|---|---|---|
| Progres | ✓ | ✓ | ✓ | ✓ |
| Foto dokumentasi | ✓ | – | ✓ | ✓ |
| Pembayaran | ✓ | ✓ | ✓ | ✓ |
| Kepemilikan unit | ✓ | ✓ | ✓ | – |
| Proyek, klaster, unit, jadwal pembangunan | ✓ | ✓ | ✓ | – |
| Akun staf, peran, penugasan | ✓ | ✓ | ✓ | – |

Tabel 4.8 memuat 20 pasangan. Isi catatan mengikuti definisi catatan lengkap pada subbab 3.10. Foto tidak diubah, melainkan dihapus dan diunggah ulang, sehingga operasi ubah tidak berlaku. Operasi pulihkan hanya berlaku pada entitas yang dihapus sementara. Penolakan aksi di luar hak dicatat menurut KF-07 dan tidak dihitung sebagai pasangan. Karena staf boleh mengubah dan menghapus data staf lain, catatan log aktivitas menjadi satu-satunya sarana untuk mengetahui siapa yang mengubah atau menghapus suatu data.

### 4.6.2 Kebutuhan Nonfungsional

Kebutuhan nonfungsional (KNF) dibatasi pada kebutuhan yang diuji, seperti yang ditunjukkan pada Tabel 4.9.

**Tabel 4.9 Kebutuhan nonfungsional**

| Kode | Kebutuhan | Cara pembuktian |
|---|---|---|
| KNF-01 | Keterlacakan: setiap aksi buat, ubah, hapus, dan pulihkan tercatat atas akun perorangan | Persamaan 3.1 |
| KNF-02 | Aman saat galat: bila pemeriksaan hak atau pencatatan log aktivitas gagal, aksi dibatalkan, bukan diteruskan | Kasus uji *black box* |
| KNF-03 | Integrasi tanpa regresi: fungsi lama tetap berjalan setelah setiap inkremen | Kasus uji *black box* fungsi lama |
| KNF-04 | Kompatibilitas aplikasi pembeli: antarmuka pemrograman yang dibaca aplikasi pembeli tetap kompatibel dan tidak mengembalikan data terhapus | Kasus uji antarmuka pemrograman |
| KNF-05 | Kompatibilitas data lama sesuai Tabel 4.10; migrasi dinyatakan aman bila jumlah baris, relasi antartabel, dan total pembayaran per kepemilikan sama sebelum dan sesudah migrasi | Pembandingan sebelum dan sesudah migrasi (subbab 3.8.2) |

KNF-02 mengubah sifat log aktivitas yang ada. Saat ini kegagalan pencatatan log aktivitas diabaikan agar operasi tetap berjalan, sedangkan pada sistem usulan, operasi dan catatan log aktivitasnya berhasil atau gagal bersama. Perlakuan data lama ditetapkan pada Tabel 4.10.

**Tabel 4.10 Keputusan perlakuan data lama**

| No | Data lama | Perlakuan |
|---|---|---|
| 1 | 5 akun `admin` bersama | Dinonaktifkan, bukan dihapus, setelah 12 akun perorangan dibuat (3 tim teknis dan 1 CS per perusahaan, A7.4), agar catatan lama tetap menunjuk akun tersebut |
| 2 | Progres, foto, dan pembayaran lama | Tetap dapat diubah dan dihapus staf sesuai bidang dan penugasan proyek (A7.11) |
| 3 | 410 progres | Riwayat progres dimulai dari nilai saat migrasi; nilai sebelum migrasi tidak dapat direkonstruksi |
| 4 | 1.001 catatan log aktivitas lama | Dipertahankan apa adanya; nilai lama kosong |
| 5 | Penghapusan permanen pada progres, dokumentasi, dan pembayaran | Diganti hapus sementara; *trigger* `update_total_dibayar` mengabaikan baris terhapus |
| 6 | Notifikasi progres | Tetap dikirim saat progres disimpan atau tahap dan persentasenya diubah |

Masa simpan data terhapus ditetapkan 30 hari (A7.10). Pengawas menghendaki data terhapus dapat dipulihkan karena kesalahan sering baru disadari beberapa hari kemudian (A3.3). Perusahaan juga menimbang masa 90 hari, tetapi memilih 30 hari agar data yang disimpan tidak terlalu banyak. Masa simpan dibuat sebagai nilai yang dapat diubah pengawas (KF-10). Masa simpan ini hanya berlaku bagi data yang dihapus sementara, sedangkan log aktivitas tetap tersimpan. Setelah masa simpan berakhir, data terhapus dimusnahkan. Untuk data yang memuat data pribadi pembeli, seperti pembayaran, pemusnahan mengikuti ketentuan penghapusan dan pemusnahan data pribadi pada UU Nomor 27 Tahun 2022 Pasal 43 dan 44 (subbab 2.2.4).

## 4.7 Pemodelan Kebutuhan

### 4.7.1 Diagram *Use Case*

Aktor pada diagram *use case* adalah peran pada Tabel 4.5 yang menjalankan fungsi baru. Direksi, owner, dan pembeli tidak digambarkan karena hanya membaca data seperti pada sistem lama, dan aplikasi pembeli berada di luar lingkup (subbab 1.5). Diagram *use case* ditunjukkan pada Gambar 4.7.

**Gambar 4.7 Diagram *use case* pengembangan lanjut**

![Use case](Gambar/UML/Gambar 4.7 Diagram use case.png)

<!-- Sumber: Gambar/UML/Gambar 4.7 Diagram use case.drawio (draw.io). Ekspor PNG dengan nama yang sama; lihat Gambar/SUMBER GAMBAR.md. -->

Gambar 4.7 memuat tiga aktor dan tujuh *use case*. Tim teknis mencatat dan memperbarui progres (UC03), sedangkan CS mencatat dan mengubah pembayaran (UC04); keduanya dapat menghapus data dalam bidangnya (UC05). Pengawas mengelola akun staf dan peran (UC01), mengelola penugasan proyek (UC02), memulihkan data terhapus (UC06), dan melihat log aktivitas (UC07). Fungsi lama yang tidak tergambar, seperti pengelolaan klaster, unit, kepemilikan, serah terima, dan retensi, tetap berjalan seperti sebelumnya, tetapi dibatasi peran, penugasan, dan pencatatan log aktivitas (KF-03, KF-05, KF-06).

### 4.7.2 Skenario *Use Case*

Skenario disajikan untuk ketujuh *use case* pada Gambar 4.7, seperti yang ditunjukkan pada Tabel 4.11 sampai Tabel 4.17. Skenario ini menjadi dasar kasus uji dan skenario uji terima pada setiap inkremen.

**Tabel 4.11 Skenario UC01 Kelola akun staf dan peran**

| Bagian | Isi |
|---|---|
| Aktor | Pengawas |
| Prasyarat | Aktor masuk dengan akun perorangan berperan pengawas |
| Alur utama | 1. Aktor membuka daftar akun staf. 2. Aktor membuat akun baru atau memilih akun yang ada, lalu mengisi data dan peran tim teknis atau CS. 3. Sistem memeriksa peran aktor dan kombinasi peran yang ditetapkan. 4. Sistem menyimpan akun dan mencatat log aktivitas beserta nilai lama dan nilai baru |
| Alur alternatif | 2a. Aktor menonaktifkan akun: sistem menolak akun tersebut masuk tanpa menghapus catatan log aktivitas atas namanya. 3a. Peran pengawas digabung dengan peran operasional pada akun yang sama: sistem menolak dan mencatat penolakan. 3b. Aktor bukan pengawas: sistem menolak dan mencatat penolakan |
| Pascakondisi | Setiap staf memiliki akun perorangan dengan satu peran operasional |

**Tabel 4.12 Skenario UC02 Kelola penugasan proyek**

| Bagian | Isi |
|---|---|
| Aktor | Pengawas |
| Prasyarat | Aktor masuk dengan akun perorangan berperan pengawas; akun staf dan proyek sudah tersedia |
| Alur utama | 1. Aktor memilih proyek, atau membuat proyek baru. 2. Aktor menambah atau mencabut staf yang ditugaskan pada proyek tersebut. 3. Sistem memeriksa peran aktor. 4. Sistem menyimpan penugasan dan mencatat log aktivitas |
| Alur alternatif | 2a. Staf yang dipilih sudah ditugaskan pada proyek lain: penugasan tetap disimpan karena satu staf dapat memegang banyak proyek. 3a. Aktor bukan pengawas: sistem menolak dan mencatat penolakan |
| Pascakondisi | Staf hanya dapat membuka dan mengubah data pada proyek yang ditugaskan kepadanya |

**Tabel 4.13 Skenario UC03 Catat dan perbarui progres**

| Bagian | Isi |
|---|---|
| Aktor | Tim teknis |
| Prasyarat | Aktor masuk dengan akun perorangan dan ditugaskan pada proyek unit tersebut |
| Alur utama | 1. Aktor memilih unit. 2. Aktor mengisi atau mengubah tahap, persentase, tanggal, dan catatan, lalu mengunggah foto. 3. Sistem memeriksa peran dan penugasan aktor. 4. Sistem menyimpan progres, mencatat log aktivitas beserta nilai lama dan nilai baru, lalu mengirim notifikasi kepada pembeli unit |
| Alur alternatif | 3a. Unit berada di proyek yang tidak ditugaskan, atau aktor bukan tim teknis: sistem menolak aksi dan mencatat penolakan. 4a. Pencatatan log aktivitas gagal: sistem membatalkan penyimpanan |
| Pascakondisi | Progres tampil kepada pembeli, dan nilai sebelum perubahan tersimpan di riwayat progres |

**Tabel 4.14 Skenario UC04 Catat dan ubah pembayaran**

| Bagian | Isi |
|---|---|
| Aktor | CS |
| Prasyarat | Aktor masuk dengan akun perorangan dan ditugaskan pada proyek unit tersebut; bukti pembayaran sudah dicocokkan bagian keuangan di luar sistem |
| Alur utama | 1. Aktor memilih kepemilikan unit. 2. Aktor mengisi atau mengubah nominal, tanggal, catatan, dan bukti pembayaran. 3. Sistem memeriksa peran dan penugasan aktor. 4. Sistem menyimpan pembayaran, menghitung ulang total dibayar, lalu mencatat log aktivitas beserta nilai lama dan nilai baru |
| Alur alternatif | 3a. Unit berada di proyek yang tidak ditugaskan, atau aktor bukan CS: sistem menolak aksi dan mencatat penolakan. 4a. Pencatatan log aktivitas gagal: sistem membatalkan penyimpanan |
| Pascakondisi | Pembayaran dan total dibayar tampil kepada pembeli, dan nominal sebelum perubahan dapat ditelusuri |

**Tabel 4.15 Skenario UC05 Hapus data**

| Bagian | Isi |
|---|---|
| Aktor | Tim teknis (progres dan foto) atau CS (pembayaran) |
| Prasyarat | Aktor masuk dengan akun perorangan; data berada pada proyek yang ditugaskan kepada aktor |
| Alur utama | 1. Aktor memilih data dan memilih hapus. 2. Sistem memeriksa peran dan penugasan aktor tanpa memandang pembuat data. 3. Sistem menandai data sebagai terhapus, mengecualikannya dari tampilan dan perhitungan total pembayaran, lalu mencatat log aktivitas beserta nilai lama |
| Alur alternatif | 2a. Data di luar bidang aktor, misalnya tim teknis menghapus pembayaran: sistem menolak dan mencatat penolakan. 2b. Data berada pada proyek yang tidak ditugaskan: sistem menolak dan mencatat penolakan |
| Pascakondisi | Data tidak tampil dan tidak dihitung, tetapi tetap tersimpan selama masa simpan |

**Tabel 4.16 Skenario UC06 Pulihkan data terhapus**

| Bagian | Isi |
|---|---|
| Aktor | Pengawas |
| Prasyarat | Aktor masuk dengan akun perorangan; terdapat data yang dihapus sementara |
| Alur utama | 1. Aktor membuka daftar data terhapus beserta pelaku dan waktu penghapusannya. 2. Aktor memilih data dan memilih pulihkan. 3. Sistem memeriksa masa simpan. 4. Sistem mengembalikan data beserta relasinya, menghitung ulang total pembayaran bila data berupa pembayaran, dan mencatat log aktivitas |
| Alur alternatif | 2a. Aktor bukan pengawas: sistem menolak dan mencatat penolakan. 3a. Masa simpan berakhir: data tidak dapat dipulihkan |
| Pascakondisi | Data tampil kembali dengan nilai semula |

**Tabel 4.17 Skenario UC07 Lihat log aktivitas**

| Bagian | Isi |
|---|---|
| Aktor | Pengawas |
| Prasyarat | Aktor masuk dengan akun perorangan berperan pengawas |
| Alur utama | 1. Aktor membuka log aktivitas. 2. Aktor menyaring catatan menurut entitas, pelaku, dan rentang waktu. 3. Sistem menampilkan pelaku, waktu, aksi, serta nilai lama dan nilai baru setiap catatan. 4. Aktor dapat membuka riwayat perubahan progres suatu unit |
| Alur alternatif | 1a. Aktor bukan pengawas: sistem menolak dan mencatat penolakan. 3a. Aktor mencoba mengubah atau menghapus catatan: aplikasi tidak menyediakan aksi tersebut |
| Pascakondisi | Setiap perubahan, penghapusan, pemulihan, dan penolakan dapat ditelusuri ke orangnya |

## 4.8 Pembagian Inkremen dan Matriks Penelusuran Awal

Kebutuhan dibagi menjadi dua inkremen sesuai ketergantungannya, seperti yang ditunjukkan pada Tabel 4.18. Inkremen pertama dikerjakan lebih dahulu karena log aktivitas pada inkremen kedua membutuhkan identitas perorangan.

**Tabel 4.18 Pembagian inkremen**

| Inkremen | Fitur | Kebutuhan | Bergantung pada |
|---|---|---|---|
| 1 | Akun per staf dan matriks hak akses; penugasan staf per proyek | KF-01 s.d. KF-05; KNF-05 (Tabel 4.10 baris 1-2) | – |
| 2 | Log aktivitas dengan nilai lama dan nilai baru; penghapusan yang dapat dipulihkan | KF-06 s.d. KF-11; KNF-02; KNF-04; KNF-05 (Tabel 4.10 baris 3-5) | Identitas perorangan (inkremen 1) |

KNF-01 dan KNF-03 berlaku pada setiap inkremen. Tabel 4.19 menghubungkan masalah, kebutuhan, dan ukuran perbandingan. Matriks ini dilengkapi dengan kode kasus uji pada tahap pengujian setiap inkremen (subbab 3.8.3).

**Tabel 4.19 Matriks penelusuran awal**

| Masalah | Kebutuhan | Ukuran perbandingan (Tabel 3.4) |
|---|---|---|
| M1 | KF-01 s.d. KF-05, KNF-01 | Keterlacakan tindakan ke orang; penolakan aksi di luar hak |
| M2 | KF-06 s.d. KF-11, KNF-02 | Cakupan log aktivitas; pemulihan penghapusan |
| Integrasi | KNF-03 s.d. KNF-05 | – (kasus uji fungsi lama dan pembandingan migrasi) |

<!--
Hal yang perlu dicek: jumlah 20 pasangan pada Tabel 4.8 bila entitas berubah; subbab 1.5 memuat aplikasi pembeli di luar lingkup.
-->
