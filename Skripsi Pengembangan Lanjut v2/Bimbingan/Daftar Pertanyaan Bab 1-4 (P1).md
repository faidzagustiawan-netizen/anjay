# Daftar Pertanyaan Bab 1-4 untuk Bimbingan P1

Acuan: proposal v3 per 4 November 2026 (commit d9249c6), dua masalah dan dua inkremen. Berkas ini menggantikan `Bahan Belajar Bimbingan - Tanya Jawab Baris per Baris.md` (16 Oktober), yang masih memuat tiga masalah dan fitur verifikasi progres.

Cara memakai:

1. Hafalkan Bagian 1 (pitch dan angka).
2. Latih Bagian 2 (isi naskah per bab) dan Bagian 3 (sisi penelitian) dengan menutup kolom jawaban.
3. Baca Bagian 4 sebelum berangkat. Celah di sana sebaiknya diakui lebih dulu, bukan menunggu ditemukan dosen.

Prinsip menjawab: (1) jawab langsung, (2) sebut dasarnya (data, kode jawaban wawancara, atau sumber), (3) akui batasnya. Bila kalimat memang lemah, jawab "Baik, Pak/Bu, akan saya perjelas di subbab ...", lalu catat.

---

## Bagian 1. Hafalan inti

### 1.1 Pitch satu menit

> PodoRukun Track sudah dipakai tiga anak perusahaan PT PodoRukun. Dari salinan basis data 12 Oktober 2026, kode sistem, dan wawancara dengan pengawas, saya menemukan dua masalah pengendalian. Pertama, setiap perusahaan memakai satu akun admin bersama untuk empat orang, yaitu tiga tim teknis dan satu CS, dengan hak ubah dan hapus di semua modul. Akibatnya pembagian tugas tidak ditegakkan dan tindakan tidak tertelusur ke orang. Kedua, perubahan progres dan foto tidak diaudit, perubahan pembayaran tidak menyimpan nilai lama, dan penghapusan bersifat permanen. Saya mengembangkan lanjut sistem tersebut dalam dua inkremen dengan model *incremental*: inkremen pertama berisi akun per staf, matriks hak akses, dan penugasan per proyek; inkremen kedua berisi jejak audit nilai lama dan nilai baru serta penghapusan yang dapat dipulihkan selama 30 hari. Hasilnya diuji dengan *white box*, *black box* terotomasi, dan uji terima per peran di lingkungan uji, lalu dibandingkan dengan sistem lama memakai empat ukuran kemampuan pengendalian.

### 1.2 Peta masalah, fitur, inkremen, ukuran

| Masalah | Fitur | Inkremen | KF | Ukuran perbandingan |
|---|---|---|---|---|
| M1 akun admin dipakai bersama | Akun per staf + matriks hak akses; penugasan staf per proyek | 1 | KF-01 s.d. KF-05 | Keterlacakan tindakan ke orang; penolakan aksi di luar hak |
| M2 perubahan dan penghapusan tidak tertelusur dan tidak dapat dipulihkan | Jejak audit nilai lama dan baru (termasuk riwayat progres); hapus sementara dan pemulihan; log hanya dibaca pengawas | 2 | KF-06 s.d. KF-11 | Cakupan audit; pemulihan penghapusan |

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
| 11 KF, 5 KNF, 7 *use case*, 20 pasangan entitas-operasi | Bab 4 |
| 4 ukuran, 5 skenario | Perbandingan (Tabel 3.4, subbab 3.10) |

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
| 1.4 | Dulu ada tiga masalah. Kenapa sekarang dua? | Masalah progres terbit tanpa pemeriksaan dikeluarkan karena perusahaan tidak menghendaki pemeriksaan orang kedua: menambah waktu dan sumber daya (A2.2, A2.3, A4.2, A5.5). Ini dicatat di Batasan 11. | 1.5 no. 11 |
| 1.5 | Dua masalah cukup? | Panduan mensyaratkan minimal dua masalah utama, dan keduanya punya bukti data, kode, dan konfirmasi pengawas. Saya mohon arahan Bapak bila dianggap perlu ditambah. | Panduan 2.5.1.2, B.1.1.4 |
| 1.6 | Kalau tidak ada keluhan pembeli dan tidak ada penghapusan disengaja, di mana urgensinya? | Urgensi bertumpu pada kemampuan pengendalian, bukan kerugian. Sistem belum menegakkan identitas unik, pemisahan tugas, hak minimum, dan isi minimum audit. Bukti hilang setiap kali data diubah, dan jumlahnya naik (penghapusan 43 ke 74, perubahan tanpa nilai lama 141 ke 261 dalam enam minggu). | 4.2 paragraf akhir |
| 1.7 | Kenapa M2 disebut risiko pengendalian, bukan kesalahan? | Penyebab 74 penghapusan tidak dapat dipastikan. Pengawas menduga uji coba atau salah input (A3.5). Saya tidak mengklaim ada kesalahan, hanya bahwa jejaknya tidak ada. | 1.1, 4.2 |
| 1.8 | Apa hubungannya dengan UU PDP? | Pembayaran termasuk data pribadi pembeli. Pasal 31 mewajibkan perekaman pemrosesan data pribadi; tanpa nilai lama dan jejak penghapusan, kewajiban itu sulit dibuktikan. Kepatuhan menyeluruh tidak dinilai (Batasan 10). | 1.1, 2.2.4, 1.5 no. 10 |
| 1.9 | Apa beda dengan penelitian terdekat? | Majid, Santoso dan Siswanto (2026) membatasi mandor per unit dan menyimpan riwayat laporan, tetapi tidak membahas nilai lama-baru maupun pemulihan, dan sistemnya baru. Penelitian ini mengerjakan akun per staf, hak per peran dan proyek, jejak audit, dan pemulihan pada sistem yang sudah berjalan. | 1.1, 2.1 |
| 1.10 | Kenapa akun per orang saja tidak cukup? | Selama setiap akun memegang hak yang sama, tim teknis tetap bisa menghapus pembayaran. Identitas unik harus dipasangkan dengan pembatasan per peran dan proyek. | 1.1, Tabel 4.2 kolom dampak |
| 1.11 | Kenapa inkremen 1 lebih dulu? | Jejak audit membutuhkan identitas perorangan. Tanpa akun per staf, audit hanya mencatat nama akun bersama. | 1.1 setelah Tabel 1.1, Tabel 4.18 |
| 1.12 | RM mana dijawab bab mana? | RM1 Bab 4, RM2 Bab 5, RM3 dan RM4 Bab 6. | 1.6, 3.11 |
| 1.13 | Manfaat bagi pembeli kalau hasilnya tidak dipakai di produksi? | Manfaat ditulis bersyarat "apabila hasil pengembangan diterapkan". Penelitian hanya menyediakan hasil yang teruji sebagai bahan keputusan perusahaan. | 1.4 no. 1 dan 3, 1.5 no. 2 |
| 1.14 | Kenapa direksi dan owner tidak diubah? | Mereka hanya melihat data dan tidak perlu membaca log (A7.2). Masalah terjadi pada peran yang menulis data. | 1.5 no. 4 |
| 1.15 | Aplikasi pembeli di luar lingkup, tetapi diuji. Kenapa? | Penghapusan sementara mengubah data yang dibaca aplikasi pembeli. Antarmuka pemrograman yang dibacanya diuji agar data terhapus tidak tampil (KNF-04). | 1.5 no. 3, Tabel 4.9 |

### Bab 2 Landasan Kepustakaan

| No | Pertanyaan | Jawaban inti | Dasar |
|---|---|---|---|
| 2.1 | Kenapa penelitian terdahulu dibagi dua kelompok? | Kelompok A menunjukkan masalah serupa di sistem perumahan. Kelompok B menyediakan pola RBAC dan pencatatan aktivitas dari bidang lain yang belum ada di kelompok A. | 2.1 |
| 2.2 | Celahnya apa? | (1) Penelitian perumahan menerapkan kendali akses pada sistem baru tanpa membahas akun bersama dan penelusuran perubahan. (2) Penelitian yang sudah mencatat aktivitas menerapkannya pada sistem baru, sedangkan satu-satunya penguatan sistem berjalan (Mary dan Febriyani, 2025) belum mencatat tindakan admin. | 2.1 paragraf akhir |
| 2.3 | Apa yang diambil dari setiap penelitian? | Majid: pembatasan per penugasan. Asrofi: uji per peran. Dewi dan Asmunin: isi log. Mary dan Febriyani: penilaian sebelum-sesudah. Suharso dan Rahman: preseden *incremental*. | Tabel 2.1 kolom kegunaan |
| 2.4 | Kenapa teori Lehman? | Menjelaskan bahwa sistem tipe E harus terus diadaptasi dan kompleksitasnya naik, sehingga pengembangan lanjut harus terintegrasi dan disertai uji regresi. | 2.2.2 |
| 2.5 | Kenapa NIST SP 800-53, bukan ISO 27001? | Hanya tiga kontrol akses (IA-2, AC-5, AC-6) dan isi audit (AU-3) yang dipakai, dan NIST menyediakan prosedur penilaian (SP 800-53A) untuk menguji pemenuhan kontrol. Saya tidak mengklaim kepatuhan standar secara utuh. | 2.2.3, 2.2.4, Tabel 3.5 |
| 2.6 | OWASP ASVS dipakai level berapa? | Tidak memakai level. Hanya persyaratan yang langsung menjadi kasus uji: 4.1.1, 4.1.3, 4.1.5, 4.2.1, 7.1.3, 7.1.4, 7.3.3. | 2.2.3, 2.2.4 |
| 2.7 | Penugasan per proyek itu masih RBAC? | Peran membatasi aksi, penugasan membatasi data proyek yang dapat diakses. Pembatasan kedua mengikuti ASVS 4.2.1 (perlindungan dari akses ke data pihak lain) dan pola Majid. Jadi RBAC dengan pembatasan lingkup data, bukan RBAC murni. | 4.5 paragraf akhir |
| 2.8 | Apa beda pemisahan tugas statis dan dinamis? | Statis: satu orang tidak boleh memegang dua peran yang bertentangan; di sini pengawas tidak boleh merangkap peran operasional (KF-02). Pemisahan dinamis (verifikasi progres) dikeluarkan bersama masalah lama. | 4.5, Tabel 4.6 catatan 3 |
| 2.9 | Kenapa audit harus dilindungi? | Log yang disimpan biasa rentan dimanipulasi (Regueiro, et al., 2021) dan ASVS 7.3.3 mensyaratkan perlindungan. Di sini log tidak dapat diubah atau dihapus melalui aplikasi (KF-08). | 2.2.4 |
| 2.10 | Kenapa BPMN masih dipakai padahal pakai heuristik? | BPMN adalah notasi, heuristik adalah metode rancangan ulang. Heuristik menggantikan BPI/ESIA, bukan BPMN. Heuristik butuh model *as-is* sebagai objek; *lane* menunjukkan masalah pembagian tugas; skenario hasil heuristik harus dimodelkan sebagai *to-be* untuk dievaluasi pengawas; dan BPMN *to-be* menjadi cakupan skenario uji terima (ISTQB). | 2.2.8, 2.2.9, 3.9 |
| 2.11 | Kenapa tidak memakai Value-Added Analysis seperti Nabil? | VVA mengukur efisiensi (aktivitas tanpa nilai tambah). Tujuan kinerja penelitian ini kualitas, dan *control addition* justru menambah pemeriksaan sehingga jumlah aktivitas tidak turun. Dumas mencatat pemeriksaan dapat dianggap tanpa nilai tambah bila tujuannya biaya. | 2.2.9 paragraf akhir |
| 2.12 | Kenapa hanya dua dari 29 heuristik? | Keduanya menargetkan dimensi kualitas dan langsung sesuai dengan isu: tanggung jawab bersama (M1) dan tidak adanya kendali atas perubahan (M2). Lihat juga Bagian 4 no. 3. | 2.2.9 |
| 2.13 | Kenapa memilih *incremental*, bukan *waterfall*? | *Waterfall* pembanding terdekat karena kebutuhan sudah jelas. Alasan utama: satu pengembang dengan tenggat tetap, keadaan yang menurut Pressman membuat *incremental* sangat berguna, karena inkremen yang selesai tetap utuh dan teruji. Alasan kedua: produk inti dievaluasi sebelum inkremen berikutnya. | Tabel 2.2 |
| 2.14 | Kenapa bukan *prototyping*, RAD, Scrum? | *Prototyping*: kebutuhan sudah relatif jelas dan pengguna tidak dapat terlibat berulang. RAD: butuh tim khusus. Scrum/XP: tanpa tim dan pemilik produk. *Spiral*: tidak menuntut analisis risiko formal. | Tabel 2.2 |
| 2.15 | Berorientasi objek atau terstruktur, kenapa? | Berorientasi objek, karena fitur berpusat pada objek dan hubungannya (pengguna, peran, penugasan, catatan audit) yang harus dihubungkan dengan objek lama, dan pertanyaan rancangannya adalah siapa boleh berbuat apa, bukan cara data mengalir (Pressman, 2010). | 2.2.10 |
| 2.16 | Kenapa *white box* hanya tiga fungsi? | Ketiganya menentukan boleh tidaknya aksi dan terekam tidaknya aksi. Cabang penolakan jarang terpicu pada pemakaian biasa sehingga bisa lolos dari *black box*. | Tabel 3.2, Batasan 8 |
| 2.17 | V(G) itu apa? | Kompleksitas siklomatis, batas atas jumlah jalur independen; V(G) = E - N + 2, diperiksa dengan V(G) = P + 1. Setiap jalur satu kasus uji. | 2.2.11 |
| 2.18 | Contoh EP dan BVA di kasus ini? | EP: kombinasi peran, aksi, proyek, misalnya tim teknis menghapus pembayaran (kelas tidak sah). BVA: batas masa simpan 30 hari, diuji di sekitar batas tersebut. Lihat Bagian 4 no. 6. | 2.2.12, 3.8.3 |
| 2.19 | Kenapa uji terima berupa skenario, bukan kuesioner? | Yang diuji adalah perilaku yang dapat diamati, termasuk penolakan aksi. Penolakan tidak terbukti dari tingkat persetujuan pengguna. | 2.2.13 |
| 2.20 | Profil perusahaan dari mana? | Dari kode sistem, Bab 1, dan wawancara. Nama anak perusahaan disamarkan. Profil dari proposal Nabil tidak disalin. | 2.2.1 |

### Bab 3 Metodologi Penelitian

| No | Pertanyaan | Jawaban inti | Dasar |
|---|---|---|---|
| 3.1 | Tipe penelitian apa, dan apa syaratnya? | Implementatif, pengembangan lanjut. Syaratnya sistem berbasis perangkat lunak sudah dipakai dalam proses bisnis dan ada sedikitnya dua masalah yang dapat diperbaiki. | 3.1, Panduan B.1.1.4 |
| 3.2 | Berapa tahap, dan mana yang diulang? | Sebelas tahap. Empat tahap pertama sekali; perancangan, implementasi, pengujian, evaluasi inkremen diulang dua kali; lalu uji terima, perbandingan, kesimpulan. Titik henti: belah ketupat "inkremen terakhir?". | 3.2, Gambar 3.1 |
| 3.3 | Kenapa hanya satu narasumber? | Pengawas memegang super admin, mengawasi ketiga perusahaan, dan memantau audit (A7.3). Keterangannya ditriangulasi dengan basis data dan kode, sesuai anjuran Dumas memadukan metode penemuan. Keterangan yang tidak dapat dicocokkan ditandai sebagai keterbatasan. | 3.6 |
| 3.4 | Kenapa draf *as-is* dibawa, tetapi *to-be* tidak? | *As-is* disusun dari bukti sistem dan perlu dikonfirmasi. *To-be* tidak dibawa agar tidak menggiring jawaban. Bagian A.5 juga ditanyakan setelah A.1-A.4. | 3.6 |
| 3.5 | Arah maju itu apa? | Penelusuran dari pemicu (pekerjaan lapangan, bukti bayar) sampai keluaran (data tampil ke pembeli) (Dumas, et al., 2018). | 3.6, 2.2.7 |
| 3.6 | Bagaimana etika datanya? | Izin perusahaan (A6.4), salinan dianonimkan, hanya di lingkungan uji, tidak dibagikan, tidak di repositori publik, nama anak perusahaan disamarkan. | 3.6 paragraf akhir |
| 3.7 | Tujuh langkah analisis kebutuhan? | *As-is*, *issue register*, heuristik, *to-be*, aktor dan matriks, kebutuhan, *use case*. | 3.7 |
| 3.8 | Integrasi dibuktikan bagaimana? | Migrasi dijalankan pada salinan data lama, lalu jumlah baris, relasi, dan total pembayaran per kepemilikan dibandingkan sebelum dan sesudah. Fungsi lama diuji ulang. | 3.8.2, KNF-03, KNF-05 |
| 3.9 | Kenapa platform tidak dipilih ulang? | Fitur dibangun di dalam sistem yang berjalan. Pemeriksaan hak dan audit harus berada di layanan dan basis data yang sama dengan data yang dilindungi. | 3.8.2 |
| 3.10 | Kapan inkremen dinyatakan selesai? | Seluruh kasus uji *white box* dan *black box* lulus pada pelari uji, lalu inkremen dievaluasi (pembimbing; inkremen 1 juga oleh pengawas). | 3.8.3, 3.8.4 |
| 3.11 | Kalau ada kasus uji gagal? | Kode diperbaiki dan kasus diuji ulang sampai lulus, di dalam tahap pengujian. Tidak ada cabang terpisah di Gambar 3.1. | 3.8.3 |
| 3.12 | Kenapa ada evaluasi oleh pembimbing? | Supaya setiap inkremen tetap dievaluasi walaupun jadwal kunjungan perusahaan mundur (A7.13). Inkremen 1 sebagai produk inti juga dievaluasi pengawas. | 3.8.4 |
| 3.13 | Uji terima dinilai bagaimana? | Jumlah skenario lulus dibanding jumlah skenario per peran; diterima bila semua skenario setiap peran sesuai harapan. Bila staf tidak hadir, pengawas menjalankan skenario dan itu dilaporkan sebagai keterbatasan. | 3.9 |
| 3.14 | Empat ukuran perbandingan apa saja? | Keterlacakan tindakan ke orang, penolakan aksi di luar hak, cakupan audit, pemulihan penghapusan. Masing-masing persentase, Persamaan 3.1-3.4. | Tabel 3.4 |
| 3.15 | Kenapa kriteria 100%? | Ditetapkan peneliti sebagai batas keberhasilan. Satu unit pengamatan yang gagal berarti kendali tidak bekerja pada kasus itu. Bukan angka baku NIST. | 3.10 |
| 3.16 | Bagaimana kalau sistem baru menolak semua aksi? | Aksi yang diizinkan juga diuji sebagai pengimbang, sehingga penolakan menyeluruh tidak dihitung sebagai keberhasilan. | 3.10 |
| 3.17 | Lima skenario apa saja, dan dari mana? | Progres keliru lalu dikembalikan; staf mengubah data di luar bidang; membuka proyek yang tidak ditugaskan; CS mengubah nominal; CS menghapus pembayaran lalu dipulihkan. Disusun dari pola basis data dan keterangan pengawas. | 3.10 |
| 3.18 | Data historis dibandingkan dengan hasil skenario? | Tidak. Data historis hanya menggambarkan kondisi awal. Yang dibandingkan adalah hasil skenario yang sama pada dua salinan sistem. | 3.10 |
| 3.19 | Jadwalnya realistis? | Setiap inkremen dua minggu: satu minggu rancang dan implementasi, satu minggu uji dan perbaikan. Kunjungan menyesuaikan perusahaan. | Tabel 3.7 |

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
| 4.9 | Kenapa staf boleh menghapus data staf lain? | Pilihan perusahaan pada tahap *evaluate* demi fleksibilitas (A7.11, A7.12), memperbarui keterangan kunjungan 1 (A3.2, A5.6). Pencegahan tetap lewat bidang dan proyek; kesalahan antarstaf ditangani audit dan pemulihan. | 4.3 paragraf akhir |
| 4.10 | Apa yang berubah dari *as-is* ke *to-be*? | Urutan kerja lapangan tidak berubah. Yang berubah: akun perorangan, pemeriksaan hak peran dan proyek di setiap aksi, audit nilai lama-baru, hapus sementara yang dapat dipulihkan pengawas. | Tabel 4.4 |
| 4.11 | Progres masih langsung terbit? | Ya, sesuai keterangan pengawas (A2.2, A5.5). Bedanya, setiap perubahan kini tercatat sebagai riwayat. | 4.4 |
| 4.12 | Kenapa pengawas tidak boleh merangkap peran operasional? | Supaya pihak yang membaca log dan memulihkan data tidak bisa mengubah data operasional, dan staf yang mengubah data tidak bisa membaca atau menghapus log yang merekamnya. | 4.5 paragraf akhir |
| 4.13 | Siapa membuat proyek baru dan mengisi data proyek? | Proyek baru oleh pengawas (A7.5). Klaster, unit, jadwal oleh CS; progres dan dokumentasi oleh tim teknis (A7.6). | Tabel 4.6 |
| 4.14 | Kenapa penolakan aksi juga dicatat? | ASVS 7.1.3 mensyaratkan kegagalan kendali akses dicatat; catatan ini juga dipakai menghitung ukuran penolakan. | KF-07 |
| 4.15 | 20 pasangan itu dari mana? | Tabel 4.8: progres 4, foto 3, pembayaran 4, kepemilikan 3, proyek-klaster-unit-jadwal 3, akun-peran-penugasan 3. Foto tidak punya operasi ubah; pulihkan hanya pada entitas yang dihapus sementara. Lihat Bagian 4 no. 4. | Tabel 4.8 |
| 4.16 | Sekarang audit *best effort*. Usulannya? | KNF-02: operasi dan catatan audit berhasil atau gagal bersama. Bila pencatatan gagal, aksi dibatalkan. | KNF-02, UC03 4a |
| 4.17 | Data lama diperlakukan bagaimana? | Akun admin dinonaktifkan, bukan dihapus, setelah 12 akun perorangan dibuat; data lama tetap dapat diubah sesuai bidang dan proyek; riwayat progres mulai dari nilai saat migrasi; audit lama dibiarkan dengan nilai lama kosong; *trigger* total pembayaran mengabaikan baris terhapus. | Tabel 4.10 |
| 4.18 | Kenapa masa simpan 30 hari? | Pilihan perusahaan (A7.10). Pengawas butuh pemulihan karena kesalahan sering baru disadari beberapa hari kemudian (A3.3). 90 hari ditimbang, tetapi dikhawatirkan memberatkan basis data. Nilainya dapat diubah pengawas (KF-10). | 4.6.2 paragraf akhir |
| 4.19 | Setelah 30 hari bagaimana? | Data terhapus dimusnahkan. Untuk data pribadi pembeli, pemusnahan mengikuti UU PDP Pasal 43 dan 44. Log tetap tersimpan. | 4.6.2 |
| 4.20 | Kenapa *use case* hanya tujuh dan aktor tiga? | Hanya fungsi baru atau yang berubah yang digambarkan. Direksi, owner, dan pembeli hanya membaca seperti sebelumnya. Fungsi lama tetap dibatasi peran, penugasan, dan audit (KF-03, KF-05, KF-06). | 4.7.1 |
| 4.21 | Pengecualian di *use case scenario* dipakai untuk apa? | Menjadi sumber kasus uji penolakan dan skenario uji terima, misalnya tim teknis menghapus pembayaran (UC05 2a). | 2.2.10.2, 4.7.2 |
| 4.22 | Matriks penelusuran dilengkapi kapan? | Kode kasus uji ditambahkan pada tahap pengujian setiap inkremen. | 4.8 |

---

## Bagian 3. Pertanyaan dari sisi penelitian

| No | Pertanyaan | Jawaban inti | Dasar |
|---|---|---|---|
| P1 | Apa kontribusi penelitian ini? | Contoh penerapan akun per staf, pemisahan tugas, dan jejak audit melalui pengembangan lanjut pada sistem perumahan yang sudah berjalan, beserta empat ukuran kemampuan pengendalian yang diturunkan dari NIST dan OWASP untuk membandingkan sistem sebelum dan sesudah. | 1.4 no. 4 |
| P2 | Ini skripsi SI atau sekadar menambah fitur? | Fitur diturunkan dari analisis proses bisnis (BPMN *as-is*, *issue register*, rancangan ulang heuristik, *to-be*), divalidasi pemilik proses, lalu dibuktikan dengan perbandingan kemampuan pengendalian. Itu urutan yang diminta B.1.1.4. | Bab 3, Panduan B.1.1.4 |
| P3 | Bagaimana menjamin data wawancara valid? | Satu narasumber yang memegang keseluruhan alur, ditriangulasi dengan bukti sistem; model dikonfirmasi dalam daur wawancara; pertanyaan konfirmasi diajukan setelah pertanyaan terbuka. | 3.6 |
| P4 | Peneliti juga pengembang dan penguji. Objektif? | Status lulus atau gagal dihasilkan pelari uji, bukan penilaian peneliti; uji terima dijalankan staf per peran dan direkam; skenario perbandingan diturunkan dari pola basis data. | 3.8.3, 3.9 |
| P5 | Hasilnya bisa digeneralisasi? | Tidak secara statistik; ini studi kasus satu sistem. Yang dapat dipakai ulang adalah polanya: matriks hak akses dua lapis, pasangan entitas-operasi untuk cakupan audit, dan cara membuktikan integrasi. | 1.4 no. 5 |
| P6 | Kenapa tidak mengukur efisiensi atau penurunan kesalahan? | Hasil tidak dipakai di produksi, jadi tidak ada data pemakaian sesudah pengembangan. Batasan 9 menyatakan yang diukur adalah kemampuan pengendalian pada skenario. Ini juga memisahkan lingkup dari penelitian Dama. | 1.5 no. 2 dan 9 |
| P7 | Hasil perbandingan sudah bisa ditebak. Apa gunanya? | Diakui di naskah. Perbandingan bukan untuk menunjukkan keunggulan, tetapi membuktikan kendali yang dirancang benar-benar bekerja pada skenario setara, termasuk tidak menolak aksi yang diizinkan. | 3.10 paragraf akhir |
| P8 | Lingkungan uji, bukan produksi. Apa yang hilang? | Perilaku pengguna nyata dan beban produksi. Yang tetap terbukti: logika kendali pada kode dan data yang sama dengan produksi (salinan teranonimkan). | 1.5 no. 2, 3.3 |
| P9 | Bagaimana kalau waktu habis? | Dengan *incremental*, inkremen yang sudah selesai tetap utuh, terintegrasi, dan teruji. Inkremen 1 sudah menjawab M1. | 2.2.5 |
| P10 | Bagaimana kalau kunjungan 2 dan 3 tidak terjadi? | Jadwal sudah relatif terhadap pekerjaan (A7.13). Evaluasi inkremen tetap oleh pembimbing. Uji terima bisa dijalankan pengawas untuk peran yang tidak hadir dan dilaporkan sebagai keterbatasan. | 3.8.4, 3.9, Tabel 3.7 |
| P11 | Apa beda dengan Nabil dan Dama? | Nabil: proses penagihan dan pencatatan iuran lingkungan, dinilai dengan Value-Added Analysis dan ESIA. Dama: efisiensi sebelum-sesudah (TKMSI). Penelitian ini: pengendalian akses dan jejak audit pada panel admin dan *backend*, dinilai dengan kemampuan pengendalian, bukan efisiensi. | 1.5 no. 3 dan 9 |
| P12 | Kebutuhan bisa berubah. Bagaimana menyerapnya? | Analisis seluruh fitur di awal, lalu masukan evaluasi produk inti menjadi rencana inkremen berikutnya (Pressman, 2010). Contoh nyata: pembatasan "hapus data milik sendiri" dibatalkan setelah wawancara lanjutan. | 2.2.6, 4.3 |
| P13 | Teori di Bab 2 semuanya dipakai? | Ya. Setiap subbab dirujuk Bab 3 atau 4: kontrol NIST/OWASP ke Tabel 3.5 dan 4.3, BPMN dan heuristik ke 4.1-4.4, UML ke 4.7 dan 3.8.1, pengujian ke 3.8.3 dan 3.9. | Bab 3-4 |
| P14 | Semua sumber sudah dibaca? | Audit sitasi 13 Oktober mencocokkan klaim ke halaman sumber, dan 4 November butir yang tersisa dicek lagi ke PDF. Sisa satu: definisi SDLC McLeod dari foto halaman. | Komentar Bab 2 |
| P15 | Apa langkah setelah P1? | Inkremen 1 (dua minggu), evaluasi, inkremen 2, uji terima, perbandingan, Bab 5-7. | Tabel 3.7 |

---

## Bagian 4. Celah yang sebaiknya diakui lebih dulu

| No | Celah | Kemungkinan pertanyaan | Jawaban yang disiapkan |
|---|---|---|---|
| 1 | Pengawas mengelola akun sekaligus membaca log dan memulihkan data. Diskusi AC-5 NIST menganjurkan pengelola kendali akses tidak sekaligus mengelola audit. | "Bukankah pengawas bisa menutupi jejak?" | Pengawas tidak dapat mengubah atau menghapus log (KF-08), dan setiap pemulihan serta perubahan akun tercatat. Perusahaan hanya punya satu pemegang super admin (A7.3), jadi pemisahan penuh tidak mungkin; ini dicatat sebagai keterbatasan dan saran. |
| 2 | Hanya dua masalah, tepat di batas minimum Panduan. | "Apakah cukup?" | Keduanya berbukti data, kode, dan konfirmasi pengawas. Masalah ketiga gugur karena ditolak perusahaan. Minta arahan dosen. |
| 3 | Dua dari 29 heuristik dipilih tanpa tabel penyaringan. | "Heuristik lain kenapa tidak?" | Pemilihan mengikuti dimensi kualitas dan kecocokan dengan isu. Bila diminta, tambahkan tabel singkat heuristik berdimensi kualitas lain beserta alasan tidak dipakai. |
| 4 | Tabel 4.8 menggabungkan proyek, klaster, unit, dan jadwal dalam satu baris, padahal tabel ini penyebut cakupan audit. | "Itu empat entitas atau satu?" | Digabung karena perlakuannya sama (buat, ubah, hapus, tanpa pemulihan). Bila dianggap mengecilkan penyebut, baris dipecah dan jumlah pasangan dihitung ulang. |
| 5 | Kepemilikan unit dapat dihapus tetapi tidak dapat dipulihkan. | "Kalau kepemilikan terhapus, pembayarannya bagaimana?" | Pemulihan dibatasi pada progres, foto, dan pembayaran sesuai kebutuhan pengawas. Perlu dipastikan di rancangan inkremen 2 apakah penghapusan kepemilikan ikut dibatasi atau dijadikan hapus sementara. |
| 6 | Batas masa simpan 30 hari belum didefinisikan inklusif atau tidak. | "Hari ke-30 masih bisa dipulihkan?" | Akan ditetapkan di rancangan inkremen 2 dan menjadi nilai BVA (hari ke-29, ke-30, ke-31). |
| 7 | *Control addition* untuk hapus sementara dan pembatasan baca log tidak persis "pemeriksaan" menurut Dumas. | "Itu *control addition*?" | Heuristik hanya memberi arah perubahan (dimensi kualitas); bentuk kendalinya diambil dari kontrol NIST dan OWASP (2.2.9 paragraf akhir). Pembatasan baca log bisa juga dipandang sebagai hak minimum (AC-6). |
| 8 | Penghapusan sementara (*soft delete*) tidak bersumber pustaka. | "Rujukannya apa?" | Dasarnya kebutuhan pengawas (A3.3) dan nilai lama di jejak audit; bila diminta, cari sumber yang membahas *soft delete*. |
| 9 | Jadwal kunjungan 2 dan 3 belum pasti. | "Uji terimanya kapan?" | Menyesuaikan perusahaan (A7.13); kegiatan dijadwalkan relatif, dan evaluasi tidak bergantung penuh pada kunjungan. |
| 10 | Perubahan sejak persetujuan 6 Oktober: judul, 3 ke 2 masalah, 3 ke 2 inkremen, F3 dan F6 keluar, Heuristic Process Redesign masuk. | "Ini masih arah yang saya setujui?" | Sampaikan di awal bimbingan, sebelum ditanya, beserta alasan setiap perubahan. |
