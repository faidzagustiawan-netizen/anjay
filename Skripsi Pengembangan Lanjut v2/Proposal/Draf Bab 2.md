# BAB 2 LANDASAN KEPUSTAKAAN

<!--
Draf 3, 29 Oktober 2026. Revisi teori Bu Faiz: SDLC dan perbandingan model dipindah dari Bab 3 (no. 2 dan 6),
teori wawancara ditambah (no. 5), pengujian white box, black box, dan uji terima dipisah (no. 3 dan 4),
teori dari 3.5 dan 3.8 lama dipindah ke sini (no. 10 dan 11). Lingkup dua masalah: teori verifikasi progres,
pemisahan tugas dinamis, state machine, finite state modeling, Rehman (2022), Shabrina dan Aminah (2022),
dan UU 8/1999 dikeluarkan. Sitasi tanpa nomor halaman (revisi penulisan no. 10).
Halaman sumber (untuk pengecekan, tidak ditulis di naskah): Pressman (2010) 39-45 model proses, 41-42 incremental,
76 dan 83 XP dan Scrum, 450-451 V&V, 462 regresi, 468 uji terima, 498 EP dan BVA, 762-763 evolusi;
McLeod dan Schell (2008) 203-208 RAD; Dumas, et al. (2018) 17, 21, 165-172, 229, 297; OMG (2013) 25-26;
OMG (2017) 639-640; Joint Task Force (2020) 22, 36, 67, 132; Joint Task Force (2022) 11-12, 31; ISTQB (2019) 15-16, 20.
PERLU DICEK KE PDF sebelum dikirim: (a) definisi SDLC di McLeod dan Schell; (b) lima aktivitas kerangka proses
umum di Pressman bab 2; (c) uraian wawancara Dumas (peran domain expert dan process analyst, daur wawancara,
arah maju dan mundur, bagian terstruktur dan bebas) di bab 5; (d) pertanyaan bebas konteks Gause dan Weinberg
di Pressman bab 5; (e) white box dan basis path testing di Pressman bab 18; (f) isi white box pada Fedianto (2024).
-->

Bab ini memuat kajian penelitian terdahulu dan teori yang dipakai pada analisis, perancangan, dan pengujian.

## 2.1 Kajian Pustaka

Kajian pustaka membandingkan delapan penelitian terdahulu dalam dua kelompok. Kelompok A berobjek perumahan dan dipakai untuk menunjukkan celah pada domain penelitian ini. Kelompok B berasal dari bidang lain yang sudah menerapkan kemampuan pengendalian yang dibutuhkan, dan dipakai sebagai sumber pola rancangan. Perbandingan kedelapan penelitian beserta judulnya ditunjukkan pada Tabel 2.1.

**Tabel 2.1 Perbandingan penelitian terdahulu**

| Penelitian | Judul | Kendali akses | Jejak audit | Pemulihan data terhapus | Jenis sistem |
|---|---|---|---|---|---|
| *Kelompok A: objek perumahan* | | | | | |
| Majid, Santoso dan Siswanto (2026) | Sistem Informasi Monitoring Pembangunan pada PT. Rahayu Lestari Sejahtera | Tiga peran | Riwayat laporan | - | Baru |
| Herdiansah, et al. (2025) | Sistem Informasi Proyek Monitoring Pembangunan Unit Rumah pada Perumahan Griya Harmoni Cibugel | Admin proyek | - | - | Baru |
| Ginting, et al. (2024) | Perancangan Sistem Informasi Pembangunan Rumah HouseFancy | Admin dan pelanggan | - | - | Rancangan baru |
| Suharso dan Rahman (2026) | Pengembangan *Dashboard Business Intelligence* sebagai Alat Monitoring Penjualan dan Konstruksi Unit Perumahan Menggunakan Metode *Incremental* | Autentikasi; peran tidak dirinci | - | - | Baru |
| *Kelompok B: pola pengendalian dari bidang lain* | | | | | |
| Mary dan Febriyani (2025) | Peningkatan Keamanan Sistem Informasi Berbasis Laravel 12 dengan *Rate Limiting* dan *Role-Based Access Control* (RBAC) | RBAC | Aksi admin tidak dicatat | - | **Berjalan** |
| Asrofi, Kasmawi dan Ristra (2026) | *Implementation of Role-Based Access Control (RBAC) in a Web-Based Mosque Information System* | Empat peran, diuji per peran | - | - | Baru |
| Wantah, et al. (2026) | Rancang Bangun Aplikasi Pengadaan Barang Berbasis Web dengan Fitur *Approval Workflow* pada Unit Karya YPAC Jakarta | Tiga peran | Riwayat persetujuan | - (hapus tanpa pemulihan) | Baru |
| Dewi dan Asmunin (2026) | Perancangan dan Implementasi Sistem Pencatatan Transaksi Berbasis Web untuk Transparansi Keuangan Agen Brilink dengan Pendekatan *Prototype* | Dua peran | *Log* aktivitas dan detail perubahan | - | Baru |
| **Penelitian ini** | **Pengembangan Lanjut Fitur Pengendalian Akses dan Jejak Audit pada Sistem Informasi PT PodoRukun** | **Akun per staf; hak per peran dan proyek** | **Nilai lama dan nilai baru** | **Ya, penghapusan sementara** | **Berjalan** |

Pada Tabel 2.1, tanda "-" berarti hal tersebut tidak dibahas dalam artikelnya, sedangkan kolom jenis sistem membedakan sistem yang dibangun baru dan sistem yang sudah berjalan. Pada kelompok A, kendali akses sudah diterapkan dengan jumlah peran yang beragam, tetapi riwayat perubahan hanya ditemukan pada penelitian Majid, Santoso dan Siswanto (2026) dalam bentuk riwayat laporan. Keempat penelitian kelompok A merancang atau membangun sistem baru dan belum menjelaskan pencatatan nilai lama dan nilai baru maupun pemulihan data terhapus.

Kelompok B menyediakan pola yang dipakai penelitian ini. Pengujian akses per peran dari Asrofi, Kasmawi dan Ristra (2026) dipakai untuk kasus uji matriks hak akses, dan isi *log* aktivitas dari Dewi dan Asmunin (2026) dipakai untuk jejak audit. *Log* aktivitas pada penelitian Dewi dan Asmunin (2026) tidak disertai uraian mekanisme pemulihan data terhapus, sedangkan Wantah, et al. (2026) menyediakan penghapusan data barang tanpa menjelaskan mekanisme pemulihannya. Satu-satunya penelitian yang secara eksplisit memperkuat sistem yang sudah berjalan adalah penelitian Mary dan Febriyani (2025). Penelitian tersebut berfokus pada RBAC dan pembatasan laju permintaan, sementara aksi admin belum dicatat.

Penelitian ini menggabungkan pola-pola tersebut pada sistem yang sudah dipakai dengan dua pembeda. Pembeda pertama adalah akun per staf dengan hak per peran dan per proyek. Pembeda kedua adalah jejak audit dengan nilai lama dan nilai baru yang disertai penghapusan yang dapat dipulihkan. Karena sistemnya sudah berjalan, integrasi dengan data dan fitur lama ikut menjadi bagian dari masalah yang diselesaikan.

## 2.2 Pengembangan Lanjut Perangkat Lunak

Perangkat lunak yang dipakai dalam lingkungan nyata harus terus diadaptasi, dan fungsinya harus terus bertambah agar pengguna tetap puas (Lehman, 1997 disitasi dalam Pressman, 2010). Perubahan perangkat lunak dapat mencakup pemindahan ke platform baru, penyesuaian terhadap perubahan teknologi, dan peningkatan untuk memenuhi kebutuhan baru pengguna (Osborne dan Chikofsky, 1990 disitasi dalam Pressman, 2010). Peningkatan semacam ini adalah pengembangan lanjut.

Berbeda dengan membangun sistem baru, pengembangan lanjut harus menjaga fungsi yang sudah berjalan. Pengujian yang pernah dilakukan atas fungsi lama perlu dijalankan ulang untuk memastikan perubahan tidak menimbulkan efek samping (Pressman, 2010).

## 2.3 Pemisahan Tugas

Pemisahan tugas membagi kewenangan atas suatu proses kepada lebih dari satu orang sehingga tidak ada satu orang pun yang dapat menyelesaikan sendiri proses yang rawan kecurangan. Kendali keamanan sistem informasi menerjemahkannya menjadi dua langkah, yaitu mengidentifikasi tugas yang harus dipisahkan, lalu menetapkan otorisasi akses yang menegakkan pemisahan tersebut (Joint Task Force, 2020). Pada sistem informasi, otorisasi akses ini diwujudkan dalam matriks hak akses yang membatasi aksi setiap peran sesuai bidang tugasnya.

## 2.4 Identitas Unik dan Kendali Akses Berbasis Peran

Pemisahan tugas hanya dapat ditegakkan bila setiap tindakan dapat dikaitkan dengan satu orang. Karena itu, setiap pengguna harus diidentifikasi secara unik, sedangkan akun bersama hanya boleh dipakai dengan syarat tertentu karena menghilangkan akuntabilitas (Joint Task Force, 2020). Pengguna akun bersama cenderung mengorbankan keamanan demi kemudahan akses (Moh, et al., 2024).

Kendali akses berbasis peran (*role-based access control*, RBAC) mengelompokkan pengguna ke dalam peran, lalu setiap peran diberi daftar izin per modul. Pengguna dalam bagian yang sama dapat memiliki izin berbeda, misalnya satu pengguna boleh membuat pesanan pembelian tetapi tidak boleh mengubahnya, sedangkan pengguna lain boleh melakukan keduanya (Yuricha dan Phan, 2023). Pemberian izin mengikuti prinsip hak minimum, yaitu pengguna hanya mendapat akses yang diperlukan untuk tugasnya (Joint Task Force, 2020).

Survei yang merujuk daftar Top 10 tahun 2021 dari Open Web Application Security Project (OWASP) melaporkan bahwa kendali akses yang rusak (*broken access control*) menempati urutan pertama (Anas, Elgamal dan Youssef, 2024). OWASP Foundation (2021) dalam *Application Security Verification Standard* (ASVS) mensyaratkan kendali akses ditegakkan di sisi peladen (*server*), mengikuti hak minimum, dan tetap aman ketika terjadi galat. Standar yang sama mensyaratkan setiap operasi buat, baca, ubah, dan hapus terlindung dari akses ke data milik pihak lain (persyaratan 4.1.1, 4.1.3, 4.1.5, dan 4.2.1). Persyaratan ini menjadi sumber kasus uji matriks hak akses, penugasan staf per proyek, dan pembatasan penghapusan pada data milik sendiri.

## 2.5 Jejak Audit dan Penghapusan yang Dapat Dipulihkan

Jejak audit adalah catatan kronologis mengenai pelaku, tindakan, waktu, dan hasil setiap kejadian. Setiap catatan audit harus memuat jenis kejadian, waktu, tempat, sumber, hasil, dan identitas pihak yang terlibat (Joint Task Force, 2020). OWASP Foundation (2021) menambahkan bahwa kegagalan kendali akses juga harus dicatat, setiap catatan harus cukup untuk menelusuri urutan kejadian, dan catatan harus terlindung dari akses serta perubahan yang tidak sah (persyaratan 7.1.3, 7.1.4, dan 7.3.3). Catatan audit yang disimpan dengan cara biasa rentan dimanipulasi sehingga integritasnya hilang (Regueiro, et al., 2021). Karena itu, jejak audit yang baik mencatat nilai lama dan nilai baru pada setiap perubahan dan tidak dapat diubah atau dihapus melalui aplikasi sehingga data yang keliru dapat ditelusuri dan dikembalikan.

Undang-Undang Nomor 27 Tahun 2022 menambahkan kewajiban serupa, yaitu pengendali data pribadi wajib merekam seluruh kegiatan pemrosesan data pribadi (Pasal 31). Pasal 43 dan 44 mengatur penghapusan dan pemusnahan data pribadi dalam kondisi yang ditentukan. Salah satu kondisi pemusnahan ialah berakhirnya masa retensi disertai keterangan dimusnahkan berdasarkan jadwal retensi arsip (Pasal 44 ayat (1) huruf a). Penghapusan sementara menandai data sebagai terhapus tanpa membuangnya dari basis data sehingga data yang terhapus karena kesalahan dapat dipulihkan selama masa simpan. Masa simpan dan pemusnahan data perlu ditetapkan dengan memperhatikan kondisi dalam kedua pasal tersebut.

## 2.6 Siklus Hidup Pengembangan Sistem

Siklus hidup pengembangan sistem (*system development life cycle*, SDLC) adalah metodologi yang dipakai untuk mengembangkan, memelihara, dan mengganti sistem informasi (McLeod dan Schell, 2007). Pressman (2010) menyusun kerangka proses umum perangkat lunak dari lima aktivitas, yaitu komunikasi, perencanaan, pemodelan, konstruksi, dan penyerahan (*deployment*). Setiap model proses mengatur urutan dan pengulangan kelima aktivitas tersebut secara berbeda. Model yang dipakai perlu dipilih sesuai keadaan proyek karena hampir semua perusahaan dalam survei terhadap 69 praktisi di Eropa memakai perpaduan beberapa pendekatan pengembangan sesuai proyek masing-masing (Kuhrmann, et al., 2019).

Pemilihan model untuk penelitian ini dilakukan dengan membandingkan prasyarat setiap model menurut sumbernya dengan keadaan kasus. Keadaan kasus yang menentukan adalah sebagai berikut:

- kebutuhan sebagian besar sudah jelas dari temuan basis data dan wawancara, tetapi masih dapat berubah setelah tinjauan pengawas atau masukan pembimbing;
- pengguna hanya dapat ditemui tiga kali, yaitu pada awal, setelah inkremen pertama, dan pada akhir pengembangan, ditambah satu tinjauan daring atas rancangan usulan;
- pengembangan dikerjakan satu orang dengan tenggat yang tetap;
- setiap tambahan harus terintegrasi dengan sistem yang sedang berjalan;
- fitur memiliki urutan ketergantungan, misalnya jejak audit membutuhkan identitas perorangan dari akun per staf;
- Panduan Skripsi Filkom mensyaratkan proses sesuai model SDLC dengan jumlah iterasi yang disesuaikan dengan kasus;
- analisis kebutuhan seluruh fitur harus selesai lebih dahulu.

Prasyarat keenam model yang dibandingkan beserta kesesuaiannya dengan keadaan kasus ditunjukkan pada Tabel 2.2.

**Tabel 2.2 Perbandingan model proses perangkat lunak**

| Model | Prasyarat menurut sumber | Keadaan kasus | Putusan |
|---|---|---|---|
| *Waterfall* | Kebutuhan terdefinisi baik dan cukup stabil; pekerjaan berjalan linear sampai selesai (Pressman, 2010) | Alur linear kurang sesuai dengan rencana penyerahan, integrasi, dan pengujian per inkremen pada sistem yang berjalan, serta evaluasi produk inti sebelum fitur berikutnya dibangun. Iterasi dapat diakomodasi secara tidak langsung, sehingga syarat Panduan tentang jumlah iterasi bukan dasar untuk meniadakan model ini | Kurang sesuai |
| *Prototyping* | Pelanggan hanya menetapkan tujuan umum tanpa kebutuhan rinci, atau pengembang belum yakin pada bentuk interaksi (Pressman, 2010) | Kebutuhan sudah relatif jelas; pengguna tidak dapat terlibat berulang | Kurang sesuai |
| RAD | Empat unsur, yaitu dukungan manajemen, tim khusus (tim SWAT, *skilled with advanced tools*), metodologi, dan perangkat; paling sesuai untuk sistem besar (McLeod dan Schell, 2007) | Satu pengembang tanpa tim khusus; pengguna terbatas | Kurang sesuai |
| *Spiral* | Analisis risiko yang menggerakkan setiap putaran, untuk banyak pemangku kepentingan (Boehm, 2001 disitasi dalam Pressman, 2010) | Skala dan risiko tidak menuntut analisis risiko formal per putaran | Kurang sesuai |
| *Scrum*/*Extreme Programming* (XP) | *Product backlog*, *sprint* dalam kotak waktu, pertemuan harian, dan pemrograman berpasangan (Pressman, 2010) | Tanpa tim dan pemilik produk | Kurang sesuai |
| ***Incremental*** | Kebutuhan awal cukup jelas, tetapi lingkup tidak memungkinkan proses linear murni; tiap inkremen dipakai atau dievaluasi rinci, lalu menjadi dasar inkremen berikutnya; sangat berguna ketika tenaga tidak cukup untuk menyelesaikan seluruh implementasi sebelum tenggat (Pressman, 2010) | Sesuai dengan satu pengembang bertenggat tetap, integrasi dan pengujian per inkremen, urutan inkremen yang mengikuti ketergantungan fitur, analisis kebutuhan di awal dengan perubahan yang diserap antarinkremen, serta jumlah inkremen yang disesuaikan dengan kasus | **Dipilih** |

Tabel 2.2 menunjukkan bahwa *waterfall* adalah pembanding terdekat karena kebutuhan sebagian besar sudah jelas dan divalidasi di awal. Alasan utama memilih *incremental* adalah pengembangan yang dikerjakan satu orang dengan tenggat tetap, keadaan yang menurut Pressman (2010) membuat model ini sangat berguna. Setiap inkremen diselesaikan, diintegrasikan, dan diuji sebelum inkremen berikutnya dimulai sehingga bila waktu habis, inkremen yang sudah selesai tetap utuh dan teruji. Alasan kedua adalah evaluasi produk inti. Inkremen pertama, yaitu akun per staf dan peran, menjadi dasar inkremen berikutnya sehingga evaluasinya oleh pengguna masih dapat mengubah rencana inkremen sesudahnya (Pressman, 2010). Model *incremental* juga sudah dipakai pada penelitian pemantauan penjualan dan konstruksi perumahan oleh Suharso dan Rahman (2026), sedangkan Aprilisa dan Aulia (2024) memakai model *prototyping* agar kebutuhan pengguna lebih dipahami melalui evaluasi prototipe berulang.

## 2.7 Model Proses *Incremental*

Model *incremental* dipakai ketika kebutuhan awal cukup jelas, tetapi lingkup pekerjaan tidak memungkinkan proses yang sepenuhnya linear. Setiap inkremen menjalankan urutan komunikasi, perencanaan, pemodelan, konstruksi, dan penyerahan sehingga fungsi bertambah dari satu inkremen ke inkremen berikutnya (Pressman, 2010). Inkremen pertama biasanya berupa produk inti yang dipakai pelanggan atau dievaluasi secara rinci, dan hasil pemakaian atau evaluasi tersebut menjadi dasar rencana inkremen berikutnya (Pressman, 2010). Susunan inkremen beserta aktivitasnya ditunjukkan pada Gambar 2.1.

**Gambar 2.1 Model *incremental***

![Model incremental asli Pressman](Gambar/Gambar 2.1 Model incremental.png)

Sumber: Pressman (2010)

Pada Gambar 2.1, setiap inkremen digambarkan sebagai satu rangkaian komunikasi, perencanaan, pemodelan, konstruksi, dan penyerahan yang dimulai setelah inkremen sebelumnya berjalan. Fungsionalitas perangkat lunak yang diserahkan bertambah dari satu inkremen ke inkremen berikutnya sampai seluruh kebutuhan terpenuhi.

## 2.8 Wawancara dalam Penemuan Proses

Penemuan proses (*process discovery*) menghimpun keterangan mengenai cara suatu proses bisnis dijalankan, lalu menuangkannya ke dalam model proses (Dumas, et al., 2018). Pengetahuan proses umumnya dimiliki pakar domain (*domain expert*), yaitu pihak yang menjalankan proses sehari-hari, sedangkan teknik pemodelan dikuasai analis proses (*process analyst*). Dumas, et al. (2018) membedakan tiga kelas metode penemuan, yaitu metode berbasis bukti (*evidence-based discovery*) yang menelaah dokumen, mengamati proses, atau menggali catatan sistem, metode berbasis wawancara (*interview-based discovery*), dan metode berbasis lokakarya (*workshop-based discovery*). Metode berbasis bukti lebih objektif, sedangkan wawancara memberi keterangan yang lebih kaya dan umpan balik yang segera, sehingga beberapa metode dianjurkan untuk dipadukan.

Wawancara penemuan proses berlangsung sebagai daur (Dumas, et al., 2018). Analis mewawancarai pakar domain, menyusun model proses dari hasil wawancara, lalu mengonfirmasi model tersebut kepada narasumber sampai model dinyatakan sesuai. Penelusuran dapat ditempuh dengan arah maju, yaitu dari pemicu proses sampai keluarannya, atau arah mundur, yaitu dari keluaran kembali ke pemicunya. Wawancara dianjurkan memadukan bagian terstruktur berupa daftar pertanyaan dan bagian bebas yang memberi narasumber kesempatan menyampaikan hal lain. Bagian bebas diperlukan karena narasumber cenderung menceritakan proses pada keadaan normal sehingga keadaan pengecualian perlu ditanyakan secara khusus.

Untuk menggali kebutuhan, Gause dan Weinberg menyusun pertanyaan bebas konteks (*context-free questions*) dalam tiga kelompok (Gause dan Weinberg, 1989 disitasi dalam Pressman, 2010). Kelompok pertama menanyakan pemangku kepentingan dan manfaat yang diharapkan. Kelompok kedua menanyakan pemahaman atas persoalan dan bentuk keluaran yang dianggap baik. Kelompok ketiga menanyakan efektivitas komunikasi itu sendiri, misalnya kesesuaian narasumber dan kelengkapan pertanyaan.

## 2.9 Analisis dan Pemodelan Proses Bisnis

Pengembangan lanjut yang menyentuh proses bisnis dimulai dari pemahaman proses yang sedang berjalan. Penemuan proses menghasilkan model proses saat ini atau *as-is* (Dumas, et al., 2018). Masalah yang ditemukan pada model tersebut dicatat dalam *issue register*, yaitu tabel yang memuat nama, uraian, dan dampak setiap masalah. Rancangan ulang proses kemudian menghasilkan model proses usulan atau *to-be* secara sistematis (Dumas, et al., 2018). Sulaiman, et al. (2025) menerapkan pola ini dengan membandingkan model *as-is* dan *to-be* untuk menunjukkan perbaikan alur kerja.

Model proses digambar dengan *Business Process Model and Notation* (BPMN). Perilaku proses dinyatakan dengan tiga objek alir, yaitu *event*, *activity*, dan *gateway*, sedangkan pembagian tanggung jawab antarpelaku digambarkan dengan *pool* dan *lane* (Object Management Group, 2013). Pembagian *lane* per bidang memperlihatkan pembagian tugas setiap pelaku sehingga masalah pemisahan tugas, yaitu akun admin yang dipakai bersama oleh tim teknis dan CS, dapat ditunjukkan pada model *as-is*.

## 2.10 Pemodelan Berorientasi Objek

Panduan bidang Pengembangan Lanjut meminta pemilihan pendekatan berorientasi objek atau terstruktur. Penelitian ini memakai pendekatan berorientasi objek dengan *Unified Modeling Language* (UML). Tiga jenis diagram dipakai pada analisis dan perancangan:

1. *Use case diagram* menyatakan perilaku sistem dari sudut pandang aktor, yaitu peran yang dimainkan pengguna atau sistem lain ketika berinteraksi dengan sistem (Object Management Group, 2017). Aktor pada penelitian ini adalah peran pada matriks hak akses.
2. *Class diagram* menggambarkan struktur data beserta hubungan antarkelas pada rancangan (Pressman, 2010).
3. *Sequence diagram* menggambarkan urutan pemanggilan antarobjek untuk satu alur penggunaan (Pressman, 2010).

## 2.11 Pengujian *White Box*

Pressman (2010) membagi kegiatan pengujian menjadi verifikasi dan validasi. Verifikasi memastikan perangkat lunak menjalankan fungsinya dengan benar, sedangkan validasi memastikan perangkat lunak dapat ditelusuri ke kebutuhan pelanggan. Penelitian ini memakai pengujian *white box* dan pengujian *black box* untuk verifikasi, serta uji terima untuk validasi.

Pengujian *white box* menurunkan kasus uji dari struktur kendali kode program (Pressman, 2010). Kasus uji disusun agar setiap jalur independen dalam suatu modul dijalankan sedikitnya satu kali, setiap keputusan logis diuji pada sisi benar dan salah, dan setiap perulangan diuji pada batasnya. Teknik yang umum dipakai adalah pengujian jalur dasar (*basis path testing*). Pada teknik ini, kode digambarkan sebagai graf alir, lalu kompleksitas siklomatis dihitung dengan rumus V(G) = E - N + 2, dengan E sebagai jumlah sisi dan N sebagai jumlah simpul. Nilai V(G) menunjukkan jumlah jalur independen yang masing-masing membutuhkan satu kasus uji. Fedianto, Aditiawan dan Al Haromainy (2024) memakai pengujian *white box* bersama pengujian *black box* untuk menguji sistem jaringan dokumentasi dan informasi.

## 2.12 Pengujian *Black Box*

Pengujian *black box* menurunkan kasus uji dari kebutuhan fungsional tanpa melihat struktur kode program (Pressman, 2010). Kasus uji pada penelitian ini diturunkan dengan dua teknik:

1. *Equivalence partitioning* membagi masukan ke dalam kelas sah dan tidak sah, misalnya kondisi boolean yang menghasilkan satu kelas sah dan satu kelas tidak sah (Pressman, 2010). Fedianto, Aditiawan dan Al Haromainy (2024) memakai teknik ini untuk menguji formulir dan menemukan masukan kosong yang tidak ditangani.
2. *Boundary value analysis* memilih nilai di tepi kelas karena kesalahan lebih sering terjadi di batas masukan (Pressman, 2010).

Kasus uji *black box* dapat dijalankan secara otomatis, seperti yang dilakukan Ayu, et al. (2024) dengan alat pengujian otomatis, sehingga status lulus atau gagal tidak bergantung pada penilaian penguji.

## 2.13 Uji Terima

Uji terima dilakukan oleh pengguna akhir, bukan oleh pengembang, untuk memvalidasi seluruh kebutuhan (Pressman, 2010). Putri, Afriansyah dan Prayesy (2026) memakai kuesioner untuk uji terima. Pada penelitian ini, uji terima memakai skenario per peran karena yang diuji adalah aksi yang boleh dan tidak boleh dilakukan setiap peran.

Penyusunan uji terima mengacu pada *Certified Tester Foundation Level Syllabus – Acceptance Testing* dari International Software Testing Qualifications Board (ISTQB). Pendekatan berbasis kebutuhan menurunkan kasus uji dari kriteria penerimaan setiap kebutuhan dan menjaga keterlacakan antara kebutuhan dan kasus uji (ISTQB, 2019). Model proses bisnis dan aturan bisnis juga digunakan untuk memilih jalur serta keputusan yang menjadi cakupan skenario uji terima (ISTQB, 2019).

## 2.14 Penilaian Kemampuan Pengendalian

Penilaian kemampuan pengendalian memerlukan hubungan antara tujuan kontrol, objek yang diperiksa, metode penilaian, dan bukti hasil. National Institute of Standards and Technology (NIST) Special Publication (SP) 800-53A Rev. 5 menjelaskan tiga metode, yaitu penelaahan (*examine*), wawancara (*interview*), dan pengujian (*test*). Penelaahan memperoleh bukti dari spesifikasi, mekanisme, atau aktivitas, sedangkan pengujian menjalankan objek pada kondisi tertentu dan membandingkan keadaan aktual dengan perilaku yang diharapkan (Joint Task Force, 2022).

Temuan penilaian dibedakan menjadi terpenuhi (*satisfied*) dan belum terpenuhi (*other than satisfied*). Kategori kedua juga dapat berarti bukti belum cukup untuk mengambil keputusan, dan alasannya dicatat dalam laporan (Joint Task Force, 2022). NIST SP 800-53 Rev. 5 menjadi dasar tujuan kontrol pada subbab 2.3 sampai 2.5, sedangkan SP 800-53A Rev. 5 menjadi dasar prosedur penilaiannya.
