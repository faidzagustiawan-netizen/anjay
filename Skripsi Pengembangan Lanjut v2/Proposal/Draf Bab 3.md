# BAB 3 METODOLOGI PENELITIAN

<!--
Draf 1, 7 Oktober 2026. Ditulis dari "Kerangka Bab 1-4.md" bagian 4 dan CONTEXT.md bagian "Keputusan metode".
Panduan 3.4.3: bab ini hanya memuat cara meneliti; daftar kebutuhan dan hasil rancangan TIDAK boleh masuk.
Halaman tercetak yang dicek ke PDF: Pressman (2010) 39-41 Waterfall, 41-42 Incremental (42: berguna saat tenaga tidak cukup sebelum tenggat), 43 Prototyping, 45 Spiral, 74 XP, 83 Scrum, 462 regresi, 468 uji terima.
McLeod dan Schell (2008) hlm. 203-208: dibaca dari foto halaman pada arsip v1 (5 Oktober 2026), bukan dicek ulang di sesi ini.
Koreksi 13 Oktober 2026: McLeod dan Schell dicek ulang ke foto (hlm. 205 empat unsur RAD, hlm. 208 sistem besar); tahun karya asli 2007 (Pearson), terjemahan Salemba Empat 2008, sesuai Panduan Filkom butir 6 buku terjemahan. Pressman hlm. 45 risiko dan banyak pemangku kepentingan adalah kutipan Boehm [Boe01a]; pair programming dijelaskan hlm. 76 (hlm. 74 hanya gambar). Aprilisa dan Aulia hlm. 334 memakai prototype agar kebutuhan pengguna lebih dipahami; tidak menyatakan kebutuhannya belum jelas.
Penanda [USULAN] = keputusan yang masih bisa diubah bersama pembimbing.
-->

## 3.1 Tipe dan Strategi Penelitian

Penelitian ini bertipe implementatif dengan pendekatan pengembangan lanjut pada bidang Pengembangan Sistem Informasi. Strateginya adalah pembuatan artefak teknologi informasi berupa perangkat lunak yang ditambahkan pada sistem yang sudah berjalan, yaitu PodoRukun Track. Pemilihan tipe ini didasarkan pada dua syarat: sistem informasi berbasis perangkat lunak sudah dipakai dalam proses bisnis perusahaan, dan terdapat sedikitnya dua masalah pada proses tersebut yang dapat diperbaiki (Tabel 1.1).

## 3.2 Subjek, Lokasi, dan Lingkungan Penelitian

Subjek penelitian adalah tiga perusahaan pengembang perumahan pengguna PodoRukun Track, yang dalam naskah disamarkan menjadi Perusahaan A, B, dan C. Perusahaan utama mewakili ketiganya karena pengawasnya mengawasi ketiga perusahaan dan memantau catatan audit. Penelitian melibatkan perusahaan utama dalam tiga kunjungan. Kunjungan pertama adalah sesi konfirmasi proses bisnis yang berjalan dan kebutuhan. Model proses usulan, matriks hak akses, dan sketsa layar disusun dari hasil kunjungan tersebut, lalu divalidasi pengawas melalui tinjauan daring sebelum analisis kebutuhan ditutup. Kunjungan kedua adalah evaluasi inkremen pertama oleh pengawas sekaligus tinjauan sketsa alur verifikasi. Kunjungan ketiga adalah peragaan seluruh inkremen yang dilanjutkan dengan uji terima oleh staf dari setiap peran.

Hasil pengembangan tidak dipasang pada sistem produksi perusahaan. Implementasi, pengujian, uji terima, dan analisis perbandingan dilakukan di lingkungan uji (*staging*) yang menjalankan salinan kode sistem dan salinan basis data per 12 Oktober 2026 yang telah dianonimkan.

## 3.3 Model Proses dan Alur Penelitian

Penelitian ini memakai model proses *incremental* (Pressman, 2010, pp.41-42). Model dipilih dengan membandingkan prasyarat setiap model menurut sumbernya dengan keadaan kasus karena dalam praktik pendekatan pengembangan diterapkan sesuai proyek masing-masing (Kuhrmann, et al., 2019). Keadaan kasus yang menentukan adalah sebagai berikut:

- kebutuhan sebagian besar sudah jelas dari temuan basis data, tetapi masih dapat berubah setelah sesi konfirmasi atau masukan pembimbing;
- pengguna hanya dapat ditemui tiga kali, yaitu pada awal, setelah inkremen pertama, dan pada akhir pengembangan, ditambah satu tinjauan daring atas rancangan usulan;
- pengembangan dikerjakan satu orang dengan tenggat yang tetap;
- setiap tambahan harus terintegrasi dengan sistem yang sedang berjalan;
- fitur memiliki urutan ketergantungan, misalnya alur verifikasi membutuhkan peran yang dibuat lebih dahulu;
- Panduan Skripsi Filkom mensyaratkan proses sesuai model siklus hidup pengembangan sistem (SDLC) dengan jumlah iterasi yang disesuaikan dengan kasus;
- analisis kebutuhan seluruh fitur harus selesai lebih dahulu (Bab 4).

**Tabel 3.1 Perbandingan model proses perangkat lunak**

| Model | Prasyarat menurut sumber | Keadaan kasus | Putusan |
|---|---|---|---|
| *Waterfall* | Kebutuhan terdefinisi baik dan cukup stabil; pekerjaan berjalan linear sampai selesai (Pressman, 2010, pp.39-41) | Alur linear kurang sesuai dengan rencana penyerahan, integrasi, dan regresi per inkremen pada sistem yang berjalan, serta evaluasi produk inti sebelum fitur berikutnya dibangun. Iterasi dapat diakomodasi secara tidak langsung (p.40); syarat Panduan tentang jumlah iterasi bukan dasar untuk meniadakan model ini | Kurang sesuai |
| *Prototyping* | Pelanggan hanya menetapkan tujuan umum tanpa kebutuhan rinci, atau pengembang belum yakin pada bentuk interaksi (Pressman, 2010, p.43) | Kebutuhan sudah relatif jelas; pengguna tidak dapat terlibat berulang | Kurang sesuai |
| RAD | Empat unsur: dukungan manajemen, tim khusus (tim SWAT, *skilled with advanced tools*), metodologi, dan perangkat; paling sesuai untuk sistem besar (McLeod dan Schell, 2007, pp.203-208) | Satu pengembang tanpa tim khusus; pengguna terbatas | Kurang sesuai |
| *Spiral* | Analisis risiko yang menggerakkan setiap putaran, untuk banyak pemangku kepentingan (Boehm, 2001 disitasi dalam Pressman, 2010, p.45) | Skala dan risiko tidak menuntut analisis risiko formal per putaran | Kurang sesuai |
| *Scrum*/*Extreme Programming* (XP) | *Product backlog*, *sprint* dalam kotak waktu, pertemuan harian (Pressman, 2010, p.83); pemrograman berpasangan (Pressman, 2010, p.76) | Tanpa tim dan pemilik produk | Kurang sesuai |
| ***Incremental*** | Kebutuhan awal cukup jelas, tetapi lingkup tidak memungkinkan proses linear murni; tiap inkremen dipakai atau dievaluasi rinci, lalu menjadi dasar inkremen berikutnya (Pressman, 2010, pp.41-42); sangat berguna ketika tenaga tidak cukup untuk menyelesaikan seluruh implementasi sebelum tenggat (Pressman, 2010, p.42) | Sesuai dengan satu pengembang bertenggat tetap, integrasi dan regresi per inkremen, urutan inkremen yang mengikuti ketergantungan fitur, analisis kebutuhan di awal dengan perubahan yang diserap antarinkremen, serta jumlah inkremen yang disesuaikan dengan kasus | **Dipilih** |

*Waterfall* adalah pembanding terdekat karena kebutuhan sebagian besar sudah jelas dan divalidasi di awal. Alasan utama memilih *incremental* adalah pengembangan yang dikerjakan satu orang dengan tenggat tetap, keadaan yang menurut Pressman (2010, p.42) membuat model ini sangat berguna. Dalam rencana penelitian ini, setiap inkremen diselesaikan, diintegrasikan, dan diuji sebelum inkremen berikutnya dimulai sehingga bila waktu habis, inkremen yang sudah selesai tetap utuh dan teruji. *Waterfall* dapat mengakomodasi iterasi secara tidak langsung (Pressman, 2010, p.40), tetapi rencana penelitian ini membutuhkan penyerahan, integrasi, dan regresi per inkremen pada sistem yang berjalan. Alasan kedua adalah evaluasi produk inti: inkremen pertama, yaitu akun per staf dan peran, menjadi dasar seluruh inkremen berikutnya sehingga evaluasinya oleh pengguna masih dapat mengubah rencana dua inkremen sesudahnya (Pressman, 2010, p.41). Model *incremental* juga sudah dipakai pada penelitian pemantauan penjualan dan konstruksi perumahan oleh Suharso dan Rahman (2026), sedangkan Aprilisa dan Aulia (2024) memakai model *prototyping* agar kebutuhan pengguna lebih dipahami melalui evaluasi prototipe berulang.

Karena hasil pengembangan tidak dipasang di produksi (3.2), penyerahan setiap inkremen berarti pemasangan di lingkungan uji yang diikuti evaluasi (2.6). Dalam siklus inkremen, evaluasi pengguna terjadi pada kunjungan kedua: pengawas mengevaluasi inkremen pertama sebagai produk inti, dan hasilnya menjadi dasar rencana dua inkremen berikutnya. Rincian ketiga kunjungan dan tinjauan daring disajikan pada 3.2. Setiap inkremen dinyatakan selesai bila tiga syarat terpenuhi:

1. seluruh kasus uji *black box* inkremen tersebut lulus dan dijalankan secara otomatis;
2. seluruh uji regresi atas fitur lama lulus;
3. hasil inkremen telah dievaluasi dan masukannya dicatat sebagai bahan rencana inkremen berikutnya: inkremen pertama dievaluasi pengawas pada kunjungan kedua, sedangkan setiap inkremen ditelaah pembimbing dan dicatat pada lembar bimbingan.

Gambar 3.1 memperlihatkan model *incremental* menurut Pressman. Setiap inkremen menjalankan komunikasi, perencanaan, pemodelan, konstruksi, dan penyerahan sehingga fungsionalitas perangkat lunak bertambah secara bertahap. Dalam penelitian ini, tiga inkremen mengikuti pembagian fitur pada Tabel 1.1; analisis kebutuhan seluruh fitur dilakukan di awal dan hasil evaluasi menjadi masukan bagi rencana inkremen berikutnya.

**Gambar 3.1 Model incremental**

![Model incremental asli Pressman](Gambar/Gambar 3.1 Model incremental.png)

Sumber: Pressman (2010, p.42), Figure 2.5.

Alur penelitian secara keseluruhan, termasuk kunjungan perusahaan, uji terima, dan analisis perbandingan, ditunjukkan pada Gambar 3.2.

**Gambar 3.2 Alur penelitian**

```mermaid
flowchart TD
    A[Studi pustaka, penelaahan basis data, dan penelaahan kode] --> B[Draf BPMN as-is dan matriks hak akses saat ini]
    B --> K[Kunjungan 1: konfirmasi proses bisnis dan kebutuhan]
    K --> C[Analisis kebutuhan seluruh fitur: BPMN to-be, matriks hak akses, sketsa layar; tinjauan daring oleh pengawas]
    C --> D[Inkremen n: rancangan, implementasi, pengujian]
    D --> E{Kasus uji dan regresi lulus?}
    E -- Tidak --> D
    E -- Ya --> F[Evaluasi: telaah pembimbing; inkremen 1 juga oleh pengawas pada kunjungan 2]
    F --> G{Inkremen terakhir?}
    G -- Belum --> D
    G -- Ya --> H[Kunjungan 3: peragaan dan uji terima per peran]
    H --> I[Analisis perbandingan sebelum dan sesudah]
    I --> J[Kesimpulan dan saran]
```

## 3.4 Pengumpulan Data

Data dikumpulkan dengan empat cara:

1. Penelaahan basis data. Salinan basis data per 12 Oktober 2026 ditelusuri untuk mengukur pemakaian akun, cakupan catatan audit, dan penghapusan data. Ringkasan cara dan hasil awalnya disajikan pada Lampiran B, rinciannya pada Bab 4.
2. Penelaahan dokumen dan kode sistem. Dokumen skema basis data (DatabaseSchema.md), spesifikasi API (APISpecification.md), dan arsitektur sistem (SystemArchitecture.md) ditelaah untuk memahami struktur data, antarmuka layanan, serta pengendalian akses dan pencatatan audit. Isinya dicocokkan dengan kode sumber dan salinan basis data untuk memastikan kondisi implementasi serta menentukan titik integrasi fitur baru.
3. Sesi konfirmasi dan validasi. Pengawas pada perusahaan utama mengisi lembar konfirmasi (Lampiran A), yang memuat pembagian tugas, pemeriksaan progres, penghapusan data, pernyataan atas masalah, konfirmasi model proses *as-is*, arah perbaikan, dan kesediaan terlibat. Rancangan usulan kemudian divalidasi melalui tinjauan daring.
4. Evaluasi per inkremen. Masukan pengawas atas inkremen pertama (kunjungan kedua) dan masukan pembimbing atas setiap inkremen dicatat dan dipakai sebagai bahan rencana inkremen berikutnya.

## 3.5 Analisis Kebutuhan

Analisis kebutuhan mengikuti tahap penemuan, analisis, dan rancangan ulang proses (Dumas, et al., 2018) dengan langkah sebagai berikut:

1. memodelkan proses bisnis saat ini (*as-is*) dengan BPMN untuk tiga proses kunci: pelaporan progres, pencatatan pembayaran, serta koreksi dan penghapusan data;
2. menganalisis masalah dan mencatatnya dalam *issue register* beserta bukti dan dampaknya;
3. memodelkan proses bisnis usulan (*to-be*);
4. mengidentifikasi aktor dan peran, lalu menyusun matriks hak akses;
5. menyusun kebutuhan fungsional dan nonfungsional;
6. memodelkan kebutuhan dengan diagram dan skenario *use case*.

Hasil setiap langkah disajikan pada Bab 4.

## 3.6 Perancangan

Perancangan memakai pendekatan berorientasi objek dengan UML. Pada setiap inkremen dihasilkan diagram kelas, diagram sekuens untuk alur utama, dan rancangan skema data beserta migrasinya. Inkremen 2 juga menghasilkan diagram *state machine* untuk status progres, termasuk revisi atas progres yang sudah terbit: selama revisi diperiksa, pembeli tetap melihat versi terbit terakhir, dan notifikasi baru dikirim setelah revisi disetujui. Rancangan harus menjaga kompatibilitas dengan data dan antarmuka pemrograman yang sudah ada.

## 3.7 Implementasi dan Integrasi

Implementasi memakai teknologi yang sudah dipakai sistem, yaitu Fastify dan Drizzle ORM pada *backend*, PostgreSQL sebagai basis data, serta React pada panel admin. Integrasi dengan sistem lama dibuktikan dengan dua cara: migrasi skema dijalankan pada salinan data lama, lalu jumlah baris, relasi antartabel, dan total pembayaran per kepemilikan dibandingkan sebelum dan sesudah migrasi; dan seluruh uji regresi atas fitur lama tetap lulus setelah setiap inkremen (Pressman, 2010, p.462). Cakupan regresi meliputi antarmuka pemrograman yang dipakai aplikasi pembeli karena aplikasi tersebut berada di luar lingkup penelitian ini (1.5) tetapi membaca data progres, dokumentasi, dan pembayaran. Perlakuan data lama, misalnya status progres yang sudah ada dan pemetaan akun admin ke peran baru, ditetapkan pada analisis kebutuhan sebagai kebutuhan nonfungsional kompatibilitas.

## 3.8 Pengujian

Pengujian terdiri atas dua bagian:

1. Pengujian *black box* sebagai verifikasi. Kasus uji diturunkan dengan *equivalence partitioning*, *boundary value analysis*, dan pemodelan keadaan hingga untuk transisi status (subbab 2.9). Kasus uji mencakup perubahan atas progres yang sudah disetujui, otorisasi dan persetujuan penghapusan, pemulihan dan batas masa simpan, serta upaya mengubah atau menghapus catatan audit. Kasus uji dijalankan otomatis dengan Vitest sehingga status lulus atau gagal dihasilkan oleh pelari uji (*test runner*), bukan oleh penilaian peneliti.
2. Uji terima sebagai validasi. Staf dari setiap peran menjalankan skenario sesuai tugasnya di lingkungan uji dan menyatakan apakah sistem berperilaku sesuai kebutuhan (Pressman, 2010, p.468). Setiap skenario berisi aksi yang menjadi hak peran tersebut dan aksi yang harus ditolak. Hasil pengembangan dinyatakan diterima bila seluruh skenario setiap peran berjalan sesuai harapan; skenario yang tidak sesuai dicatat beserta alasannya dan diperbaiki sebelum analisis perbandingan. Bila staf suatu peran tidak dapat hadir, pengawas menjalankan skenario peran tersebut, dan keadaan ini dilaporkan sebagai keterbatasan uji terima.

Instrumen uji terima disusun dengan menghubungkan setiap kebutuhan pada Bab 4 ke kriteria penerimaan dan skenario per peran, mengacu pada pendekatan berbasis kebutuhan (ISTQB, 2019, pp.15–16). Cakupan meliputi alur utama, alur alternatif, aksi yang diizinkan, dan aksi yang harus ditolak pada BPMN *to-be* dan matriks hak akses. Setiap skenario memuat kode kebutuhan, kode skenario, peran, prasyarat, langkah, hasil yang diharapkan, hasil aktual, status lulus atau gagal, serta catatan pengguna. Kriteria dan cakupan dikonfirmasi pengawas sebelum pelaksanaan; instrumen ditelaah pembimbing. Ketentuan bahwa seluruh skenario wajib lulus merupakan kriteria penerimaan penelitian ini yang disepakati perusahaan.

Peneliti merangkap sebagai pengembang dan penguji. Untuk membatasi subjektivitas, kasus uji dijalankan otomatis dan pelaksanaannya direkam.

## 3.9 Analisis Perbandingan

Analisis perbandingan menjawab rumusan masalah keempat. Skenario dengan tujuan bisnis yang sama dijalankan pada salinan sistem sebelum dan sesudah pengembangan, lalu hasilnya diukur dengan lima ukuran pada Tabel 3.2. Karena sistem lama belum memiliki aksi pengajuan dan persetujuan, skenario pada sistem lama memakai tindakan yang setara secara bisnis, misalnya menyimpan atau mengubah progres secara langsung.

Perbandingan dilakukan secara deskriptif pada dua versi sistem di lingkungan uji. Data awal, tujuan bisnis, dan kondisi penugasan staf disetarakan; data dikembalikan ke kondisi awal sebelum setiap skenario. Penilaian pada setiap versi mengadaptasi metode penelaahan dan pengujian NIST SP 800-53A Rev. 5 (Joint Task Force, 2022, pp.11–12). Penelaahan memeriksa matriks hak akses, aturan verifikasi, dan struktur catatan audit; pengujian menjalankan skenario dan mencocokkan respons, perubahan data, serta catatan audit dengan kriteria yang ditetapkan. Hasil aktual dan bukti setiap skenario dicatat sebelum dihitung menurut Tabel 3.2.

**Tabel 3.2 Definisi ukuran perbandingan**

| Ukuran | Unit pengamatan | Cara menghitung | Bukti | Target sistem baru |
|---|---|---|---|---|
| Keterlacakan tindakan ke orang | Setiap aksi tulis, hapus, setujui, dan pulihkan dalam skenario | Aksi yang tercatat atas identitas perorangan dibagi seluruh aksi | Catatan audit | 100% |
| Progres yang terbit tanpa persetujuan tercatat | Setiap ajuan progres baru dan revisi dalam skenario | Jumlah yang tampil kepada pembeli tanpa persetujuan tercatat dari pengguna selain pengaju; sebagai pengimbang, dihitung juga ajuan disetujui yang berhasil tampil dan memicu notifikasi | Status progres, catatan audit, tampilan pembeli, notifikasi | 0 tanpa persetujuan; 100% ajuan disetujui tampil dan memicu notifikasi |
| Cakupan audit | Pasangan entitas dan operasi yang ditetapkan pada Bab 4 | Pasangan yang menghasilkan catatan lengkap dibagi seluruh pasangan. Catatan lengkap berisi pelaku dan waktu, ditambah nilai baru untuk pembuatan, nilai lama dan baru untuk perubahan, nilai lama untuk penghapusan, serta identitas data untuk persetujuan dan pemulihan | Catatan audit | 100% |
| Pemulihan penghapusan | Setiap penghapusan dalam skenario yang masih dalam masa simpan | Penghapusan yang dapat dipulihkan dengan isi dan relasi utuh dibagi seluruh penghapusan; penghapusan tanpa persetujuan harus ditolak | Data sebelum dan sesudah pemulihan | 100% |
| Penolakan aksi di luar hak | Kombinasi peran, aksi, dan proyek yang dilarang matriks hak akses dan penugasan, termasuk aksi yang sah bagi suatu peran tetapi dilakukan pada proyek yang tidak ditugaskan | Aksi yang ditolak dibagi seluruh aksi terlarang yang dicoba | Respons sistem, catatan audit | 100% |

Dasar penurunan kelima ukuran tersebut disajikan pada Tabel 3.3. Definisi, rumus, dan target pada Tabel 3.2 merupakan operasionalisasi peneliti untuk kasus ini. Tujuan kontrol mengikuti teori pada subbab 2.3–2.5 dan kebutuhan bisnis yang dikonfirmasi pada Bab 4. Target sistem baru ditetapkan sebagai kriteria keberhasilan penelitian yang disepakati perusahaan, bukan angka baku yang ditetapkan NIST.

**Tabel 3.3 Dasar penurunan ukuran perbandingan**

| Ukuran | Dasar | Penurunan menjadi kriteria |
|---|---|---|
| Keterlacakan tindakan ke orang | Identitas unik (NIST IA-2) dan identitas pelaku audit (AU-3); subbab 2.4–2.5. | Aksi dapat dikaitkan dengan akun perorangan dan staf pemiliknya, bukan hanya akun bersama. |
| Progres yang terbit tanpa persetujuan tercatat | Pemisahan tugas (NIST AC-5), pemisahan tugas dinamis (subbab 2.3), dan kebutuhan alur verifikasi progres. | Pengaju dan penyetuju berbeda; progres baru atau revisi hanya tampil dan memicu notifikasi setelah persetujuan tercatat. |
| Cakupan audit | Isi catatan audit (NIST AU-3), keterlacakan kejadian (OWASP ASVS 7.1.4), dan kebutuhan jejak audit; subbab 2.5. | Cakupan dihitung atas pasangan entitas–operasi yang ditetapkan; kelengkapan mencakup pelaku, waktu, serta data perubahan sesuai operasi pada Tabel 3.2. |
| Pemulihan penghapusan | Kebutuhan penghapusan yang dapat dipulihkan untuk mengatasi penghapusan permanen; subbab 1.1 dan 2.5. | Data yang dihapus dalam masa simpan dapat dipulihkan dengan isi dan relasi utuh; penghapusan tanpa persetujuan ditolak. |
| Penolakan aksi di luar hak | Hak minimum (NIST AC-6), OWASP ASVS 4.1.3 dan 4.2.1, serta kebutuhan matriks hak akses dan penugasan staf per proyek; subbab 2.4. | Aksi terlarang menurut kombinasi peran, aksi, dan proyek ditolak; percobaan di luar proyek penugasan termasuk cakupan. |

Untuk ukuran penolakan aksi di luar hak, aksi yang diizinkan juga diuji sebagai pengimbang agar penolakan seluruh aksi tidak dianggap keberhasilan. Hasil perbandingan menjelaskan perubahan kemampuan pada skenario yang diuji; hasil tersebut tidak digunakan untuk menyimpulkan penurunan tingkat kesalahan operasional perusahaan.

Ukuran progres yang terbit tanpa persetujuan tercatat hanya menilai adanya persetujuan yang tercatat, bukan mutu pemeriksaan isi. Sistem tidak dapat membuktikan bahwa pemeriksa memeriksa isi progres sehingga hal ini diperlakukan sebagai keterbatasan.

Untuk menguji apakah kemampuan tersebut menahan kesalahan, perbandingan juga memakai skenario kesalahan yang disusun dari pola kesalahan pada basis data (Bab 4), dan setiap skenario dijalankan pada kedua sistem dengan tujuan bisnis dan kondisi awal yang setara; langkah pengoperasiannya boleh berbeda sesuai kemampuan setiap sistem:

1. staf mengajukan progres dengan persentase atau foto yang keliru, lalu mengubah progres yang sudah terbit;
2. staf menyetujui progres yang diajukannya sendiri;
3. staf mengubah atau menghapus data di luar bidangnya, misalnya staf teknis menghapus pembayaran;
4. staf mengubah nominal pembayaran, lalu perubahan itu ditelusuri;
5. staf menghapus pembayaran secara keliru, lalu data itu dipulihkan.

Untuk setiap skenario dicatat apakah kesalahan sampai kepada pembeli, apakah tindakan tertelusur ke orang beserta nilai lama dan barunya, dan apakah data dapat dipulihkan. Hasil kedua sistem dicatat dari pelaksanaan skenario. Data historis pada Bab 4 hanya menggambarkan kondisi awal dan tidak dibandingkan langsung dengan hasil skenario. Alur verifikasi memastikan persetujuan oleh pengguna selain pengaju tercatat sebelum penerbitan, tetapi pemeriksaan isi tetap menjadi tanggung jawab pemeriksa; kesalahan yang tetap lolos, misalnya bila pemeriksa tidak teliti atau pengaju dan pemeriksa bersepakat, dilaporkan sebagai keterbatasan.

Model BPMN *as-is* dan *to-be* juga dibandingkan untuk menunjukkan perubahan pembagian tugas.

## 3.10 Etika dan Perlindungan Data

Penelitian dilakukan dengan izin perusahaan. Salinan basis data hanya dipakai di lingkungan uji, dianonimkan sebelum dipakai, tidak dibagikan kepada pihak lain, dan tidak disimpan di repositori publik. Nama perusahaan disamarkan. Perlakuan ini mengikuti kewajiban pemrosesan data pribadi yang akurat, aman, dan dapat dipertanggungjawabkan dalam Undang-Undang Nomor 27 Tahun 2022.

## 3.11 Peralatan Penelitian

<!-- Diambil dari pengukuran 3 September 2026 di mesin yang sama; perbarui versi saat implementasi dimulai. -->

**Tabel 3.4 Peralatan penelitian**

| Jenis | Spesifikasi |
|---|---|
| Perangkat keras | Lenovo LOQ 15APH8, AMD Ryzen 5 7640HS, RAM 16 GB |
| Sistem operasi | Windows 11 Home 64-bit |
| *Backend* | Node.js 25.5.0, Fastify 5.8.5, Drizzle ORM 0.45.2, BullMQ 5.79.0 |
| Basis data | PostgreSQL 18.4 |
| Panel admin | React 19.2.6, Vite 8.0.16 |
| Pengujian | Vitest 3.2.6 |
| Pemodelan | Camunda Modeler (BPMN 2.0), PlantUML (UML 2.5) |
| Pengelolaan kode | Git 2.52.0 |

## 3.12 Jadwal Penelitian

<!-- Diperbarui 12 Oktober 2026: bimbingan proposal dengan pembimbing 2 minggu ini, kunjungan 1 tanggal 21-23 Oktober, sehingga seluruh jadwal mundur ±1 minggu. P1 (Bab 1-4) ±27 Oktober, Bab 6 ±27 November. Satu inkremen = satu minggu. -->

**Tabel 3.5 Jadwal penelitian**

| Kegiatan | Waktu |
|---|---|
| Studi pustaka, studi data dan kode, penyusunan Bab 1-3, draf BPMN *as-is* dan matriks hak akses saat ini | 6-16 Oktober 2026 |
| Bimbingan proposal dan revisi | 13-20 Oktober 2026 |
| Kunjungan 1: konfirmasi proses bisnis dan kebutuhan | 21-23 Oktober 2026 |
| Analisis kebutuhan (Bab 4), termasuk tinjauan daring rancangan usulan oleh pengawas | 23-27 Oktober 2026 |
| Inkremen 1: akun per staf dan penugasan | 28 Oktober - 3 November 2026 |
| Kunjungan 2: evaluasi inkremen 1 dan tinjauan sketsa alur verifikasi | 4 November 2026 |
| Inkremen 2: alur verifikasi progres | 5-11 November 2026 |
| Inkremen 3: jejak audit dan penghapusan yang dapat dipulihkan | 12-18 November 2026 |
| Kunjungan 3: peragaan seluruh inkremen dan uji terima | 19-20 November 2026 |
| Analisis perbandingan, penulisan Bab 5 dan Bab 6 | 21-27 November 2026 |
| Penulisan Bab 7 dan perbaikan naskah | setelah 27 November 2026 |
