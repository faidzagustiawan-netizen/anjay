# Daftar Pertanyaan Bab 1-4 untuk Bimbingan P1

Acuan: proposal v4 per 9 November 2026, dua masalah dan dua inkremen. Berkas ini menggantikan `Bahan Belajar Bimbingan - Tanya Jawab Baris per Baris.md` (16 Oktober), yang masih memuat tiga masalah dan fitur verifikasi progres.

Pembaruan 23 November 2026: rumusan masalah disesuaikan dari empat butir (v3) menjadi tiga butir (v4); nomor KF, KNF, dan jumlah pasangan entitas-operasi disesuaikan dengan Tabel 4.8 dan Tabel 4.9 saat ini; jawaban soal teknik analisis wawancara (B1) dikoreksi karena naskah sekarang memakai analisis tematik.

Cara memakai:

1. Hafalkan Bagian 1 (pitch dan angka).
2. Latih Bagian 2 (isi naskah per bab) dan Bagian 3 (sisi penelitian) dengan menutup kolom jawaban.
3. Baca Bagian 4 sebelum berangkat. Celah di sana sebaiknya diakui lebih dulu, bukan menunggu ditemukan dosen.

Prinsip menjawab: (1) jawab langsung, (2) sebut dasarnya (data, kode jawaban wawancara, atau sumber), (3) akui batasnya. Bila kalimat memang lemah, jawab "Baik, Pak/Bu, akan saya perjelas di subbab ...", lalu catat.

---

## Bagian 1. Hafalan inti

### 1.1 Pitch satu menit

> PodoRukun Track sudah dipakai tiga anak perusahaan PT PodoRukun. Dari salinan basis data 12 Oktober 2026, kode sistem, dan wawancara dengan pengawas, saya menemukan dua masalah pengendalian. Pertama, setiap perusahaan memakai satu akun admin bersama untuk empat orang, yaitu tiga tim teknis dan satu CS, dengan hak ubah dan hapus di semua modul. Akibatnya pembagian tugas tidak ditegakkan dan tindakan tidak tertelusur ke orang. Kedua, perubahan progres dan foto tidak tercatat, perubahan pembayaran tidak menyimpan nilai lama, dan penghapusan bersifat permanen. Saya mengembangkan lanjut sistem tersebut dalam dua inkremen dengan model *incremental*: inkremen pertama berisi akun per staf dan matriks hak akses; inkremen kedua berisi *log* aktivitas dengan nilai lama dan nilai baru serta penghapusan yang dapat dipulihkan selama 30 hari. Hasilnya diuji dengan *white box*, *black box* terotomasi, dan uji terima per peran di lingkungan uji, lalu dibandingkan dengan sistem lama memakai empat ukuran kemampuan pengendalian.

### 1.2 Peta masalah, fitur, inkremen, ukuran

| Masalah | Fitur | Inkremen | KF | Ukuran perbandingan |
|---|---|---|---|---|
| M1 akun admin dipakai bersama | Akun per staf + matriks hak akses | 1 | KF-01 s.d. KF-04 | Keterlacakan tindakan ke orang; penolakan aksi di luar hak |
| M2 perubahan dan penghapusan tidak tertelusur dan tidak dapat dipulihkan | *Log* aktivitas nilai lama dan baru (termasuk riwayat progres); hapus sementara dan pemulihan; log hanya dibaca pengawas | 2 | KF-05 s.d. KF-10 | Cakupan *log* aktivitas; pemulihan penghapusan |

### 1.3 Angka wajib hafal (salinan 12 Oktober 2026)

| Angka | Arti |
|---|---|
| 5 akun `admin` | 3 operasional (1 per perusahaan) + 2 akun penguji |
| 4 orang per akun | 1 CS + 3 tim teknis (A1.1, A4.1, A7.4) |
| 398/410 progres, 2.292/2.324 foto, 1.469/1.488 pembayaran | Diisi lewat 3 akun operasional; sisanya akun penguji |
| 988 dari 1.001 (99%) | Catatan audit atas nama akun admin |
| 236 dari 410 (58%) | Progres yang pernah diubah setelah dibuat, nilai lamanya hilang |
| 0 | Catatan audit untuk progres dan dokumentasi |
| 261 | Perubahan pembayaran tanpa nilai lama (naik dari 141 pada 29 Agustus) |
| 74 | Penghapusan pembayaran permanen (naik dari 43 pada 29 Agustus) |
| 31 dari 37 | Penghapusan terjadi kurang dari sehari setelah pembayaran dicatat; 18 diikuti pembayaran baru dalam 24 jam |
| 30 hari | Masa simpan data terhapus (A7.10); 90 hari sempat ditimbang |
| 12 akun perorangan | 3 tim teknis + 1 CS per perusahaan (Tabel 4.10) |
| 10 KF, 6 KNF, 6 *use case*, 30 pasangan entitas-operasi | Bab 4 |
| 4 ukuran, 5 skenario | Perbandingan (Tabel 3.5, subbab 3.8) |

### 1.4 Tanggal

| Tanggal | Kegiatan |
|---|---|
| 6 Oktober 2026 | Arah pengembangan lanjut disetujui Pak Mahrus |
| 12 Oktober 2026 | Salinan basis data yang dipakai naskah dan lingkungan uji |
| 21-23 Oktober 2026 | Kunjungan 1: konfirmasi *as-is* dan kebutuhan (A1-A6) |
| 26 Oktober 2026 | Wawancara luring lanjutan atas rancangan usulan (A7) |
| Belum pasti | Kunjungan 2 (evaluasi inkremen 1) dan 3 (uji terima); mundur menurut A7.13 |

---

## Bagian 2. Pertanyaan substansi per bab

### Judul

| No | Pertanyaan | Jawaban inti | Dasar |
|---|---|---|---|
| J1 | Kenapa judulnya "Sistem Informasi Progres Konstruksi PT PodoRukun", bukan PodoRukun Track? | Judul memakai nama deskriptif agar jelas jenis sistemnya. Di naskah keduanya disamakan sejak kalimat pertama subbab 1.1 paragraf 2. | 1.1 |
| J2 | Kenapa "Menggunakan Metode *Incremental*" masuk judul? | Model proses adalah bagian metode yang dinilai Panduan (poin 10, proses sesuai SDLC). Judul sudah diganti 29 Oktober dan perlu disampaikan ke Bapak. | CONTEXT, Panduan B.1.1.4 |
| J3 | Judul menyebut "pengendalian akses dan jejak audit". Di mana pemulihan data? | Pemulihan adalah bagian jejak audit: nilai lama yang tersimpan menjadi dasar pemulihan, dan penghapusan sementara dibahas di dalam subbab 2.2.4. | 2.2.4 |

### Bab 1 Pendahuluan

| No | Pertanyaan | Jawaban inti | Dasar |
|---|---|---|---|
| 1.1 | Apa masalahnya dalam satu kalimat? | Satu akun admin dipakai empat orang lintas bidang, dan perubahan serta penghapusan data tidak meninggalkan jejak yang bisa dipulihkan. | 1.1, Tabel 4.2 |
| 1.2 | Admin itu jabatan atau peran? | Peran akun di sistem, bukan jabatan pegawai. Yang memakainya tim teknis dan CS. | 1.1, 2.2.1, 4.1.1 |
| 1.3 | Dari mana tahu satu akun dipakai empat orang? | Dari pengawas (A1.1, A4.1), dicocokkan dengan basis data: hanya 3 akun operasional yang mengisi hampir semua data. | A1.1, Tabel 4.2 |
| 1.4 | Dulu ada tiga masalah. Kenapa sekarang dua? | Masalah progres terbit tanpa pemeriksaan dikeluarkan karena perusahaan tidak menghendaki pemeriksaan orang kedua: menambah waktu dan sumber daya (A2.2, A2.3, A4.2, A5.5). Batasan lama tentang hal ini sudah dihapus; alasannya cukup dijawab lisan. | Lampiran A |
| 1.5 | Dua masalah cukup? | Panduan mensyaratkan minimal dua masalah utama, dan keduanya punya bukti data, kode, dan konfirmasi pengawas. Saya mohon arahan Bapak bila dianggap perlu ditambah. | Panduan 2.5.1.2, B.1.1.4 |
| 1.6 | Kalau tidak ada keluhan pembeli dan tidak ada penghapusan disengaja, di mana urgensinya? | Urgensi bertumpu pada kemampuan pengendalian, bukan kerugian. Sistem belum menegakkan identitas unik, pemisahan tugas, hak minimum, dan isi minimum audit. Bukti hilang setiap kali data diubah, dan jumlahnya naik (penghapusan 43 ke 74, perubahan tanpa nilai lama 141 ke 261 dalam enam minggu). | 4.2 paragraf akhir |
| 1.7 | Kenapa M2 disebut risiko pengendalian, bukan kesalahan? | Penyebab 74 penghapusan tidak dapat dipastikan. Pengawas menduga uji coba atau salah input (A3.5). Saya tidak mengklaim ada kesalahan, hanya bahwa jejaknya tidak ada. | 1.1, 4.2 |
| 1.8 | Apa hubungannya dengan UU PDP? | Pembayaran termasuk data pribadi pembeli. Pasal 31 mewajibkan perekaman pemrosesan data pribadi; tanpa nilai lama dan jejak penghapusan, kewajiban itu sulit dibuktikan. Kepatuhan menyeluruh tidak dinilai (Batasan 8). | 1.1, 2.2.4, 1.5 no. 8 |
| 1.9 | Apa beda dengan penelitian terdekat? | Majid, Santoso dan Siswanto (2026) membatasi mandor per unit dan menyimpan riwayat laporan, tetapi tidak membahas nilai lama-baru maupun pemulihan, dan sistemnya baru. Penelitian ini mengerjakan akun per staf, hak per peran, *log* aktivitas dengan nilai lama dan baru, dan pemulihan pada sistem yang sudah berjalan. | 1.1, 2.1 |
| 1.10 | Kenapa akun per orang saja tidak cukup? | Selama setiap akun memegang hak yang sama, tim teknis tetap bisa menghapus pembayaran. Identitas unik harus dipasangkan dengan pembatasan fitur per peran (matriks hak akses). | 1.1, Tabel 4.2 kolom dampak |
| 1.11 | Kenapa inkremen 1 lebih dulu? | Jejak audit membutuhkan identitas perorangan. Tanpa akun per staf, audit hanya mencatat nama akun bersama. | 1.1 setelah Tabel 1.1, Tabel 4.18 |
| 1.12 | RM mana dijawab bab mana? | RM1 (kondisi dan faktor penyebab) dijawab Bab 4, RM2 (pengembangan) dijawab Bab 5, RM3 (efektivitas) dijawab Bab 6. Bab 7 menyimpulkan ketiga rumusan masalah. | 1.6, Sistematika Pembahasan |
| 1.13 | Manfaat bagi pembeli kalau hasilnya tidak dipakai di produksi? | Manfaat ditulis bersyarat "apabila hasil pengembangan diterapkan". Penelitian hanya menyediakan hasil yang teruji sebagai bahan keputusan perusahaan. | 1.4 no. 1 dan 3, 1.5 no. 2 |
| 1.14 | Kenapa direksi dan owner tidak diubah? | Mereka hanya melihat data dan tidak perlu membaca log (A7.2). Masalah terjadi pada peran yang menulis data. | 1.5 no. 4 |
| 1.15 | Aplikasi pembeli di luar lingkup, tetapi diuji. Kenapa? | Penghapusan sementara mengubah data yang dibaca aplikasi pembeli. Antarmuka pemrograman yang dibacanya diuji agar data terhapus tidak tampil (KNF-04). | 1.5 no. 3, Tabel 4.9 |

### Bab 2 Landasan Kepustakaan

| No | Pertanyaan | Jawaban inti | Dasar |
|---|---|---|---|
| 2.1 | Kenapa penelitian terdahulu disusun per keputusan rancangan? | Penelitian terdahulu dipakai untuk memvalidasi lima keputusan: akun per staf, pembatasan fitur per peran, *log* aktivitas, pemulihan, dan pengembangan pada sistem berjalan. Setiap keputusan didukung jurnal internasional; 9 dari 12 sumber terbit 2021 ke atas. | 2.1, Tabel 2.1 |
| 2.2 | Celahnya apa? | Penelitian internasional membahas setiap pengendalian terpisah dan berlatar organisasi besar (kesehatan, perguruan tinggi). Penelitian perumahan di Indonesia (Herdiansah 2025, Majid 2026) membangun sistem baru dan belum membahas akun bersama maupun penelusuran perubahan. | 2.1 paragraf terakhir |
| 2.3 | Apa yang diambil dari setiap penelitian? | Moh 2024 dan Song 2019: akun bersama membuat pelaku tidak dapat dipastikan. Renaud 2024, Groll 2025, Kim 2025, Padayachee 2016: hak akses minimum dan pemisahan tugas mencegah kesalahan, bukan hanya kecurangan. Ullah 2024 dan Adler-Milstein 2020: isi *log* (pelaku, peran, waktu, aksi). Marco-Pérez 2026: penghapusan logis dapat dipulihkan. Ayala-Rivera 2024: *logging*, RBAC, dan masa simpan disisipkan ke sistem berjalan lewat *sequence diagram*. | Tabel 2.1 |
| 2.4 | Kenapa teori Lehman? | Menjelaskan bahwa sistem tipe E harus terus diadaptasi dan kompleksitasnya naik, sehingga pengembangan lanjut harus terintegrasi dan disertai uji regresi. | 2.2.2 |
| 2.5 | Kenapa NIST SP 800-53, bukan ISO 27001? | Hanya tiga kontrol akses (IA-2, AC-5, AC-6) dan isi audit (AU-3) yang dipakai, dan NIST menyediakan prosedur penilaian (SP 800-53A) untuk menguji pemenuhan kontrol. Saya tidak mengklaim kepatuhan standar secara utuh. | 2.2.3, 2.2.4, Tabel 3.6 |
| 2.6 | OWASP ASVS dipakai level berapa? | Tidak memakai level. Hanya persyaratan yang langsung menjadi kasus uji: 4.1.1, 4.1.3, 4.1.5, 4.2.1, 7.1.3, 7.1.4, 7.3.3. | 2.2.3, 2.2.4 |
| 2.7 | Kenapa tidak membatasi staf per proyek? | Staf dapat memegang proyek mana pun di perusahaannya, dan penugasannya berubah-ubah (A7.8). Pembatasan per proyek akan sering menghalangi pekerjaan tanpa mengurangi masalah utama. Pembatasan cukup per fitur melalui peran (RBAC murni), ditambah pemisahan data per perusahaan yang sudah ada. Dicatat di Batasan 4. | 1.5 no. 4, Draf Matriks Hak Akses catatan 1 |
| 2.8 | Apa beda pemisahan tugas statis dan dinamis? | Statis: satu orang tidak boleh memegang dua peran yang bertentangan; di sini pengawas tidak boleh merangkap peran operasional (KF-02), dan hak membaca *log* serta memulihkan data tidak dapat diberikan ke peran operasional (KF-03). Pemisahan dinamis (verifikasi progres) dikeluarkan bersama masalah lama. | 4.5 paragraf akhir, Tabel 4.7 catatan 3 |
| 2.9 | Kenapa audit harus dilindungi? | Log yang disimpan biasa rentan dimanipulasi (Regueiro, et al., 2021) dan ASVS 7.3.3 mensyaratkan perlindungan. Di sini log tidak dapat diubah atau dihapus melalui aplikasi (KF-07). | 2.2.4 |
| 2.10 | Kenapa BPMN masih dipakai padahal pakai heuristik? | BPMN adalah notasi, heuristik adalah metode rancangan ulang. Heuristik menggantikan BPI/ESIA, bukan BPMN. Heuristik butuh model *as-is* sebagai objek; *lane* menunjukkan masalah pembagian tugas; skenario hasil heuristik harus dimodelkan sebagai *to-be* untuk dievaluasi pengawas; dan BPMN *to-be* menjadi cakupan skenario uji terima (ISTQB). | 2.2.8, 2.2.9, 3.9 |
| 2.11 | Kenapa tidak memakai Value-Added Analysis seperti Nabil? | VVA mengukur efisiensi (aktivitas tanpa nilai tambah). Tujuan kinerja penelitian ini kualitas, dan *control addition* justru menambah pemeriksaan sehingga jumlah aktivitas tidak turun. Dumas mencatat pemeriksaan dapat dianggap tanpa nilai tambah bila tujuannya biaya. | 2.2.9 paragraf akhir |
| 2.12 | Kenapa hanya dua dari 29 heuristik? | Keduanya menargetkan dimensi kualitas dan langsung sesuai dengan isu: tanggung jawab bersama (M1) dan tidak adanya kendali atas perubahan (M2). Lihat juga Bagian 4 no. 3. | 2.2.9 |
| 2.13 | Kenapa memilih *incremental*, bukan *waterfall*? | *Waterfall* pembanding terdekat karena kebutuhan sudah jelas. Alasan utama: satu pengembang dengan tenggat tetap, keadaan yang menurut Pressman membuat *incremental* sangat berguna, karena inkremen yang selesai tetap utuh dan teruji. Alasan kedua: produk inti dievaluasi sebelum inkremen berikutnya. | Tabel 2.2 |
| 2.14 | Kenapa bukan *prototyping*, RAD, Scrum? | *Prototyping*: kebutuhan sudah relatif jelas dan pengguna tidak dapat terlibat berulang. RAD: butuh tim khusus. Scrum/XP: tanpa tim dan pemilik produk. *Spiral*: tidak menuntut analisis risiko formal. | Tabel 2.2 |
| 2.15 | Berorientasi objek atau terstruktur, kenapa? | Berorientasi objek, karena fitur berpusat pada objek dan hubungannya (pengguna, peran, catatan *log* aktivitas) yang harus dihubungkan dengan objek lama, dan pertanyaan rancangannya adalah siapa boleh berbuat apa, bukan cara data mengalir (Pressman, 2010). | 2.2.10 |
| 2.16 | Kenapa *white box* hanya tiga fungsi? | Ketiganya menentukan boleh tidaknya aksi dan terekam tidaknya aksi. Cabang penolakan jarang terpicu pada pemakaian biasa sehingga bisa lolos dari *black box*. | Tabel 3.3, Batasan 6 |
| 2.17 | V(G) itu apa? | Kompleksitas siklomatis, batas atas jumlah jalur independen; V(G) = E - N + 2, diperiksa dengan V(G) = P + 1. Setiap jalur satu kasus uji. | 2.2.11 |
| 2.18 | Contoh EP dan BVA di kasus ini? | EP: kombinasi peran, aksi, proyek, misalnya tim teknis menghapus pembayaran (kelas tidak sah). BVA: batas masa simpan 30 hari, diuji di sekitar batas tersebut. Lihat Bagian 4 no. 6. | 2.2.12, 3.8.3 |
| 2.19 | Kenapa uji terima berupa skenario, bukan kuesioner? | Yang diuji adalah perilaku yang dapat diamati, termasuk penolakan aksi. Penolakan tidak terbukti dari tingkat persetujuan pengguna. | 2.2.13 |
| 2.20 | Profil perusahaan dari mana? | Dari kode sistem, Bab 1, dan wawancara. Nama anak perusahaan disamarkan. Profil dari proposal Nabil tidak disalin. | 2.2.1 |

### Bab 3 Metodologi Penelitian

| No | Pertanyaan | Jawaban inti | Dasar |
|---|---|---|---|
| 3.1 | Tipe penelitian apa, dan apa syaratnya? | Implementatif, pengembangan lanjut. Syaratnya sistem berbasis perangkat lunak sudah dipakai dalam proses bisnis dan ada sedikitnya dua masalah yang dapat diperbaiki. | Pembuka Bab 3, Panduan B.1.1.4 |
| 3.2 | Berapa tahap, dan mana yang diulang? | Sebelas tahap. Empat tahap pertama sekali; perancangan, implementasi, pengujian, evaluasi inkremen diulang dua kali; lalu uji terima, perbandingan, kesimpulan. Titik henti: belah ketupat "inkremen terakhir?". | 3.1, Gambar 3.1 |
| 3.3 | Kenapa hanya satu narasumber? | Pengawas memegang super admin, mengawasi ketiga perusahaan, dan memantau audit (A7.3). Keterangannya ditriangulasi dengan basis data dan kode, sesuai anjuran Dumas memadukan metode penemuan. Keterangan yang tidak dapat dicocokkan ditandai sebagai keterbatasan. | 3.4 |
| 3.4 | Kenapa draf *as-is* dibawa, tetapi *to-be* tidak? | *As-is* disusun dari bukti sistem dan perlu dikonfirmasi. *To-be* tidak dibawa agar tidak menggiring jawaban. Bagian A.5 juga ditanyakan setelah A.1-A.4. | 3.4 |
| 3.5 | Arah maju itu apa? | Penelusuran dari pemicu (pekerjaan lapangan, bukti bayar) sampai keluaran (data tampil ke pembeli) (Dumas, et al., 2018). | 3.4, 2.2.7 |
| 3.6 | Bagaimana etika datanya? | Izin perusahaan (A6.4), salinan dianonimkan, hanya di lingkungan uji, tidak dibagikan, tidak di repositori publik, nama anak perusahaan disamarkan. | 3.4 paragraf akhir |
| 3.7 | Tujuh langkah analisis kebutuhan? | *As-is*, *issue register*, heuristik, *to-be*, aktor dan matriks, kebutuhan, *use case*. | 3.5 |
| 3.8 | Integrasi dibuktikan bagaimana? | Migrasi dijalankan pada salinan data lama, lalu jumlah baris, relasi, dan total pembayaran per kepemilikan dibandingkan sebelum dan sesudah. Fungsi lama diuji ulang. | 3.6.2, KNF-03, KNF-05 |
| 3.9 | Kenapa platform tidak dipilih ulang? | Fitur dibangun di dalam sistem yang berjalan. Pemeriksaan hak dan audit harus berada di layanan dan basis data yang sama dengan data yang dilindungi. | 3.6.2 |
| 3.10 | Kapan inkremen dinyatakan selesai? | Seluruh kasus uji *white box* dan *black box* lulus pada pelari uji, lalu inkremen dievaluasi (pembimbing; inkremen 1 juga oleh pengawas). | 3.6.3, 3.6.4 |
| 3.11 | Kalau ada kasus uji gagal? | Kode diperbaiki dan kasus diuji ulang sampai lulus, di dalam tahap pengujian. Tidak ada cabang terpisah di Gambar 3.1. | 3.6.3 |
| 3.12 | Kenapa ada evaluasi oleh pembimbing? | Supaya setiap inkremen tetap dievaluasi walaupun jadwal kunjungan perusahaan mundur (A7.13). Inkremen 1 sebagai produk inti juga dievaluasi pengawas. | 3.6.4 |
| 3.13 | Uji terima dinilai bagaimana? | Jumlah skenario lulus dibanding jumlah skenario per peran; diterima bila semua skenario setiap peran sesuai harapan. Bila staf tidak hadir, pengawas menjalankan skenario dan itu dilaporkan sebagai keterbatasan. | 3.7 |
| 3.14 | Empat ukuran perbandingan apa saja? | Keterlacakan tindakan ke orang, penolakan aksi di luar hak, cakupan audit, pemulihan penghapusan. Masing-masing persentase, Persamaan 3.1-3.4. | Tabel 3.4 |
| 3.15 | Kenapa kriteria 100%? | Ditetapkan peneliti sebagai batas keberhasilan. Satu unit pengamatan yang gagal berarti kendali tidak bekerja pada kasus itu. Bukan angka baku NIST. | 3.8 |
| 3.16 | Bagaimana kalau sistem baru menolak semua aksi? | Aksi yang diizinkan juga diuji sebagai pengimbang, sehingga penolakan menyeluruh tidak dihitung sebagai keberhasilan. | 3.8 |
| 3.17 | Lima skenario apa saja, dan dari mana? | Progres keliru lalu dikembalikan; staf mengubah data di luar bidang; membuka proyek yang tidak ditugaskan; CS mengubah nominal; CS menghapus pembayaran lalu dipulihkan. Disusun dari pola basis data dan keterangan pengawas. | 3.8 |
| 3.18 | Data historis dibandingkan dengan hasil skenario? | Tidak. Data historis hanya menggambarkan kondisi awal. Yang dibandingkan adalah hasil skenario yang sama pada dua salinan sistem. | 3.8 |
| 3.19 | Jadwalnya realistis? | Setiap inkremen dua minggu: satu minggu rancang dan implementasi, satu minggu uji dan perbaikan. Kunjungan menyesuaikan perusahaan. | Tabel 3.7 |
| 3.20 | Kenapa subjek, lokasi, dan peralatan tidak punya subbab sendiri? | Panduan 3.4.3 hanya mewajibkan hal tersebut dijelaskan; susunan subbab diserahkan ke penulis dan pembimbing. Bab 3 disusun satu subbab per tahap Gambar 3.1, seperti skripsi pengembangan lanjut sebelumnya di perusahaan yang sama. Tipe dan strategi ada di pembuka bab, subjek dan kunjungan di 3.4, lingkungan uji dan peralatan di 3.6.2. Jadwal tetap di akhir sesuai Panduan 3.8.2. | Panduan hlm. 40-41, 71 |

### Bab 4 Analisis Kebutuhan

| No | Pertanyaan | Jawaban inti | Dasar |
|---|---|---|---|
| 4.1 | Tabel 4.1 hak akses saat ini dari mana? | Diturunkan dari kode pembatasan akses dan dinyatakan sesuai oleh pengawas (A5.2). | 4.1.1 |
| 4.2 | Pengendalian apa yang sudah ada? | Autentikasi per akun, pembatasan aksi per peran di peladen, pemisahan data per perusahaan, dan audit sejak Agustus 2026 yang bersifat *best effort* dan belum mencakup progres dan foto. | 4.1.1 |
| 4.3 | Kenapa tiga proses itu yang dimodelkan? | Ketiganya memuat titik terjadinya kedua masalah: pelaporan progres, pencatatan pembayaran, koreksi dan penghapusan. | 4.1.2 |
| 4.4 | *As-is* sudah divalidasi? | Ya, dinyatakan sesuai oleh pengawas pada kunjungan 1 (A5.1). | 4.1.2 |
| 4.5 | Apa itu *issue register*? | Tabel masalah berisi bukti, penyebab, dan dampak (Dumas, et al., 2018). Penyebab dipisah antara keterbatasan sistem dari kode dan prosedur dari wawancara. | Tabel 4.2 |
| 4.6 | Kenapa pola 53 progres bertanggal maju dan 19 variasi nama tahap tidak ditangani? | Penyebabnya uji coba atau salah input (A2.6), dan variasi nama tahap adalah masalah kualitas data di luar kedua masalah utama. | 4.2 |
| 4.7 | Bagaimana heuristik diterapkan? | *Initiate*: tujuan kinerja kualitas, dibatasi keinginan perusahaan tanpa pemeriksaan orang kedua. *Design*: setiap isu dipasangkan dengan heuristik dan kontrol (Tabel 4.3). *Evaluate*: kualitatif bersama pengawas 26 Oktober. | 4.3 |
| 4.8 | *Control addition* menambah waktu. Bagaimana di sini? | Tambahannya ditanggung sistem (pemeriksaan hak dan pencatatan otomatis), sehingga langkah kerja staf tidak bertambah. | 4.3 |
| 4.9 | Kenapa staf boleh menghapus data staf lain? | Pilihan perusahaan pada tahap *evaluate* demi fleksibilitas (A7.11, A7.12), memperbarui keterangan kunjungan 1 (A3.2, A5.6). Pencegahan tetap lewat pembatasan bidang (peran); kesalahan antarstaf ditangani *log* aktivitas dan pemulihan. | 4.3 paragraf akhir |
| 4.10 | Apa yang berubah dari *as-is* ke *to-be*? | Urutan kerja lapangan tidak berubah. Yang berubah: akun perorangan, pemeriksaan hak peran di setiap aksi, *log* aktivitas nilai lama-baru, hapus sementara yang dapat dipulihkan pengawas. | Tabel 4.4 |
| 4.11 | Progres masih langsung terbit? | Ya, sesuai keterangan pengawas (A2.2, A5.5). Bedanya, setiap perubahan kini tercatat sebagai riwayat. | 4.4 |
| 4.12 | Kenapa pengawas tidak boleh merangkap peran operasional? | Supaya pihak yang membaca log dan memulihkan data tidak bisa mengubah data operasional, dan staf yang mengubah data tidak bisa membaca atau menghapus log yang merekamnya. | 4.5 paragraf akhir |
| 4.13 | Siapa membuat proyek baru dan mengisi data proyek? | Proyek baru oleh pengawas (A7.5). Klaster, unit, jadwal oleh CS; progres dan dokumentasi oleh tim teknis (A7.6). | Tabel 4.6 |
| 4.14 | Kenapa penolakan aksi juga dicatat? | ASVS 7.1.3 mensyaratkan kegagalan kendali akses dicatat; catatan ini juga dipakai menghitung ukuran penolakan. | KF-06 |
| 4.15 | 30 pasangan itu dari mana? | Tabel 4.9, sepuluh entitas: progres 4, foto 3, pembayaran 4, kepemilikan unit 3, proyek 3, klaster 3, unit 3, jadwal pembangunan 3, akun staf 3, hak peran atas fitur 1. Foto tidak punya operasi ubah; pulihkan hanya pada entitas yang dihapus sementara; hak peran atas fitur hanya diubah. | Tabel 4.9 |
| 4.16 | Sekarang audit *best effort*. Usulannya? | KNF-02: operasi dan catatan audit berhasil atau gagal bersama. Bila pencatatan gagal, aksi dibatalkan. | KNF-02, UC03 4a |
| 4.17 | Data lama diperlakukan bagaimana? | Akun admin dinonaktifkan, bukan dihapus, setelah 12 akun perorangan dibuat; data lama tetap dapat diubah sesuai bidang; riwayat progres mulai dari nilai saat migrasi; audit lama dibiarkan dengan nilai lama kosong; *trigger* total pembayaran mengabaikan baris terhapus. | Tabel 4.10 |
| 4.18 | Kenapa masa simpan 30 hari? | Pilihan perusahaan (A7.10). Pengawas butuh pemulihan karena kesalahan sering baru disadari beberapa hari kemudian (A3.3). 90 hari ditimbang, tetapi dikhawatirkan memberatkan basis data. Nilainya dapat diubah pengawas (KF-09). | 4.6.2 paragraf akhir |
| 4.19 | Setelah 30 hari bagaimana? | Data terhapus dimusnahkan. Untuk data pribadi pembeli, pemusnahan mengikuti UU PDP Pasal 43 dan 44. Log tetap tersimpan. | 4.6.2 |
| 4.20 | Kenapa *use case* hanya enam dan aktor tiga? | Hanya fungsi baru atau yang berubah yang digambarkan. Direksi, owner, dan pembeli hanya membaca seperti sebelumnya. Fungsi lama tetap dibatasi peran dan dicatat dalam *log* aktivitas (KF-03, KF-04, KF-05). | 4.7.1 |
| 4.21 | Pengecualian di *use case scenario* dipakai untuk apa? | Menjadi sumber kasus uji penolakan dan skenario uji terima, misalnya tim teknis menghapus pembayaran (UC05 2a). | 2.2.10.2, 4.7.2 |
| 4.22 | Matriks penelusuran dilengkapi kapan? | Kode kasus uji ditambahkan pada tahap pengujian setiap inkremen. | 4.8 |

---

## Bagian 3. Pertanyaan dari sisi penelitian

| No | Pertanyaan | Jawaban inti | Dasar |
|---|---|---|---|
| P1 | Apa kontribusi penelitian ini? | Contoh penerapan akun per staf, pemisahan tugas, dan jejak audit melalui pengembangan lanjut pada sistem perumahan yang sudah berjalan, beserta empat ukuran kemampuan pengendalian yang diturunkan dari NIST dan OWASP untuk membandingkan sistem sebelum dan sesudah. | 1.4 no. 4 |
| P2 | Ini skripsi SI atau sekadar menambah fitur? | Fitur diturunkan dari analisis proses bisnis (BPMN *as-is*, *issue register*, rancangan ulang heuristik, *to-be*), divalidasi pemilik proses, lalu dibuktikan dengan perbandingan kemampuan pengendalian. Itu urutan yang diminta B.1.1.4. | Bab 3, Panduan B.1.1.4 |
| P3 | Bagaimana menjamin data wawancara valid? | Satu narasumber yang memegang keseluruhan alur, ditriangulasi dengan bukti sistem; model dikonfirmasi dalam daur wawancara; pertanyaan konfirmasi diajukan setelah pertanyaan terbuka. | 3.4 |
| P4 | Peneliti juga pengembang dan penguji. Objektif? | Status lulus atau gagal dihasilkan pelari uji, bukan penilaian peneliti; uji terima dijalankan staf per peran dan direkam; skenario perbandingan diturunkan dari pola basis data. | 3.8.3, 3.9 |
| P5 | Hasilnya bisa digeneralisasi? | Tidak secara statistik; ini studi kasus satu sistem. Yang dapat dipakai ulang adalah polanya: matriks hak akses dua lapis, pasangan entitas-operasi untuk cakupan audit, dan cara membuktikan integrasi. | 1.4 no. 5 |
| P6 | Kenapa tidak mengukur efisiensi atau penurunan kesalahan? | Hasil tidak dipakai di produksi, jadi tidak ada data pemakaian sesudah pengembangan. Batasan 7 menyatakan yang diukur adalah efektivitas pada skenario yang diuji. Ini juga memisahkan lingkup dari penelitian Dama. | 1.5 no. 2 dan 7 |
| P7 | Hasil perbandingan sudah bisa ditebak. Apa gunanya? | Diakui di naskah. Perbandingan bukan untuk menunjukkan keunggulan, tetapi membuktikan kendali yang dirancang benar-benar bekerja pada skenario setara, termasuk tidak menolak aksi yang diizinkan. | 3.8 paragraf akhir |
| P8 | Lingkungan uji, bukan produksi. Apa yang hilang? | Perilaku pengguna nyata dan beban produksi. Yang tetap terbukti: logika kendali pada kode dan data yang sama dengan produksi (salinan teranonimkan). | 1.5 no. 2, 3.3 |
| P9 | Bagaimana kalau waktu habis? | Dengan *incremental*, inkremen yang sudah selesai tetap utuh, terintegrasi, dan teruji. Inkremen 1 sudah menjawab M1. | 2.2.5 |
| P10 | Bagaimana kalau kunjungan 2 dan 3 tidak terjadi? | Jadwal sudah relatif terhadap pekerjaan (A7.13). Evaluasi inkremen tetap oleh pembimbing. Uji terima bisa dijalankan pengawas untuk peran yang tidak hadir dan dilaporkan sebagai keterbatasan. | 3.6.4, 3.7, Tabel 3.7 |
| P11 | Apa beda dengan Nabil dan Dama? | Nabil: proses penagihan dan pencatatan iuran lingkungan, dinilai dengan Value-Added Analysis dan ESIA. Dama: efisiensi sebelum-sesudah (TKMSI). Penelitian ini: pengendalian akses dan jejak audit pada panel admin dan *backend*, dinilai dengan kemampuan pengendalian, bukan efisiensi. | 1.5 no. 3 dan 9 |
| P12 | Kebutuhan bisa berubah. Bagaimana menyerapnya? | Analisis seluruh fitur di awal, lalu masukan evaluasi produk inti menjadi rencana inkremen berikutnya (Pressman, 2010). Contoh nyata: pembatasan "hapus data milik sendiri" dibatalkan setelah wawancara lanjutan. | 2.2.6, 4.3 |
| P13 | Teori di Bab 2 semuanya dipakai? | Ya. Setiap subbab dirujuk Bab 3 atau 4: kontrol NIST/OWASP ke Tabel 3.6 dan 4.3, BPMN dan heuristik ke 4.1-4.4, UML ke 4.7 dan 3.8.1, pengujian ke 3.8.3 dan 3.9. | Bab 3-4 |
| P14 | Semua sumber sudah dibaca? | Audit sitasi 13 Oktober mencocokkan klaim ke halaman sumber, dan 4 November butir yang tersisa dicek lagi ke PDF. Sisa satu: definisi SDLC McLeod dari foto halaman. | Komentar Bab 2 |
| P15 | Apa langkah setelah P1? | Inkremen 1 (dua minggu), evaluasi, inkremen 2, uji terima, perbandingan, Bab 5-7. | Tabel 3.7 |

---

## Bagian 4. Celah yang sebaiknya diakui lebih dulu

| No | Celah | Kemungkinan pertanyaan | Jawaban yang disiapkan |
|---|---|---|---|
| 1 | Pengawas mengelola akun sekaligus membaca log dan memulihkan data. Diskusi AC-5 NIST menganjurkan pengelola kendali akses tidak sekaligus mengelola audit. | "Bukankah pengawas bisa menutupi jejak?" | Pengawas tidak dapat mengubah atau menghapus log (KF-07), dan setiap pemulihan serta perubahan akun tercatat. Perusahaan hanya punya satu pemegang super admin (A7.3), jadi pemisahan penuh tidak mungkin; ini dicatat sebagai keterbatasan dan saran. |
| 2 | Hanya dua masalah, tepat di batas minimum Panduan. | "Apakah cukup?" | Keduanya berbukti data, kode, dan konfirmasi pengawas. Masalah ketiga gugur karena ditolak perusahaan. Minta arahan dosen. |
| 3 | Dua dari 29 heuristik dipilih tanpa tabel penyaringan. | "Heuristik lain kenapa tidak?" | Pemilihan mengikuti dimensi kualitas dan kecocokan dengan isu. Bila diminta, tambahkan tabel singkat heuristik berdimensi kualitas lain beserta alasan tidak dipakai. |
| 4 | *(Sudah tidak berlaku pada v4)* Tabel 4.9 sebelumnya menggabungkan proyek, klaster, unit, dan jadwal dalam satu baris. | "Itu empat entitas atau satu?" | Sudah dipecah menjadi baris terpisah pada naskah saat ini (proyek, klaster, unit, jadwal pembangunan masing-masing satu baris), sehingga jumlah pasangan menjadi 30, bukan 20. Tidak perlu dijawab ulang kecuali dosen menanyakan versi lama. |
| 5 | Kepemilikan unit dapat dihapus tetapi tidak dapat dipulihkan. | "Kalau kepemilikan terhapus, pembayarannya bagaimana?" | Pemulihan dibatasi pada progres, foto, dan pembayaran sesuai kebutuhan pengawas. Perlu dipastikan di rancangan inkremen 2 apakah penghapusan kepemilikan ikut dibatasi atau dijadikan hapus sementara. |
| 6 | Batas masa simpan 30 hari belum didefinisikan inklusif atau tidak. | "Hari ke-30 masih bisa dipulihkan?" | Akan ditetapkan di rancangan inkremen 2 dan menjadi nilai BVA (hari ke-29, ke-30, ke-31). |
| 7 | *Control addition* untuk hapus sementara dan pembatasan baca log tidak persis "pemeriksaan" menurut Dumas. | "Itu *control addition*?" | Heuristik hanya memberi arah perubahan (dimensi kualitas); bentuk kendalinya diambil dari kontrol NIST dan OWASP (2.2.9 paragraf akhir). Pembatasan baca log bisa juga dipandang sebagai hak minimum (AC-6). |
| 8 | Penghapusan sementara (*soft delete*) tidak bersumber pustaka. | "Rujukannya apa?" | Dasarnya kebutuhan pengawas (A3.3) dan nilai lama di jejak audit; bila diminta, cari sumber yang membahas *soft delete*. |
| 9 | Jadwal kunjungan 2 dan 3 belum pasti. | "Uji terimanya kapan?" | Menyesuaikan perusahaan (A7.13); kegiatan dijadwalkan relatif, dan evaluasi tidak bergantung penuh pada kunjungan. |
| 10 | Perubahan sejak persetujuan 6 Oktober: judul, 3 ke 2 masalah, 3 ke 2 inkremen, F3 dan F6 keluar, Heuristic Process Redesign masuk. | "Ini masih arah yang saya setujui?" | Sampaikan di awal bimbingan, sebelum ditanya, beserta alasan setiap perubahan. |

---

## Bagian 5. Fokus metode: pengambilan dan pengolahan data

Bagian ini untuk pertanyaan seperti "wawancaranya pakai metode dan *framework* apa", "pertanyaannya disusun dari mana", dan "datanya diolah bagaimana di Bab 4". Halaman yang disebut adalah halaman tercetak buku dan sudah dicek ke PDF pada 4 November 2026.

### 5.1 Peta singkat (hafalkan)

| Data | Jenis | Cara memperoleh | Diolah menjadi | Dipakai di |
|---|---|---|---|---|
| Salinan basis data 12 Oktober 2026 | Sekunder, dari sistem perusahaan | Skrip menghitung angka agregat (tanpa data pribadi) | Fakta dan indikasi pada Lampiran B; bukti di *issue register* | 1.1, Tabel 4.2 |
| Kode sumber dan dokumen sistem (DatabaseSchema.md, APISpecification.md, SystemArchitecture.md) | Sekunder | Penelaahan dokumen, dicocokkan dengan kode | Hak akses saat ini, pengendalian yang sudah ada, titik integrasi | Tabel 4.1, 4.1.1, Tabel 4.10 |
| Wawancara kunjungan 1 (A1-A6) | Primer | *Interview-based discovery* dengan lembar konfirmasi | Konfirmasi *as-is*, penyebab prosedural, pembagian tugas, arah perbaikan | 4.1-4.5 |
| Wawancara lanjutan 26 Oktober (A7) | Primer | Wawancara luring atas rancangan usulan | Peran, matriks hak akses, masa simpan, perlakuan data lama; tahap *evaluate* | 4.3, 4.5, 4.6 |

### 5.2 Metode dan *framework* wawancara

| No | Pertanyaan | Jawaban inti | Dasar |
|---|---|---|---|
| M1 | Wawancaranya pakai metode apa? | *Interview-based discovery*, yaitu salah satu dari tiga kelas metode penemuan proses menurut Dumas, et al. (2018): berbasis bukti, berbasis wawancara, dan berbasis lokakarya. | 2.2.7; Dumas bab 5 |
| M2 | *Framework*-nya apa? | Fase *process discovery* pada BPM *lifecycle* Dumas, et al. (2018): wawancara, susun model, konfirmasi ke narasumber sampai sesuai. Untuk menggali kebutuhan dipakai pertanyaan bebas konteks Gause dan Weinberg (disitasi dalam Pressman, 2010). | 2.2.7; Dumas hlm. 162, 169-170; Pressman hlm. 127-128 |
| M3 | Terstruktur, semi-terstruktur, atau tidak terstruktur? | Semi-terstruktur. Dumas menganjurkan memadukan bagian terstruktur (daftar pertanyaan untuk menguji dugaan) dan bagian bebas (narasumber menyampaikan hal lain). Di lembar, bagian terstruktur berupa daftar pertanyaan dan bagian bebas berupa kolom catatan. | 2.2.7, 3.6; Dumas hlm. 169-170 |
| M4 | Kenapa wawancara, bukan observasi atau kuesioner? | Metode berbasis bukti sudah dipakai lewat penelaahan basis data dan kode, yang lebih objektif. Wawancara melengkapinya karena memberi keterangan yang tidak tercatat sistem, misalnya siapa memakai akun dan alur pencocokan pembayaran di luar sistem. Kuesioner tidak cocok untuk penemuan proses, dan penggunanya hanya 12 staf. Observasi tidak dilakukan karena waktu kunjungan terbatas; ini keterbatasan. | 2.2.7, 3.6 |
| M5 | Kenapa narasumbernya pengawas? | Dumas mendefinisikan pakar domain sebagai orang yang paham betul cara proses dijalankan, bisa pelaksana, pemilik proses, atau manajer yang mengoordinasi pelaksana. Pengawas mengawasi ketiga perusahaan, memegang super admin, dan memantau audit (A7.3). Persetujuan model oleh pemilik proses juga menjadi akhir daur penemuan. | Dumas hlm. 161-162; 3.6 |
| M6 | Kenapa cuma satu narasumber? | Pengawas memegang keseluruhan alur ketiga perusahaan. Untuk mengurangi bias satu sudut pandang, keterangannya ditriangulasi dengan bukti yang tidak bergantung pada ingatan, yaitu basis data dan kode. Keterangan yang tidak cocok ditandai sebagai keterbatasan. | 3.4 |
| M7 | Arah penelusuran yang dipakai? | Arah maju, dari pemicu (pekerjaan lapangan, bukti bayar) sampai keluaran (data tampil ke pembeli). Dumas menyebut arah maju membantu memahami keputusan yang diambil di setiap tahap. | 3.6; Dumas hlm. 169 |
| M8 | Wawancara dilakukan berapa kali? | Dua kali: kunjungan 1 (21-23 Oktober, A1-A6) untuk kondisi saat ini, dan wawancara luring lanjutan 26 Oktober (A7) atas rancangan usulan. Wawancara lanjutan menggantikan tinjauan daring (A6.1) yang tidak terlaksana. | 3.3, Lampiran A |
| M9 | Kenapa rancangan usulan tidak dibawa ke kunjungan 1? | Supaya jawaban narasumber tentang kondisi saat ini tidak digiring oleh solusi peneliti. *To-be* disusun sesudahnya, lalu dibahas pada wawancara lanjutan. | 3.6, 3.7 |

### 5.3 Landasan penyusunan pertanyaan

| No | Pertanyaan | Jawaban inti | Dasar |
|---|---|---|---|
| Q1 | Pertanyaannya disusun dari mana? | Dari dua sumber. (1) Temuan penelaahan basis data dan kode, yang diubah menjadi dugaan untuk dikonfirmasi, sesuai fungsi bagian terstruktur menurut Dumas. (2) Unsur penemuan proses dan pertanyaan bebas konteks. Dasar setiap kelompok ada di Tabel 3.1 kolom "Dasar penyusunan". | Tabel 3.1; Dumas hlm. 170 |
| Q2 | Contoh pertanyaan dari temuan basis data? | A2.4 (lebih dari separuh progres pernah diubah), A2.6 (tanggal maju dan foto ganda), A3.5 (31 dari 37 penghapusan kurang dari sehari), A4.1-A4.3 (pernyataan masalah). | Lampiran A, Lampiran B |
| Q3 | Contoh dari unsur proses? | A1.1-A1.2 dan A1.5 (pelaku, aktivitas, masukan dan keluaran), A2.1 (alur dari lapangan sampai pembeli). Dumas meminta analis menanyakan masukan, keputusan, keluaran, dan ke mana hasil kerja diteruskan. | Tabel 3.1 baris A.1-A.2; Dumas hlm. 169 |
| Q4 | Kenapa ada pertanyaan tentang kesalahan dan penghapusan? | Narasumber cenderung menceritakan keadaan normal, sehingga keadaan pengecualian perlu ditanyakan khusus (A2.5, A3.1-A3.5). | 2.2.7; Tabel 3.1 baris A.2-A.3 |
| Q5 | Pertanyaan bebas konteks itu yang mana? | Kelompok pemangku kepentingan dan manfaat: A5.3 (bidang yang memakai sistem), A5.7 (pengelola akun), A3.4 (pembaca audit). Kelompok pemahaman persoalan dan keluaran yang baik: A3.3 (perlunya pemulihan dan masa simpan). Kelompok efektivitas komunikasi: isian kewenangan narasumber mewakili ketiga perusahaan di kepala lembar. | 2.2.7; Pressman hlm. 127-128 |
| Q6 | Kenapa A.5 ditanyakan paling akhir? | A.5 menunjukkan draf BPMN dan matriks dari peneliti. Diajukan setelah A.1-A.4 agar jawaban terbuka tidak terpengaruh draf. | 3.4 |
| Q7 | Pertanyaan wawancara lanjutan (A7) disusun dari mana? | Dari hal yang belum terjawab atau perlu diputuskan saat menyusun *to-be* dan matriks: pembaca log, pemegang super admin, jumlah staf, pembuat proyek, pengisi tiap data, penugasan, pemulih, masa simpan, perlakuan data lama, hak atas data staf lain, dan jadwal. | Lampiran A bagian A.7 |
| Q8 | Ada uji coba instrumen? | Tidak ada uji coba formal. Lembar disusun 7 Oktober, ditambah butir dari temuan basis data 12 Oktober, lalu ditambah A1.5 dan A5.7 serta disamakan dengan Lampiran A proposal bersama revisi Bu Faiz pada 18 Oktober. Jawab jujur bila ditanya. | Riwayat di kepala Lembar Konfirmasi |

### 5.4 Pelaksanaan dan pencatatan

| No | Pertanyaan | Jawaban inti | Dasar |
|---|---|---|---|
| L1 | Instrumennya apa? | Lembar konfirmasi (Lampiran A), ditambah panduan wawancara berbahasa awam yang memberi urutan dan menandai pertanyaan utama. | 3.6; Panduan Wawancara Kunjungan 1 |
| L2 | Jawaban dicatat bagaimana? | Kunjungan 1: jawaban tertulis pada lembar dan disalin apa adanya ke Lampiran A; yang dirapikan hanya tanda baca. Wawancara lanjutan: jawaban dicatat peneliti, lalu dikonfirmasi ulang. Setiap jawaban diberi kode (A1.1 dst.) agar dapat dirujuk dari Bab 4. | Hasil Wawancara Kunjungan 1 dan Lanjutan |
| L3 | Itu wawancara atau kuesioner, kalau narasumber menulis jawabannya? | Lembar dipakai dalam sesi tatap muka mengikuti panduan; jawaban yang ditulis narasumber justru menjaga kata-kata narasumber tetap utuh. **Pastikan jawaban ini sesuai dengan yang terjadi saat kunjungan.** | 3.4 |
| L4 | Apa yang dilakukan bila jawaban bertentangan? | Ditanyakan ulang secara eksplisit. Contoh: A3.2 dan A5.6 (staf hanya menghapus data miliknya) diperbarui oleh A7.11-A7.12 (boleh data staf lain dalam bidang yang sama), dan naskah memakai jawaban terbaru dengan menyebut perubahannya. | 4.3 paragraf akhir |
| L5 | Etikanya bagaimana? | Izin perusahaan (A6.4), basis data dianonimkan sebelum dipakai, hanya di lingkungan uji, tidak dibagikan, nama anak perusahaan disamarkan, angka disajikan agregat. | 3.6 paragraf akhir, Lampiran B |

### 5.5 Pengolahan data basis data

| No | Pertanyaan | Jawaban inti | Dasar |
|---|---|---|---|
| D1 | Basis data diolah dengan apa? | Skrip Python membaca salinan basis data dan hanya mencetak jumlah, tanpa data pribadi. Hasilnya angka agregat di Lampiran B. | 3.4; `Alat/analisis_basis_data*.py` |
| D2 | "236 progres pernah diubah" dihitung bagaimana? | Membandingkan waktu pembuatan dan waktu perubahan terakhir setiap progres (perubahan lebih dari satu menit setelah dibuat). Ini fakta bahwa baris berubah, bukan bukti bahwa isinya salah. | Lampiran B; Temuan Basis Data bagian 2 |
| D3 | "99% audit atas nama akun admin" dari mana? | Penghitungan pelaku pada tabel catatan audit: 988 dari 1.001 catatan (4 Agustus-12 Oktober 2026). | Lampiran B |
| D4 | Fakta dan indikasi bedanya apa? | Fakta langsung terbaca dari data atau kode (misalnya 74 penghapusan permanen). Indikasi adalah pola yang mengarah pada kesalahan tetapi belum membuktikannya (31 dari 37 penghapusan kurang dari sehari). Indikasi tidak dipakai sebagai bukti kesalahan. | 3.4, Lampiran B, 4.2 |
| D5 | Kenapa ada dua salinan (29 Agustus dan 12 Oktober)? | Naskah memakai salinan 12 Oktober. Salinan 29 Agustus hanya dipakai untuk menunjukkan tren: penghapusan permanen 43 ke 74, perubahan tanpa nilai lama 141 ke 261. | 4.2 paragraf akhir |
| D6 | Data historis dibandingkan dengan hasil pengembangan? | Tidak. Data historis hanya menggambarkan kondisi awal; perbandingan memakai skenario yang sama pada dua salinan sistem. | 3.8 |

### 5.6 Pengolahan data di Bab 4

Alurnya mengikuti tujuh langkah subbab 3.5. Hafalkan bentuk "data masuk, diolah dengan apa, keluar apa".

| Langkah | Data masuk | Diolah dengan | Keluaran |
|---|---|---|---|
| 1. *As-is* | Penelaahan kode dan basis data, A1.x, A2.1, A1.5 | BPMN (OMG, 2013); daur wawancara, konfirmasi A5.1 | Gambar 4.1-4.3 |
| 2. Analisis masalah | Lampiran B, kode, A1.3, A1.4, A2.4, A3.1, A4.x | *Issue register* (Dumas, et al., 2018); penyebab dipisah sistem dan prosedur | Tabel 4.2 |
| 3. Rancangan ulang | Tabel 4.2, kontrol 2.2.3-2.2.4, A2.2 | *Heuristic Process Redesign*: *initiate*, *design*, *evaluate* | Tabel 4.3 |
| 4. *To-be* | Tabel 4.3, A7.x | BPMN | Tabel 4.4, Gambar 4.4-4.6 |
| 5. Peran dan matriks | A1.2, A5.3, A5.7, A7.1-A7.9 | Kontrol identitas unik, pemisahan tugas, hak minimum | Tabel 4.5, 4.6 |
| 6. Kebutuhan | Kolom perubahan Tabel 4.3, Tabel 4.6, A7.10-A7.12, temuan kode (*best effort*, hapus permanen) | Penurunan kebutuhan per perubahan proses | Tabel 4.7-4.10 |
| 7. Pemodelan kebutuhan | Tabel 4.7 | *Use case diagram* dan skenario (OMG, 2017; Pressman, 2010) | Gambar 4.7, Tabel 4.11-4.17, 4.18-4.19 |

| No | Pertanyaan | Jawaban inti | Dasar |
|---|---|---|---|
| B1 | Jawaban wawancara dianalisis dengan teknik apa? Tematik? | Ya, analisis tematik (Braun dan Clarke, 2006). Kode awal disusun teoretis dari kontrol pada subbab 2.2.3-2.2.4 (identitas unik, pemisahan tugas, hak minimum, pencatatan kejadian); tiga kode baru muncul dari data (kebijakan akun dari atasan, kebutuhan pemulihan, pengutamaan fleksibilitas kerja). Kode dikelompokkan jadi tema kondisi (T1-T4) dan faktor penyebab (F1-F5), lalu tiap tema dicocokkan ke bukti sistem dan dilabel fakta atau indikasi sebelum dituang ke *issue register*. | 3.4, 4.2, 2.2.8 |
| B2 | Bagaimana jawaban wawancara jadi kebutuhan? | Jawaban menentukan perubahan proses pada Tabel 4.3 dan isi matriks (Tabel 4.6). Setiap perubahan diturunkan menjadi KF, misalnya A7.9-A7.10 (masa simpan dan pemulihan) menjadi KF-09 dan KF-10, A7.8 (staf memegang proyek mana pun) menjadi dasar KF-04 tidak membatasi per proyek. | Tabel 4.3, 4.6, 4.8 |
| B3 | Kebutuhan divalidasi siapa? | *To-be* dan matriks dibahas bersama pengawas pada wawancara lanjutan, yang sekaligus menjadi tahap *evaluate*. Kriteria uji terima akan dikonfirmasi pengawas sebelum pelaksanaan. | 3.7, 3.9 |
| B4 | Apa bukti *as-is* benar? | Disusun dari kode dan basis data, lalu dinyatakan sesuai oleh pengawas (A5.1). Hak akses saat ini juga dinyatakan sesuai (A5.2). | 4.1.1, 4.1.2 |

### 5.7 Celah metode yang perlu disiapkan

| No | Celah | Saran |
|---|---|---|
| 1 | Nama narasumber, jabatan, tanggal, dan kewenangan mewakili di lembar asli kunjungan 1 masih kosong. | Minta pengawas melengkapi dan menandatangani lembar, atau siapkan bukti lain kunjungan (surat, foto, catatan bimbingan). Ini yang paling mungkin ditanyakan saat dosen meminta bukti wawancara. |
| 2 | Wawancara lanjutan 26 Oktober dicatat peneliti, tanpa lembar yang diisi narasumber. | Siapkan lembar A7 untuk dikonfirmasi atau ditandatangani pengawas pada kunjungan berikutnya. |
| 3 | Wawancara tidak disebut direkam. | Jawab jujur. Bila rekaman ada, sebutkan; bila tidak, andalkan jawaban tertulis kunjungan 1. |
| 4 | Cara anonimisasi basis data tidak tertulis di naskah maupun di folder Alat. | Siapkan jawaban: kolom apa saja yang disamarkan (nama, telepon, email, alamat, dan sebagainya) dan dengan cara apa. Bila diminta, tambahkan satu kalimat di 3.6. |
| 5 | Tabel 4.7 hanya mencantumkan kolom masalah, tanpa kode jawaban wawancara yang menjadi sumber setiap KF. | Bila dosen menanyakan asal setiap kebutuhan, jawab dengan rantai Tabel 4.3 dan 4.6 (B2). Pertimbangkan menambah kolom "Sumber" di Tabel 4.7. |
| 6 | Naskah tidak memakai istilah data primer dan sekunder. | Hafalkan peta 5.1. Bila diminta, tambahkan satu kalimat di 3.6. |
| 7 | Tidak ada observasi langsung dan tidak ada uji coba instrumen. | Akui sebagai keterbatasan; triangulasi dengan bukti sistem menjadi penggantinya. |
