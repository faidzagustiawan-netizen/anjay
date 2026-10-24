# BAB 4 ANALISIS KEBUTUHAN

<!--
Draf 1, 24 Oktober 2026. Ditulis dari "Kerangka Bab 1-4.md" bagian 5, "Analisis/Temuan Basis Data.md" (salinan 12 Oktober), "Draf Matriks Hak Akses.md", dan BPMN as-is di "Gambar/BPMN/".
Jawaban kunjungan 1 (21-23 Oktober) belum masuk. Bagian yang bergantung jawaban diberi penanda [MENUNGGU Axx]; isi sementara di sekitarnya adalah hipotesis peneliti dan harus diganti atau dikonfirmasi sebelum P1. Daftar penanda ada di akhir berkas.
Penanda [GAMBAR] = gambar belum dibuat.
Aturan bukti (Temuan Basis Data): "indikasi" dan "perlu konfirmasi" tidak boleh ditulis sebagai kesalahan sebelum dikonfirmasi.
Tidak ada sitasi baru; yang dipakai sudah ada di Bab 2-3.
-->

Bab ini menyajikan hasil analisis kebutuhan sesuai langkah pada subbab 3.5: model proses bisnis yang berjalan, analisis masalah, model proses usulan, peran dan matriks hak akses, kebutuhan fungsional dan nonfungsional, pemodelan kebutuhan, serta pembagian inkremen. Sumber datanya adalah kode sistem, salinan basis data per 12 Oktober 2026, dan sesi konfirmasi dengan pengawas perusahaan utama (Lampiran A).

## 4.1 Sistem dan Proses Bisnis yang Berjalan

### 4.1.1 Gambaran PodoRukun Track

PodoRukun Track terdiri atas panel admin berbasis web, layanan *backend*, dan aplikasi bergerak untuk pembeli. Panel admin mengelola proyek, klaster, unit, jadwal pembangunan, progres dan foto dokumentasi, kepemilikan unit dan pembayaran, serah terima, retensi bangunan, serta akun pengguna. Sistem dipakai tiga perusahaan; data setiap perusahaan dipisahkan berdasarkan identitas perusahaan.

Sistem menyediakan enam peran: `super_admin`, `owner`, `direksi`, `admin`, `customer_service`, dan `customer` (pembeli). Pada salinan basis data 12 Oktober 2026 terdapat 5 akun `admin`, 9 akun `direksi`, 3 akun `owner`, dan 1 akun `super_admin`; peran `customer_service` tidak dipakai. Tabel 4.1 merangkum hak setiap peran yang diturunkan dari kode.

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

Keterangan: B = baca; T = tulis (buat, ubah, hapus); – = tidak boleh. Peran `admin` dan `direksi` dibatasi pada data perusahaannya, sedangkan `super_admin` dan `owner` melihat data lintas perusahaan. Tidak ada pembatasan per proyek maupun per bidang.

Pengendalian yang sudah ada adalah autentikasi per akun, pembatasan aksi per peran di sisi server, dan pemisahan data per perusahaan. Catatan audit mulai berjalan pada Agustus 2026 dan dipanggil pada modul kepemilikan, autentikasi, klaster, perusahaan, proyek, unit, dan pengguna, tetapi tidak pada progres dan dokumentasi. Pencatatannya bersifat upaya terbaik (*best effort*): bila pencatatan gagal, kegagalan itu diabaikan dan operasi tetap berjalan. Pada salinan basis data, catatan audit hanya memuat entitas pembayaran, penjualan (kepemilikan unit), dan pengguna.

Hasil konfirmasi atas Tabel 4.1: [MENUNGGU A5.2].

### 4.1.2 Model Proses Bisnis *As-Is*

Tiga proses kunci dimodelkan dengan BPMN, yaitu pelaporan progres, pencatatan pembayaran, serta koreksi dan penghapusan data. Ketiganya dipilih karena memuat titik terjadinya ketiga masalah pada Bab 1. Model disusun dari kode dan basis data, lalu dikonfirmasi pengawas pada kunjungan pertama [MENUNGGU A5.1].

**Gambar 4.1 BPMN *as-is* pelaporan progres**

![AS-IS 1](Gambar/BPMN/AS-IS-1-Pelaporan-Progres.png)

Tim teknis memeriksa lapangan dan memotret, lalu masuk ke panel admin dengan akun admin bersama dan mengisi tahap, persentase, tanggal, serta catatan. Nama tahap diisi bebas. Sistem menyimpan progres dan saat itu juga mengirim notifikasi kepada pembeli unit, sehingga menyimpan sama dengan menerbitkan. Foto dokumentasi diunggah sesudahnya. Tidak ada langkah pemeriksaan oleh orang kedua di dalam sistem; ada atau tidaknya pemeriksaan di luar sistem [MENUNGGU A2.1].

**Gambar 4.2 BPMN *as-is* pencatatan pembayaran**

![AS-IS 2](Gambar/BPMN/AS-IS-2-Pencatatan-Pembayaran.png)

Pembeli membayar dan mengirim bukti pembayaran. Staf keuangan mencocokkan bukti dengan rekening, masuk dengan akun admin bersama, lalu mencatat nominal, tanggal, catatan, dan bukti. Sistem menyimpan pembayaran, menghitung ulang total dibayar, dan mencatat audit atas nama akun admin. Cara bukti diterima dan dicocokkan [MENUNGGU A1.5].

**Gambar 4.3 BPMN *as-is* koreksi dan penghapusan data**

![AS-IS 3](Gambar/BPMN/AS-IS-3-Koreksi-Penghapusan.png)

Ketika kesalahan data diketahui, staf dari bidang mana pun dapat mengubah atau menghapus progres, foto, maupun pembayaran karena semua memakai peran admin yang sama. Perubahan menimpa nilai lama. Untuk pembayaran, audit mencatat nilai baru tanpa nilai lama; untuk progres, perubahan tidak diaudit, dan bila tahap atau persentase berubah, notifikasi dikirim ulang kepada pembeli. Penghapusan menghapus baris secara permanen; untuk pembayaran, audit hanya mencatat identitas kepemilikan tanpa nominal yang dihapus.

## 4.2 Analisis Permasalahan

Masalah dicatat dalam *issue register* (Dumas, et al., 2018, p.229) pada Tabel 4.2. Setiap masalah memuat bukti, penyebab, dan dampaknya terhadap pengendalian. Penyebab dikelompokkan menjadi keterbatasan sistem (terverifikasi dari kode), prosedur (dari sesi konfirmasi), dan kualitas data.

**Tabel 4.2 *Issue register***

| Kode | Masalah | Bukti (salinan 12 Oktober 2026 dan kode) | Penyebab | Dampak pengendalian |
|---|---|---|---|---|
| M1 | Akun admin dipakai bersama; pembagian tugas antarbidang tidak tercermin dalam sistem | 410 progres, 2.324 foto, dan 1.488 pembayaran diisi melalui 4 akun admin; satu akun mengisi 214 progres (52%); 988 dari 1.001 catatan audit (99%) atas nama akun admin. Seluruh aksi tulis memakai satu peran `admin`; tidak ada tabel penugasan staf ke proyek | Sistem: hanya satu peran operasional dengan hak tulis di semua modul; pembatasan hanya per perusahaan. Prosedur: alasan akun dipakai bersama [MENUNGGU A1.4]; jumlah dan bidang pemakai [MENUNGGU A1.1] | Tindakan tidak dapat ditelusuri ke orang; staf teknis dapat menghapus pembayaran dan staf keuangan dapat mengubah progres. Akun per orang saja tidak menyelesaikan masalah selama haknya sama |
| M2 | Sistem belum mewajibkan dan merekam pemeriksaan orang kedua sebelum progres terbit kepada pembeli | Menyimpan progres langsung menerbitkannya dan mengirim notifikasi; notifikasi juga dikirim saat tahap atau persentase diubah. 236 dari 410 progres (58%) pernah diubah setelah dibuat; median selang ke perubahan terakhir 472 jam. Isi, alasan, dan pelaku perubahan tidak diketahui karena progres tidak diaudit | Sistem: tidak ada status progres selain tersimpan. Prosedur: pemeriksaan di luar sistem [MENUNGGU A2.1]; jenis perubahan pascaterbit [MENUNGGU A2.4] | Progres yang keliru sampai kepada pembeli bersama notifikasinya dan tidak dapat ditarik kembali; tidak ada bukti bahwa progres pernah diperiksa |
| M3 | Perubahan dan penghapusan data tidak tertelusur dan tidak dapat dipulihkan | Progres dan dokumentasi: 0 catatan audit. 261 perubahan pembayaran tercatat tanpa nilai lama. Sebanyak 74 penghapusan pembayaran bersifat permanen tanpa nominal yang dihapus. Penghapusan fisik juga berlaku untuk progres, dokumentasi, dan kepemilikan. Audit bersifat upaya terbaik | Sistem: audit belum mencakup progres dan dokumentasi, tidak menyimpan nilai lama, dan tidak ada hapus sementara. Prosedur: kewenangan menghapus [MENUNGGU A3.2] | Kesalahan ubah atau hapus tidak dapat ditelusuri maupun dikembalikan; kewajiban merekam pemrosesan data pribadi (UU 27/2022 Pasal 31) sulit dibuktikan |

Beberapa pola pada basis data mengarah pada koreksi, tetapi belum membuktikan kesalahan:

1. Dari 37 penghapusan pembayaran yang waktu pembuatannya tercatat, 31 terjadi kurang dari sehari setelah dicatat, dan 18 di antaranya diikuti pembayaran baru untuk kepemilikan yang sama dalam 24 jam (4 dengan nominal sama, 14 berbeda). Pola ini mengindikasikan koreksi salah input [MENUNGGU A3.5].
2. Sebanyak 53 progres bertanggal lebih dari sehari setelah tanggal input, dan 10 berkas foto identik yang terkait progres dipakai pada unit di proyek berbeda. Keduanya dapat memiliki penjelasan yang sah [MENUNGGU A2.6].
3. Nama tahap ditulis dalam 19 variasi untuk sekitar empat tahap karena diisi bebas tanpa validasi. Temuan ini adalah masalah kualitas data di luar ketiga masalah utama dan tidak ditangani dalam penelitian ini.

Pengalaman perusahaan atas progres yang keliru dan data yang hilang [MENUNGGU A2.5, A3.1].

Urgensi perbaikan tidak bertumpu pada bukti kerugian. Sistem sudah mendukung kegiatan operasional ketiga perusahaan, tetapi pengendaliannya belum dapat membatasi tindakan berdasarkan tanggung jawab, mewajibkan pemeriksaan sebelum publikasi, dan menelusuri perubahan data. Prinsip pemisahan tugas (2.3), identitas unik (2.4), dan isi minimum catatan audit (2.5) belum ditegakkan oleh sistem, sedangkan volume data terus bertambah: antara 29 Agustus dan 12 Oktober 2026, penghapusan pembayaran permanen naik dari 43 menjadi 74 dan perubahan pembayaran tanpa nilai lama dari 141 menjadi 261. Pernyataan pengawas atas ketiga masalah [MENUNGGU A4.1-A4.3].

## 4.3 Proses Bisnis Usulan

Proses usulan disusun dengan mengubah titik masalah pada model *as-is* tanpa mengubah urutan kerja lapangan. Tabel 4.3 merangkum letak perubahannya.

**Tabel 4.3 Letak perubahan proses *as-is* ke *to-be***

| Proses | *As-is* | *To-be* | Masalah |
|---|---|---|---|
| Semua proses | Staf masuk dengan akun admin bersama | Setiap staf masuk dengan akun perorangan sesuai peran dan proyek yang ditugaskan | M1 |
| Pelaporan progres | Menyimpan progres berarti menerbitkan dan mengirim notifikasi | Tim teknis mengajukan progres beserta foto; pemeriksa selain pengaju menyetujui atau mengembalikan; progres terbit dan notifikasi dikirim hanya setelah disetujui | M2 |
| Pelaporan progres (perubahan) | Progres terbit diubah langsung, notifikasi dikirim ulang | Perubahan diajukan sebagai revisi dan diperiksa ulang; selama itu pembeli tetap melihat versi terbit terakhir | M2, M3 |
| Pencatatan pembayaran | Dicatat staf mana pun dengan akun admin bersama; audit atas nama akun | Dicatat staf keuangan pada proyek yang ditugaskan; audit mencatat orang, nilai lama, dan nilai baru | M1, M3 |
| Koreksi dan penghapusan | Staf mana pun mengubah atau menghapus secara permanen; nilai lama hilang | Perubahan tercatat dengan nilai lama dan baru; penghapusan diajukan, disetujui pihak berwenang, lalu dihapus sementara dan dapat dipulihkan selama masa simpan | M1, M3 |

Pemeriksa progres untuk sementara dianggap pengawas perusahaan utama [MENUNGGU A2.2, A5.5]. Ajuan yang ditolak dikembalikan kepada pengaju dengan catatan untuk diperbaiki dan diajukan ulang [MENUNGGU A2.3]. Penghapusan disetujui oleh pemeriksa [MENUNGGU A3.2, A5.6].

**Gambar 4.4 BPMN *to-be* pelaporan progres**

![TO-BE 1](Gambar/BPMN/TO-BE-1-Pelaporan-Progres.png)

Tim teknis masuk dengan akun perorangan dan mengisi ajuan progres beserta foto. Sistem memeriksa hak peran dan penugasan proyek, lalu menyimpan ajuan tanpa menerbitkannya. Pemeriksa memeriksa isi dan foto ajuan, kemudian menyetujui atau mengembalikannya. Ajuan yang dikembalikan diperbaiki pengaju dan diajukan ulang. Sebelum menerbitkan, sistem menolak persetujuan bila penyetuju adalah pengaju ajuan tersebut. Progres terbit dan notifikasi dikirim hanya setelah persetujuan yang sah. Revisi atas progres terbit melewati alur yang sama.

**Gambar 4.5 BPMN *to-be* pencatatan pembayaran**

![TO-BE 2](Gambar/BPMN/TO-BE-2-Pencatatan-Pembayaran.png)

Urutan kerja keuangan tidak berubah. Perbedaannya terletak pada akun perorangan, pemeriksaan hak peran dan penugasan proyek, serta catatan audit yang menunjuk staf pencatat. Perubahan pembayaran mencatat nilai lama dan baru, sedangkan penghapusan mengikuti alur koreksi pada Gambar 4.6.

**Gambar 4.6 BPMN *to-be* koreksi dan penghapusan data**

![TO-BE 3](Gambar/BPMN/TO-BE-3-Koreksi-Penghapusan.png)

Koreksi dibedakan menurut jenisnya. Perubahan progres diajukan sebagai revisi melalui alur pada Gambar 4.4. Perubahan pembayaran disimpan langsung oleh staf keuangan dengan catatan audit berisi nilai lama dan baru. Penghapusan diajukan beserta alasan dan data tetap tampil sampai pemeriksa memutuskan. Bila disetujui oleh pengguna selain pengaju, data dihapus sementara. Selama masa simpan, data terhapus dapat dipulihkan beserta relasinya.

Ketiga model *to-be* ditinjau pengawas melalui tinjauan daring sebelum analisis kebutuhan ditutup [MENUNGGU A6.1].

## 4.4 Aktor, Peran, dan Matriks Hak Akses

Peran operasional dipecah menurut bidang yang mengisi data. Peran yang sudah ada dan tidak bermasalah dipertahankan. Tabel 4.4 memuat peran usulan.

**Tabel 4.4 Peran usulan**

| Peran | Dipegang oleh | Asal |
|---|---|---|
| Tim teknis | Staf lapangan atau teknik | Baru, menggantikan sebagian `admin` [MENUNGGU A1.2, A5.3] |
| Keuangan | Staf keuangan | Baru, menggantikan sebagian `admin` [MENUNGGU A1.2, A5.3] |
| Pemasaran | Staf pemasaran atau penjualan | Baru, menggantikan sebagian `admin` [MENUNGGU A1.2, A5.3] |
| Pemeriksa | Pengawas perusahaan utama | Baru [MENUNGGU A2.2, A5.5] |
| Direksi/owner | Pemegang peran `direksi` dan `owner` | Tetap, hanya baca |
| Admin sistem | Pemegang peran `super_admin` | Tetap; mengelola akun, peran, dan penugasan [MENUNGGU A5.7] |
| Pembeli | Pemegang peran `customer` | Tetap |

Tabel 4.5 memuat matriks hak akses usulan untuk seluruh modul. Selain B dan T, sel memakai lambang A (ajukan), S (setujui atau kembalikan), dan P (pulihkan).

**Tabel 4.5 Matriks hak akses usulan**

| Modul dan aksi | Tim teknis | Keuangan | Pemasaran | Pemeriksa | Direksi/owner | Admin sistem | Pembeli |
|---|---|---|---|---|---|---|---|
| Progres: ajukan baru atau revisi | A¹ | – | – | – | – | – | – |
| Progres: setujui atau kembalikan | – | – | – | S² | – | – | – |
| Progres: baca | B¹ | – | B¹ | B | B | B | B (terbit, unit miliknya) |
| Foto dokumentasi: unggah dalam ajuan progres | A¹ | – | – | – | – | – | – |
| Pembayaran: catat dan ubah | – | T¹ | – | – | – | – | – |
| Pembayaran, progres, foto: ajukan penghapusan | A¹ | A¹ | – | – | – | – | – |
| Penghapusan: setujui atau tolak | – | – | – | S² | – | – | – |
| Data terhapus: pulihkan | – | – | – | P | – | P | – |
| Kepemilikan unit, serah terima, retensi | – | – | T¹ | – | B | – | B (miliknya) |
| Akun pembeli | – | – | T | – | – | T | – |
| Proyek, klaster, unit, jadwal pembangunan | T¹ | – | – | – | B | T | – |
| Akun staf, peran, penugasan proyek | – | – | – | – | – | T³ | – |
| Catatan audit: baca | – | – | – | B | B | B | – |
| Catatan audit: ubah atau hapus | – | – | – | – | – | – | – |

¹ Hanya untuk proyek yang ditugaskan kepada staf tersebut.
² Ditolak bila penyetuju adalah pengaju ajuan yang sama (pemisahan tugas dinamis, 2.3).
³ Admin sistem tidak boleh merangkap peran operasional (pemisahan tugas statis, 2.3).

Isi sel yang masih bergantung pada jawaban pengawas: pengelola data proyek, klaster, unit, dan jadwal [MENUNGGU A5.4]; pengaju dan penyetuju penghapusan serta pihak yang boleh memulihkan [MENUNGGU A3.2, A5.6]; pembaca catatan audit [MENUNGGU A3.4]; cakupan pemeriksa untuk ketiga perusahaan [MENUNGGU A5.5].

Matriks ini menegakkan dua bentuk pemisahan tugas (2.3). Pemisahan statis melarang admin sistem merangkap peran operasional, sehingga pengelola akun tidak dapat memberi dirinya hak mengubah data. Pemisahan dinamis membolehkan seseorang memegang peran tim teknis dan pemeriksa sekaligus, tetapi menolak persetujuan atas ajuannya sendiri.

## 4.5 Kebutuhan Fungsional dan Nonfungsional

### 4.5.1 Kebutuhan Fungsional

Kebutuhan fungsional (KF) dikelompokkan per inkremen sesuai Tabel 1.1.

**Tabel 4.6 Kebutuhan fungsional**

| Kode | Kebutuhan | Fitur | Masalah |
|---|---|---|---|
| **Inkremen 1** | | | |
| KF-01 | Admin sistem dapat membuat, mengubah, dan menonaktifkan akun staf perorangan serta menetapkan perannya | F1 | M1 |
| KF-02 | Sistem menolak penetapan peran admin sistem bersama peran operasional pada akun yang sama | F1 | M1 |
| KF-03 | Sistem menegakkan matriks hak akses (Tabel 4.5) di sisi server pada setiap aksi dan menolak aksi di luar hak peran | F1 | M1 |
| KF-04 | Admin sistem dapat menugaskan dan mencabut penugasan staf pada proyek | F2 | M1 |
| KF-05 | Sistem membatasi staf tim teknis, keuangan, dan pemasaran pada data proyek yang ditugaskan kepadanya | F2 | M1 |
| **Inkremen 2** | | | |
| KF-06 | Tim teknis dapat mengajukan progres baru beserta foto dokumentasi; ajuan tidak tampil kepada pembeli | F3 | M2 |
| KF-07 | Pemeriksa dapat melihat daftar ajuan yang menunggu pemeriksaan | F3 | M2 |
| KF-08 | Pemeriksa dapat menyetujui ajuan, sehingga progres terbit dan notifikasi dikirim kepada pembeli | F3 | M2 |
| KF-09 | Pemeriksa dapat mengembalikan ajuan dengan catatan; pengaju dapat memperbaiki dan mengajukannya ulang [MENUNGGU A2.3] | F3 | M2 |
| KF-10 | Sistem menolak persetujuan oleh pengaju ajuan yang sama | F3 | M2 |
| KF-11 | Perubahan atas progres terbit diajukan sebagai revisi; selama revisi diperiksa, pembeli tetap melihat versi terbit terakhir | F3 | M2 |
| **Inkremen 3** | | | |
| KF-12 | Sistem mencatat jejak audit untuk setiap pasangan entitas dan operasi pada Tabel 4.7, berisi pelaku, waktu, serta nilai sesuai jenis operasi | F5 | M3 |
| KF-13 | Catatan audit tidak dapat diubah atau dihapus melalui aplikasi | F5 | M3 |
| KF-14 | Pihak berwenang dapat membaca catatan audit dan menyaringnya menurut entitas, pelaku, dan rentang waktu [MENUNGGU A3.4] | F5 | M3 |
| KF-15 | Staf dapat mengajukan penghapusan progres, foto, dan pembayaran; data tetap utuh sampai penghapusan disetujui [MENUNGGU A3.2] | F4 | M3 |
| KF-16 | Penghapusan yang disetujui bersifat sementara: data tidak tampil dan tidak dihitung, tetapi tetap tersimpan | F4 | M3 |
| KF-17 | Pihak berwenang dapat memulihkan data terhapus beserta relasinya selama masa simpan [MENUNGGU A3.3, A5.6] | F4 | M3 |

Tabel 4.7 menetapkan pasangan entitas dan operasi yang wajib diaudit. Pasangan ini menjadi unit pengamatan ukuran cakupan audit pada Tabel 3.2.

**Tabel 4.7 Pasangan entitas dan operasi yang diaudit**

| Entitas | Buat | Ubah | Hapus | Ajukan | Setujui atau kembalikan | Pulihkan |
|---|---|---|---|---|---|---|
| Progres | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Foto dokumentasi | ✓ | – | ✓ | – | – | ✓ |
| Pembayaran | ✓ | ✓ | ✓ | – | – | ✓ |
| Kepemilikan unit | ✓ | ✓ | ✓ | – | – | – |
| Proyek, klaster, unit, jadwal pembangunan | ✓ | ✓ | ✓ | – | – | – |
| Akun staf, peran, penugasan | ✓ | ✓ | ✓ | – | – | – |
| Pengajuan penghapusan | – | – | – | ✓ | ✓ | – |

Jumlah pasangan: 24. Isi catatan mengikuti definisi catatan lengkap pada Tabel 3.2. Penolakan aksi di luar hak juga dicatat (2.5). Foto tidak diubah, melainkan dihapus dan diunggah ulang, sehingga operasi ubah tidak berlaku.

### 4.5.2 Kebutuhan Nonfungsional

Kebutuhan nonfungsional (KNF) dibatasi pada yang diuji.

**Tabel 4.8 Kebutuhan nonfungsional**

| Kode | Kebutuhan | Cara pembuktian |
|---|---|---|
| KNF-01 | Keterlacakan: setiap aksi tulis, hapus, setujui, kembalikan, dan pulihkan tercatat atas akun perorangan | Ukuran keterlacakan (Tabel 3.2) |
| KNF-02 | Kendali akses aman saat galat: bila pemeriksaan hak atau pencatatan audit gagal, aksi dibatalkan, bukan diteruskan | Kasus uji *black box* |
| KNF-03 | Integrasi tanpa regresi: fungsi lama tetap lulus uji regresi setelah setiap inkremen | Uji regresi (3.7) |
| KNF-04 | Kompatibilitas aplikasi pembeli: antarmuka pemrograman yang dibaca aplikasi pembeli tetap kompatibel dan hanya mengembalikan progres terbit | Uji regresi antarmuka pemrograman |
| KNF-05 | Kompatibilitas data lama sesuai Tabel 4.9; migrasi dinyatakan aman bila jumlah baris, relasi antartabel, dan total pembayaran per kepemilikan sama sebelum dan sesudah migrasi | Pembandingan sebelum dan sesudah migrasi (3.7) |

KNF-02 mengubah sifat audit yang ada. Saat ini kegagalan pencatatan audit diabaikan agar operasi tetap berjalan; pada sistem usulan, operasi dan catatan auditnya berhasil atau gagal bersama.

**Tabel 4.9 Keputusan perlakuan data lama**

| No | Data lama | Perlakuan |
|---|---|---|
| 1 | 410 progres yang sudah ada | Berstatus terbit tanpa riwayat pemeriksaan, bukan "disetujui" |
| 2 | 5 akun admin bersama | Dipetakan ke peran baru atau dinonaktifkan setelah akun per staf dibuat [MENUNGGU A1.1] |
| 3 | 1.001 catatan audit lama | Dipertahankan; nilai lama kosong |
| 4 | Penghapusan pembayaran, progres, dan dokumentasi | Menjadi hapus sementara; *trigger* `update_total_dibayar` mengabaikan baris terhapus |
| 5 | Notifikasi progres | Dikirim saat progres terbit, bukan saat disimpan atau diubah |
| 6 | Antarmuka pemrograman aplikasi pembeli | Hanya mengembalikan progres terbit |

Masa simpan data terhapus sebelum dimusnahkan [MENUNGGU A3.3] ditetapkan dengan memperhatikan ketentuan penghapusan data pribadi pada UU 27/2022 Pasal 43 dan 44 (2.5).

## 4.6 Pemodelan Kebutuhan

### 4.6.1 Diagram *Use Case*

Aktor pada diagram *use case* adalah peran pada Tabel 4.4. Pembeli tidak digambarkan sebagai aktor karena aplikasi pembeli berada di luar lingkup (1.5); pembeli hanya menerima progres terbit dan notifikasinya.

**Gambar 4.7 Diagram *use case* pengembangan lanjut** [GAMBAR: render dari PlantUML di bawah]

```plantuml
@startuml
left to right direction
actor "Tim teknis" as TT
actor "Keuangan" as KU
actor "Pemasaran" as PM
actor "Pemeriksa" as PR
actor "Direksi/owner" as DO
actor "Admin sistem" as AS
rectangle "PodoRukun Track (pengembangan lanjut)" {
  usecase "Kelola akun staf dan peran" as UC01
  usecase "Kelola penugasan proyek" as UC02
  usecase "Ajukan progres" as UC03
  usecase "Ajukan revisi progres" as UC04
  usecase "Periksa ajuan progres" as UC05
  usecase "Catat dan ubah pembayaran" as UC06
  usecase "Ajukan penghapusan" as UC07
  usecase "Periksa ajuan penghapusan" as UC08
  usecase "Pulihkan data terhapus" as UC09
  usecase "Lihat jejak audit" as UC10
}
AS --> UC01
AS --> UC02
AS --> UC09
AS --> UC10
TT --> UC03
TT --> UC04
TT --> UC07
KU --> UC06
KU --> UC07
PR --> UC05
PR --> UC08
PR --> UC09
PR --> UC10
DO --> UC10
@enduml
```

Pemasaran tidak memiliki *use case* baru; haknya atas kepemilikan unit, serah terima, dan retensi tetap seperti fungsi lama, tetapi dibatasi peran dan penugasan (KF-03, KF-05).

### 4.6.2 Skenario *Use Case* Utama

Skenario disajikan untuk tiga *use case* yang paling banyak mengubah proses. Skenario *use case* lainnya disajikan pada Lampiran [nomor menyusul].

**Tabel 4.10 Skenario UC03 Ajukan progres**

| Bagian | Isi |
|---|---|
| Aktor | Tim teknis |
| Prasyarat | Aktor masuk dengan akun perorangan dan ditugaskan pada proyek unit tersebut |
| Alur utama | 1. Aktor memilih unit. 2. Aktor mengisi tahap, persentase, tanggal, dan catatan, lalu mengunggah foto. 3. Sistem menyimpan ajuan berstatus diajukan dan mencatat audit. 4. Sistem menampilkan ajuan pada daftar pemeriksa |
| Alur alternatif | 1a. Unit berada di proyek yang tidak ditugaskan: sistem menolak dan mencatat penolakan. 3a. Ajuan dikembalikan pemeriksa: aktor memperbaiki dan mengajukan ulang |
| Pascakondisi | Ajuan tersimpan dan belum tampil kepada pembeli; tidak ada notifikasi |

**Tabel 4.11 Skenario UC05 Periksa ajuan progres**

| Bagian | Isi |
|---|---|
| Aktor | Pemeriksa |
| Prasyarat | Ada ajuan berstatus diajukan |
| Alur utama | 1. Aktor membuka daftar ajuan. 2. Aktor memeriksa isi dan foto ajuan. 3. Aktor menyetujui. 4. Sistem mengubah status menjadi terbit, menggantikan versi terbit sebelumnya bila ajuan berupa revisi, mengirim notifikasi kepada pembeli, dan mencatat audit |
| Alur alternatif | 3a. Aktor mengembalikan ajuan dengan catatan: status menjadi dikembalikan, tanpa notifikasi [MENUNGGU A2.3]. 3b. Aktor adalah pengaju ajuan tersebut: sistem menolak persetujuan dan mencatat penolakan |
| Pascakondisi | Progres terbit hanya bila disetujui oleh pengguna selain pengaju |

**Tabel 4.12 Skenario UC07–UC09 Penghapusan dan pemulihan**

| Bagian | Isi |
|---|---|
| Aktor | Tim teknis atau keuangan (pengaju); pemeriksa (penyetuju); pemeriksa atau admin sistem (pemulih) [MENUNGGU A3.2, A5.6] |
| Prasyarat | Data berada pada proyek yang ditugaskan kepada pengaju |
| Alur utama | 1. Pengaju mengajukan penghapusan beserta alasan. 2. Sistem mencatat ajuan; data tetap tampil. 3. Penyetuju menyetujui. 4. Sistem menghapus data secara sementara, mengecualikannya dari tampilan dan perhitungan total pembayaran, lalu mencatat audit beserta nilai lama. 5. Selama masa simpan, pemulih dapat memulihkan data; sistem mengembalikan data beserta relasinya dan mencatat audit |
| Alur alternatif | 3a. Penyetuju menolak: data tetap utuh. 3b. Penyetuju adalah pengaju: sistem menolak. 5a. Masa simpan berakhir: data tidak dapat dipulihkan [MENUNGGU A3.3] |
| Pascakondisi | Tidak ada penghapusan tanpa persetujuan; data terhapus dapat dipulihkan selama masa simpan |

## 4.7 Pembagian Inkremen dan Matriks Penelusuran Awal

Kebutuhan dibagi menjadi tiga inkremen sesuai ketergantungannya: peran dan penugasan menjadi dasar alur verifikasi, dan keduanya menjadi dasar jejak audit serta penghapusan yang dapat dipulihkan.

**Tabel 4.13 Pembagian inkremen**

| Inkremen | Fitur | Kebutuhan | Bergantung pada |
|---|---|---|---|
| 1 | F1 akun per staf dan matriks hak akses; F2 penugasan staf per proyek | KF-01 s.d. KF-05; KNF-05 butir 2 | – |
| 2 | F3 alur verifikasi progres | KF-06 s.d. KF-11; KNF-04; KNF-05 butir 1, 5, 6 | Peran pemeriksa dan tim teknis (inkremen 1) |
| 3 | F5 jejak audit; F4 penghapusan yang dapat dipulihkan | KF-12 s.d. KF-17; KNF-02; KNF-05 butir 3, 4 | Identitas perorangan (inkremen 1); status progres (inkremen 2) |

KNF-01 dan KNF-03 berlaku pada setiap inkremen.

Tabel 4.14 menghubungkan masalah, kebutuhan, dan ukuran perbandingan. Kolom kasus uji diisi pada Bab 5 dan Bab 6.

**Tabel 4.14 Matriks penelusuran awal**

| Masalah | Kebutuhan | Ukuran perbandingan (Tabel 3.2) | Kasus uji |
|---|---|---|---|
| M1 | KF-01–KF-05, KNF-01 | Keterlacakan tindakan ke orang; penolakan aksi di luar hak | [diisi Bab 5-6] |
| M2 | KF-06–KF-11, KNF-04 | Progres yang terbit tanpa persetujuan tercatat | [diisi Bab 5-6] |
| M3 | KF-12–KF-17, KNF-02 | Cakupan audit; pemulihan penghapusan | [diisi Bab 5-6] |
| Integrasi | KNF-03, KNF-05 | – (uji regresi dan pembandingan migrasi) | [diisi Bab 5-6] |

<!--
DAFTAR PENANDA (hapus setelah ditutup)
[MENUNGGU A1.1] 4.2 M1, Tabel 4.9 butir 2
[MENUNGGU A1.2] Tabel 4.4
[MENUNGGU A1.4] 4.2 M1
[MENUNGGU A1.5] 4.1.2 pembayaran
[MENUNGGU A2.1] 4.1.2 progres, 4.2 M2
[MENUNGGU A2.2] 4.3, Tabel 4.4
[MENUNGGU A2.3] 4.3, KF-09, Tabel 4.11
[MENUNGGU A2.4] 4.2 M2
[MENUNGGU A2.5] 4.2
[MENUNGGU A2.6] 4.2 butir 2
[MENUNGGU A3.1] 4.2
[MENUNGGU A3.2] 4.2 M3, 4.3, 4.4, KF-15, Tabel 4.12
[MENUNGGU A3.3] 4.5.2, KF-17, Tabel 4.12
[MENUNGGU A3.4] 4.4, KF-14
[MENUNGGU A3.5] 4.2 butir 1
[MENUNGGU A4.1-A4.3] 4.2 urgensi
[MENUNGGU A5.1] 4.1.2
[MENUNGGU A5.2] 4.1.1
[MENUNGGU A5.3] Tabel 4.4
[MENUNGGU A5.4] 4.4
[MENUNGGU A5.5] 4.3, 4.4
[MENUNGGU A5.6] 4.3, 4.4, KF-17, Tabel 4.12
[MENUNGGU A5.7] Tabel 4.4
[MENUNGGU A6.1] 4.3
[GAMBAR] Gambar 4.7 (render PlantUML)
Hal yang perlu dicek: jumlah 24 pasangan pada Tabel 4.7 dihitung ulang bila entitas berubah; nomor lampiran skenario use case lainnya.
-->
