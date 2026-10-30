# BAB 4 ANALISIS KEBUTUHAN

<!--
Draf 2, 30 Oktober 2026. Ditulis ulang dari draf 1 (24 Oktober) setelah kunjungan 1 (Kunjungan Perusahaan/Hasil Wawancara Kunjungan 1.md).
Perubahan utama: perusahaan menolak pemeriksaan progres oleh orang kedua (A2.2, A2.3, A4.2, A5.5), sehingga masalah verifikasi,
peran pemeriksa, dan inkremen verifikasi dikeluarkan. Dua masalah dan dua inkremen, selaras dengan Bab 1 draf 4 (Tabel 1.1).
Peran mengikuti A1.1, A1.2, A5.3, A5.4 (tim teknis dan CS), A3.4 (audit dibaca atasan), A5.6 (hapus data milik sendiri), A5.7 (super admin dipegang kepala).
Sumber lain: kode (salinan backend 5 Oktober), "Analisis/Temuan Basis Data.md" (salinan 12 Oktober), "Draf Matriks Hak Akses.md" draf 2, BPMN di "Gambar/BPMN/".
Penanda [konfirmasi] = ditanyakan pada tinjauan daring atau kunjungan 2 (daftar di akhir berkas).
Tidak ada sitasi baru; yang dipakai sudah ada di Bab 2-3. Sitasi tanpa nomor halaman (revisi penulisan no. 10).
-->

Bab ini menyajikan hasil analisis kebutuhan sesuai langkah pada subbab 3.7, yaitu model proses bisnis yang berjalan, analisis masalah, rancangan ulang proses, model proses usulan, peran dan matriks hak akses, kebutuhan fungsional dan nonfungsional, pemodelan kebutuhan, serta pembagian inkremen. Sumber datanya adalah kode sistem, salinan basis data per 12 Oktober 2026, dan wawancara dengan pengawas PT PodoRukun pada kunjungan pertama (Lampiran A). Kode jawaban wawancara, misalnya A1.2, merujuk butir pada Lampiran A.

## 4.1 Sistem dan Proses Bisnis yang Berjalan

### 4.1.1 Gambaran PodoRukun Track

PodoRukun Track terdiri atas panel admin berbasis web, layanan *backend*, dan aplikasi bergerak untuk pembeli. Panel admin mengelola proyek, klaster, unit, jadwal pembangunan, progres dan foto dokumentasi, kepemilikan unit dan pembayaran, serah terima, retensi bangunan, serta akun pengguna. Sistem dipakai tiga perusahaan, dan data setiap perusahaan dipisahkan berdasarkan identitas perusahaan.

Aplikasi menyediakan lima peran, yaitu `super_admin`, `owner`, `direksi`, `admin`, dan `customer` (pembeli). Pada salinan basis data 12 Oktober 2026 terdapat 5 akun `admin`, 9 akun `direksi`, 3 akun `owner`, dan 1 akun `super_admin`. Menurut pengawas, sistem hanya dipakai oleh tim teknis dan CS (A5.3). Setiap perusahaan memakai satu akun `admin` secara bersamaan oleh empat orang, yaitu satu CS dan tiga anggota tim teknis (A1.1, A4.1). Tim teknis mengisi progres dan foto, sedangkan CS mengisi pembayaran serta data penjualan dan unit (A1.2). Tabel 4.1 merangkum hak setiap peran yang diturunkan dari kode dan telah dinyatakan sesuai oleh pengawas (A5.2).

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
| Catatan audit | B | B | B | B | – |
| Perusahaan, banner | T | B | B | B | – |

Keterangan: B = baca; T = tulis (buat, ubah, hapus); – = tidak boleh. Peran `admin` dan `direksi` dibatasi pada data perusahaannya, sedangkan `super_admin` dan `owner` melihat data lintas perusahaan. Tidak ada pembatasan per proyek, per bidang, maupun per pembuat data.

Pengendalian yang sudah ada adalah autentikasi per akun, pembatasan aksi per peran di sisi server, dan pemisahan data per perusahaan. Catatan audit mulai berjalan pada Agustus 2026 dan dipanggil pada modul kepemilikan, autentikasi, klaster, perusahaan, proyek, unit, dan pengguna, tetapi tidak pada progres dan dokumentasi. Pencatatannya bersifat upaya terbaik (*best effort*): bila pencatatan gagal, kegagalan itu diabaikan dan operasi tetap berjalan. Pada salinan basis data, catatan audit hanya memuat entitas pembayaran, penjualan (kepemilikan unit), dan pengguna.

### 4.1.2 Model Proses Bisnis *As-Is*

Tiga proses kunci dimodelkan dengan BPMN, yaitu pelaporan progres, pencatatan pembayaran, serta koreksi dan penghapusan data. Ketiganya dipilih karena memuat titik terjadinya kedua masalah pada Bab 1. Model disusun dari kode dan basis data, lalu dinyatakan sesuai oleh pengawas pada kunjungan pertama (A5.1).

**Gambar 4.1 BPMN *as-is* pelaporan progres**

![AS-IS 1](Gambar/BPMN/AS-IS-1-Pelaporan-Progres.png)

Tim teknis memeriksa lapangan dan memotret, lalu masuk ke panel admin dengan akun admin bersama dan mengisi tahap, persentase, tanggal, serta catatan. Sistem menyimpan progres dan saat itu juga mengirim notifikasi kepada pembeli unit, sehingga menyimpan sama dengan menerbitkan. Tidak ada pemeriksaan oleh orang kedua, baik di dalam maupun di luar sistem, karena tim teknis dan CS langsung mengerjakan sesuai pembagian tugasnya (A2.1). Pembaruan rutin dilakukan dengan mengubah catatan progres yang sama dan menambah foto (A2.4), sehingga nilai sebelumnya tertimpa.

**Gambar 4.2 BPMN *as-is* pencatatan pembayaran**

![AS-IS 2](Gambar/BPMN/AS-IS-2-Pencatatan-Pembayaran.png)

Pembeli membayar dan mengirim bukti pembayaran kepada CS. CS meneruskan bukti kepada bagian keuangan, yang mencocokkannya dengan mutasi rekening di luar sistem. Setelah bukti cocok, CS masuk dengan akun admin bersama dan mencatat nominal, tanggal, catatan, dan bukti (A1.5). Sistem menyimpan pembayaran, menghitung ulang total dibayar, dan mencatat audit atas nama akun admin, bukan atas nama orang.

**Gambar 4.3 BPMN *as-is* koreksi dan penghapusan data**

![AS-IS 3](Gambar/BPMN/AS-IS-3-Koreksi-Penghapusan.png)

Ketika kesalahan data diketahui, staf dari bidang mana pun dapat mengubah atau menghapus progres, foto, maupun pembayaran karena semua memakai peran admin yang sama. Perubahan menimpa nilai lama. Untuk pembayaran, audit mencatat nilai baru tanpa nilai lama. Untuk progres, perubahan tidak diaudit, dan bila tahap atau persentase berubah, notifikasi dikirim ulang kepada pembeli. Penghapusan membuang baris secara permanen; untuk pembayaran, audit hanya mencatat identitas kepemilikan tanpa nominal yang dihapus.

## 4.2 Analisis Permasalahan

Masalah dicatat dalam *issue register* (Dumas, et al., 2018) pada Tabel 4.2. Setiap masalah memuat bukti, penyebab, dan dampaknya terhadap pengendalian. Penyebab dibedakan menjadi keterbatasan sistem yang terverifikasi dari kode dan prosedur yang diperoleh dari wawancara.

**Tabel 4.2 *Issue register***

| Kode | Masalah | Bukti (salinan 12 Oktober 2026, kode, dan wawancara) | Penyebab | Dampak pengendalian |
|---|---|---|---|---|
| M1 | Akun admin dipakai bersama sehingga pembagian tugas antarbidang tidak tercermin dan tindakan tidak tertelusur ke orang | 410 progres, 2.324 foto, dan 1.488 pembayaran diisi melalui 4 akun admin; 988 dari 1.001 catatan audit (99%) atas nama akun admin. Pengisi data yang keliru tidak dapat diketahui, dan data dapat diisi staf yang bukan bidangnya (A1.3) | Sistem: hanya satu peran operasional dengan hak tulis di semua modul; pembatasan hanya per perusahaan; tidak ada penugasan staf ke proyek. Prosedur: atasan tidak mewajibkan akun per orang (A1.4) | Tim teknis dapat mengubah atau menghapus pembayaran, CS dapat mengubah progres, dan staf dapat menghapus data staf lain. Akun per orang saja tidak menyelesaikan masalah selama haknya sama |
| M2 | Perubahan dan penghapusan data tidak tertelusur dan tidak dapat dipulihkan | Progres dan dokumentasi: 0 catatan audit, padahal 236 dari 410 progres (58%) pernah diubah setelah dibuat. 261 perubahan pembayaran tercatat tanpa nilai lama. 74 penghapusan pembayaran bersifat permanen tanpa nominal yang dihapus. Pelaku perubahan dan penghapusan tidak pernah dapat diketahui (A3.1, A4.3) | Sistem: audit belum mencakup progres dan dokumentasi, tidak menyimpan nilai lama, bersifat upaya terbaik, dan tidak ada hapus sementara. Prosedur: pembaruan progres dilakukan dengan mengubah catatan yang sama (A2.4) | Nilai sebelum perubahan hilang; kesalahan ubah atau hapus tidak dapat ditelusuri maupun dikembalikan; kewajiban merekam pemrosesan data pribadi (UU 27/2022 Pasal 31) sulit dibuktikan |

Beberapa pola pada basis data mengarah pada koreksi atau uji coba, tetapi tidak diperlakukan sebagai kesalahan karena penyebabnya tidak dapat dipastikan:

1. Dari 37 penghapusan pembayaran yang waktu pembuatannya tercatat, 31 terjadi kurang dari sehari setelah dicatat, dan 18 di antaranya diikuti pembayaran baru untuk kepemilikan yang sama dalam 24 jam. Menurut pengawas, penghapusan tersebut kemungkinan besar berasal dari uji coba atau salah input, tetapi jejaknya sulit ditelusuri ulang (A3.5).
2. Sebanyak 53 progres bertanggal lebih dari sehari setelah tanggal input, dan 10 berkas foto identik dipakai pada unit di proyek berbeda. Menurut pengawas, tanggal yang maju berasal dari uji coba atau salah input, sedangkan foto yang sama memang dapat dipakai beberapa unit (A2.6).
3. Nama tahap ditulis dalam 19 variasi untuk sekitar empat tahap karena diisi bebas tanpa validasi. Temuan ini adalah masalah kualitas data di luar kedua masalah utama dan tidak ditangani dalam penelitian ini.

Perusahaan belum pernah menerima keluhan pembeli atas progres yang keliru karena kesalahan dapat langsung diubah (A2.5), dan tidak menemukan penghapusan yang disengaja (A3.1). Karena itu, urgensi perbaikan tidak bertumpu pada bukti kerugian, tetapi pada kemampuan pengendalian. Sistem belum menegakkan identitas unik, pemisahan tugas, dan hak minimum (subbab 2.2.3), serta belum memenuhi isi minimum catatan audit (subbab 2.2.4). Bukti untuk menelusuri kesalahan juga hilang setiap kali data diubah atau dihapus, sedangkan volumenya terus bertambah: antara 29 Agustus dan 12 Oktober 2026, penghapusan pembayaran permanen naik dari 43 menjadi 74 dan perubahan pembayaran tanpa nilai lama dari 141 menjadi 261. Pengawas menyatakan kedua masalah sesuai dengan kondisi perusahaan (A4.1, A4.3).

## 4.3 Rancangan Ulang Proses

Proses usulan dirumuskan dengan *Heuristic Process Redesign* (subbab 2.2.9). Pada tahap *initiate*, tujuan kinerja ditetapkan pada dimensi kualitas, yaitu setiap tindakan atas data dibatasi sesuai tanggung jawab dan dapat ditelusuri ke pelakunya. Tujuan ini dibatasi oleh keterangan pengawas bahwa perusahaan tidak menghendaki pemeriksaan oleh orang kedua karena menambah waktu dan sumber daya (A2.2). Karena itu, kendali yang ditambahkan dijalankan oleh sistem dan tidak menambah langkah kerja manusia. Pada tahap *design*, setiap isu dipasangkan dengan heuristik dan kontrol yang belum terpenuhi, seperti yang ditunjukkan pada Tabel 4.3.

**Tabel 4.3 Pemasangan isu, heuristik, dan kontrol**

| Isu | Heuristik | Kontrol yang belum terpenuhi | Perubahan proses |
|---|---|---|---|
| M1: satu akun dan satu peran dipakai bersama oleh tim teknis dan CS | *Split responsibilities* | Identitas unik (IA-2); pemisahan tugas (AC-5); hak minimum (AC-6) | Setiap staf memakai akun perorangan dengan peran sesuai bidangnya dan hanya mengakses proyek yang ditugaskan |
| M1: staf dapat menghapus data staf lain | *Split responsibilities* | Hak minimum (AC-6); perlindungan data milik pihak lain (ASVS 4.2.1) | Staf hanya dapat menghapus data yang dibuatnya sendiri (A3.2, A5.6) |
| M2: perubahan dan penghapusan tidak tercatat dan nilai lama hilang | *Control addition* | Isi catatan audit (AU-3); pencatatan kegagalan kendali akses dan keterlacakan kejadian (ASVS 7.1.3, 7.1.4) | Sistem mencatat setiap pembuatan, perubahan, penghapusan, pemulihan, dan penolakan aksi beserta pelaku, nilai lama, dan nilai baru |
| M2: data yang terhapus tidak dapat dikembalikan | *Control addition* | Penghapusan sementara (subbab 2.2.4) | Penghapusan bersifat sementara; data terhapus dapat dipulihkan selama masa simpan (A3.3) |
| M2: catatan audit dapat dibaca semua peran operasional | *Control addition* | Perlindungan catatan audit (ASVS 7.3.3) | Catatan audit hanya dibaca pengawas dan tidak dapat diubah atau dihapus melalui aplikasi (A3.4) |

Kedua heuristik dipilih karena menargetkan dimensi kualitas. *Control addition* biasanya menambah waktu atau biaya proses (Dumas, et al., 2018). Pada rancangan ini, tambahan tersebut ditanggung sistem dalam bentuk pemeriksaan hak dan pencatatan otomatis, sehingga urutan kerja staf tidak bertambah panjang. Tahap *evaluate* dilakukan secara kualitatif melalui tinjauan daring oleh pengawas atas model *to-be*, matriks hak akses, dan sketsa layar (subbab 3.7) [konfirmasi tinjauan daring].

## 4.4 Proses Bisnis Usulan

Model *to-be* diturunkan dari perubahan pada Tabel 4.3 tanpa mengubah urutan kerja lapangan. Tabel 4.4 merangkum letak perubahannya.

**Tabel 4.4 Letak perubahan proses *as-is* ke *to-be***

| Proses | *As-is* | *To-be* | Masalah |
|---|---|---|---|
| Semua proses | Staf masuk dengan akun admin bersama | Setiap staf masuk dengan akun perorangan; sistem memeriksa hak peran dan penugasan proyek pada setiap aksi, lalu menolak dan mencatat aksi di luar hak | M1 |
| Pelaporan progres | Progres diperbarui dengan menimpa catatan yang sama tanpa audit | Progres tetap diperbarui dengan mengubah catatan yang sama, tetapi setiap perubahan tercatat dengan nilai lama dan nilai baru sebagai riwayat progres; progres tetap langsung terbit | M1, M2 |
| Pencatatan pembayaran | Dicatat melalui akun admin bersama; audit atas nama akun tanpa nilai lama | Dicatat CS pada proyek yang ditugaskan setelah dicocokkan keuangan; audit mencatat orang, nilai lama, dan nilai baru | M1, M2 |
| Koreksi dan penghapusan | Staf mana pun mengubah atau menghapus secara permanen | Perubahan tercatat dengan nilai lama dan baru; staf hanya menghapus data miliknya sendiri; penghapusan bersifat sementara dan dapat dipulihkan pengawas selama masa simpan | M1, M2 |

**Gambar 4.4 BPMN *to-be* pelaporan progres**

![TO-BE 1](Gambar/BPMN/TO-BE-1-Pelaporan-Progres.png)

Tim teknis masuk dengan akun perorangan, lalu mengisi atau memperbarui progres dan mengunggah foto. Sistem memeriksa bahwa pengguna berperan tim teknis dan ditugaskan pada proyek unit tersebut. Bila berhak, sistem menyimpan progres beserta catatan audit, lalu mengirim notifikasi kepada pembeli seperti sebelumnya. Bila tidak berhak, aksi ditolak dan penolakannya dicatat. Tidak ada pemeriksaan oleh orang kedua sesuai keterangan pengawas (A2.2, A5.5).

**Gambar 4.5 BPMN *to-be* pencatatan pembayaran**

![TO-BE 2](Gambar/BPMN/TO-BE-2-Pencatatan-Pembayaran.png)

Urutan kerja CS dan keuangan tidak berubah. Perbedaannya terletak pada akun perorangan, pemeriksaan hak peran dan penugasan proyek, serta catatan audit yang menunjuk CS pencatat. Perubahan pembayaran mencatat nilai lama dan nilai baru, sedangkan penghapusan mengikuti alur koreksi pada Gambar 4.6.

**Gambar 4.6 BPMN *to-be* koreksi dan penghapusan data**

![TO-BE 3](Gambar/BPMN/TO-BE-3-Koreksi-Penghapusan.png)

Koreksi dibedakan menurut jenisnya. Untuk perubahan, sistem memeriksa hak peran dan penugasan proyek, lalu menyimpan perubahan beserta nilai lama dan nilai baru. Untuk penghapusan, sistem juga memeriksa bahwa data dibuat oleh staf tersebut. Bila syarat terpenuhi, data dihapus sementara sehingga tidak tampil dan tidak dihitung, tetapi tetap tersimpan selama masa simpan. Bila kekeliruan penghapusan diketahui, pengawas memilih data terhapus dan memulihkannya [konfirmasi kunjungan 2]. Sistem mengembalikan data beserta relasinya dan mencatat pemulihan bila masa simpan belum berakhir.

## 4.5 Aktor, Peran, dan Matriks Hak Akses

Peran operasional `admin` dipecah menurut bidang yang mengisi data, yaitu tim teknis dan CS (A1.2, A5.3). Peran lain dipertahankan dengan penyesuaian hak baca catatan audit. Tabel 4.5 memuat peran usulan.

**Tabel 4.5 Peran usulan**

| Peran | Dipegang oleh | Asal |
|---|---|---|
| Tim teknis | Staf lapangan, tiga orang per perusahaan (A1.1) | Baru, menggantikan `admin` |
| CS | Staf layanan pelanggan, satu orang per perusahaan (A1.1) | Baru, menggantikan `admin` |
| Pengawas | Atasan yang mewakili ketiga perusahaan (A3.4) | Peran `owner`, ditambah hak membaca audit dan memulihkan data [konfirmasi kunjungan 2] |
| Direksi | Pemegang peran `direksi` | Tetap, hanya membaca data operasional |
| Admin sistem | Kepala, pemegang `super_admin` (A5.7) | Tetap; mengelola akun, peran, dan penugasan |
| Pembeli | Pemegang peran `customer` | Tetap |

Tabel 4.6 memuat matriks hak akses usulan. Lambang yang dipakai adalah B (baca), T (buat dan ubah), H (hapus sementara), P (pulihkan), dan – (tidak boleh).

**Tabel 4.6 Matriks hak akses usulan**

| Modul dan aksi | Tim teknis | CS | Pengawas | Direksi | Admin sistem | Pembeli |
|---|---|---|---|---|---|---|
| Progres dan foto dokumentasi | B, T¹ | B¹ | B | B | – | B (unit miliknya) |
| Pembayaran | B¹ | B, T¹ | B | B | – | B (miliknya) |
| Kepemilikan unit, serah terima, retensi | B¹ | B, T¹ | B | B | – | B (miliknya) |
| Unit dan jadwal pembangunan | B, T¹ | B, T¹ | B | B | – | B (unit miliknya) |
| Proyek dan klaster: ubah | T¹ | T¹ | B | B | T | – |
| Proyek baru | – | – | – | – | T⁴ | – |
| Progres, foto, pembayaran: hapus | H¹ ² | H¹ ² | – | – | – | – |
| Data terhapus: pulihkan | – | – | P | – | – | – |
| Akun pembeli | – | T | – | – | T | – |
| Akun staf, peran, penugasan proyek | – | – | – | – | T³ | – |
| Catatan audit: baca | – | – | B | – | – | – |
| Catatan audit: ubah atau hapus | – | – | – | – | – | – |

¹ Hanya pada proyek yang ditugaskan kepada staf tersebut.
² Hanya data yang dibuat staf itu sendiri (A3.2, A5.6).
³ Admin sistem tidak boleh merangkap peran operasional.
⁴ Proyek baru dibuat admin sistem karena penugasan staf melekat pada proyek; pengisian datanya dilanjutkan staf yang ditugaskan (A5.4) [konfirmasi kunjungan 2].

Matriks ini menerapkan kontrol pada subbab 2.2.3 dalam tiga lapis. Peran membatasi aksi menurut bidang, penugasan membatasi proyek yang dapat diakses, dan kepemilikan data membatasi penghapusan pada data buatan sendiri. Pemisahan tugas statis diterapkan dengan melarang admin sistem merangkap peran operasional, sehingga pengelola akun tidak dapat memberi dirinya hak mengubah data. Pemeriksaan oleh orang kedua tidak dipakai sesuai keterangan pengawas (A2.2).

## 4.6 Kebutuhan Fungsional dan Nonfungsional

### 4.6.1 Kebutuhan Fungsional

Kebutuhan fungsional (KF) dikelompokkan per inkremen sesuai Tabel 1.1, seperti yang ditunjukkan pada Tabel 4.7.

**Tabel 4.7 Kebutuhan fungsional**

| Kode | Kebutuhan | Masalah |
|---|---|---|
| **Inkremen 1** | | |
| KF-01 | Admin sistem dapat membuat, mengubah, dan menonaktifkan akun staf perorangan serta menetapkan perannya | M1 |
| KF-02 | Sistem menolak penetapan peran admin sistem bersama peran operasional pada akun yang sama | M1 |
| KF-03 | Sistem menegakkan matriks hak akses (Tabel 4.6) di sisi server pada setiap aksi dan menolak aksi di luar hak peran | M1 |
| KF-04 | Admin sistem dapat menugaskan dan mencabut penugasan staf pada proyek | M1 |
| KF-05 | Sistem membatasi tim teknis dan CS pada data proyek yang ditugaskan kepadanya | M1 |
| KF-06 | Sistem mencatat pembuat progres, foto, dan pembayaran, lalu hanya mengizinkan staf menghapus data yang dibuatnya sendiri | M1 |
| **Inkremen 2** | | |
| KF-07 | Sistem mencatat jejak audit untuk setiap pasangan entitas dan operasi pada Tabel 4.8, berisi pelaku, waktu, serta nilai sesuai jenis operasi | M2 |
| KF-08 | Sistem mencatat setiap aksi yang ditolak beserta pelaku, aksi, dan data yang dituju | M2 |
| KF-09 | Catatan audit tidak dapat diubah atau dihapus melalui aplikasi | M2 |
| KF-10 | Pengawas dapat membaca catatan audit, menyaringnya menurut entitas, pelaku, dan rentang waktu, serta melihat riwayat perubahan progres per unit | M2 |
| KF-11 | Penghapusan progres, foto, dan pembayaran bersifat sementara: data tidak tampil dan tidak dihitung, tetapi tetap tersimpan selama masa simpan | M2 |
| KF-12 | Pengawas dapat memulihkan data terhapus beserta relasinya selama masa simpan | M2 |

Tabel 4.8 menetapkan pasangan entitas dan operasi yang wajib diaudit. Pasangan ini menjadi unit pengamatan ukuran cakupan audit pada Tabel 3.4.

**Tabel 4.8 Pasangan entitas dan operasi yang diaudit**

| Entitas | Buat | Ubah | Hapus | Pulihkan |
|---|---|---|---|---|
| Progres | ✓ | ✓ | ✓ | ✓ |
| Foto dokumentasi | ✓ | – | ✓ | ✓ |
| Pembayaran | ✓ | ✓ | ✓ | ✓ |
| Kepemilikan unit | ✓ | ✓ | ✓ | – |
| Proyek, klaster, unit, jadwal pembangunan | ✓ | ✓ | ✓ | – |
| Akun staf, peran, penugasan | ✓ | ✓ | ✓ | – |

Tabel 4.8 memuat 20 pasangan. Isi catatan mengikuti definisi catatan lengkap pada subbab 3.10. Foto tidak diubah, melainkan dihapus dan diunggah ulang, sehingga operasi ubah tidak berlaku. Operasi pulihkan hanya berlaku pada entitas yang dihapus sementara. Penolakan aksi di luar hak dicatat menurut KF-08 dan tidak dihitung sebagai pasangan.

### 4.6.2 Kebutuhan Nonfungsional

Kebutuhan nonfungsional (KNF) dibatasi pada kebutuhan yang diuji, seperti yang ditunjukkan pada Tabel 4.9.

**Tabel 4.9 Kebutuhan nonfungsional**

| Kode | Kebutuhan | Cara pembuktian |
|---|---|---|
| KNF-01 | Keterlacakan: setiap aksi buat, ubah, hapus, dan pulihkan tercatat atas akun perorangan | Persamaan 3.1 |
| KNF-02 | Aman saat galat: bila pemeriksaan hak atau pencatatan audit gagal, aksi dibatalkan, bukan diteruskan | Kasus uji *black box* |
| KNF-03 | Integrasi tanpa regresi: fungsi lama tetap berjalan setelah setiap inkremen | Kasus uji *black box* fungsi lama |
| KNF-04 | Kompatibilitas aplikasi pembeli: antarmuka pemrograman yang dibaca aplikasi pembeli tetap kompatibel dan tidak mengembalikan data terhapus | Kasus uji antarmuka pemrograman |
| KNF-05 | Kompatibilitas data lama sesuai Tabel 4.10; migrasi dinyatakan aman bila jumlah baris, relasi antartabel, dan total pembayaran per kepemilikan sama sebelum dan sesudah migrasi | Pembandingan sebelum dan sesudah migrasi (subbab 3.8.2) |

KNF-02 mengubah sifat audit yang ada. Saat ini kegagalan pencatatan audit diabaikan agar operasi tetap berjalan, sedangkan pada sistem usulan operasi dan catatan auditnya berhasil atau gagal bersama. Perlakuan data lama ditetapkan pada Tabel 4.10.

**Tabel 4.10 Keputusan perlakuan data lama**

| No | Data lama | Perlakuan |
|---|---|---|
| 1 | 5 akun `admin` bersama | Dinonaktifkan, bukan dihapus, setelah akun perorangan dibuat, agar catatan lama tetap menunjuk akun tersebut. Akun perorangan dibuat untuk 1 CS dan 3 tim teknis per perusahaan (A1.1) [jumlah dikonfirmasi kunjungan 2] |
| 2 | Pembuat progres, foto, dan pembayaran lama | Dicatat sebagai akun `admin` bersama, sehingga tidak ada staf yang menjadi pemiliknya dan staf tidak dapat menghapusnya. Data lama tetap dapat diubah staf sesuai bidang dan penugasan. Pihak yang boleh menghapus data lama [konfirmasi kunjungan 2] |
| 3 | 410 progres | Riwayat progres dimulai dari nilai saat migrasi; nilai sebelum migrasi tidak dapat direkonstruksi |
| 4 | 1.001 catatan audit lama | Dipertahankan apa adanya; nilai lama kosong |
| 5 | Penghapusan permanen pada progres, dokumentasi, dan pembayaran | Diganti hapus sementara; *trigger* `update_total_dibayar` mengabaikan baris terhapus |
| 6 | Notifikasi progres | Tetap dikirim saat progres disimpan atau tahap dan persentasenya diubah |

Masa simpan data terhapus diusulkan 90 hari [konfirmasi kunjungan 2]. Pengawas menghendaki masa simpan yang panjang karena kesalahan sering baru disadari beberapa hari kemudian (A3.3). Setelah masa simpan berakhir, data dimusnahkan sesuai ketentuan penghapusan dan pemusnahan data pribadi pada UU 27/2022 Pasal 43 dan 44 (subbab 2.2.4).

## 4.7 Pemodelan Kebutuhan

### 4.7.1 Diagram *Use Case*

Aktor pada diagram *use case* adalah peran pada Tabel 4.5 yang menjalankan fungsi baru. Direksi dan pembeli tidak digambarkan karena keduanya hanya membaca data seperti pada sistem lama, dan aplikasi pembeli berada di luar lingkup (subbab 1.5). Diagram *use case* ditunjukkan pada Gambar 4.7.

**Gambar 4.7 Diagram *use case* pengembangan lanjut**

![Use case](Gambar/UML/Gambar 4.7 Diagram use case.png)

<!-- Sumber: Gambar/UML/Gambar 4.7 Diagram use case.puml. Render ulang dari folder v2: java -jar Alat/plantuml.jar -tpng "Proposal/Gambar/UML/Gambar 4.7 Diagram use case.puml" -->

Fungsi lama yang tidak tergambar, seperti pengelolaan unit, kepemilikan, serah terima, dan retensi, tetap berjalan seperti sebelumnya, tetapi dibatasi peran, penugasan, dan pencatatan audit (KF-03, KF-05, KF-07).

### 4.7.2 Skenario *Use Case* Utama

Skenario disajikan untuk tiga *use case* yang paling banyak mengubah proses. Skenario *use case* lainnya disajikan pada Lampiran [nomor menyusul].

**Tabel 4.11 Skenario UC03 Catat dan perbarui progres**

| Bagian | Isi |
|---|---|
| Aktor | Tim teknis |
| Prasyarat | Aktor masuk dengan akun perorangan dan ditugaskan pada proyek unit tersebut |
| Alur utama | 1. Aktor memilih unit. 2. Aktor mengisi atau mengubah tahap, persentase, tanggal, dan catatan, lalu mengunggah foto. 3. Sistem memeriksa peran dan penugasan aktor. 4. Sistem menyimpan progres, mencatat audit beserta nilai lama dan nilai baru, lalu mengirim notifikasi kepada pembeli unit |
| Alur alternatif | 3a. Unit berada di proyek yang tidak ditugaskan, atau aktor bukan tim teknis: sistem menolak aksi dan mencatat penolakan. 4a. Pencatatan audit gagal: sistem membatalkan penyimpanan |
| Pascakondisi | Progres tampil kepada pembeli, dan nilai sebelum perubahan tersimpan di riwayat progres |

**Tabel 4.12 Skenario UC05 Hapus data milik sendiri**

| Bagian | Isi |
|---|---|
| Aktor | Tim teknis (progres dan foto) atau CS (pembayaran) |
| Prasyarat | Aktor masuk dengan akun perorangan; data berada pada proyek yang ditugaskan kepada aktor |
| Alur utama | 1. Aktor memilih data dan memilih hapus. 2. Sistem memeriksa peran, penugasan, dan pembuat data. 3. Sistem menandai data sebagai terhapus, mengecualikannya dari tampilan dan perhitungan total pembayaran, lalu mencatat audit beserta nilai lama |
| Alur alternatif | 2a. Data dibuat staf lain atau berasal dari akun `admin` bersama: sistem menolak dan mencatat penolakan. 2b. Data di luar bidang aktor, misalnya tim teknis menghapus pembayaran: sistem menolak dan mencatat penolakan |
| Pascakondisi | Data tidak tampil dan tidak dihitung, tetapi tetap tersimpan selama masa simpan |

**Tabel 4.13 Skenario UC06 Pulihkan data terhapus**

| Bagian | Isi |
|---|---|
| Aktor | Pengawas [konfirmasi kunjungan 2] |
| Prasyarat | Aktor masuk dengan akun perorangan; terdapat data yang dihapus sementara |
| Alur utama | 1. Aktor membuka daftar data terhapus beserta pelaku dan waktu penghapusannya. 2. Aktor memilih data dan memilih pulihkan. 3. Sistem memeriksa masa simpan. 4. Sistem mengembalikan data beserta relasinya, menghitung ulang total pembayaran bila data berupa pembayaran, dan mencatat audit |
| Alur alternatif | 3a. Masa simpan berakhir: data tidak dapat dipulihkan. 2a. Aktor bukan pengawas: sistem menolak dan mencatat penolakan |
| Pascakondisi | Data tampil kembali dengan nilai semula |

## 4.8 Pembagian Inkremen dan Matriks Penelusuran Awal

Kebutuhan dibagi menjadi dua inkremen sesuai ketergantungannya, seperti yang ditunjukkan pada Tabel 4.14. Inkremen pertama dikerjakan lebih dahulu karena jejak audit pada inkremen kedua membutuhkan identitas perorangan dan pencatatan pembuat data.

**Tabel 4.14 Pembagian inkremen**

| Inkremen | Fitur | Kebutuhan | Bergantung pada |
|---|---|---|---|
| 1 | Akun per staf dan matriks hak akses; penugasan staf per proyek; penghapusan hanya atas data milik sendiri | KF-01 s.d. KF-06; KNF-05 butir 1 dan 2 | – |
| 2 | Jejak audit dengan nilai lama dan nilai baru; penghapusan yang dapat dipulihkan | KF-07 s.d. KF-12; KNF-02; KNF-04; KNF-05 butir 3 s.d. 5 | Identitas perorangan dan pembuat data (inkremen 1) |

KNF-01 dan KNF-03 berlaku pada setiap inkremen. Tabel 4.15 menghubungkan masalah, kebutuhan, dan ukuran perbandingan. Kolom kasus uji diisi pada bab hasil pengujian.

**Tabel 4.15 Matriks penelusuran awal**

| Masalah | Kebutuhan | Ukuran perbandingan (Tabel 3.4) | Kasus uji |
|---|---|---|---|
| M1 | KF-01 s.d. KF-06, KNF-01 | Keterlacakan tindakan ke orang; penolakan aksi di luar hak | [diisi Bab 6] |
| M2 | KF-07 s.d. KF-12, KNF-02 | Cakupan audit; pemulihan penghapusan | [diisi Bab 6] |
| Integrasi | KNF-03 s.d. KNF-05 | – (kasus uji fungsi lama dan pembandingan migrasi) | [diisi Bab 6] |

<!--
DAFTAR PENANDA [konfirmasi] (hapus setelah ditutup)
- 4.3 tahap evaluate: hasil tinjauan daring pengawas (A6.1)
- 4.4, Tabel 4.5, Tabel 4.13: pemulih data terhapus (pengawas atau juga pembuat data)
- Tabel 4.5: pengawas dipetakan ke peran owner
- Tabel 4.6 catatan 4: pembuat proyek baru
- Tabel 4.10 butir 1: jumlah akun perorangan; butir 2: penghapus data lama
- 4.6.2: masa simpan 90 hari
Hal yang perlu dicek: jumlah 20 pasangan pada Tabel 4.8 bila entitas berubah; nomor lampiran skenario use case lainnya;
subbab 1.5 (batasan) memuat aplikasi pembeli di luar lingkup; nomor bab hasil pengujian (Bab 6).
-->
