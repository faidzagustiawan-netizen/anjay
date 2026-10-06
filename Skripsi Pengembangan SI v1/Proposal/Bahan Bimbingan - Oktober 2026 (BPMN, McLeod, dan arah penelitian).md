# Bahan Bimbingan — Oktober 2026

Muhammad Faidz Agustiawan — 235150400111013
Disusun 5 Oktober 2026 dari naskah **Proposal Skripsi - PodoRukunTrack v12** (64 halaman), untuk bimbingan pertama setelah revisi seminar proposal.

Berkas ini punya dua fungsi: bagian 1-5 untuk dibawa dan dibicarakan, bagian 6-8 untuk persiapan Anda sendiri sebelum berangkat. Bagian 9 diisi saat atau sesudah bimbingan.

---

## 1. Ringkasan penelitian dalam 60 detik

> Penelitian ini mendokumentasikan dan menguji pengembangan modul pelacakan progres konstruksi pada panel admin PodoRukun Track, sistem yang sudah dipakai tiga perusahaan properti. Sebelum ada sistem, Tim Teknis menimpa isi sel lembar kerja bersama dan Marketing memeriksanya setiap hari lalu meneruskan kabar ke pelanggan satu per satu lewat WhatsApp. Karena modul sudah selesai dibangun Mei-Agustus 2026, tahapan Prototyping disusun kembali dari riwayat repositori dengan aturan yang bisa diperiksa ulang, memakai model prototipe evolusioner McLeod dan Schell yang punya titik henti. Yang benar-benar dikerjakan selama penelitian adalah pengujian: black box, white box dengan kompleksitas siklomatik, dan keandalan dari uji injeksi kegagalan serta catatan pengiriman notifikasi. Hasilnya ditelusuri ke masalah proses bisnis lewat matriks penelusuran dan dikonfirmasi perusahaan secara tertulis.

**Kartu fakta**

| Butir | Isi |
|---|---|
| Judul | Penerapan Metode Prototype untuk Pengembangan Fitur Pelacakan Progres Konstruksi pada Sistem Informasi PT PodoRukun |
| Tipe | Implementatif-Pengembangan, bidang PSI (Panduan B.1.1.1) |
| Objek | Modul pelacakan progres konstruksi, panel admin web |
| Model proses | Prototyping, jenis prototipe evolusioner (McLeod dan Schell, 2008), direkonstruksi dari riwayat repositori |
| Pemodelan | BPMN (proses bisnis), UML: use case, sequence, class |
| RM 1 | Hasil analisis proses bisnis dan kebutuhan |
| RM 2 | Hasil perancangan dan implementasi per iterasi prototipe |
| RM 3 | Kualitas: kesesuaian fungsional, keandalan, keterpeliharaan, plus keterpenuhan kebutuhan menurut pengguna |
| Pengujian | Black box (EP + BVA, terotomatisasi), white box (basis path, ambang V(G) 10 dari Watson dan McCabe 1996), keandalan (UK-01..UK-06 + analisis catatan notifikasi) |
| Pihak luar | Satu sesi konfirmasi dengan perwakilan perusahaan (Lampiran A), penelaahan instrumen uji oleh pembimbing (Lampiran B) |
| Tanpa | Kuesioner, sampel responden, uji hipotesis, klaim efisiensi |

---

## 2. Yang berubah sejak seminar proposal 14 September

| Catatan penguji | Yang dikerjakan | Letak | Sudah disetujui pembimbing? |
|---|---|---|---|
| Jangan sebut ISO kalau tidak semua karakteristik diuji | ISO dilepas dari rumusan masalah, tujuan, judul subbab. Dipakai terbatas sebagai sumber definisi tiga atribut, dengan kalimat bahwa penelitian ini tidak mengevaluasi kualitas menyeluruh | 1.2, 1.3, 2.2.10, Tabel 3.3 | Belum dibicarakan |
| Alasan Prototyping lemah, RAD juga memenuhi | Subbab 3.2.1 + Tabel 3.1: enam model dibandingkan pada tiga lapis (prasyarat, faktor situasional Clarke dan O'Connor 2012, ketersediaan bukti). RAD ditolak dengan Beynon-Davies dkk. (1999) dan McLeod dan Schell (2008, hlm. 208) | 3.2.1, Tabel 3.1 | Belum |
| Gambar Prototyping tanpa titik henti | Rujukan model dipindah ke prototipe evolusioner McLeod dan Schell (2008, hlm. 201-202). Gambar 2.1 = Figur 7.5 (punya belah ketupat "dapat diterima?" dan langkah akhir). Gambar 3.1 diberi titik keputusan yang sama. Aturan penutupan iterasi di 3.6.1 | 2.2.4, Gambar 2.1, 3.3, Gambar 3.1, 3.6.1 | **Belum — perlu keputusan hari ini** |
| Hapus kata "admin" di judul | Sudah | Sampul, 1.1-1.3 | — |

Tambahan atas permintaan pembimbing dan antisipasi pertanyaan:

| Tambahan | Letak |
|---|---|
| BPMN tiga model: kondisi berjalan, kondisi usulan, dan kondisi usulan **tanpa perangkat lunak** sebagai pembanding | `Proposal/BPMN/` (belum disisipkan ke naskah, hasilnya untuk Bab 4) |
| Tabel 3.2 uji alternatif tanpa perangkat lunak: menjawab "apakah cukup dengan perbaikan proses saja?" | 3.7 |
| Kolom baru Lampiran A.3: "Pernah diatasi tanpa sistem? Cara dan hasilnya" | Lampiran A.3, 3.6.3 |

---

## 3. Yang dimohonkan dari pembimbing (urut prioritas)

### K1. Tinjauan BPMN — diwajibkan pembimbing

Tiga model terlampir. Yang ingin ditanyakan:

1. Apakah tingkat rinciannya sudah cukup, atau aktivitas perlu dipecah lebih halus?
2. Pada kondisi usulan, Marketing tidak lagi muncul karena notifikasi terkirim otomatis. Apakah lane Marketing tetap perlu digambar (kosong atau dengan peran baru, misalnya menjawab pertanyaan pelanggan)?
3. Anotasi M1-M5 ditempel langsung di model supaya tersambung ke matriks penelusuran. Apakah cara ini diterima, atau masalah cukup dinyatakan di tabel terpisah?
4. Apakah model ketiga (tanpa perangkat lunak) layak masuk Bab 4, atau cukup sebagai bahan jawaban lisan?

### K2. Persetujuan jangkar model McLeod dan Schell

Sudah diterapkan di v12, belum disetujui. Kalau ditolak, v11 (siklus Pressman) masih utuh.

- **Alasan:** McLeod membedakan jenis prototipe (evolusioner dan persyaratan), dan jenis evolusioner sesuai dengan modul yang dibangun langsung dengan teknologi produksi. Gambarnya punya jalur keluar dan langkah akhir, sedangkan lima penggambaran Pressman yang diperiksa semuanya siklus tertutup. McLeod adalah buku Sistem Informasi, sesuai prodi.
- **Koreksi (v13):** klaim lama bahwa McLeod adalah "satu-satunya gambar yang punya jalur keluar" ternyata salah. Figure 4-3 Motiwalla dan Thompson (2012, hlm. 93), buku dari dosen, juga punya titik keputusan. Motiwalla kini disitasi di 2.2.4 dan 3.2.1 apa adanya, termasuk sisi yang tidak mendukung: prototipe digambarkan sebagai kerangka berdata tiruan tanpa analisis dan perancangan, konteksnya implementasi ERP paket, dan RAD didefinisikan longgar (versi 1 sampai N, hlm. 95) sehingga penolakan RAD bergantung pada pilihan definisi Beynon-Davies dkk. (1999). Pilihan definisi ini dicatat sebagai ancaman validitas di 3.14.
- **Bukti:** buku dibaca langsung dari Perpustakaan Pusat UB (nomor induk 011205178); foto hlm. 200-209 tersimpan.
- **Yang ditanyakan:** setuju atau tidak; kalau setuju, apakah lima tahap Pressman tetap disebut sebagai pembanding (sekarang: ya, satu alinea).

### K3. Usulan menambah satu iterasi nyata selama penelitian

Ini usulan terbesar dan paling perlu arahan.

- **Masalahnya:** seluruh pengembangan sudah terjadi sebelum penelitian. Penguji bisa menilai ini "laporan PKL yang dirapikan", dan judul berbunyi "Penerapan".
- **Usulan:** temuan pengujian dijadikan masukan satu iterasi prototipe yang benar-benar dijalankan. Bahannya sudah ada: 45 dari 100 pengiriman notifikasi gagal, dan fungsi pengiriman `whatsapp.service.js` ber-V(G) 17, di atas ambang 10. Iterasinya mengikuti empat langkah McLeod: kebutuhan dari temuan uji, perbaikan, perusahaan menyatakan diterima atau tidak, lalu dipakai. Pengukuran sebelum dan sesudah memakai perkakas yang sama.
- **Dampak:** RM 3 dan tujuan 3 bertambah satu butir, 3.3 dan jadwal (November) bertambah.
- **Pilihan:**
  - A. Tetap rekonstruktif murni (sekarang). Paling sedikit pekerjaan, paling rentan terhadap keberatan "laporan PKL".
  - B. Tambah satu iterasi perbaikan keandalan (usulan). Menjawab keberatan itu dan sekaligus membuat penerapan metode jadi nyata.

### K4. Kata "Penerapan" pada judul

Isi naskah mengaku rekonstruktif (3.1), judul menyebut "Penerapan". Kalau K3 pilihan B disetujui, judul aman apa adanya. Kalau pilihan A, mohon arahan apakah judul perlu disesuaikan (misalnya "Rekonstruksi dan Pengujian ...") atau cukup dijelaskan di 3.1.

### K5. Bukti langkah 1 dan 3 Prototyping

Riwayat commit membuktikan langkah 2 (membuat prototipe). Langkah 1 (menggali kebutuhan dengan pengguna) dan langkah 3 (pengguna menerima atau menolak) tidak tercatat di git. Usulan: percakapan WhatsApp dan catatan umpan balik dengan pengguna dipakai sebagai sumber data tambahan di 3.6, dianonimkan seperti data basis data. Mohon persetujuan, karena menyangkut etika dan izin perusahaan.

### K6. Hal kecil

1. Format daftar referensi buku terjemahan (Panduan tidak mengatur). Sekarang: `McLeod, R. Jr. & Schell, G.P., 2008. Sistem informasi manajemen. Edisi 10. Diterjemahkan dari bahasa Inggris oleh A.A. Yulianto & A.R. Fitriati. Jakarta: Salemba Empat.`
2. Jadwal sesi penelaahan instrumen uji (PR-1, Lampiran B): rencana November.
3. Usia sumber: McLeod (2008) dan Pressman (2010) adalah buku teks. Apakah ada ketentuan prodi tentang usia buku teks?

---

## 4. Antisipasi pertanyaan dan jawaban singkat

**"Ini laporan PKL, bukan skripsi. Aplikasinya sudah jadi sebelum penelitian."**
Laporan PKL mencatat kegiatan. Penelitian ini menjawab tiga rumusan masalah dengan metode yang bisa diulang: rekonstruksi proses dari riwayat repositori dengan aturan penutupan iterasi yang ditetapkan lebih dahulu (Hindle 2010; Hassan 2008), pengujian yang angkanya dihasilkan perkakas dan catatan sistem, dan validasi tertulis dari perusahaan. Kalau K3 disetujui: ada satu iterasi yang dijalankan selama penelitian, dengan pengukuran sebelum dan sesudah.

**"Pakai SDLC lain juga bisa."**
Untuk membangun dari nol, betul. Penelitian ini menyusun ulang proses yang sudah terjadi, jadi pertanyaannya bukan model mana yang bisa dipakai, tapi model mana yang jejaknya ada. Waterfall menuntut dokumen kebutuhan awal, Spiral menuntut analisis risiko per putaran, Scrum menuntut sprint backlog, RAD menuntut tim 4-8 orang dan lokakarya. Tidak satu pun ada. Mengklaim model itu sama dengan mengarang (Tabel 3.1).

**"Kenapa tidak cukup dengan perbaikan proses (BPI) saja?"**
Sudah diuji terbuka (Tabel 3.2 dan BPMN ketiga). M4 dan M2 memang bisa selesai tanpa aplikasi, dan itu diakui. Yang tersisa: lembar kerja memuat data seluruh pelanggan sehingga tidak bisa dibagikan ke pelanggan, dan penyampaian ke tiap pemilik tetap manual satu per satu. Otomasi lembar kerja lewat skrip sama saja membangun perangkat lunak. Jawaban akhirnya dari perusahaan sendiri lewat kolom baru Lampiran A.3.

**"Kenapa buku McLeod 2008, sudah lama?"**
Yang dikutip adalah definisi model dan gambarnya, bukan temuan empiris yang bisa usang. Model prototipe evolusioner tidak berubah. Dipasangkan dengan Pressman (2010), Beynon-Davies dkk. (1999), dan Clarke dan O'Connor (2012).

**"Berapa iterasinya?"**
Belum diketahui, karena itu hasil, bukan ketetapan. Aturan penutupan iterasi (3.6.1) ditetapkan dulu, jumlah iterasi baru dihitung saat rekonstruksi. Ini sengaja, supaya jumlah iterasi tidak bisa diatur peneliti.

**"Pengembang menguji sistemnya sendiri, subjektif."**
Tabel 3.9 menunjukkan hanya black box yang terpengaruh. White box dihitung ESLint dan Vitest, keandalan dari catatan sistem yang terbentuk sebelum penelitian. Black box dikendalikan PR-1 sampai PR-4: penelaahan instrumen oleh pembimbing, otomasi pelari uji, rekaman, pelaksana pihak ketiga bila ada.

**"Kenapa tidak ada UAT atau kuesioner?"**
Akun panel admin satu per perusahaan dan dipakai bersama tanpa identitas, jadi populasi responden tidak bisa ditentukan. Penggantinya pernyataan penanganan per masalah bertanda tangan dari perusahaan (Lampiran A.3). Panduan B.1.1.1 poin 8 tidak mensyaratkan uji terima.

**"ISO dilepas, tapi definisinya masih dipakai?"**
Ya, terbatas sebagai sumber definisi supaya istilah tidak ditafsirkan longgar. Naskah menyatakan tegas bahwa penelitian ini tidak melakukan evaluasi kualitas menyeluruh menurut ISO dan tidak mengklaim memenuhinya (2.2.10).

**"Datanya cuma 100 notifikasi."**
Betul, dan dilaporkan apa adanya beserta jumlah amatannya, tanpa ambang lulus. Keandalan diberi lulus atau gagal lewat uji injeksi kegagalan, bukan lewat angka 100 itu. Argumen perlunya sistem juga tidak bersandar pada volume.

**"Apa bedanya dengan penelitian Nabil?"**
Nabil mengembangkan aplikasi bergerak pelanggan dan menganalisis perubahan proses dengan BPI (VAA dan ESIA). Penelitian ini pada panel admin, tidak mengukur efisiensi proses (batasan masalah 4). Pembagian lingkup sudah tertulis di batasan masalah Nabil nomor 3 yang lolos seminar.

---

## 5. Kelemahan yang sebaiknya Anda sampaikan sendiri

Lebih baik disebut lebih dulu daripada ditemukan pembimbing.

1. Bukti langkah 1 dan 3 Prototyping belum ada di luar dugaan dari pola revisi kode (K5).
2. Jumlah iterasi belum diketahui. Kalau ternyata hanya satu, argumen "prototipe iteratif" melemah.
3. Tabel 3.2 masih dugaan awal. Aplikasi lembar kerja yang dulu dipakai belum dipastikan (Google Sheets atau Excel), padahal menentukan dugaan untuk M1 dan M2.
4. BPMN kondisi usulan belum dicocokkan dengan kode: validasi isian, mekanisme kirim ulang notifikasi.
5. Surat izin penelitian tertulis belum ada, padahal jadi prasyarat sesi konfirmasi.

---

## 6. Yang dibawa

- [ ] Naskah v12, cetak minimal: 1.2-1.3, 2.2.4 + Gambar 2.1, 3.2.1 + Tabel 3.1, 3.3 + Gambar 3.1, 3.6.1, 3.7 + Tabel 3.2, Lampiran A
- [ ] Tiga BPMN, cetak A4 landscape atau A3 (`Proposal/BPMN/*.png`)
- [ ] Foto McLeod hlm. 202 (Figur 7.5) dan hlm. 208 (`Referensi/Daftar Pustaka/Proposal/McLeod & Schell (2008) .../`)
- [ ] Lembar Revisi Seminar Proposal (`Proposal/Lembar Revisi Seminar Proposal.md`)
- [ ] Lembar bimbingan untuk ditandatangani

## 7. Persiapan sebelum berangkat

- [ ] **Buka repositori sistem** (tidak ada di laptop ini, `D:\Podorukuntrack`). Hitung kasar jumlah commit modul progres dan jeda lebih dari tujuh hari, supaya bisa menjawab "kira-kira berapa iterasi". Jalankan di folder `backend`:

  ```bash
  git log --since=2026-05-01 --until=2026-08-31 --date=short --pretty="%ad %s" -- src/modules/progress src/modules/timelines src/modules/documentation
  ```
- [ ] Pastikan aplikasi lembar kerja yang dulu dipakai perusahaan (untuk Tabel 3.2).
- [ ] Cari percakapan WhatsApp atau catatan yang berisi permintaan dan umpan balik pengguna Mei-Agustus 2026 (untuk K5). Cukup tahu ada atau tidak, belum perlu dikumpulkan.
- [ ] Ekspor v12 ke PDF lewat Word, periksa tampilan Gambar 2.1, Gambar 3.1, Tabel 3.2, dan Tabel A.3 yang kini terbelah di hlm. 60-61.
- [ ] Hafalkan ringkasan 60 detik di bagian 1.

## 8. Posisi terhadap jadwal (Tabel 3.12)

| Kegiatan | Rencana | Keadaan 5 Oktober |
|---|---|---|
| Pengumpulan data riwayat pengembangan | Sep-Okt | Belum dimulai; repositori perlu dibuka |
| Pemodelan proses bisnis dan sesi konfirmasi | Okt | BPMN draf selesai; sesi konfirmasi menunggu surat izin dan persetujuan BPMN |
| Rekonstruksi rekayasa persyaratan | Okt | Belum |
| Dokumentasi perancangan dan implementasi | Okt-Nov | Belum |
| Penelaahan instrumen uji | Nov | Belum |
| Pengujian black box, white box, keandalan | Nov | Pengukuran pendahuluan V(G) sudah (3 September) |
| Laporan dan seminar hasil | Nov-Des | — |

Oktober padat. Kalau K3 pilihan B disetujui, iterasi perbaikan masuk November dan jadwal perlu digeser atau dipadatkan.

---

## 9. Catatan hasil bimbingan

Tanggal: ____________________

| Butir | Keputusan pembimbing | Tindak lanjut |
|---|---|---|
| K1 BPMN | | |
| K2 McLeod | | |
| K3 Iterasi nyata | | |
| K4 Judul | | |
| K5 Bukti umpan balik pengguna | | |
| K6 Hal kecil | | |
| Lain-lain | | |
