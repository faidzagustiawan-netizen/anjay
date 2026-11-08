# BAB 2 LANDASAN KEPUSTAKAAN

<!--
Draf 10, 8 November 2026: penugasan staf per proyek dikeluarkan (Tabel 2.1 baris Majid dan penelitian ini, 2.1, 2.2.3, 2.2.10).
Draf 9, 8 November 2026: 2.2.7 ditambah analisis tematik (Braun dan Clarke, 2006, hlm. 79, 82, 83-84, 87)
sebagai teknik analisis data wawancara untuk RM 1 (kondisi dan faktor penyebab).
Draf 8, 8 November 2026: judul baru (modul pengelolaan aktivitas pengguna); penutup 2.1 dan pengantar 2.2 menyebut nama modul.
Draf 7, 4 November 2026: alasan pendekatan berorientasi objek (2.2.10, Pressman 7.1); V(G) sebagai batas atas dan simpul predikat dua sisi keluar atau lebih (2.2.11).
Draf 6, 4 November 2026: Kim, et al. (2020) dipindah dari pembuka Bab 1 ke 2.2.3; notasi yang tidak dipakai gambar mana pun dibuang
(intermediate event, parallel gateway, data object, data store; include, extend, generalisasi use case); admin ditegaskan sebagai peran akun.
Draf 4, 29 Oktober 2026. Struktur 2.1 Penelitian Terdahulu dan 2.2 Landasan Teori (2.2.1-2.2.12); judul subbab
menyebut nama teori. Subbab Penilaian Kemampuan Pengendalian (NIST SP 800-53A) dilebur ke 2.2.3 dan 2.2.4.
Kolom pemulihan pada Tabel 2.1 dihapus; penghapusan sementara dibahas di dalam 2.2.4. Tambah 2.2.1 profil objek
(Panduan Tabel 3.1: Bab 2 memuat konteks masalah) dan 2.2.10.2 Use Case Scenario.
30 Oktober 2026: tambah 2.2.9 Heuristic Process Redesign sebagai metode perumusan solusi (setara BPI pada proposal
Nabil); UML dan pengujian bergeser ke 2.2.10-2.2.13; black box ditegaskan satu pengujian dengan dua teknik.
Draf 3: revisi teori Bu Faiz no. 2-6, 10, 11; sitasi tanpa nomor halaman (revisi penulisan no. 10).
Halaman sumber (untuk pengecekan, tidak ditulis di naskah): Pressman (2010) 39-45 model proses, 41-42 incremental,
76 dan 83 XP dan Scrum, 450-451 V&V, 468 uji terima, 498 EP dan BVA, 762-763 evolusi;
McLeod dan Schell (2007; terjemahan 2008) 203-208 RAD; Dumas, et al. (2018) 17, 21, 165-172, 229, 297; OMG (2013) 25-26;
OMG (2017) 639-640; Joint Task Force (2020) 22, 36, 67, 132; Joint Task Force (2022) 11-12, 31; ISTQB (2019) 15-16, 20.
30 Oktober 2026: tabel notasi BPMN (OMG 2013 Tabel 7.1 hlm. 26-27), use case (OMG 2017 hlm. 681-686),
class (hlm. 144, 237, 242-244, 81), sequence (hlm. 614, 619, 625, 637), tujuan UML (hlm. 43), hukum Lehman
(Pressman pdf hlm. 791) sudah dicek ke PDF.
Dicek ke PDF 4 November 2026 (nomor = halaman PDF): (b) lima aktivitas kerangka proses, Pressman pdf 90;
(c) domain expert pdf 185, daur dan persetujuan pdf 186, arah maju dan mundur serta bagian terstruktur dan bebas
pdf 193-194 (tercetak 169-170), Dumas bab 5; (d) tiga kelompok pertanyaan bebas konteks, Pressman pdf 156-157;
(e) white box pdf 514; (j) V(G) = E - N + 2 dan V(G) = P + 1, simpul predikat "two or more edges", jalur independen,
V(G) sebagai batas atas, Pressman pdf 516-517; (f) Fedianto hlm. 2 dan 5 (basic path, flowgraph, cyclomatic complexity);
(h) AC-5 dua langkah, Joint Task Force (2020) pdf 63; terstruktur vs berorientasi objek, Pressman pdf 215 (tercetak 186).
Sudah dicek 30 Oktober 2026: (i) Dumas bab 8.2.3 hlm. 315-316 dan Lampiran A hlm. 501-507; (g) templat Cockburn (Pressman pdf 165).
MASIH PERLU DICEK: (a) definisi SDLC di McLeod dan Schell (foto halaman di arsip v1).
Catatan AC-5 (pdf 63): diskusi kontrol menganjurkan pengelola kendali akses tidak sekaligus mengelola fungsi log aktivitas;
pada penelitian ini pengawas memegang keduanya (Tabel 4.7). Siapkan sebagai keterbatasan.
Fakta 2.2.1 berasal dari kode sistem (schema.js, folder modules) dan Bab 1, bukan dari pustaka.
-->

Bab ini memuat penelitian terdahulu dan landasan teori yang dipakai pada analisis, perancangan, dan pengujian.

## 2.1 Penelitian Terdahulu

<!--
Draf 5, 30 Oktober 2026: 2.1 ditulis ulang setelah kesembilan artikel dibaca ulang dari PDF.
Ginting, et al. (2024) dikeluarkan karena berupa cetak biru jasa bangun rumah dan semula dipakai untuk masalah verifikasi
yang sudah dikeluarkan dari lingkup; diganti Wanita, et al. (2023) yang sudah disitir di 1.1.
Dasar setiap klaim (halaman untuk pengecekan): Wanita 4 aktor; Herdiansah hlm. 457 (PIECES Control), 458 (admin tambah,
ubah, hapus dengan konfirmasi); Majid hlm. 1147 (mandor hanya unit tugasnya), 1149 (riwayat laporan), 1150 (butir UAT
"laporan dapat diperbaiki sebelum verifikasi"), 1152 (keterbatasan dan saran tanpa log aktivitas); Suharso bagian
JWT dan saran pengujian keamanan; Mary bagian 3.7 Error Handling Review butir C (logging), 3.9 (5,38 menjadi 8,56);
Asrofi hlm. 91 (uji per peran, peran statis, "access control alone does not guarantee"); Wantah hlm. 304-305
(keputusan tercatat beserta penanggung jawab; saran log aktivitas); Dewi Gambar 23 (isi log aktivitas, dipantau owner).
-->

Penelitian terdahulu ditelaah untuk tiga keperluan, yaitu menunjukkan bahwa masalah pada PodoRukun Track juga muncul pada sistem sejenis, menemukan bagian yang belum dikerjakan penelitian sebelumnya, dan mengambil pola rancangan serta pengujian yang dapat dipakai. Delapan penelitian dibagi menjadi dua kelompok. Kelompok A berobjek pembangunan perumahan, sedangkan kelompok B berasal dari bidang lain yang sudah menerapkan kendali akses berbasis peran atau pencatatan aktivitas. Ringkasan dan kegunaan setiap penelitian ditunjukkan pada Tabel 2.1.

**Tabel 2.1 Perbandingan penelitian terdahulu**

| Penelitian | Objek dan jenis sistem | Kendali akses | Catatan perubahan | Kegunaan bagi penelitian ini |
|---|---|---|---|---|
| *Kelompok A: objek pembangunan perumahan* | | | | |
| Wanita, et al. (2023) | Pemantauan progres Perumahan Rachita Garden; baru | Empat peran: pimpinan, admin, staf konstruksi, mandor | - | Bukti bahwa pelaporan progres perumahan sebelumnya berjalan melalui aplikasi pesan |
| Herdiansah, et al. (2025) | Pemantauan unit rumah Perumahan Griya Harmoni Cibugel; baru | Satu peran admin proyek mengelola seluruh data | - | Bukti pola satu peran admin yang memegang hak tambah, ubah, dan hapus |
| Majid, Santoso dan Siswanto (2026) | Pemantauan pembangunan PT Rahayu Lestari Sejahtera; baru | Tiga peran; mandor hanya melihat unit tugasnya | Riwayat laporan; nilai sebelum perbaikan tidak dibahas | Pembanding terdekat; pola pembagian hak akses per peran |
| Suharso dan Rahman (2026) | Penjualan dan konstruksi Perumahan Citrayasa; baru | Autentikasi token; hak per peran tidak dirinci | - | Preseden model *incremental* per modul beserta *black box* dan UAT |
| *Kelompok B: pola pengendalian dari bidang lain* | | | | |
| Mary dan Febriyani (2025) | *Website* Sekolah XYZ; **berjalan** | RBAC dan pembatasan laju permintaan | Tindakan admin belum dicatat | Pola penilaian sebelum dan sesudah pada sistem berjalan; bukti RBAC belum mencakup penelusuran tindakan |
| Asrofi, Kasmawi dan Ristra (2026) | Sistem informasi masjid; baru | Empat peran, diuji per peran | - | Pola kasus uji akses per peran |
| Wantah, et al. (2026) | Pengadaan barang Unit Karya YPAC Jakarta; baru | Tiga peran | Hanya keputusan persetujuan; *log* aktivitas disarankan untuk penelitian lanjut | Bukti bahwa riwayat satu proses belum mencakup aktivitas lain |
| Dewi dan Asmunin (2026) | Pencatatan transaksi Agen BRILink; baru | Dua peran: *owner* dan karyawan | *Log* aktivitas berisi pengguna, waktu, jenis aktivitas, dan detail perubahan; dipantau *owner* | Pola isi catatan log aktivitas dan pembatasan pembacanya |
| **Penelitian ini** | **PodoRukun Track; berjalan** | **Akun per staf; hak per peran** | **Nilai lama dan nilai baru; penghapusan dapat dipulihkan** | |

Keterangan: tanda - berarti hal tersebut tidak dibahas dalam artikelnya.

Kelompok A memperlihatkan bahwa sistem pemantauan pembangunan perumahan umumnya dibangun untuk menggantikan pelaporan manual atau pelaporan melalui aplikasi pesan (Wanita, et al., 2023; Herdiansah, et al., 2025). Persoalan yang diselesaikan adalah tersedianya data progres secara terpusat, sedangkan siapa yang mengubah data belum menjadi perhatian. Pada sistem Herdiansah, et al. (2025), admin proyek menambah, mengubah, dan menghapus seluruh data penjadwalan dan progres. Pengamanan penghapusan pada sistem tersebut hanya berupa pesan konfirmasi. Padahal, analisis pada penelitian tersebut mencatat lemahnya kontrol terhadap data laporan. Pola satu peran admin ini sama dengan keadaan PodoRukun Track saat ini, yaitu satu peran admin memegang hak ubah dan hapus pada semua modul.

Majid, Santoso dan Siswanto (2026) merupakan pembanding terdekat. Penelitian tersebut membagi hak akses mandor, staf konstruksi, dan pimpinan, membatasi mandor pada unit rumah yang menjadi tanggung jawabnya, dan menyediakan riwayat laporan yang dapat dicari per proyek, mandor, dan status. Pembagian hak per peran tersebut menjadi pembanding pembatasan aksi per peran pada penelitian ini. Namun, laporan masih dapat diperbaiki sebelum diverifikasi, dan artikel tidak menjelaskan apakah nilai sebelum perbaikan disimpan. Riwayat yang tersedia berupa daftar laporan, bukan catatan perubahan. Bagian keterbatasan dan saran penelitian tersebut juga tidak menyinggung log aktivitas. Dari kelompok yang sama, Suharso dan Rahman (2026) dipakai sebagai preseden model *incremental* pada sistem perumahan, yaitu pembagian inkremen per modul dengan pengujian *black box* teknik *equivalence partitioning* dan UAT. Hak akses pada penelitian tersebut hanya dijelaskan sebatas autentikasi token.

Kelompok B menunjukkan bahwa kendali akses dan pencatatan aktivitas saling membutuhkan. Di antara delapan penelitian pada Tabel 2.1, Mary dan Febriyani (2025) merupakan satu-satunya penelitian yang memperkuat sistem yang sudah berjalan. Penelitian tersebut menerapkan RBAC dan pembatasan laju permintaan pada *website* sekolah yang pernah diretas, lalu menilai delapan aspek kode sebelum dan sesudah perbaikan. Hasil pemeriksaan kode pada penelitian tersebut mencatat belum adanya pencatatan (*logging*) eksplisit, dan penulisnya menyarankan pencatatan untuk menelusuri tindakan admin. Asrofi, Kasmawi dan Ristra (2026) menguji setiap peran dengan memastikan aksi yang diizinkan berhasil dan aksi di luar hak ditolak, tetapi menyatakan bahwa kendali akses saja tidak menjamin keamanan sistem secara menyeluruh.

Wantah, et al. (2026) mencatat setiap keputusan persetujuan beserta pihak yang bertanggung jawab, tetapi pencatatan terbatas pada keputusan tersebut, dan penulisnya menyarankan *log* aktivitas untuk pengembangan selanjutnya. Dewi dan Asmunin (2026) melengkapi pembagian hak *owner* dan karyawan dengan *log* aktivitas yang mencatat nama pengguna, waktu, jenis aktivitas, dan detail perubahan data. *Log* tersebut hanya dipantau *owner*. Penelitian ini memakai pola uji per peran dari Asrofi, Kasmawi dan Ristra (2026) untuk kasus uji matriks hak akses, isi *log* dari Dewi dan Asmunin (2026) untuk isi catatan log aktivitas, serta penilaian sebelum dan sesudah dari Mary dan Febriyani (2025) sebagai pola ukuran perbandingan.

Kedua kelompok tersebut menyisakan dua celah. Celah pertama terletak pada penelitian berobjek perumahan yang menerapkan kendali akses pada sistem baru tanpa membahas keadaan ketika satu akun dipakai beberapa orang maupun penelusuran perubahan data. Celah kedua terletak pada penelitian yang sudah mencatat aktivitas, tetapi menerapkannya pada sistem baru, sedangkan satu-satunya penguatan sistem berjalan pada telaah ini justru belum mencatat tindakan admin. Kedua celah tersebut berkaitan langsung dengan keadaan PodoRukun Track. Sebanyak 99% catatan log aktivitas tercatat atas nama akun admin yang dipakai bersama, nilai sebelumnya pada 236 catatan progres yang pernah diubah tidak dapat diketahui lagi, dan 74 penghapusan pembayaran berlangsung permanen tanpa pencatatan nominal yang dihapus. Akun per staf tanpa log aktivitas hanya membatasi akses tanpa merekam tindakan, sedangkan log aktivitas tanpa akun per staf hanya merekam nama akun bersama. Karena itu, penelitian ini mengerjakan keduanya pada sistem yang sudah berjalan, yaitu akun per staf dengan hak per peran, serta log aktivitas dengan nilai lama dan nilai baru beserta penghapusan yang dapat dipulihkan. Ketiganya dikembangkan sebagai satu modul pengelolaan aktivitas pengguna. Sistem tersebut sudah dipakai sehingga kedua fitur juga harus menyatu dengan data dan fitur lama tanpa mengganggu fungsi yang sedang berjalan.

## 2.2 Landasan Teori

Landasan teori memuat konteks objek penelitian, konsep pengendalian yang menjadi dasar modul pengelolaan aktivitas pengguna, yaitu RBAC dan log aktivitas, model proses pengembangan, teknik pengumpulan dan analisis data, notasi pemodelan, dan teknik pengujian.

### 2.2.1 Profil Perusahaan dan PodoRukun Track

PT PodoRukun adalah perusahaan induk dari tiga anak perusahaan yang bertindak langsung sebagai pengembang perumahan. Dalam naskah ini, ketiga anak perusahaan disamarkan menjadi Perusahaan A, B, dan C. Setiap anak perusahaan memiliki tim teknis yang mengawasi pembangunan di lapangan dan bagian layanan pelanggan (*customer service*, CS) yang melayani pembeli, sedangkan pengawas di perusahaan induk memantau ketiganya.

PodoRukun Track adalah sistem informasi yang dipakai ketiga anak perusahaan untuk menyampaikan perkembangan pembangunan dan pembayaran unit kepada pembeli. Sistem terdiri atas tiga bagian, yaitu layanan *backend* yang dibangun dengan Fastify dan PostgreSQL, panel admin berbasis *website* yang dibangun dengan React untuk staf perusahaan, serta aplikasi bergerak bagi pembeli. Modul yang tersedia antara lain proyek dan klaster, unit, progres pembangunan, dokumentasi foto, pembayaran, serah terima, notifikasi, dan catatan log aktivitas. Kode sistem mendefinisikan peran *super admin*, *admin*, *direksi*, *owner*, dan *customer*, tetapi seluruh staf operasional memakai peran *admin*. Istilah admin pada naskah ini merujuk pada peran akun tersebut, bukan pada jabatan pegawai. Penelitian ini mengembangkan lanjut layanan *backend* dan panel admin, sedangkan aplikasi pembeli berada di luar lingkup penelitian.

### 2.2.2 Pengembangan Lanjut Sistem Informasi

Perangkat lunak yang dipakai dalam lingkungan nyata harus terus diadaptasi, dan fungsinya harus terus bertambah agar pengguna tetap puas (Lehman, 1997 disitasi dalam Pressman, 2010). Perubahan perangkat lunak dapat mencakup pemindahan ke platform baru, penyesuaian terhadap perubahan teknologi, dan peningkatan untuk memenuhi kebutuhan baru pengguna (Osborne dan Chikofsky, 1990 disitasi dalam Pressman, 2010). Peningkatan semacam ini adalah pengembangan lanjut.

Lehman dan rekan-rekannya merumuskan hukum evolusi perangkat lunak dari pengamatan terhadap sistem tipe E, yaitu perangkat lunak yang diterapkan dalam konteks komputasi dunia nyata sehingga terus berevolusi (Lehman, 1997 disitasi dalam Pressman, 2010). Empat hukum berikut berkaitan langsung dengan pengembangan lanjut.

1. Hukum perubahan berkelanjutan (*continuing change*), yaitu sistem tipe E harus terus diadaptasi agar tidak makin kurang memuaskan.
2. Hukum pertumbuhan berkelanjutan (*continuing growth*), yaitu isi fungsional sistem harus terus bertambah untuk menjaga kepuasan pengguna selama masa pakainya.
3. Hukum kompleksitas yang meningkat (*increasing complexity*), yaitu kompleksitas sistem bertambah selama berevolusi kecuali ada upaya untuk menjaga atau menguranginya.
4. Hukum kualitas yang menurun (*declining quality*), yaitu kualitas sistem akan tampak menurun kecuali sistem dipelihara dengan cermat dan disesuaikan dengan perubahan lingkungan operasionalnya.

Pressman (2010) menggambarkan bahwa setelah perangkat lunak diserahkan, pengembang segera menerima laporan kesalahan, permintaan penyesuaian dengan kebutuhan lingkungan pengguna, dan permintaan peningkatan dari kelompok pengguna yang baru melihat manfaat sistem. PodoRukun Track termasuk sistem tipe E karena dipakai dalam proses bisnis perusahaan. Kebutuhan pengendalian akses dan log aktivitas pada sistem ini pun baru tampak setelah beberapa bidang menggunakannya. Karena itu, penelitian ini termasuk peningkatan fungsi pada sistem yang sedang berjalan.

Berbeda dengan membangun sistem baru, pengembangan lanjut harus menjaga fungsi yang sudah berjalan. Pengujian yang pernah dilakukan atas fungsi lama perlu dijalankan ulang untuk memastikan perubahan tidak menimbulkan efek samping (Pressman, 2010). Hukum kompleksitas yang meningkat juga menuntut agar fitur baru dirancang terintegrasi dengan struktur yang ada, bukan ditambahkan secara terpisah.

### 2.2.3 *Role-Based Access Control* (RBAC)

National Institute of Standards and Technology (NIST) Special Publication (SP) 800-53 Rev. 5 memuat katalog kontrol keamanan dan privasi bagi sistem informasi (Joint Task Force, 2020). Setiap kontrol diberi kode berupa singkatan kelompok kontrol dan nomor urut, misalnya AC (*Access Control*), AU (*Audit and Accountability*), dan IA (*Identification and Authentication*). Tiga kontrol dari katalog tersebut, yaitu identitas unik, pemisahan tugas, dan hak minimum, menjadi dasar pengendalian akses pada penelitian ini. Identitas unik ditegakkan melalui akun perorangan, sedangkan pemisahan tugas dan hak minimum ditegakkan melalui kendali akses berbasis peran yang menjadi pokok subbab ini.

Kontrol identitas unik (IA-2) mensyaratkan setiap pengguna diidentifikasi secara unik, sedangkan akun bersama hanya boleh dipakai dengan syarat tertentu karena menghilangkan akuntabilitas (Joint Task Force, 2020). Pengguna akun bersama cenderung mengorbankan keamanan demi kemudahan akses (Moh, et al., 2024). Kontrol pemisahan tugas (AC-5) membagi kewenangan atas suatu proses kepada lebih dari satu orang sehingga tidak ada satu orang pun yang dapat menyelesaikan sendiri proses yang rawan kecurangan. Konsep ini berasal dari sistem akuntansi, tempat pemisahan tugas (*segregation of duties*) mencegah kecurangan dengan mempersempit peluang kolusi, dan masalah pada pemisahan tugas sering menjadi salah satu penyebab lemahnya pengendalian internal (Kim, et al., 2020). Pemisahan ini dilakukan dengan dua langkah, yaitu mengidentifikasi tugas yang harus dipisahkan, lalu menetapkan otorisasi akses yang menegakkan pemisahan tersebut. Kontrol hak minimum (AC-6) membatasi pengguna hanya pada akses yang diperlukan untuk tugasnya (Joint Task Force, 2020).

Kendali akses berbasis peran (*role-based access control*, RBAC) menegakkan pemisahan tugas dan hak minimum dengan mengelompokkan pengguna ke dalam peran, lalu memberi setiap peran daftar izin per modul. Pengguna dalam bagian yang sama dapat memiliki izin berbeda, misalnya satu pengguna boleh membuat pesanan pembelian tetapi tidak boleh mengubahnya, sedangkan pengguna lain boleh melakukan keduanya (Yuricha dan Phan, 2023). Pada sistem informasi, pembagian izin ini dituangkan dalam matriks hak akses yang membatasi aksi setiap peran sesuai bidang tugasnya.

Survei yang merujuk daftar Top 10 tahun 2021 dari Open Web Application Security Project (OWASP) melaporkan bahwa kendali akses yang rusak (*broken access control*) menempati urutan pertama (Anas, Elgamal dan Youssef, 2024). OWASP Foundation (2021) dalam *Application Security Verification Standard* (ASVS) mensyaratkan kendali akses ditegakkan di sisi peladen (*server*), mengikuti hak minimum, dan tetap aman ketika terjadi galat. Standar yang sama mensyaratkan setiap operasi buat, baca, ubah, dan hapus terlindung dari akses ke data milik pihak lain (persyaratan 4.1.1, 4.1.3, 4.1.5, dan 4.2.1). Persyaratan ini menjadi sumber kasus uji matriks hak akses dan pembatasan data per perusahaan.

### 2.2.4 Log Aktivitas

Log aktivitas adalah catatan kronologis mengenai pelaku, tindakan, waktu, dan hasil setiap kejadian. Kontrol isi catatan kejadian (AU-3) mensyaratkan setiap catatan memuat jenis kejadian, waktu, tempat, sumber, hasil, dan identitas pihak yang terlibat (Joint Task Force, 2020). OWASP Foundation (2021) menambahkan bahwa kegagalan kendali akses juga harus dicatat, setiap catatan harus cukup untuk menelusuri urutan kejadian, dan catatan harus terlindung dari akses serta perubahan yang tidak sah (persyaratan 7.1.3, 7.1.4, dan 7.3.3). Catatan log aktivitas yang disimpan dengan cara biasa rentan dimanipulasi sehingga integritasnya hilang (Regueiro, et al., 2021). Karena itu, catatan log aktivitas perlu dilindungi agar tidak dapat diubah atau dihapus melalui aplikasi. Selain itu, pencatatan nilai lama dan nilai baru pada setiap perubahan memungkinkan data yang keliru ditelusuri dan dikembalikan.

Nilai lama yang tersimpan pada log aktivitas juga menjadi dasar pemulihan data yang terhapus. Penghapusan sementara (*soft delete*) menandai data sebagai terhapus tanpa membuangnya dari basis data sehingga data yang terhapus karena kesalahan dapat dipulihkan selama masa simpan. Undang-Undang Nomor 27 Tahun 2022 mewajibkan pengendali data pribadi merekam seluruh kegiatan pemrosesan data pribadi (Pasal 31). Pasal 43 dan 44 mengatur penghapusan dan pemusnahan data pribadi dalam kondisi yang ditentukan, salah satunya adalah berakhirnya masa retensi disertai keterangan dimusnahkan berdasarkan jadwal retensi arsip (Pasal 44 ayat (1) huruf a). Karena itu, masa simpan data terhapus perlu ditetapkan dengan memperhatikan Pasal 43 dan 44 tersebut.

Pemenuhan kontrol pada subbab 2.2.3 dan 2.2.4 dapat dinilai dengan prosedur pada NIST SP 800-53A Rev. 5. Prosedur ini memakai tiga metode, yaitu penelaahan (*examine*), wawancara (*interview*), dan pengujian (*test*). Penelaahan memperoleh bukti dari spesifikasi, mekanisme, atau aktivitas, sedangkan pengujian menjalankan objek pada kondisi tertentu dan membandingkan keadaan aktual dengan perilaku yang diharapkan. Temuan penilaian dibedakan menjadi terpenuhi (*satisfied*) dan belum terpenuhi (*other than satisfied*), dan kategori kedua juga dipakai bila bukti belum cukup untuk mengambil keputusan (Joint Task Force, 2022).

### 2.2.5 *Software Development Life Cycle* (SDLC)

Siklus hidup pengembangan sistem (*system development life cycle*, SDLC) adalah metodologi yang dipakai untuk mengembangkan, memelihara, dan mengganti sistem informasi (McLeod dan Schell, 2007). Pressman (2010) menyusun kerangka proses umum perangkat lunak dari lima aktivitas, yaitu komunikasi, perencanaan, pemodelan, konstruksi, dan penyerahan (*deployment*). Setiap model proses mengatur urutan dan pengulangan kelima aktivitas tersebut secara berbeda. Model yang dipakai perlu dipilih sesuai keadaan proyek. Hal ini sejalan dengan survei terhadap 69 praktisi di Eropa yang menemukan bahwa hampir semua perusahaan memakai perpaduan beberapa pendekatan pengembangan sesuai proyek masing-masing (Kuhrmann, et al., 2019).

Pemilihan model untuk penelitian ini dilakukan dengan membandingkan prasyarat setiap model menurut sumbernya dengan keadaan kasus. Keadaan kasus yang menentukan adalah sebagai berikut:

- kebutuhan sebagian besar sudah jelas dari temuan basis data dan wawancara, tetapi masih dapat berubah setelah tinjauan pengawas atau masukan pembimbing;
- pengguna hanya dapat ditemui tiga kali, yaitu pada awal, setelah inkremen pertama, dan pada akhir pengembangan, ditambah satu wawancara lanjutan atas rancangan usulan;
- pengembangan dikerjakan satu orang dengan tenggat yang tetap;
- setiap tambahan harus terintegrasi dengan sistem yang sedang berjalan;
- fitur memiliki urutan ketergantungan, misalnya log aktivitas membutuhkan identitas perorangan dari akun per staf;
- Panduan Skripsi Filkom mensyaratkan proses sesuai model SDLC dengan jumlah iterasi yang disesuaikan dengan kasus;
- analisis kebutuhan seluruh fitur harus selesai lebih dahulu.

Prasyarat keenam model yang dibandingkan beserta kesesuaiannya dengan keadaan kasus ditunjukkan pada Tabel 2.2.

**Tabel 2.2 Perbandingan model proses perangkat lunak**

| Model | Prasyarat menurut sumber | Keadaan kasus | Putusan |
|---|---|---|---|
| *Waterfall* | Kebutuhan terdefinisi baik dan cukup stabil; pekerjaan berjalan linear sampai selesai (Pressman, 2010) | Alur linear kurang sesuai dengan rencana penyerahan, integrasi, dan pengujian per inkremen pada sistem yang berjalan, serta evaluasi produk inti sebelum fitur berikutnya dibangun. Iterasi dapat diakomodasi secara tidak langsung sehingga syarat Panduan tentang jumlah iterasi bukan dasar untuk meniadakan model ini | Kurang sesuai |
| *Prototyping* | Pelanggan hanya menetapkan tujuan umum tanpa kebutuhan rinci, atau pengembang belum yakin pada bentuk interaksi (Pressman, 2010) | Kebutuhan sudah relatif jelas; pengguna tidak dapat terlibat berulang | Kurang sesuai |
| RAD | Empat unsur, yaitu dukungan manajemen, tim khusus (tim SWAT, *skilled with advanced tools*), metodologi, dan perangkat; paling sesuai untuk sistem besar (McLeod dan Schell, 2007) | Satu pengembang tanpa tim khusus; pengguna terbatas | Kurang sesuai |
| *Spiral* | Analisis risiko yang menggerakkan setiap putaran, untuk banyak pemangku kepentingan (Boehm, 2001 disitasi dalam Pressman, 2010) | Skala dan risiko tidak menuntut analisis risiko formal per putaran | Kurang sesuai |
| *Scrum*/*Extreme Programming* (XP) | *Product backlog*, *sprint* dalam kotak waktu, pertemuan harian, dan pemrograman berpasangan (Pressman, 2010) | Tanpa tim dan pemilik produk | Kurang sesuai |
| ***Incremental*** | Kebutuhan awal cukup jelas, tetapi lingkup tidak memungkinkan proses linear murni; tiap inkremen dipakai atau dievaluasi rinci, lalu menjadi dasar inkremen berikutnya; sangat berguna ketika tenaga tidak cukup untuk menyelesaikan seluruh implementasi sebelum tenggat (Pressman, 2010) | Sesuai dengan satu pengembang bertenggat tetap, integrasi dan pengujian per inkremen, urutan inkremen yang mengikuti ketergantungan fitur, analisis kebutuhan di awal dengan perubahan yang diserap antarinkremen, serta jumlah inkremen yang disesuaikan dengan kasus | **Dipilih** |

Tabel 2.2 menunjukkan bahwa *waterfall* adalah pembanding terdekat karena kebutuhan sebagian besar sudah jelas dan divalidasi di awal. Alasan utama memilih *incremental* adalah pengembangan yang dikerjakan satu orang dengan tenggat tetap, keadaan yang menurut Pressman (2010) membuat model ini sangat berguna. Setiap inkremen diselesaikan, diintegrasikan, dan diuji sebelum inkremen berikutnya dimulai sehingga bila waktu habis, inkremen yang sudah selesai tetap utuh dan teruji. Alasan kedua adalah evaluasi produk inti. Inkremen pertama, yaitu akun per staf dan peran, menjadi dasar inkremen berikutnya sehingga evaluasinya oleh pengguna masih dapat mengubah rencana inkremen sesudahnya (Pressman, 2010). Model *incremental* juga sudah dipakai pada penelitian pemantauan penjualan dan konstruksi perumahan oleh Suharso dan Rahman (2026), sedangkan Aprilisa dan Aulia (2024) memakai model *prototyping* karena kebutuhan pengguna perlu dipahami melalui evaluasi prototipe berulang, keadaan yang berbeda dari kasus ini karena kebutuhan sudah relatif jelas (Tabel 2.2).

### 2.2.6 Model *Incremental*

Model *incremental* dipakai ketika kebutuhan awal cukup jelas, tetapi lingkup pekerjaan tidak memungkinkan proses yang sepenuhnya linear. Model ini memadukan alur proses linear dan paralel, yaitu rangkaian linear dijalankan secara bertingkat seiring berjalannya waktu, dan setiap rangkaian menghasilkan inkremen perangkat lunak yang dapat diserahkan (Pressman, 2010). Susunan inkremen beserta aktivitasnya ditunjukkan pada Gambar 2.1.

**Gambar 2.1 Model *incremental***

![Model incremental asli Pressman](Gambar/Gambar 2.1 Model incremental.png)

Sumber: Pressman (2010)

Pada Gambar 2.1, setiap inkremen digambarkan sebagai satu rangkaian komunikasi, perencanaan, pemodelan, konstruksi, dan penyerahan yang dimulai setelah inkremen sebelumnya berjalan. Fungsionalitas perangkat lunak yang diserahkan bertambah dari satu inkremen ke inkremen berikutnya sampai seluruh kebutuhan terpenuhi.

Inkremen pertama biasanya berupa produk inti, yaitu inkremen yang memenuhi kebutuhan dasar, sedangkan fitur pelengkap belum diserahkan. Produk inti dipakai pelanggan atau dievaluasi secara rinci, dan hasil pemakaian atau evaluasi tersebut menjadi dasar rencana inkremen berikutnya, termasuk perubahan pada produk inti dan tambahan fitur. Proses ini diulang setelah setiap inkremen diserahkan sampai produk lengkap dihasilkan (Pressman, 2010). Dengan sifat tersebut, model *incremental* memberi dua keuntungan bagi pengembangan lanjut, yaitu setiap inkremen yang selesai sudah terintegrasi dan teruji pada sistem yang berjalan, serta masukan pengguna atas produk inti masih dapat mengubah rencana inkremen berikutnya.

### 2.2.7 *Interview-Based Discovery* dan Analisis Tematik

Penemuan proses (*process discovery*) menghimpun keterangan mengenai cara suatu proses bisnis dijalankan, lalu menuangkannya ke dalam model proses (Dumas, et al., 2018). Pengetahuan proses umumnya dimiliki pakar domain (*domain expert*), yaitu pihak yang menjalankan proses sehari-hari, sedangkan teknik pemodelan dikuasai analis proses (*process analyst*). Dumas, et al. (2018) membedakan tiga kelas metode penemuan, yaitu metode berbasis bukti (*evidence-based discovery*) yang menelaah dokumen, mengamati proses, atau menggali catatan sistem; metode berbasis wawancara (*interview-based discovery*); dan metode berbasis lokakarya (*workshop-based discovery*). Metode berbasis bukti lebih objektif, sedangkan wawancara memberi keterangan yang lebih kaya dan umpan balik yang segera sehingga beberapa metode dianjurkan untuk dipadukan.

Wawancara penemuan proses berlangsung sebagai daur (Dumas, et al., 2018). Analis mewawancarai pakar domain, menyusun model proses dari hasil wawancara, lalu mengonfirmasi model tersebut kepada narasumber sampai model dinyatakan sesuai. Penelusuran dapat ditempuh dengan arah maju, yaitu dari pemicu proses sampai keluarannya, atau arah mundur, yaitu dari keluaran kembali ke pemicunya. Wawancara dianjurkan memadukan bagian terstruktur berupa daftar pertanyaan dan bagian bebas yang memberi narasumber kesempatan menyampaikan hal lain. Bagian bebas diperlukan karena narasumber cenderung menceritakan proses pada keadaan normal sehingga keadaan pengecualian perlu ditanyakan secara khusus.

Untuk menggali kebutuhan, Gause dan Weinberg menyusun pertanyaan bebas konteks (*context-free questions*) dalam tiga kelompok (Gause dan Weinberg, 1989 disitasi dalam Pressman, 2010). Kelompok pertama menanyakan pemangku kepentingan dan manfaat yang diharapkan. Kelompok kedua menanyakan pemahaman atas persoalan dan bentuk keluaran yang dianggap baik. Kelompok ketiga menanyakan efektivitas komunikasi itu sendiri, misalnya kesesuaian narasumber dan kelengkapan pertanyaan.

Keterangan yang diperoleh dari wawancara berupa data kualitatif sehingga perlu dianalisis secara sistematis sebelum dijadikan temuan. Analisis tematik (*thematic analysis*) adalah metode untuk mengenali, menganalisis, dan melaporkan pola makna di dalam data yang disebut tema (Braun dan Clarke, 2006). Tema menangkap hal penting dari data yang berkaitan dengan pertanyaan penelitian. Pengodean dapat dilakukan secara induktif, yaitu kode muncul dari data itu sendiri, atau secara teoretis, yaitu kode diarahkan oleh pertanyaan penelitian dan konsep yang sudah ada.

Braun dan Clarke (2006) menguraikan enam fase analisis tematik. Peneliti terlebih dahulu mengenali data dengan membacanya berulang kali. Peneliti lalu menyusun kode awal pada potongan data yang relevan dan mengelompokkan kode yang serupa menjadi calon tema. Calon tema ditinjau kembali terhadap data untuk memastikan kecocokannya, kemudian setiap tema didefinisikan dan diberi nama. Fase terakhir adalah menyusun laporan yang disertai kutipan data sebagai bukti setiap tema.

### 2.2.8 *Business Process Model and Notation* (BPMN)

Pengembangan lanjut yang menyentuh proses bisnis dimulai dari pemahaman proses yang sedang berjalan. Penemuan proses menghasilkan model proses saat ini atau *as-is* (Dumas, et al., 2018). Masalah yang ditemukan pada model tersebut dicatat dalam *issue register*, yaitu tabel yang memuat nama, uraian, dan dampak setiap masalah. Rancangan ulang proses kemudian menghasilkan model proses usulan atau *to-be* secara sistematis (Dumas, et al., 2018) dengan metode pada subbab 2.2.9. Sulaiman, et al. (2025) menerapkan pola ini dengan membandingkan model *as-is* dan *to-be* untuk menunjukkan perbaikan alur kerja.

Model proses digambar dengan *Business Process Model and Notation* (BPMN). BPMN mengelompokkan unsur pemodelannya ke dalam lima kategori, yaitu objek alir, data, objek penghubung, *swimlane*, dan artefak (Object Management Group, 2013). Objek alir terdiri atas *event*, *activity*, dan *gateway* yang menyatakan perilaku proses. Objek penghubung menghubungkan objek alir satu sama lain atau dengan informasi, sedangkan *swimlane*, yang berupa *pool* dan *lane*, mengelompokkan aktivitas menurut pelakunya. Notasi dasar yang dipakai pada penelitian ini ditunjukkan pada Tabel 2.3.

**Tabel 2.3 Notasi dasar BPMN**

| Simbol | Nama | Keterangan |
|---|---|---|
| ![](Gambar/Notasi/bpmn_start.png) | *Start event* | Menandai awal proses. *Event* adalah sesuatu yang terjadi selama proses berlangsung dan digambarkan sebagai lingkaran |
| ![](Gambar/Notasi/bpmn_end.png) | *End event* | Menandai akhir proses dan digambarkan dengan garis lingkaran tebal |
| ![](Gambar/Notasi/bpmn_task.png) | *Task* | Aktivitas atomik, yaitu pekerjaan yang dilakukan dalam proses dan tidak dipecah lagi |
| ![](Gambar/Notasi/bpmn_xor.png) | *Exclusive gateway* | Mengendalikan percabangan alur sehingga hanya satu jalur keluar yang dipilih sesuai kondisinya |
| ![](Gambar/Notasi/bpmn_sequence.png) | *Sequence flow* | Menunjukkan urutan pelaksanaan aktivitas dalam proses |
| ![](Gambar/Notasi/bpmn_message.png) | *Message flow* | Menunjukkan aliran pesan antara dua peserta yang digambarkan sebagai dua *pool* berbeda |
| ![](Gambar/Notasi/bpmn_association.png) | *Association* | Menghubungkan informasi atau artefak, misalnya anotasi teks, dengan unsur BPMN |
| ![](Gambar/Notasi/bpmn_pool.png) | *Pool* | Representasi grafis seorang peserta dalam kolaborasi dan wadah aktivitas peserta tersebut |
| ![](Gambar/Notasi/bpmn_lane.png) | *Lane* | Subbagian di dalam *pool* untuk mengelompokkan aktivitas menurut pelaku atau bidang |

Sumber: Object Management Group (2013)

Tabel 2.3 menunjukkan bahwa setiap unsur BPMN memiliki bentuk yang berbeda sehingga peran unsur dapat dikenali dari simbolnya. Pada penelitian ini, pembagian *lane* per bidang memperlihatkan pembagian tugas setiap pelaku sehingga masalah pemisahan tugas, yaitu akun admin yang dipakai bersama oleh tim teknis dan CS, dapat ditunjukkan pada model *as-is*. *Exclusive gateway* dipakai untuk keputusan seperti diterima atau ditolaknya suatu aksi, sedangkan anotasi teks yang dihubungkan dengan *association* menandai letak masalah M1 dan M2 pada model.

### 2.2.9 *Heuristic Process Redesign*

*Heuristic Process Redesign* adalah metode rancangan ulang proses yang menelaah secara sistematis sekumpulan prinsip rancangan ulang sehingga bersifat analitis, bukan kreatif (Dumas, et al., 2018). Metode ini terdiri atas tiga tahap berikut.

1. *Initiate*, yaitu memahami keadaan proses yang berjalan melalui model dan analisis proses, lalu menetapkan tujuan kinerja rancangan ulang. Tujuan kinerja dinyatakan pada empat dimensi *Devil's Quadrangle*, yaitu waktu, biaya, kualitas, dan fleksibilitas.
2. *Design*, yaitu memilih heuristik rancangan ulang yang dikenal memperbaiki dimensi kinerja yang dituju, lalu menyusun skenario yang menjelaskan heuristik yang diterapkan dan cara penerapannya.
3. *Evaluate*, yaitu menilai skenario rancangan ulang secara kualitatif, misalnya oleh panel pakar, atau secara kuantitatif dengan simulasi.

Heuristik rancangan ulang adalah aturan praktis untuk menurunkan proses baru dari proses yang sudah ada. Dumas, et al. (2018) memuat 29 heuristik yang disusun dari proyek rancangan ulang yang berhasil, beserta dimensi kinerja yang umumnya diperbaiki oleh setiap heuristik. Dua heuristik berikut menargetkan dimensi kualitas dan sesuai dengan masalah pada penelitian ini.

1. *Split responsibilities*, yaitu menghindari tanggung jawab atas suatu tugas yang dipegang bersama oleh orang dari bidang yang berbeda. Tanggung jawab bersama lebih mudah menjadi sumber kelalaian dan konflik sehingga pengurangan tumpang tindih tanggung jawab memperbaiki kualitas pelaksanaan aktivitas (Dumas, et al., 2018).
2. *Control addition*, yaitu menambahkan pemeriksaan pada proses untuk meningkatkan kualitas, misalnya memeriksa kelengkapan dan kebenaran masukan serta memeriksa keluaran sebelum diterima pelanggan (Dumas, et al., 2018).

Heuristik hanya menentukan arah perubahan proses, sedangkan bentuk kendali yang dipasang diambil dari kontrol pada subbab 2.2.3 dan 2.2.4. Dumas, et al. (2018) juga mencatat bahwa aktivitas pemeriksaan dapat dipandang sebagai aktivitas tanpa nilai tambah bila tujuan kinerjanya adalah biaya. Karena itu, penambahan kendali hanya tepat bila tujuan kinerja yang ditetapkan adalah kualitas, dengan konsekuensi bahwa waktu atau biaya proses dapat bertambah.

### 2.2.10 *Unified Modeling Language* (UML)

*Unified Modeling Language* (UML) adalah bahasa pemodelan standar dari Object Management Group yang bertujuan menyediakan alat bagi arsitek sistem, perekayasa perangkat lunak, dan pengembang untuk analisis, perancangan, dan implementasi sistem berbasis perangkat lunak, serta untuk pemodelan proses bisnis (Object Management Group, 2017). Diagram UML dibedakan menjadi diagram struktur, yang menggambarkan bagian statis sistem, dan diagram perilaku, yang menggambarkan perilaku dinamis sistem.

Panduan bidang Pengembangan Lanjut meminta pemilihan pendekatan berorientasi objek atau terstruktur. Pendekatan terstruktur memodelkan data dan proses yang mengubah data sebagai dua hal terpisah serta menitikberatkan aliran data antarproses, sedangkan pendekatan berorientasi objek memodelkan kelas beserta kerja sama antarkelas (Pressman, 2010). Penelitian ini memakai pendekatan berorientasi objek karena kedua fitur berpusat pada objek dan hubungannya, yaitu pengguna, peran, izin, dan catatan log aktivitas, yang harus dihubungkan dengan objek yang sudah ada, seperti progres dan pembayaran. Pertanyaan yang dijawab rancangan juga bukan cara data mengalir, melainkan siapa yang boleh menjalankan aksi atas suatu objek dan bagaimana aksi tersebut tercatat. Pendekatan ini dituangkan dengan UML melalui empat model berikut. *Use case diagram* dan *use case scenario* dipakai pada analisis kebutuhan, sedangkan *class diagram* dan *sequence diagram* dipakai pada perancangan.

#### 2.2.10.1 *Use Case Diagram*

*Use case diagram* menyatakan perilaku sistem dari sudut pandang penggunanya. Setiap *use case* merupakan spesifikasi perilaku, yaitu satu unit fungsi bermanfaat yang disediakan subjek kepada penggunanya. Subjek adalah sistem yang sedang dibahas, sedangkan pengguna dan sistem lain yang berinteraksi dengan subjek digambarkan sebagai aktor. Aktor memodelkan peran yang dimainkan oleh suatu entitas, baik pengguna manusia, perangkat keras, maupun sistem lain (Object Management Group, 2017). Simbol pada *use case diagram* ditunjukkan pada Tabel 2.4.

**Tabel 2.4 Simbol pada *use case diagram***

| Simbol | Nama | Keterangan |
|---|---|---|
| ![](Gambar/Notasi/uc_actor.png) | Aktor | Peran yang dimainkan pengguna atau sistem lain ketika berinteraksi dengan subjek |
| ![](Gambar/Notasi/uc_usecase.png) | *Use case* | Satu unit fungsi bermanfaat yang disediakan sistem kepada aktor, digambarkan sebagai elips |
| ![](Gambar/Notasi/uc_association.png) | Asosiasi | Hubungan antara aktor dan *use case* yang menunjukkan aktor terlibat dalam *use case* tersebut |
| ![](Gambar/Notasi/uc_boundary.png) | Batas sistem | Persegi panjang yang menandai subjek; *use case* di dalamnya berlaku bagi subjek tersebut |

Sumber: Object Management Group (2017)

Dari Tabel 2.4 terlihat bahwa *use case diagram* hanya memakai sedikit simbol sehingga mudah dibaca oleh pengguna nonteknis. Pada penelitian ini, aktor adalah peran pada matriks hak akses, seperti tim teknis, CS, dan pengawas, sehingga *use case diagram* sekaligus memperlihatkan fungsi yang boleh dijalankan setiap peran.

#### 2.2.10.2 *Use Case Scenario*

*Use case diagram* belum menjelaskan langkah interaksi di dalam setiap *use case*. Karena itu, setiap *use case* diuraikan dalam bentuk naratif berupa urutan langkah interaksi antara aktor dan sistem, yang disebut *use case scenario* (Pressman, 2010). Cockburn menyarankan templat uraian rinci yang memuat tujuan, aktor, prasyarat, pemicu, skenario, dan pengecualian (Cockburn, 2001 disitasi dalam Pressman, 2010). Unsur templat yang dipakai pada penelitian ini ditunjukkan pada Tabel 2.5.

**Tabel 2.5 Unsur *use case scenario***

| Unsur | Keterangan |
|---|---|
| Nama *use case* | Nama fungsi yang diuraikan, sama dengan nama pada *use case diagram* |
| Aktor utama | Peran yang berinteraksi langsung dengan sistem untuk mencapai tujuan *use case* |
| Tujuan | Hasil yang ingin dicapai aktor melalui *use case* |
| Prasyarat | Keadaan yang harus terpenuhi sebelum *use case* dapat dijalankan |
| Pemicu | Kejadian yang membuat aktor memulai *use case* |
| Skenario utama | Urutan langkah interaksi aktor dan sistem pada keadaan normal |
| Pengecualian | Langkah alternatif ketika terjadi keadaan di luar skenario utama, misalnya aksi ditolak karena di luar hak |

Sumber: Pressman (2010)

Tabel 2.5 menunjukkan bahwa pengecualian menjadi bagian tetap dari setiap *use case scenario*. Bagian tersebut penting bagi penelitian ini karena aksi yang harus ditolak sistem, seperti penghapusan pembayaran oleh tim teknis, dicatat sebagai pengecualian dan kemudian menjadi sumber kasus uji.

#### 2.2.10.3 *Class Diagram*

*Class diagram* termasuk diagram struktur yang menggambarkan kelas beserta atribut, operasi, dan hubungan antarkelas (Pressman, 2010). Kelas digambarkan sebagai persegi panjang dengan bagian nama, atribut, dan operasi (Object Management Group, 2017). Hubungan antarkelas dapat berupa asosiasi yang dilengkapi multiplisitas, agregasi dan komposisi untuk hubungan keseluruhan dan bagian, generalisasi untuk pewarisan, serta dependensi. Simbol pada *class diagram* ditunjukkan pada Tabel 2.6.

**Tabel 2.6 Simbol pada *class diagram***

| Simbol | Nama | Keterangan |
|---|---|---|
| ![](Gambar/Notasi/cl_class.png) | Kelas | Persegi panjang dengan bagian nama, atribut, dan operasi; tanda - berarti privat dan + berarti publik |
| ![](Gambar/Notasi/cl_association.png) | Asosiasi dan multiplisitas | Hubungan struktural antarkelas; angka di ujung garis menyatakan jumlah objek yang terhubung, misalnya 1 dan 0..* |
| ![](Gambar/Notasi/cl_aggregation.png) | Agregasi | Hubungan keseluruhan dan bagian dengan belah ketupat kosong di sisi keseluruhan; bagian dapat berdiri sendiri |
| ![](Gambar/Notasi/cl_composition.png) | Komposisi | Hubungan keseluruhan dan bagian dengan belah ketupat penuh; bagian ikut terhapus bila keseluruhannya dihapus |
| ![](Gambar/Notasi/cl_generalization.png) | Generalisasi | Garis dengan segitiga kosong yang menunjuk ke kelas umum; kelas khusus mewarisi sifat kelas umum |
| ![](Gambar/Notasi/cl_dependency.png) | Dependensi | Panah putus-putus dari elemen yang bergantung ke elemen yang menjadi sandarannya |

Sumber: Object Management Group (2017)

Perbedaan jenis hubungan antarkelas pada Tabel 2.6 dinyatakan melalui bentuk ujung garis. Pada penelitian ini, *class diagram* dipakai untuk menggambarkan kelas baru, seperti peran, izin, dan catatan log aktivitas, beserta hubungannya dengan kelas yang sudah ada, misalnya hubungan satu pengguna dengan banyak catatan log aktivitas.

#### 2.2.10.4 *Sequence Diagram*

*Sequence diagram* termasuk diagram perilaku yang menggambarkan interaksi dengan menitikberatkan pada urutan pesan yang dipertukarkan antarpeserta (Object Management Group, 2017). Setiap peserta digambarkan sebagai *lifeline*, yaitu persegi panjang sebagai kepala yang diikuti garis vertikal putus-putus yang menyatakan masa hidup peserta. Pesan sinkron digambarkan dengan panah berkepala penuh, sedangkan pesan balasan digambarkan dengan garis putus-putus. Pilihan perilaku digambarkan dengan *combined fragment* bertanda alt, yang hanya menjalankan satu operan yang kondisinya bernilai benar (Object Management Group, 2017). Simbol pada *sequence diagram* ditunjukkan pada Tabel 2.7.

**Tabel 2.7 Simbol pada *sequence diagram***

| Simbol | Nama | Keterangan |
|---|---|---|
| ![](Gambar/Notasi/sq_actor.png) | Aktor | Pengguna yang memulai interaksi beserta garis hidupnya |
| ![](Gambar/Notasi/sq_lifeline.png) | *Lifeline* | Peserta interaksi, misalnya objek atau komponen sistem, beserta garis masa hidupnya |
| ![](Gambar/Notasi/sq_activation.png) | Aktivasi | Persegi panjang sempit pada *lifeline* yang menandai rentang waktu peserta menjalankan suatu perilaku |
| ![](Gambar/Notasi/sq_sync.png) | Pesan sinkron | Panah berkepala penuh; pengirim menunggu sampai penerima selesai memproses pesan |
| ![](Gambar/Notasi/sq_reply.png) | Pesan balasan | Garis putus-putus yang membawa hasil kembali kepada pengirim pesan |
| ![](Gambar/Notasi/sq_alt.png) | *Combined fragment* alt | Pilihan perilaku; hanya operan dengan kondisi bernilai benar yang dijalankan |

Sumber: Object Management Group (2017)

Tabel 2.7 menunjukkan bahwa *sequence diagram* menggambarkan urutan pesan dari atas ke bawah sesuai waktu. Pada penelitian ini, diagram ini dipakai untuk menunjukkan titik pemeriksaan hak akses dan titik pembentukan catatan log aktivitas pada alur utama. *Combined fragment* alt dipakai untuk menggambarkan cabang aksi yang diizinkan dan aksi yang ditolak.

### 2.2.11 *White Box Testing*

Pressman (2010) membagi kegiatan pengujian menjadi verifikasi dan validasi. Verifikasi memastikan perangkat lunak menjalankan fungsinya dengan benar, sedangkan validasi memastikan perangkat lunak dapat ditelusuri ke kebutuhan pelanggan. Penelitian ini memakai pengujian *white box* dan pengujian *black box* untuk verifikasi, serta uji terima untuk validasi.

Pengujian *white box* menurunkan kasus uji dari struktur kendali kode program (Pressman, 2010). Kasus uji disusun agar setiap jalur independen dalam suatu modul dijalankan sedikitnya satu kali, setiap keputusan logis diuji pada sisi benar dan salah, dan setiap perulangan diuji pada batasnya. Teknik yang umum dipakai adalah pengujian jalur dasar (*basis path testing*). Pada teknik ini, kode digambarkan sebagai graf alir yang terdiri atas simpul dan sisi, lalu kompleksitas siklomatisnya dihitung dengan Persamaan 2.1 atau Persamaan 2.2 (Pressman, 2010). Fedianto, Aditiawan dan Al Haromainy (2024) memakai pengujian *white box* bersama pengujian *black box* untuk menguji sistem jaringan dokumentasi dan informasi.

$$V(G) = E - N + 2$$

$$V(G) = P + 1$$

Keterangan:

$V(G)$ = kompleksitas siklomatis graf alir $G$

$E$ = jumlah sisi (*edge*), yaitu garis alir yang menghubungkan dua simpul

$N$ = jumlah simpul (*node*), yaitu satu atau beberapa pernyataan program yang dijalankan berurutan

$P$ = jumlah simpul predikat, yaitu simpul yang memuat kondisi dan memiliki dua sisi keluar atau lebih

Nilai $V(G)$ menunjukkan batas atas jumlah jalur independen pada himpunan jalur dasar. Jalur independen adalah jalur yang melewati sedikitnya satu sisi yang belum dilewati jalur lain. Setiap jalur independen membutuhkan satu kasus uji, dan kedua persamaan menghasilkan nilai yang sama sehingga salah satunya dapat dipakai untuk memeriksa hasil yang lain (Pressman, 2010).

### 2.2.12 *Black Box Testing*

Pengujian *black box* menurunkan kasus uji dari kebutuhan fungsional tanpa melihat struktur kode program (Pressman, 2010). Pada penelitian ini, pengujian *black box* dilakukan sebagai satu pengujian atas seluruh kebutuhan fungsional, sedangkan kasus ujinya disusun dengan dua teknik yang saling melengkapi:

1. *Equivalence partitioning* membagi masukan ke dalam kelas sah dan tidak sah, misalnya kondisi boolean yang menghasilkan satu kelas sah dan satu kelas tidak sah (Pressman, 2010). Fedianto, Aditiawan dan Al Haromainy (2024) memakai teknik ini untuk menguji formulir dan menemukan masukan kosong yang tidak ditangani.
2. *Boundary value analysis* memilih nilai di tepi kelas karena kesalahan lebih sering terjadi di batas masukan (Pressman, 2010).

Kasus uji *black box* dapat dijalankan secara otomatis sehingga status lulus atau gagal tidak bergantung pada penilaian penguji. Ayu, et al. (2024) menerapkan cara ini dengan alat pengujian otomatis. Penelitian ini menempuh cara yang sama dengan menjalankan seluruh kasus uji melalui pelari uji (subbab 3.8.3).

### 2.2.13 *User Acceptance Testing* (UAT)

Uji terima pengguna (*user acceptance testing*, UAT) dilakukan oleh pengguna akhir, bukan oleh pengembang, untuk memvalidasi seluruh kebutuhan (Pressman, 2010). Uji terima dapat dilaksanakan dengan dua cara, yaitu kuesioner yang mengukur penilaian pengguna atau skenario yang dijalankan pengguna dan dinilai lulus atau gagal terhadap hasil yang diharapkan. Cara pertama dipakai antara lain oleh Putri, Afriansyah dan Prayesy (2026). Penelitian ini memakai skenario per peran karena yang diuji adalah perilaku sistem yang dapat diamati, yaitu aksi yang harus berhasil dan aksi yang harus ditolak pada setiap peran. Penolakan aksi di luar hak tidak dapat dibuktikan melalui tingkat persetujuan pengguna, sedangkan skenario menunjukkan secara langsung apakah sistem menolaknya.

Penyusunan uji terima mengacu pada *Certified Tester Foundation Level Syllabus – Acceptance Testing* dari International Software Testing Qualifications Board (ISTQB). Pendekatan berbasis kebutuhan menurunkan kasus uji dari kriteria penerimaan setiap kebutuhan dan menjaga keterlacakan antara kebutuhan dan kasus uji (ISTQB, 2019). Model proses bisnis dan aturan bisnis juga digunakan untuk memilih jalur serta keputusan yang menjadi cakupan skenario uji terima (ISTQB, 2019). Kriteria penerimaan adalah kondisi yang harus dipenuhi sistem agar suatu kebutuhan dinyatakan diterima (ISTQB, 2019). Pada penelitian ini, setiap kriteria penerimaan dituliskan sebagai hasil yang diharapkan pada skenario sehingga hasil uji terima berupa status lulus atau gagal setiap skenario yang dapat ditelusuri ke kebutuhannya.
