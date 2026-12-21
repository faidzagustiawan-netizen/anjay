# Bahan Belajar Ujian — Skripsi v2 Bab 1–6

Disusun 18 Desember 2026 dari `Proposal/Draf Bab 1.md` sampai `Draf Bab 6.md`. Bahan lama yang masih berguna: `Bahan Belajar Bimbingan - Tanya Jawab Baris per Baris.md` dan `Daftar Pertanyaan Bab 1-4 (P1).md` (khusus Bab 1–4 versi P1; sebagian sudah usang karena Bab 3 dan Bab 4 direvisi).

Cara pakai:
1. Hafalkan Bagian 1 sampai bisa diucapkan tanpa membaca (±1 menit).
2. Pahami Bagian 2 sampai bisa menggambar rantainya di kertas kosong.
3. Hafalkan angka di Bagian 3 seperlunya; cukup tahu urutan besarnya dan asal datanya.
4. Latih Bagian 4 dan 5 dengan menutup jawaban, menjawab lisan, lalu mencocokkan.

---

## 1. Ringkasan satu menit

> PodoRukun Track adalah sistem informasi progres konstruksi yang sudah dipakai tiga anak perusahaan PT PodoRukun. Dari salinan basis data 12 Oktober 2026, kode sumber, dan wawancara dengan pengawas, saya menemukan dua masalah. Pertama, satu akun admin dipakai bersama oleh empat orang per perusahaan, yaitu tiga tim teknis dan satu CS, dengan hak yang sama, sehingga pembagian tugas tidak ditegakkan dan tindakan tidak dapat ditelusuri ke orang. Kedua, perubahan dan penghapusan data tidak tertelusur dan tidak dapat dipulihkan: 58% progres pernah diubah tanpa catatan, dan 74 pembayaran terhapus permanen.
>
> Saya mengembangkan modul pengelolaan aktivitas pengguna dengan model *incremental* dua inkremen. Inkremen 1 memberi akun per staf dan matriks hak akses 13 fitur yang dapat diatur pengawas. Inkremen 2 menambah *log* aktivitas dengan nilai lama dan nilai baru melalui *trigger* basis data, serta hapus sementara dengan masa simpan 30 hari yang dapat dipulihkan pengawas.
>
> Hasilnya, 598 kasus uji *white box* dan *black box* lulus seluruhnya, cakupan *log* aktivitas 39 dari 39 pasangan entitas dan operasi, dan data lama tetap utuh sesudah migrasi. Inkremen 1 diterima pengawas tanpa perubahan. Evaluasi inkremen 2, uji penerimaan, dan analisis perbandingan dilaksanakan pada kunjungan ketiga.

---

## 2. Benang merah (harus bisa digambar)

```
Masalah (Bab 1, Tabel 1.1)
  M1 akun bersama           M2 perubahan/hapus tak tertelusur & tak pulih
   │                           │
Analisis tematik (Bab 4.2, Tabel 4.2)
  T1, T2 + F1, F2            T3, T4 + F3, F4        (F5 = penjelas)
   │                           │
Heuristic Process Redesign (Tabel 4.4)
  split responsibilities     control addition
  NIST IA-2, AC-5, AC-6      NIST AU-3, ASVS 7.1.4, 7.3.3, hapus sementara
   │                           │
Kebutuhan (Tabel 4.8)
  KF-01..04                  KF-05..10
   │                           │
Inkremen 1 (Bab 5.1)         Inkremen 2 (Bab 5.2)   ← 2 bergantung pada 1
   │                           │
Uji (Bab 6.1/6.2): white box + black box + regresi
   │                           │
Ukuran perbandingan (Tabel 3.5)
  Keterlacakan K_T           Cakupan log C_A
  Penolakan aksi P_A         Pemulihan P_H
```

Pemetaan RM ke bab:
- RM 1 (kondisi dan faktor penyebab) dijawab Bab 4.2 (Tabel 4.2 dan *issue register* Tabel 4.3).
- RM 2 (pengembangan yang kompatibel) dijawab Bab 5 (termasuk Tabel 5.4 dan 5.10 sebagai bukti data lama utuh).
- RM 3 (efektivitas) dijawab Bab 6: pengujian, uji penerimaan, analisis perbandingan, pembahasan efektivitas.

Pemetaan ke *design science research* (Peffers): identifikasi masalah = identifikasi, pengumpulan data, analisis permasalahan; tujuan solusi = analisis kebutuhan per inkremen; perancangan, pengembangan, demonstrasi = pengembangan inkremen; evaluasi = uji penerimaan dan perbandingan; komunikasi = naskah. Pengujian per inkremen = evaluasi **formatif**; uji penerimaan dan perbandingan = evaluasi **sumatif**; semuanya **artifisial** karena di lingkungan uji (Venable dkk., 2016).

---

## 3. Angka yang perlu diingat

| Kelompok | Angka | Letak |
|---|---|---|
| Salinan basis data | 12 Oktober 2026 (pembanding: 29 Agustus 2026) | Bab 1, 3.2 |
| Akun admin | 5 akun; 3 akun operasional (satu per perusahaan) | Tabel 4.3 |
| Data diisi akun admin | 410 progres, 2.324 foto, 1.488 pembayaran (398, 2.292, 1.469 lewat 3 akun operasional) | Tabel 4.3 |
| *Log* lama (`audit_logs`) | 1.001 catatan, 988 (99%) atas nama admin; hanya pembayaran, penjualan, pengguna | Tabel 4.3 |
| Progres diubah | 236 dari 410 (58%) tanpa catatan | Tabel 4.2, 4.3 |
| Pembayaran | 261 perubahan tanpa nilai lama (naik dari 141); 74 hapus permanen (naik dari 43) | Bab 4.2 |
| Pola hapus cepat | 31 dari 37 terhapus < 1 hari; 18 diikuti pembayaran baru dalam 24 jam | Bab 4.2 |
| Pemakai per akun | 4 orang per perusahaan (1 CS + 3 tim teknis); kebutuhan 12 akun | Bab 1, 5.1.5 |
| Matriks rinci | 13 fitur, 45 sakelar per peran operasional, aksi L/T/U/H | Tabel 5.1 |
| Cakupan *log* | 11 entitas, 39 pasangan entitas–operasi | Tabel 4.9 |
| *Trigger* | `pr_catat_aktivitas` pada 14 tabel; `pr_kunci_log` mengunci `activity_logs` | Tabel 5.8 |
| Masa simpan | 30 hari (data terhapus dan *log*); dapat diubah 1–365 hari; tugas terjadwal 01.00 | 4.6.2, 5.2.3.3 |
| Uji inkremen 1 | 509 = 43 *white box* (6 fungsi) + 33 per KF + 433 sakelar/regresi dsb.; lulus 1 Des 2026 | Tabel 6.1 |
| Uji inkremen 2 | 598 = 22 *white box* (4 fungsi) + 26 per KF + 41 cakupan *log* + 509 regresi; lulus 17 Des 2026 | Tabel 6.20 |
| V(G) | F1 4, F2 5, F3 18, F4 3, F5 5, F6 8; F7 9, F8 3, F9 3, F10 7 | Tabel 6.2, 6.21 |
| Migrasi | 13.478 baris di 18 tabel; 0 baris tanpa induk di 28 relasi; 309 kepemilikan total pembayaran sama | Tabel 5.4, 5.10 |
| Evaluasi inkremen 1 | 15 Des 2026; 16 skenario demo sesuai; diterima tanpa perubahan | Tabel 5.5 |
| Jadwal kegiatan | Kunjungan 1: 21–23 Okt; wawancara lanjutan: 26 Okt; kunjungan 2: 15 Des (evaluasi inkremen 1 + wawancara inkremen 2) | Bab 3.4, 5 |

---

## 4. Tanya jawab per bab

### Bab 1 Pendahuluan

**T: Apa masalah penelitian Anda dalam satu kalimat?**
J: Akun admin dipakai bersama sehingga tindakan tidak tertelusur ke orang dan pembagian tugas tidak ditegakkan, serta perubahan dan penghapusan data tidak tercatat dan tidak dapat dipulihkan.

**T: Kenapa tidak cukup hanya membuat akun per orang?**
J: Selama setiap akun memegang hak yang sama, staf CS tetap bisa mengubah progres dan tim teknis tetap bisa menghapus pembayaran. Identitas unik (IA-2) harus disertai pemisahan tugas (AC-5) dan hak minimum (AC-6). Karena itu inkremen 1 berisi akun per staf **dan** matriks hak akses.

**T: Apa arti "pengelolaan aktivitas pengguna" pada judul?**
J: Definisi operasional di akhir 1.1: (1) membatasi fitur sesuai peran lewat akun per staf dan matriks hak akses; (2) mencatat perubahan dan penghapusan beserta pelaku, waktu, nilai lama, nilai baru; (3) memulihkan data terhapus. Kata "pengguna", bukan "admin", karena peran admin diganti tim teknis dan CS.

**T: Kalau perusahaan belum pernah rugi, di mana urgensinya?**
J: Urgensi tidak bertumpu pada bukti kerugian, tetapi pada kemampuan pengendalian: kontrol IA-2, AC-5, AC-6, AU-3 belum terpenuhi, bukti hilang setiap kali data diubah atau dihapus, dan kejadiannya terus bertambah (hapus permanen 43 → 74, ubah tanpa nilai lama 141 → 261 dalam ±1,5 bulan). Selain itu, UU 27/2022 Pasal 31 mewajibkan perekaman pemrosesan data pribadi, dan pembayaran termasuk data pribadi pembeli. M2 ditulis sebagai risiko pengendalian, bukan keluhan.

**T: Kebaruan penelitian Anda apa?**
J: Penelitian SI perumahan sebelumnya membangun sistem baru dan tidak membahas akun bersama maupun penelusuran perubahan. Majid, Santoso dan Siswanto (2026) paling dekat (RBAC + riwayat laporan) tetapi tidak menyimpan nilai lama–nilai baru dan tidak memulihkan data. Penelitian ini menggabungkan akun per staf, hak per peran, *log* nilai lama–baru, dan pemulihan dalam satu modul pada **sistem yang sudah berjalan**.

**T: Kenapa penugasan per proyek tidak dikerjakan?**
J: Pengawas menyatakan staf dapat memegang proyek mana pun sesuai kebutuhan (A7.8). Pembatasan cukup per bidang lewat peran, ditambah pembatasan per perusahaan yang sudah ada (batasan no. 4).

**T: Kalau staf tetap saling meminjamkan akun, apa gunanya?**
J: Itu di luar kendali perangkat lunak (batasan no. 9). Ukuran keterlacakan mengasumsikan satu akun dipakai satu staf, dan asumsinya ditulis terbuka di 3.8. Faktor F1 (atasan tidak mewajibkan akun per orang) dijawab dengan rekomendasi kebijakan di Bab 7, bukan dengan fitur.

### Bab 2 Landasan Kepustakaan

**T: Kenapa NIST SP 800-53, bukan ISO 27001?**
J: NIST menyediakan katalog kontrol yang rinci per kode (IA-2, AC-5, AC-6, AU-3) sehingga bisa diturunkan langsung menjadi kebutuhan dan ukuran. Saya **tidak mengklaim** memenuhi NIST secara utuh; hanya kontrol yang disebut yang dipakai, dan kriteria 100% adalah operasionalisasi saya, bukan angka NIST (3.8).

**T: Apa peran OWASP ASVS?**
J: Sumber kasus uji: kendali akses di sisi peladen, hak minimum, aman saat galat (4.1.1, 4.1.3, 4.1.5, 4.2.1), serta isi dan perlindungan *log* (7.1.3, 7.1.4, 7.3.3).

**T: Kenapa *incremental*, bukan *waterfall*?**
J: Tabel 2.2 membandingkan prasyarat enam model dengan keadaan kasus. *Waterfall* pembanding terdekat karena kebutuhan sebagian besar jelas, tetapi alurnya linear sehingga tidak ada penyerahan, integrasi, dan pengujian per bagian, serta tidak ada evaluasi produk inti sebelum fitur berikutnya. Alasan utama *incremental*: satu pengembang dengan tenggat tetap, keadaan yang menurut Pressman membuat model ini sangat berguna; bila waktu habis, inkremen yang sudah selesai tetap utuh dan teruji. Alasan kedua: evaluasi produk inti (inkremen 1) dapat mengubah rencana inkremen 2, dan memang terjadi (Tabel 5.6).

**T: Kenapa bukan *prototyping*, RAD, Scrum, *spiral*?**
J: *Prototyping*: kebutuhan sudah relatif jelas dan pengguna tidak bisa ditemui berulang. RAD: butuh tim khusus dan dukungan manajemen. Scrum/XP: tidak ada tim dan *product owner*. *Spiral*: skala tidak menuntut analisis risiko formal per putaran.

**T: Apa hubungan hukum Lehman dengan penelitian Anda?**
J: PodoRukun Track adalah sistem tipe E. *Continuing growth*: fungsi harus bertambah (modul ini). *Increasing complexity*: fitur baru harus menyatu dengan struktur yang ada, itulah alasan pencatatan dipasang di basis data dan regresi dijalankan.

**T: Analisis tematik dan *interview-based discovery* dipakai di mana?**
J: *Interview-based discovery* untuk wawancara kunjungan 1 (Tabel 3.1). Analisis tematik mengolah jawaban menjadi tema kondisi (T1–T4) dan faktor penyebab (F1–F5) di Tabel 4.2. Kode awal deduktif dari kontrol NIST, kode baru induktif (kebijakan atasan, kebutuhan pemulihan, fleksibilitas kerja).

**T: Kenapa ada FURPS?**
J: Untuk memberi kategori mutu pada kebutuhan nonfungsional (Tabel 4.10), misalnya KNF-02 *Reliability*, KNF-03 sampai KNF-05 *Supportability*. Bukan klaim standar mutu menyeluruh.

**T: Rumus kompleksitas siklomatis?**
J: V(G) = E − N + 2 dan V(G) = P + 1. Keduanya harus sama; nilai V(G) = jumlah jalur independen = jumlah kasus uji minimum. Contoh F1 `authorizeFeature`: N 8, E 10, P 3, sehingga 10 − 8 + 2 = 4 dan 3 + 1 = 4.

### Bab 3 Metodologi

**T: Jelaskan Gambar 3.1.**
J: Dua belas tahap. Empat tahap awal sekali jalan (identifikasi masalah, studi literatur, pengumpulan data, analisis permasalahan). Lima tahap diulang per inkremen dalam bingkai putus-putus (analisis kebutuhan, perancangan, implementasi, pengujian, evaluasi). Dua titik keputusan: (1) diterima pengawas? kalau belum, ulangi dari tahap terdampak; (2) inkremen terakhir? kalau belum, lanjut ke analisis kebutuhan inkremen berikutnya. Sesudah itu uji penerimaan, analisis perbandingan, penarikan kesimpulan. Titik henti jelas.

**T: Narasumber hanya satu orang (pengawas). Bukankah bias?**
J: Diakui di 3.4. Dikendalikan tiga cara: (1) triangulasi dengan basis data dan kode; (2) setiap tema diberi status fakta atau indikasi; (3) masalah dasar rancangan hanya bertumpu pada tema berstatus fakta (M1: T1, T2, F2; M2: T3, F3, F4). F1 dan F5 yang berstatus indikasi hanya penjelas. Pengawas juga mewakili ketiga perusahaan dan memantau *log*.

**T: Anda pengembang, penguji, sekaligus peneliti. Bagaimana objektivitasnya?**
J: Seluruh kasus uji dijalankan otomatis oleh Vitest, jadi lulus/gagal ditentukan pelari uji, ada tangkapan layar terminal. Evaluasi inkremen dinilai pengawas, uji penerimaan dijalankan staf per peran dan direkam.

**T: Kenapa kriteria lulus 100%? Bukankah sistem lama pasti kalah?**
J: Setiap unit pengamatan yang gagal berarti kendali tidak bekerja pada kasus itu, jadi ambang di bawah 100% tidak bermakna. Benar, nilai rendah sistem lama sudah dapat diduga dari strukturnya; perbandingan **tidak** dimaksudkan menunjukkan keunggulan, tetapi membuktikan kendali benar-benar bekerja pada skenario setara, **termasuk tidak menolak aksi yang diizinkan** (aksi sah ikut diuji sebagai pengimbang).

**T: Sebutkan empat ukuran dan rumusnya.**
J: K_T = A_P / A × 100% (aksi tercatat atas identitas perorangan). P_A = T_D / T × 100% (aksi terlarang yang ditolak). C_A = O_L / O × 100% (pasangan entitas–operasi dengan catatan lengkap). P_H = H_P / H × 100% (penghapusan dalam masa simpan yang pulih dengan isi dan relasi utuh).

**T: Apa bedanya kasus uji pemulihan, UT-03, dan skenario perbandingan keempat? Bukankah tumpang tindih?**
J: Tabel 3.7. Pelaksana berbeda (Vitest / pengawas / peneliti), versi sistem berbeda (baru / baru / lama dan baru), cakupan berbeda (batas masa simpan / alur normal / alur kesalahan utuh), hal yang dibuktikan berbeda (fungsi benar / diterima pengguna / hapus permanen tidak terjadi lagi), jenis evaluasi formatif vs sumatif.

**T: Bagaimana efektivitas disimpulkan?**
J: 3.9. Faktor penyebab ditelusuri menurut jenisnya. Faktor sistem (F2, F3) dan prosedur yang dapat ditopang sistem (F4) ditelusuri sampai kebutuhan, kasus uji, skenario uji penerimaan, ukuran perbandingan, dan penilaian pengawas. Modul efektif atas faktor itu bila kebutuhannya lulus uji, skenarionya diterima, dan ukurannya 100%. Faktor organisasi (F1, F5) tidak bisa diatasi perangkat lunak, jadi dijawab rekomendasi kebijakan.

**T: Kenapa platform tidak dipilih ulang?**
J: Pengembangan lanjut di dalam sistem berjalan. Pemeriksaan hak dan pencatatan *log* harus satu layanan dan satu basis data dengan data yang dilindungi. Teknologi lain justru memisahkan fitur dari data dan kode lama (3.6.3).

### Bab 4 Analisis Kebutuhan

**T: Bedakan tema kondisi dan faktor penyebab.**
J: Kondisi = apa yang terjadi (T1 tindakan tak terkait orang, T2 pembagian tugas tak ditegakkan, T3 riwayat hilang, T4 kesalahan disadari belakangan sedangkan data tak bisa kembali). Faktor = mengapa terjadi (F1 atasan tidak mewajibkan akun per orang, F2 satu peran operasional, F3 *log* belum lengkap dan hapus permanen, F4 progres diperbarui di catatan yang sama, F5 utamakan fleksibilitas).

**T: Jenis faktor?**
J: Sistem: F2, F3. Prosedur: F1, F4 (F4 dapat ditopang sistem). Organisasi: F5.

**T: Kenapa staf boleh menghapus data staf lain? Bukankah melanggar hak minimum?**
J: Itu pilihan perusahaan (A7.11, A7.12) pada tahap *evaluate*. Tugas di dalam satu bidang dikerjakan bersama, jadi batas hak minimum ditarik per bidang, bukan per staf. Di dalam bidang, pencegahan diganti dua kendali sesudah kejadian: *log* untuk menemukan, pemulihan untuk memperbaiki. Ini pertukaran fleksibilitas vs kualitas pada *Devil's Quadrangle*.

**T: Kenapa tidak ada pemeriksaan progres oleh orang kedua (verifikasi)?**
J: Perusahaan menolaknya karena menambah waktu dan sumber daya (A2.2). Karena itu kendali yang ditambahkan dijalankan sistem, tidak menambah langkah kerja manusia, dan F3 verifikasi lama dikeluarkan dari lingkup.

**T: Heuristik apa yang dipakai dan kenapa?**
J: *Split responsibilities* untuk M1 (memisah tanggung jawab tim teknis dan CS) dan *control addition* untuk M2 (menambah pencatatan, hapus sementara, perlindungan *log*). Keduanya menargetkan dimensi kualitas. Tambahan waktu dari *control addition* ditanggung sistem.

**T: Kenapa pengawas tidak boleh merangkap peran operasional (KF-02)?**
J: Pemisahan tugas statis: yang membaca *log* dan memulihkan tidak boleh sekaligus mengubah data operasional, dan staf yang mengubah data tidak bisa membaca atau menghapus *log* tindakannya. KF-02 adalah keputusan peneliti yang diturunkan dari A7.1, A7.6, A7.9 (ditandai ¹ di Tabel 4.8).

**T: Kenapa akun dinonaktifkan, bukan dihapus?**
J: Supaya catatan *log* lama tetap menunjuk akun pelakunya.

**T: Kenapa 39 pasangan?**
J: 8 entitas memiliki empat operasi (progres, pembayaran, kepemilikan unit, proyek, klaster, unit, jadwal, serah terima dan retensi) = 32. Ditambah foto 3 (buat, hapus, pulihkan; foto tidak diubah, tetapi dihapus dan diunggah ulang), akun staf 3 (buat, ubah, nonaktif; tanpa pulihkan), dan hak peran 1 (ubah saja, karena daftar peran dan fitur ditetapkan sistem). 32 + 3 + 3 + 1 = 39 pasangan dari 11 entitas.

**T: Kenapa masa simpan 30 hari?**
J: A7.10, dikonfirmasi B3.3. Kesalahan biasanya disadari beberapa hari kemudian (A3.3). Perusahaan sempat menimbang 90 hari tetapi memilih 30 agar data simpanan tidak terlalu banyak. Masa simpan dapat diubah pengawas.

**T: Apa itu KNF-02 dan kenapa penting?**
J: Aman saat galat: perubahan data dan catatan *log*-nya dalam satu transaksi. Kalau pencatatan gagal, aksi dibatalkan. Sistem lama sebaliknya, *log* "upaya terbaik" (gagal dicatat pun operasi jalan terus).

### Bab 5 Perancangan dan Implementasi

**T: Kenapa matriks berubah dari 6 modul × 2 aksi menjadi 13 fitur × 4 aksi?**
J: Uji coba menu Hak Akses menemukan tiga kekurangan: (1) mematikan baca pembayaran membuat daftar unit kosong karena dimuat satu permintaan; (2) hak tulis tidak bisa dipecah sehingga CS tidak bisa diizinkan mencatat tanpa sekaligus boleh menghapus; (3) satu modul mencampur beberapa jenis data. Perincian tidak mengubah pembagian bidang, masih dalam lingkup KF-03 dan KF-04, dan dipicu temuan uji, bukan permintaan perusahaan.

**T: Bagaimana mencegah hak khusus pengawas diberikan ke peran operasional?**
J: Dua lapis: validasi masukan di peladen, dan batasan `CHECK` pada tabel `role_permissions` yang hanya menerima peran `tim_teknis`/`cs` dan 13 fitur tersebut.

**T: Bagaimana hak ditegakkan?**
J: Di sisi peladen: setiap rute operasional (15 berkas rute) memanggil `authorizeFeature(fitur, aksi)`. Tampilan yang menyembunyikan tombol hanya kemudahan, bukan pengaman.

**T: Kenapa *log* dicatat dengan *trigger* basis data, bukan di kode aplikasi?**
J: Supaya semua perubahan tercatat tanpa mengubah rute lama satu per satu (rute inkremen 1 tidak diubah), tidak ada jalur yang terlewat, dan pencatatan berada dalam transaksi yang sama dengan perubahan data (KNF-02). Pelaku dikirim lewat konteks transaksi (`konteksAktor.js`).

**T: Kenapa hapus sementara memakai tabel arsip (`deleted_records`), bukan kolom `deleted_at`?**
J: Kolom `deleted_at` mengharuskan seluruh kueri lama diubah, termasuk aplikasi pembeli dan perhitungan total pembayaran; satu kueri terlewat akan menampilkan atau menghitung data terhapus. Dengan tabel arsip, baris benar-benar keluar dari tabel asal sehingga kueri lama, *trigger* `update_total_dibayar`, dan aplikasi pembeli tidak perlu diubah (KF-08, KNF-04).

**T: Bagaimana pemulihan menjaga relasi?**
J: Baris yang terhapus dalam satu aksi membentuk satu kelompok (misalnya progres beserta fotonya, kepemilikan beserta pembayarannya). `pulihkan` mengambil satu kelompok, menolak bila ada baris lewat masa simpan (410), mengurutkan dari induk ke anak, memasukkan kembali dengan identitas semula, dan membatalkan dengan pesan jelas bila induknya masih terhapus (galat 23503) atau identitas bentrok (23505). Sesudahnya progres unit dihitung ulang; total pembayaran dihitung ulang otomatis oleh *trigger* lama.

**T: Bagaimana *log* dilindungi?**
J: `pr_kunci_log` menolak `UPDATE` dan `DELETE` pada `activity_logs`. Pengecualiannya hanya untuk pemusnahan otomatis sesudah masa simpan dan pengosongan nilai saat data pribadi dimusnahkan (KF-10); tidak ada rute aplikasi yang menyalakannya.

**T: Bagaimana membuktikan kompatibilitas dengan data lama?**
J: Membandingkan salinan basis data sebelum dan sesudah migrasi: jumlah dan isi baris 18 tabel (13.478 sama), baris tanpa induk pada 28 relasi (0), total pembayaran per kepemilikan (309 sama). Ditambah regresi fungsi lama termasuk antarmuka aplikasi pembeli.

**T: Apa yang berubah di inkremen 2 akibat evaluasi inkremen 1?**
J: Tabel 5.6: cakupan diperluas 30 → 39 pasangan; pencatatan aksi yang ditolak dihapus (B2.6); masa simpan *log* 30 hari; kebutuhan utama jadi pencarian per unit; hapus sementara berlaku untuk semua entitas; relasi pemulihan mencakup foto; kebutuhan baru pemusnahan (KF-10). Ini bukti nyata manfaat model *incremental*.

**T: Akun perorangan untuk 12 staf sudah dibuat?**
J: Belum di lingkungan uji karena nama dan surel staf belum diperoleh. Peran diwakili akun uji, dan langkah penonaktifan akun lama didemokan (5.1.3.4).

### Bab 6 Pengujian

**T: Kenapa fungsi yang diuji *white box* jadi sepuluh padahal Tabel 3.3 hanya tiga?**
J: Satu keputusan pada Tabel 3.3 diwujudkan beberapa fungsi kode (3.6.4 sudah mengatur ini). Pemeriksaan hak = F1–F6; pembentukan *log* = F7; pemulihan = F8–F10.

**T: F3 `getTenantScope` dan F8 `authorize` dari sistem lama, kenapa diuji?**
J: F3 menentukan data perusahaan mana yang boleh diakses sesudah hak aksi diperiksa. F8 menjamin hanya pengawas yang dapat memulihkan.

**T: Kenapa V(G) F3 besar (18)?**
J: Banyak cabang pembatasan per perusahaan: data milik perusahaan staf, data milik pembeli, dan pengecualian perusahaan penguji, dengan kondisi majemuk yang dipecah menjadi simpul predikat sendiri.

**T: Teknik *black box* apa saja?**
J: Kasus uji per KF; *equivalence partitioning* untuk kombinasi peran × sakelar hak (menyala/mati) dan peran berhak tetap; *boundary value analysis* untuk batas masa simpan; regresi fungsi lama dan seluruh kasus inkremen 1.

**T: Cacat apa yang ditemukan?**
J: Inkremen 1: daftar unit kosong saat hak baca pembayaran mati; unggah berkas selalu ditolak (skema isian + hak unggah selalu cek progres). Inkremen 2: permintaan tertahan karena balasan *thenable*; `pr_catat_aktivitas` bentuk awal punya jalur tak tertempuh (17 predikat) lalu disusun ulang; status jadwal manual tidak tercatat (migrasi `0007`); ringkasan menu *log* tidak bermakna. Dua cacat sistem lama juga ditemukan (galat 500 kepemilikan tanpa tanggal; ubah progres sebagian mengembalikan nilai bawaan), menunjukkan *log* baru sudah membantu menemukan kesalahan.

**T: Pengujian membuktikan apa dan tidak membuktikan apa?**
J: Membuktikan fungsi benar terhadap rancangan (verifikasi). Kesesuaian dengan kebutuhan perusahaan dinilai di evaluasi inkremen dan uji penerimaan (validasi), sedangkan pengaruh terhadap keterlacakan dan pemulihan dinilai di analisis perbandingan.

---

## 5. Titik rawan yang mungkin ditanyakan penguji

1. **Masa simpan *log* 30 hari vs UU PDP Pasal 31.** KF-06 menyebut *log* tidak dapat dihapus siapa pun, tetapi tugas terjadwal menghapus catatan berumur > 30 hari. Jawaban: masa simpan *log* adalah keputusan perusahaan (B2.7, B2.8); "tidak dapat dihapus" berarti tidak melalui aplikasi atau oleh pengguna; UU PDP hanya dirujuk terbatas (batasan no. 8). Siapkan saran Bab 7: memperpanjang masa simpan *log* atau mengekspor *log* sebelum dimusnahkan.
2. **Satu narasumber yang juga pemegang hak *log*.** Lihat jawaban Bab 3.
3. **Efektivitas hanya di lingkungan uji.** Akui: evaluasi artifisial, batasan no. 2 dan 7. Efektivitas diukur pada skenario, bukan pada penurunan kesalahan operasional.
4. **Kepatuhan akun per staf.** Modul menyediakan, kepatuhan adalah kebijakan (batasan no. 9, F1).
5. **Pencatatan aksi yang ditolak tidak ada,** padahal OWASP ASVS 7.1.3 menyebut kegagalan kendali akses dicatat. Jawaban: dihapus atas pernyataan pengawas (B2.6); penolakan tetap ditegakkan KF-04 dan dibuktikan oleh ukuran P_A. Bisa jadi saran.
6. **Skenario demo D6 menyebut "penugasan"** padahal penugasan per proyek dikeluarkan dari lingkup. Siapkan penjelasan: yang dimaksud menu penugasan bawaan sistem lama yang hanya dilihat tim teknis, bukan fitur baru. **Cek kebenarannya di sistem sebelum ujian.**
7. **Sistematika Bab 3 di 1.6 masih menyebut "jadwal penelitian",** padahal subbab Jadwal Penelitian sudah dihapus dari Bab 3. Perbaiki naskah sebelum dikirim.
8. **Uji *white box* memakai basis data tiruan** (inkremen 1). Jawaban: agar hasil hanya bergantung pada kode; *black box* tetap memakai basis data salinan.
9. **Kenapa tidak ada uji kinerja dan penetrasi?** Batasan no. 6. *Trigger* menambah beban tulis, tetapi tidak diukur.
10. **Kriteria "efektif" diturunkan peneliti sendiri.** Akui terbuka (3.8): operasionalisasi peneliti, dengan dasar kontrol pada Tabel 3.6.

---

## 6. Bagian yang belum selesai dan cara menjawabnya

| Bagian | Status | Jawaban bila ditanya |
|---|---|---|
| 5.2.5 Evaluasi inkremen 2 | Menunggu demo ke pengawas | Prosedur sama dengan 5.1.5: skenario demo dari KF-05 sampai KF-10, pertanyaan evaluasi, kesimpulan penerimaan |
| 6.3 Uji penerimaan | Menunggu kunjungan 3 | Minimal satu tim teknis dan satu CS per perusahaan + pengawas; skenario per peran; tingkat penerimaan = skenario lulus / skenario per peran; diterima bila semua lulus |
| 6.4 Analisis perbandingan | Menunggu | Empat skenario kesalahan, dijalankan sekali pada sistem lama (akun admin bersama) dan baru (akun perorangan), direkam; empat ukuran |
| 6.5 Pembahasan efektivitas | Menunggu | Penelusuran faktor penyebab menurut jenis (3.9) |
| Bab 7 dan abstrak | Belum ditulis | Kesimpulan per RM; saran: menu Hak Akses lebih sederhana dengan contoh dampak, rekomendasi kebijakan akun per staf, perpanjangan masa simpan *log* |

Perkiraan hasil 6.4 yang wajar (jangan dipastikan sebelum dijalankan): sistem lama K_T rendah karena semua aksi atas akun admin, P_A 0% karena satu peran berhak semua, C_A rendah karena *log* lama hanya tiga entitas tanpa nilai lama, P_H 0% karena hapus permanen; sistem baru diharapkan 100% pada keempatnya.

---

## 7. Istilah: pakai dan hindari

| Pakai | Hindari | Alasan |
|---|---|---|
| *log* aktivitas | audit, jejak audit | Revisi dosen 4 November |
| pengembangan lanjut satu sistem | integrasi | Revisi dosen; "integrasi" untuk lebih dari satu sistem |
| uji penerimaan | uji terima | Revisi sesudah P1 |
| pengguna, tim teknis, CS, pengawas | admin (sebagai jabatan) | Admin hanya nama peran akun lama |
| kontrol NIST yang disebut (IA-2, AC-5, AC-6, AU-3) | "memenuhi standar NIST/ISO" | Jangan klaim standar yang tidak dipakai utuh |
| evaluasi formatif/sumatif, artifisial | "evaluasi nyata di produksi" | Semua di lingkungan uji |

---

## 8. Latihan mandiri

1. Gambar ulang Gambar 3.1 dari ingatan, termasuk dua titik keputusan.
2. Hitung ulang V(G) untuk F1 (N 8, E 10, P 3) dan F10 (N 16, E 21, P 6) dengan kedua rumus.
3. Jelaskan lisan dalam 30 detik: kenapa tabel arsip, bukan `deleted_at`.
4. Sebutkan T1–T4 dan F1–F5 beserta statusnya (fakta/indikasi) tanpa melihat.
5. Jelaskan alur satu perubahan progres oleh tim teknis dari klik sampai catatan *log* tersimpan (rute → `authorizeFeature` → transaksi berpelaku → `UPDATE` → `pr_catat_aktivitas` → `activity_logs`).
6. Jawab: "Kalau besok perusahaan ingin CS boleh menghapus progres, apa yang harus diubah?" (Jawaban: tidak ada kode; pengawas menyalakan sakelar hapus progres untuk CS di menu Hak Akses, seperti skenario D9–D10.)
