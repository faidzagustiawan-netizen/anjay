# BAB 2 LANDASAN KEPUSTAKAAN

<!--
Draf 1, 7 Oktober 2026. Ditulis dari "Kerangka Bab 1-4.md" bagian 3. Hanya teori yang dipakai di Bab 3-4.
Halaman tercetak setiap sitasi sudah dicek ke PDF:
- Pressman (2010): 41-42 incremental; 450-451 V&V; 462 regresi; 468 uji terima; 497 finite state modeling; 498 EP dan BVA; 762-763 evolusi dan pemeliharaan.
- Kim, et al. (2020): 165-166, 167 (catatan kaki 5 SoD statis/dinamis). Joint Task Force (2020): 22 AC-2(9), 36 AC-5 dan AC-6, 67 AU-3, 132 IA-2.
- Moh, et al. (2024): 219-220. Anas, Elgamal dan Youssef (2024): 773. Yuricha dan Phan (2023): 342. OWASP (2021): 36 (V4), 44-45 (V7).
- Regueiro, et al. (2021): hlm. 2 artikel 341. Rehman, Shafiq dan Ullah (2022): abstrak dan simpulan artikel 1037. UU 27/2022: Pasal 31, 43, 44.
- Dumas, et al. (2018): 17 (as-is), 21 (to-be), 159 dan 165-172 (penemuan proses dan metodenya), 229 (issue register), 297 (rancangan ulang). OMG (2013): 25-26. OMG (2017): 305 state machine, 639-640 use case dan aktor.
Draf 2 bagian 2.1, 12 Oktober 2026: sembilan penelitian dalam dua kelompok, kolom menurut cara penerapan. Rofi'ah dan Lutfi (2024), Al Imran, et al. (2026), dan Yuricha dan Phan (2023) dikeluarkan dari tabel (Yuricha tetap di 2.4).
- Wanita dicek 12 Oktober 2026: 20 (empat aktor), 22 (UAT 16 responden, 82%); Herdiansah 458 (admin proyek), 459 (black box).
- Halaman 2.1 dicek ke PDF: Majid 1148 (verifikasi), 1149 (riwayat); Herdiansah 457 (informasi ke konsumen); Wantah 299 (peran), 301 (riwayat), 304 (hapus), 305 (saran log); Dewi 352 (peran), 357 (isi log).
- Ginting (2024) dan Mary (2025) dicek ke PDF 12 Oktober 2026: Ginting 157 (akses pelanggan, fitur progres), 159-161 (rancangan Figma, tanpa pengujian); Mary 473-474 (website Sekolah XYZ yang sudah berjalan dan pernah diretas), 475 (lingkungan lokal), 478-479 (skor kualitas kode sebelum-sesudah, tanpa pencatatan aksi admin).
- 2.2: penanda TAMBAH BILA DIDAPAT (ISO 14764/SWEBOK) dihapus 12 Oktober 2026; Pressman (2010, pp.762-763) dinilai cukup.
Koreksi 13 Oktober 2026 (cek ulang ke PDF): Yuricha hlm. 342 mencontohkan "membuat tetapi tidak dapat mengubah pesanan", tidak menyebut persetujuan. Moh: hubungan sistem satu akun dan berbagi akun bersifat pertentangan, bukan sebab. Pressman hlm. 763 adalah kutipan Osborne dan Chikofsky [Osb90]. Kim hlm. 167: definisi statis/dinamis ada di catatan kaki 5 yang merujuk literatur RBAC (Botha dan Eloff, 2001). Ginting tidak membahas pemeriksaan sama sekali. Kuhrmann: survei praktisi; perpaduan pendekatan dipakai hampir semua perusahaan dan diterapkan per proyek. Dumas: to-be hlm. 21; metode penemuan (dokumen, pengamatan, wawancara, lokakarya) hlm. 165-172.
-->

Bab ini memuat kajian penelitian terdahulu dan teori yang dipakai pada analisis, perancangan, dan pengujian.

## 2.1 Kajian Pustaka

Tabel 2.1 membandingkan sembilan penelitian terdahulu dalam dua kelompok. Kelompok pertama berobjek perumahan dan dipakai untuk menunjukkan celah pada domain penelitian ini. Kelompok kedua berasal dari bidang lain yang sudah menerapkan kemampuan pengendalian yang dibutuhkan, dan dipakai sebagai sumber pola rancangan. Kolom tabel mencatat cara setiap kemampuan diterapkan; verifikasi digabung dengan penolakan atas ajuan sendiri, dan jejak audit digabung dengan penghapusan. Tanda "-" berarti hal tersebut tidak dibahas dalam artikelnya.

**Tabel 2.1 Perbandingan penelitian terdahulu**

| Penelitian | Objek dan metode | Kendali akses | Verifikasi (oleh, untuk) dan ajuan sendiri | Jejak audit dan penghapusan | Pengujian |
| --- | --- | --- | --- | --- | --- |
| *Kelompok A: objek perumahan* |  |  |  |  |  |
| Majid, Santoso dan Siswanto (2026) | Pemantauan pembangunan perumahan; *Agile-Kanban*; sistem baru | Tiga peran: mandor, staf konstruksi, pimpinan | Staf konstruksi memverifikasi laporan mandor; hanya laporan terverifikasi tampil ke pimpinan (p.1148). Ajuan sendiri: Pelapor dan pemeriksa dipisah per peran; pemeriksaan per ajuan tidak dibahas | Riwayat laporan per proyek, mandor, dan status (p.1149). Penghapusan: - | Uji terima 80% dan validasi pakar |
| Herdiansah, et al. (2025) | Pemantauan pembangunan unit rumah; *Rapid Application Development* (RAD); sistem baru | Admin proyek (p.458) | - | Jejak audit: -. Penghapusan data penjadwalan disertai konfirmasi (pp.458–459); pemulihan: - | *Black box* (p.459) |
| Wanita, et al. (2023) | Pemantauan progres pembangunan perumahan; *Agile*; sistem baru | Empat aktor: pimpinan, admin, staf, mandor (p.20) | - | - | Uji terima dengan kuesioner, 16 responden, 82% (p.22) |
| Ginting, et al. (2024) | Rancangan sistem pembangunan rumah; siklus hidup pengembangan sistem (SDLC); sistem baru | Admin dan pelanggan; akses pelanggan dibatasi setelah pemesanan (p.157) | Pemeriksaan: -; laporan progres dapat dilihat pelanggan (p.159). Ajuan sendiri: - | - | Tidak diuji; hasil berupa rancangan (p.161) |
| Suharso dan Rahman (2026) | *Dashboard* penjualan dan konstruksi perumahan; *Incremental*; sistem baru | Autentikasi JWT; pembatasan rinci per peran: - (p.64) | - | - | *Black box*, *equivalence partitioning*; uji terima 88,75% (pp.65–66) |
| *Kelompok B: pola pengendalian dari bidang lain* |  |  |  |  |  |
| Mary dan Febriyani (2025) | Website sekolah; **sistem Laravel yang sudah berjalan** dan pernah diretas (p.473) | Kendali akses berbasis peran (RBAC) dengan Spatie dan pembatasan laju permintaan | - | Tidak ada pencatatan aksi admin (p.479). Penghapusan: - | Penilaian kualitas kode sebelum dan sesudah, skala 10 (p.479) |
| Asrofi, Kasmawi dan Ristra (2026) | Sistem informasi masjid; sistem baru | Empat peran: admin, pengurus, bendahara, publik | - | - | Uji akses per peran |
| Wantah, et al. (2026) | Pengadaan barang; sistem baru | Tiga peran: staf, penyetuju, admin (p.299) | Penyetuju memeriksa ajuan staf (p.299). Ajuan sendiri: Pengaju dan penyetuju dipisah per peran; pemeriksaan per ajuan tidak dibahas | Tabel riwayat persetujuan (p.301); log aktivitas disarankan untuk penelitian berikutnya (p.305). Penghapusan: Admin menghapus data barang (p.304); pemulihan: - | *Black box* 12 skenario |
| Dewi dan Asmunin (2026) | Pencatatan transaksi; *Prototype*; sistem baru | Dua peran: pemilik, karyawan (p.352) | - | Log aktivitas: pengguna, waktu, jenis aktivitas, detail perubahan (p.357). Penghapusan: - | *Black box* 20 skenario; uji terima 89,06% |
| **Penelitian ini** | **Sistem informasi pengembang perumahan; Incremental; pengembangan lanjut sistem yang sudah berjalan** | **Akun per staf, matriks hak akses, penugasan per proyek** | **Pengguna selain pengaju menyetujui progres sebelum terbit ke pembeli; persetujuan tercatat. Ajuan sendiri: Ya, sistem menolak persetujuan atas ajuan sendiri** | **Entitas dan operasi yang ditetapkan pada analisis kebutuhan, termasuk nilai lama dan nilai baru. Penghapusan: Hapus sementara, dapat dipulihkan, dengan batas waktu** | **Black box (*equivalence partitioning*, *boundary value analysis*, pemodelan keadaan hingga), regresi, uji terima per peran** |

Pada kelompok A, verifikasi progres hanya ditemukan pada Majid, Santoso dan Siswanto (2026, p.1148), dan hasilnya disajikan kepada pimpinan internal. Sebaliknya, Ginting, et al. (2024, p.159) menampilkan laporan progres kepada pelanggan tanpa menyebut tahap pemeriksaan sebelumnya, padahal Herdiansah, et al. (2025, p.457) mencatat bahwa informasi progres yang diterima konsumen sering kurang akurat. Dalam penelitian kelompok A pada Tabel 2.1, belum ditemukan uraian pemeriksaan progres sebelum ditampilkan kepada pembeli. Penelitian tersebut merancang atau membangun sistem baru dan belum menjelaskan jejak audit perubahan maupun pemulihan data terhapus.

Kelompok B menyediakan pola yang dipakai penelitian ini: pengujian akses per peran dari Asrofi, Kasmawi dan Ristra (2026) untuk kasus uji matriks hak akses, riwayat keputusan persetujuan dari Wantah, et al. (2026) untuk alur verifikasi progres, dan isi log aktivitas dari Dewi dan Asmunin (2026) untuk jejak audit. Namun, penelitian Majid, Santoso dan Siswanto (2026) dan Wantah, et al. (2026) membedakan peran pengaju dan penyetuju (2.3), tetapi artikel tidak menjelaskan pembatasan kombinasi peran maupun penolakan persetujuan atas ajuan sendiri. Log aktivitas pada penelitian Dewi dan Asmunin (2026) tidak disertai uraian mekanisme pemulihan data terhapus, sedangkan Wantah, et al. (2026) menyediakan penghapusan data barang tanpa menjelaskan mekanisme pemulihannya. Di antara sembilan penelitian pada Tabel 2.1, penelitian yang secara eksplisit membahas penguatan sistem yang sudah berjalan adalah penelitian Mary dan Febriyani (2025), yang berfokus pada RBAC dan pembatasan laju permintaan, sementara aksi admin belum dicatat (p.479).

Penelitian ini menggabungkan pola-pola tersebut pada sistem yang sudah dipakai, dengan tiga pembeda: pemisahan tugas dinamis pada alur verifikasi, verifikasi sebelum progres terbit ke pembeli, serta jejak audit dengan nilai lama dan baru yang disertai penghapusan yang dapat dipulihkan. Karena sistemnya sudah berjalan, integrasi dengan data dan fitur lama ikut menjadi bagian dari masalah yang diselesaikan. Pemeriksaan progres dalam penelitian ini tetap dilakukan manusia. Dalam tinjauan literatur tahun 2022, teknik otomasi pemantauan progres berbasis visi komputer masih bersifat eksperimental dan membutuhkan keterlibatan manusia (Rehman, Shafiq dan Ullah, 2022).

## 2.2 Pengembangan Lanjut Perangkat Lunak

Perangkat lunak yang dipakai dalam lingkungan nyata harus terus diadaptasi, dan fungsinya harus terus bertambah agar pengguna tetap puas (Lehman, 1997 disitasi dalam Pressman, 2010, p.762). Perubahan perangkat lunak dapat mencakup pemindahan ke platform baru, penyesuaian terhadap perubahan teknologi, dan peningkatan untuk memenuhi kebutuhan baru pengguna (Osborne dan Chikofsky, 1990 disitasi dalam Pressman, 2010, p.763). Peningkatan semacam ini adalah pengembangan lanjut.

Berbeda dengan membangun sistem baru, pengembangan lanjut harus menjaga fungsi yang sudah berjalan. Uji regresi, yaitu menjalankan ulang sebagian pengujian yang sudah pernah dilakukan, memastikan perubahan tidak menimbulkan efek samping pada fungsi lama (Pressman, 2010, p.462). Prinsip ini dipakai pada 3.7 untuk membuktikan integrasi.

## 2.3 Pemisahan Tugas

Pemisahan tugas membagi kewenangan atas suatu proses kepada lebih dari satu orang sehingga tidak ada satu orang pun yang dapat menyelesaikan sendiri proses yang rawan kecurangan. Kendali keamanan sistem informasi menerjemahkannya menjadi dua langkah: mengidentifikasi tugas yang harus dipisahkan, lalu menetapkan otorisasi akses yang menegakkan pemisahan itu (Joint Task Force, 2020, p.36).

Literatur kendali akses berbasis peran membedakan dua bentuk pemisahan tugas (Botha dan Eloff, 2001 disitasi dalam Kim, et al., 2020, p.167):

1. Pemisahan tugas statis membatasi kombinasi peran pada saat peran diberikan kepada seseorang. Matriks hak akses mengatur izin per peran; matriks tersebut baru menegakkan pemisahan tugas statis apabila disertai aturan yang melarang penetapan kombinasi peran tertentu.
2. Pemisahan tugas dinamis membatasi penggunaan hak pada saat transaksi diproses. Bentuk ini diterapkan pada alur verifikasi progres: seorang staf boleh memiliki hak mengajukan dan hak menyetujui, tetapi sistem menolak persetujuan atas ajuannya sendiri.

## 2.4 Identitas Unik dan Kendali Akses Berbasis Peran

Pemisahan tugas hanya dapat ditegakkan bila setiap tindakan dapat dikaitkan dengan satu orang. Karena itu, setiap pengguna harus diidentifikasi secara unik (Joint Task Force, 2020, p.132), sedangkan akun bersama hanya boleh dipakai dengan syarat tertentu karena menghilangkan akuntabilitas (Joint Task Force, 2020, p.22). Pengguna akun bersama cenderung mengorbankan keamanan demi kemudahan akses (Moh, et al., 2024).

Kendali akses berbasis peran (*role-based access control*, RBAC) mengelompokkan pengguna ke dalam peran, lalu setiap peran diberi daftar izin per modul. Dua pengguna dalam bagian yang sama dapat memiliki izin berbeda, misalnya boleh membuat pesanan pembelian tetapi tidak boleh mengubah pesanan yang sudah dibuat (Yuricha dan Phan, 2023, p.342). Pemberian izin mengikuti prinsip hak minimum: pengguna hanya mendapat akses yang diperlukan untuk tugasnya (Joint Task Force, 2020, p.36). Dalam penelitian ini, peran dan izinnya disusun sebagai matriks hak akses pada 4.4.

Kendali akses yang rusak (*broken access control*) dilaporkan menempati urutan pertama dalam OWASP Top 10 tahun 2021 melalui survei yang merujuk dokumen tersebut (Anas, Elgamal dan Youssef, 2024). OWASP Foundation (2021) mensyaratkan kendali akses ditegakkan di sisi server, mengikuti hak minimum, tetap aman ketika terjadi galat, dan melindungi setiap operasi buat, baca, ubah, dan hapus dari akses ke data milik pihak lain (persyaratan 4.1.1, 4.1.3, 4.1.5, dan 4.2.1). Persyaratan ini menjadi sumber kasus uji matriks hak akses dan penugasan staf per proyek.

## 2.5 Jejak Audit dan Penghapusan yang Dapat Dipulihkan

Jejak audit adalah catatan kronologis tentang siapa melakukan apa, kapan, dan dengan hasil apa. Setiap catatan audit harus memuat jenis kejadian, waktu, tempat, sumber, hasil, dan identitas pihak yang terlibat (Joint Task Force, 2020, p.67). OWASP Foundation (2021) menambahkan bahwa kegagalan kendali akses juga harus dicatat, setiap catatan harus cukup untuk menelusuri urutan kejadian, dan catatan harus terlindung dari akses serta perubahan yang tidak sah (persyaratan 7.1.3, 7.1.4, dan 7.3.3). Catatan audit yang disimpan dengan cara biasa rentan dimanipulasi sehingga integritasnya hilang (Regueiro, et al., 2021). Pada jejak audit yang dikembangkan, sistem mencatat nilai lama dan nilai baru pada setiap perubahan untuk entitas dan operasi yang ditetapkan pada analisis kebutuhan, dan catatan audit tidak dapat diubah atau dihapus melalui aplikasi sehingga data yang keliru dapat ditelusuri dan dikembalikan.

Undang-Undang Nomor 27 Tahun 2022 menambahkan kewajiban serupa: pengendali data pribadi wajib merekam seluruh kegiatan pemrosesan data pribadi (Pasal 31). Pasal 43 dan 44 mengatur penghapusan dan pemusnahan data pribadi dalam kondisi yang ditentukan. Salah satu kondisi pemusnahan ialah berakhirnya masa retensi disertai keterangan dimusnahkan berdasarkan jadwal retensi arsip (Pasal 44 ayat (1) huruf a). Dalam rancangan penghapusan yang dapat dipulihkan, penghapusan sementara dipilih agar kesalahan penghapusan dapat dipulihkan; masa simpan dan pemusnahan ditetapkan dengan memperhatikan kondisi dalam kedua pasal tersebut.

## 2.6 Model Proses *Incremental*

Model *incremental* dipakai ketika kebutuhan awal cukup jelas, tetapi lingkup pekerjaan tidak memungkinkan proses yang sepenuhnya linear. Setiap inkremen menjalankan urutan komunikasi, perencanaan, pemodelan, konstruksi, dan penyerahan sehingga fungsi bertambah dari satu inkremen ke inkremen berikutnya (Pressman, 2010, pp.41-42). Inkremen pertama biasanya berupa produk inti yang dipakai pelanggan atau dievaluasi secara rinci, dan hasil pemakaian atau evaluasi itu menjadi dasar rencana inkremen berikutnya (Pressman, 2010, pp.41-42). Dalam penelitian ini, setiap inkremen dievaluasi di lingkungan uji.

Survei terhadap 69 praktisi perangkat lunak di Eropa menunjukkan bahwa, dalam sampel yang ditelaah, hampir semua perusahaan memakai perpaduan beberapa pendekatan pengembangan sesuai proyek masing-masing (Kuhrmann, et al., 2019). Perbandingan model proses untuk kasus ini disajikan pada 3.3.

## 2.7 Analisis dan Pemodelan Proses Bisnis

Pengembangan lanjut yang menyentuh proses bisnis dimulai dari pemahaman proses yang sedang berjalan. Dumas, et al. (2018) menyebut tahap ini penemuan proses (*process discovery*), yang menghasilkan model proses saat ini (*as-is*) (p.17), melalui wawancara dengan pelaku proses, pengamatan, dan penelaahan dokumen (pp.165-172). Masalah yang ditemukan dicatat dalam *issue register*, yaitu tabel yang memuat nama, uraian, dan dampak setiap masalah (p.229). Rancangan ulang proses kemudian menghasilkan model proses usulan (*to-be*) (p.21) secara sistematis (p.297). Sulaiman, et al. (2025) menerapkan pola ini dengan membandingkan model *as-is* dan *to-be* untuk menunjukkan perbaikan alur kerja.

Model proses digambar dengan *Business Process Model and Notation* (BPMN). Perilaku proses dinyatakan dengan tiga objek alir, yaitu *event*, *activity*, dan *gateway* (Object Management Group, 2013, p.25), sedangkan pembagian tanggung jawab antarpelaku digambarkan dengan *pool* dan *lane* (Object Management Group, 2013, p.26). Pembagian *lane* per bidang memperlihatkan siapa mengerjakan tugas apa sehingga masalah pemisahan tugas, yaitu akun admin yang dipakai bersama dan belum adanya pemeriksaan orang kedua sebelum progres terbit, dapat ditunjukkan pada model *as-is*.

## 2.8 Pemodelan Berorientasi Objek

Panduan bidang Pengembangan Lanjut meminta pemilihan pendekatan berorientasi objek atau terstruktur; penelitian ini memakai pendekatan berorientasi objek dengan *Unified Modeling Language* (UML). Empat jenis diagram dipakai pada analisis dan perancangan:

1. Diagram *use case* menyatakan perilaku sistem dari sudut pandang aktor, yaitu peran yang dimainkan pengguna atau sistem lain ketika berinteraksi dengan sistem (Object Management Group, 2017, pp.639-640). Aktor pada penelitian ini adalah peran pada matriks hak akses.
2. Diagram *state machine* memodelkan perilaku yang digerakkan kejadian dengan formalisme mesin keadaan hingga, termasuk urutan interaksi yang sah (Object Management Group, 2017, p.305). Diagram ini menetapkan status progres pada alur verifikasi (diajukan, dikembalikan, disetujui, terbit) beserta transisi yang diizinkan, termasuk revisi atas progres yang sudah terbit.
3. Diagram kelas dan diagram sekuens menggambarkan struktur data dan urutan pemanggilan pada rancangan (Pressman, 2010, pp.841-862).

## 2.9 Pengujian *Black Box* dan Uji Terima

Pengujian dibagi menjadi verifikasi, yang memastikan perangkat lunak menjalankan fungsinya dengan benar, dan validasi, yang memastikan perangkat lunak dapat ditelusuri ke kebutuhan pelanggan (Pressman, 2010, pp.450-451). Penelitian ini memakai pengujian *black box* untuk verifikasi dan uji terima untuk validasi, sesuai syarat B.1.1.4 poin 6 dan 8 dalam Panduan Skripsi Filkom UB versi 3.0 (Fakultas Ilmu Komputer Universitas Brawijaya, 2018).

Kasus uji *black box* diturunkan dengan tiga teknik:

1. *Equivalence partitioning* membagi masukan ke dalam kelas sah dan tidak sah; misalnya kondisi boolean menghasilkan satu kelas sah dan satu kelas tidak sah (Pressman, 2010, p.498). Fedianto, Aditiawan dan Al Haromainy (2024) memakai teknik ini untuk menguji formulir dan menemukan masukan kosong yang tidak ditangani. Pada penelitian ini, teknik yang sama dipakai untuk menguji kombinasi peran dan aksi pada matriks hak akses.
2. *Boundary value analysis* memilih nilai di tepi kelas karena kesalahan lebih sering terjadi di batas masukan (Pressman, 2010, p.498).
3. Pemodelan keadaan hingga (*finite state modeling*) menurunkan kasus uji dari keadaan dan transisi perangkat lunak (Beizer, 1995 disitasi dalam Pressman, 2010, p.497). Teknik ini dipakai untuk menguji setiap transisi status alur verifikasi progres, baik yang sah maupun yang harus ditolak.

Kasus uji dijalankan secara otomatis, seperti yang dilakukan Ayu, et al. (2024) dengan alat pengujian otomatis, dan dijalankan ulang sebagai uji regresi pada setiap inkremen. Uji terima dilakukan oleh pengguna akhir, bukan oleh pengembang, untuk memvalidasi seluruh kebutuhan (Pressman, 2010, p.468). Putri, Afriansyah dan Prayesy (2026) memakai kuesioner untuk uji terima. Penelitian ini memakai skenario per peran karena yang diuji adalah aksi yang boleh dan tidak boleh dilakukan setiap peran.

Dasar penyusunan uji terima mengacu pada *Certified Tester Foundation Level Syllabus – Acceptance Testing* dari International Software Testing Qualifications Board (ISTQB). Pendekatan berbasis kebutuhan menurunkan kasus uji dari kriteria penerimaan setiap kebutuhan dan menjaga keterlacakan antara kebutuhan dan kasus uji (ISTQB, 2019, pp.15–16). Model proses bisnis dan aturan bisnis juga digunakan untuk memilih jalur serta keputusan yang menjadi cakupan skenario uji terima (ISTQB, 2019, p.20).

## 2.10 Penilaian Kemampuan Pengendalian

Penilaian kemampuan pengendalian memerlukan hubungan antara tujuan kontrol, objek yang diperiksa, metode penilaian, dan bukti hasil. NIST SP 800-53A Rev. 5 menjelaskan tiga metode, yaitu penelaahan (*examine*), wawancara (*interview*), dan pengujian (*test*). Penelaahan memperoleh bukti dari spesifikasi, mekanisme, atau aktivitas; pengujian menjalankan objek pada kondisi tertentu dan membandingkan keadaan aktual dengan perilaku yang diharapkan (Joint Task Force, 2022, pp.11–12).

Temuan penilaian dibedakan menjadi terpenuhi (*satisfied*) dan belum terpenuhi (*other than satisfied*); kategori kedua juga dapat berarti bukti belum cukup untuk mengambil keputusan, dengan alasan dicatat dalam laporan (Joint Task Force, 2022, p.31). Dalam penelitian ini, penelaahan dan pengujian diadaptasi untuk kontrol terpilih. NIST SP 800-53 Rev. 5 menjadi dasar tujuan kontrol pada subbab 2.3–2.5, sedangkan SP 800-53A Rev. 5 menjadi dasar prosedur penilaiannya. Ukuran operasional dan targetnya ditetapkan sesuai kebutuhan kasus pada subbab 3.9.
