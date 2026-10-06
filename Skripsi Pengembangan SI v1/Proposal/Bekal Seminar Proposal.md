# Bekal Seminar Proposal — PodoRukun Track

Disusun 9 September 2026 dari naskah **v7** (`Proposal/Proposal Skripsi - PodoRukunTrack v7.docx`).
Berkas ini bahan **belajar dan latihan lisan**, bukan bagian naskah. Tidak ada rujukan baru di sini yang boleh masuk daftar referensi sebelum disitasi di badan naskah (Panduan Filkom Subbab 3.5.1).

Pelengkap yang sudah ada: `Bekal Sidang - Pertahanan Lampiran.md` (khusus Lampiran A dan B). Berkas ini menutup sisanya.

---

## 0. Cara memakai berkas ini

1. Hafal **Bagian 1** (pitch) sampai bisa diucapkan tanpa membaca.
2. Hafal **Bagian 5** (angka kunci). Penguji menilai penguasaan lewat angka, bukan lewat kalimat.
3. Latih **Bagian 3** dengan cara: baca pertanyaannya saja, jawab lisan, baru cocokkan.
4. **Bagian 4** adalah kelemahan yang tidak bisa dibela. Hafalkan cara mengakuinya, bukan cara menghindarinya.
5. Ceklis di **Bagian 7** dikerjakan mundur dari tanggal seminar.

---

## 1. Pitch 90 detik

Latih sampai lancar. Ini yang keluar kalau penguji bilang "coba jelaskan singkat penelitian Anda".

> PT PodoRukun menjual unit hunian dengan pembayaran bertahap, sehingga pelanggan terikat pada unit jauh sebelum bangunannya berdiri dan sepenuhnya bergantung pada informasi progres dari pengembang. Sebelum ada sistem, progres itu dikelola pada satu lembar kerja bersama: Tim Teknis menimpa isi sel, Marketing membuka lembar itu tiap hari untuk mencari perubahan, lalu mengetik ulang jadi pesan ke pelanggan satu per satu. Lembar itu tidak punya kolom capaian pekerjaan maupun waktu pencatatan, dan karena sel ditimpa tanpa penanda, riwayat pekerjaan tidak dapat ditelusuri.
>
> Modul pelacakan progres pada panel admin PodoRukun Track sudah dibangun untuk menjawab persoalan itu, dan sudah dipakai tiga perusahaan. Tetapi pengembangannya belum pernah didokumentasikan mengikuti kaidah rekayasa perangkat lunak.
>
> Penelitian ini mendokumentasikan dan menganalisis pengembangan modul tersebut dengan metode Prototyping, direkonstruksi dari riwayat repositori Mei sampai Agustus 2026, lalu menguji kualitasnya pada tiga karakteristik ISO/IEC 25010:2023: kesesuaian fungsional lewat black box, keterpeliharaan lewat white box basis path, dan keandalan lewat uji injeksi kegagalan serta analisis catatan sistem. Keterpenuhan kebutuhan divalidasi lewat matriks penelusuran dan pernyataan perwakilan perusahaan.

**Tiga kata kunci yang harus muncul**: rekonstruksi, tiga karakteristik ISO, ukuran objektif (perkakas dan catatan sistem, bukan penilaian peneliti).

---

## 2. Kerangka presentasi

Alokasi lazim sempro: **15 menit presentasi, 20-30 menit tanya jawab**. Konfirmasi ke prodi. Kriteria penilaian presentasi mencakup sistematika, kemampuan menjelaskan poin penting, teknik, sikap, kreativitas, dan **pengaturan waktu** (Parameter Penilaian Skripsi, Tabel 9-14) — jadi melebihi waktu itu memotong nilai, bukan sekadar tidak enak.

| Slide | Isi | Menit |
|---|---|---|
| 1 | Judul, nama, NIM, pembimbing | 0,5 |
| 2 | Latar: skema bayar bertahap, ketergantungan pelanggan pada informasi progres | 1 |
| 3 | Kondisi sebelum sistem: alur lembar kerja + 4 cacat strukturalnya | 2 |
| 4 | Sistem sudah ada, dokumentasi rekayasanya belum ada — inilah celahnya | 1,5 |
| 5 | Rumusan masalah (3) dan tujuan (3), sejajar satu-satu | 1 |
| 6 | Batasan: satu modul, panel admin, pembagian lingkup dengan rekan tim | 1 |
| 7 | Posisi terhadap 4 penelitian terdahulu (Tabel 2.1) | 1,5 |
| 8 | Metode: Prototyping + sifat rekonstruktif dari repositori (MSR) | 2 |
| 9 | Diagram alir tahapan penelitian (Gambar 3.1) | 1 |
| 10 | Rancangan pengujian: tiga saringan S1-S3, tiga karakteristik, penghasil angka | 2 |
| 11 | Pengendalian rangkap peran (PR-1, PR-2, PR-3) | 1 |
| 12 | Jadwal dan keluaran tiap tahap | 0,5 |

**Slide cadangan** (jangan ditampilkan, siapkan untuk tanya jawab): Tabel 3.1 sembilan karakteristik beserta alasan pengecualian, Tabel 3.3 teknik dipakai vs ditolak, Tabel 3.5 UK-01..UK-06, Tabel 3.9 matriks penelusuran, angka V(G) pendahuluan, dan struktur lembar kerja lama.

**Aturan slide 3.** Ini slide terpenting. Kalau penguji tidak percaya masalahnya nyata, seluruh sisanya runtuh. Tampilkan struktur kolom lembar kerja lama apa adanya: identitas pelanggan, identitas unit, tanggal mulai, tanggal target, penanggung jawab subkontraktor — lalu tunjuk bahwa tidak ada satu pun kolom capaian pekerjaan atau waktu pencatatan, dan status penyelesaian dituliskan ke kolom yang seharusnya berisi tanggal.

---

## 3. Bank pertanyaan penguji

Dikelompokkan menurut sumbu serangan. Urutan di dalam tiap kelompok: yang paling mungkin ditanya lebih dahulu.

### 3.1 Kelayakan penelitian (paling mungkin ditanya)

**Q1. Sistemnya sudah jadi, jadi apa yang Anda kerjakan? Ini bukan penelitian, ini laporan.**
Yang diteliti bukan pembuatan perangkat lunaknya, melainkan rekonstruksi dan pengujian proses rekayasanya. Keluarannya tiga hal yang saat ini belum ada: model proses bisnis kondisi berjalan dan usulan yang terkonfirmasi pemilik proses, spesifikasi kebutuhan beserta rancangan yang tertelusur, dan hasil pengujian terukur pada tiga karakteristik kualitas. Panduan Filkom Lampiran B.1.1.1 tidak mensyaratkan sistem dibangun selama penelitian; yang disyaratkan adalah kompleksitas sistem, penerapan metode, dan pengujian yang sesuai kebutuhan proses bisnis. Ketiganya dipenuhi.

**Q2. Kalau begitu, kenapa bukan Pengembangan Lanjut?**
Pengembangan Lanjut (B.1.1.4) mensyaratkan proses lama sudah memakai sistem informasi berbasis perangkat lunak. Proses lama di sini bertumpu pada lembar kerja bersama dan aplikasi pesan instan, yang bukan sistem informasi berbasis perangkat lunak. Karena itu tipenya Pengembangan (B.1.1.1). Konsekuensinya penting: **analisis perbandingan sebelum-sesudah hanya melekat pada Pengembangan Lanjut poin 9**, bukan pada tipe ini.

**Q3. Bagaimana Anda membuktikan tahapan Prototyping benar-benar terjadi, bukan dikarang belakangan?**
Buktinya riwayat perubahan kode pada repositori backend dan frontend, Mei sampai Agustus 2026. Tiap iterasi ditandai kelompok commit beserta tanggal dan berkas yang berubah, dan diselaraskan dengan perubahan kebutuhan yang dilaporkan pengguna. Pemakaian repositori sebagai sumber data adalah pendekatan mapan di bidang Mining Software Repositories (Hassan, 2008). Rekonstruksinya dinyatakan terbuka sebagai rekonstruksi, dan hasil pemodelan proses bisnisnya dikembalikan ke pemilik proses untuk dikonfirmasi.

**Q4. Apa jaminan rekonstruksi Anda tidak bias, mengingat Anda sendiri pengembangnya?**
Dua lapis. Pertama, bukti primernya bukan ingatan peneliti melainkan artefak bertanggal, yaitu commit dan catatan basis data. Kedua, hasil rekonstruksi proses bisnis dikembalikan kepada perwakilan perusahaan untuk diperiksa kebenarannya pada sesi konfirmasi, dan hasilnya lembar bertanda tangan. Sisa keterbatasannya sudah dinyatakan terbuka pada Subbab 3.14 Ancaman validitas.

**Q5. Kenapa hanya satu modul? Apakah cukup untuk skripsi?**
Ruang lingkup dipersempit setelah audit basis data 29 Agustus 2026. Modul keluhan masa retensi dilepas karena datanya hanya 24 catatan dan 10 yang tuntas menunjukkan durasi identik berpola penyuntingan borongan — tidak layak dianalisis. Modul progres sendiri memenuhi syarat Kompleksitas Sistem B.1.1.1 poin 1 karena punya tiga kebutuhan fungsional utama, dan mencakup progres, lini masa, serta dokumentasi foto.

### 3.2 Pengujian dan ISO/IEC 25010

**Q6. Kenapa hanya tiga dari sembilan karakteristik? Bukankah itu menyederhanakan standar?**
Bukan penyederhanaan, melainkan langkah yang memang diperintahkan proses evaluasi seri SQuaRE: penetapan cakupan evaluasi dilakukan sebelum pengukuran. Pemilihan ketiganya melalui tiga saringan yang dinyatakan di Subbab 3.11.1: **S1** ada dasar pemilihan, **S2** ada bukti terukur, **S3** pengukurannya tidak bergantung penilaian peneliti. Enam karakteristik lain gugur dengan alasan eksplisit yang tertulis di Tabel 3.1.

**Q7. Kenapa tepatnya tiga itu? Jelaskan dasar masing-masing.**
Dasarnya berbeda jenis, bukan seragam:
- **Kesesuaian fungsional** — *diwajibkan* Panduan Filkom B.1.1.1 Penerapan Metode poin 6.
- **Keandalan** — *dituntut temuan lapangan*, yaitu 45 dari 100 catatan pengiriman notifikasi berstatus gagal pada audit 29 Agustus 2026.
- **Keterpeliharaan** — *prasyarat tujuan penelitian*, karena tujuan penelitian ini menghasilkan dokumentasi sebagai dasar pengembangan lanjutan; dokumentasi tanpa ukuran keterpeliharaan tidak menjawab tujuan itu.

**Q8. Kenapa kemampuan interaksi (interaction capability) tidak diuji?**
Pengukurannya menuntut penilaian pengguna, sehingga gugur di saringan S3. Ini bukan karena kemampuan interaksi termasuk kualitas penggunaan — pada model 25010 ia tetap bagian product quality. Yang pindah ke ISO/IEC 25019:2023 adalah quality in use, termasuk kepuasan.

**Q9. Apa bedanya edisi 2023 dengan 2011, dan kenapa Anda pakai 2023?**
Edisi 2023 memuat sembilan karakteristik: Safety ditambahkan, Usability menjadi Interaction Capability, Portability lebur ke Flexibility, dan quality in use dipindah ke ISO/IEC 25019:2023. Edisi 2023 dipakai atas arahan pembimbing pada bimbingan 1 September 2026. Ketiga karakteristik yang diuji definisinya tidak berubah antaredisi, sehingga penelitian terdahulu yang memakai edisi lama tetap sebanding — ini dinyatakan di Bab 2.1.

**Q10. Standar ISO menetapkan ambang berapa untuk dinyatakan lulus?**
ISO/IEC 25010 tidak menetapkan ambang apa pun; ia mendefinisikan karakteristik, bukan nilai batas. Karena itu ambang diambil dari sumber lain per jenis ukuran, dan dinyatakan di Tabel 3.4: kompleksitas siklomatik memakai batas 10 menurut Watson dan McCabe (1996), NIST SP 500-235 bagian 2.5 halaman 15; kesesuaian fungsional memakai kriteria lulus-gagal per kasus uji; keandalan memakai lulus-gagal pada uji injeksi UK-01 sampai UK-06. Tingkat kegagalan notifikasi **sengaja dilaporkan deskriptif tanpa vonis** karena perusahaan tidak memiliki ambang layanan tertulis yang dapat dirujuk.

**Q11. Kenapa equivalence partitioning dan boundary value analysis, bukan teknik black box lain?**
Alasannya ada di Tabel 3.3. Keduanya menurunkan kasus uji langsung dari spesifikasi kebutuhan sehingga tertelusur ke matriks penelusuran, dan cakupannya dapat dinyatakan sebagai proporsi kelas dan batas yang diuji. Teknik yang ditolak: graph-based testing (menuntut model perilaku yang tidak tersedia), orthogonal array (bernilai bila ada banyak parameter berinteraksi, tidak sepadan pada modul ini), model-based testing (menuntut model formal yang harus dibangun lebih dahulu). Rujukan teknik: Pressman (2010), halaman 497-498.

**Q12. Kenapa basis path, bukan condition, data flow, atau loop testing?**
Basis path satu-satunya yang menghasilkan angka terhitung, yaitu kompleksitas siklomatik V(G), yang sekaligus merupakan ukuran keterpeliharaan. Teknik white box lain menghasilkan kasus uji tetapi tidak menghasilkan ukuran kualitas yang dapat dibandingkan terhadap ambang. Rujukan: Pressman (2010), halaman 485-491.

**Q13. Apa itu kompleksitas siklomatik, dan berapa nilainya di sistem Anda?**
V(G) adalah jumlah jalur bebas linear pada graf alir sebuah fungsi, yang menetapkan batas bawah jumlah kasus uji yang diperlukan untuk melewati tiap jalur sekurang-kurangnya sekali. Pengukuran pendahuluan 3 September 2026 (bukan hasil penelitian, sekadar memastikan perkakasnya jalan): modul progres 25 fungsi dengan V(G) 2 sampai 12, satu melampaui ambang yaitu `progress.repository.js:24` dengan V(G)=12; modul timelines dan documentation tidak ada yang melampaui ambang; `whatsapp.service.js:26` bernilai **17**.

**Q14. Kenapa angka 17 pada modul WhatsApp itu penting?**
Karena fungsi itulah pengirim notifikasi, yaitu tempat asal 45 dari 100 kegagalan pengiriman. Kompleksitas tinggi pada fungsi yang sama dengan sumber masalah keandalan adalah temuan yang menghubungkan dua karakteristik uji, dan akan dibahas pada Bab 6 dan Bab 7.

**Q15. Bagaimana Anda menguji keandalan kalau tidak boleh mengganggu sistem produksi?**
Dua lapis, dan hanya lapis pertama yang menyentuh sistem: uji injeksi kegagalan UK-01 sampai UK-06 dijalankan pada lingkungan uji, bukan produksi; analisis catatan sistem bersifat pasif atas salinan basis data. UK-01 dan UK-05 menguji antrean dan pengulangan pengiriman, yang memang mekanisme yang ada pada sistem karena BullMQ sudah dipakai untuk pekerjaan latar.

### 3.3 Rangkap peran — titik tekan pembimbing sendiri

**Q16. Anda pengembang, penguji, sekaligus peneliti. Bagaimana pertanggungjawabannya?**
Kedudukan rangkap itu dinyatakan terbuka di Subbab 3.11.8, tidak disembunyikan. Pemetaannya: dari tiga bentuk pengujian, dua sudah tidak terpengaruh penilaian peneliti karena angkanya dihasilkan perkakas (kompleksitas siklomatik) dan catatan sistem (keandalan). Yang terpengaruh hanya black box, dan di situlah tiga pengendalian dipasang: **PR-1** penelaahan instrumen uji oleh dosen pembimbing sebelum pengujian dijalankan, dicatat pada lembar bimbingan dan Lampiran B; **PR-2** otomasi pelaksanaan kasus uji sehingga status lulus-gagal dihasilkan pelari uji, bukan diputuskan peneliti; **PR-3** rekaman pelaksanaan pengujian.

**Q17. Kenapa tidak memakai expert judgment dari pihak luar?**
Bentuk pengendaliannya dikonsultasikan kepada pembimbing pada 3 September 2026 dan yang beliau kehendaki adalah penelaahan instrumen uji oleh pembimbing sendiri, dicatat pada lembar bimbingan. Menurut IEEE Std 1028-2008, syarat penelaah eksternal dan independen dari organisasi pengembang hanya melekat pada **audit**; technical review disyaratkan dilakukan personel yang berkualifikasi. PR-1 berbentuk technical review. Syarat pokok inspeksi menurut Fagan (1976), yaitu penelaah bukan penulis artefak, terpenuhi karena pembimbing tidak menyusun kasus uji dan tidak membangun sistem.

**Q18. Kalau otomasi (PR-2) tidak jadi dilaksanakan?**
Maka sel "penghasil angka" pada baris kesesuaian fungsional di Tabel 3.7 dikembalikan menjadi peneliti, dan alasannya dinyatakan terbuka. Vitest 3.2.6 sudah terpasang di backend dan frontend, jadi prasyarat teknisnya sudah ada.

### 3.4 Ketiadaan pengukuran dampak dan UAT

**Q19. Kenapa tidak ada perbandingan sebelum dan sesudah? Bukankah itu yang membuktikan sistemnya berguna?**
Empat alasan, berurutan dari yang paling kuat. Pertama, normatif: perbandingan itu syarat Pengembangan Lanjut, bukan Pengembangan. Kedua, datanya tidak ada: berkas kerja lama tidak punya kolom capaian pekerjaan maupun waktu pencatatan, sel ditimpa tanpa penanda perubahan, sehingga tidak ada besaran apa pun dari kondisi sebelum yang dapat dibandingkan. Ketiga, seluruh catatan basis data baru terbentuk Juli 2026 dan sebagian hasil pengisian mundur saat migrasi. Keempat, analisis perbandingan efisiensi proses bisnis perusahaan ini sudah menjadi cakupan penelitian mahasiswa lain pada bidang Tata Kelola dan Manajemen Sistem Informasi; menduplikasinya justru bermasalah. Semua ini sudah dinyatakan di batasan nomor 4 dan 5.

**Q20. Kenapa tidak ada UAT dengan kuesioner seperti penelitian sejenis?**
Karena populasinya tidak dapat dienumerasi: akun panel admin satu per perusahaan dan dipakai bersama tanpa pencatatan identitas pemakai (batasan nomor 6). Menyebarkan kuesioner pada kondisi ini menghasilkan angka yang tidak dapat dipertanggungjawabkan sebarannya. Sebagai gantinya, keterpenuhan kebutuhan divalidasi lewat matriks penelusuran (masalah - kebutuhan - rancangan - kasus uji, memenuhi B.1.1.1 poin 7 dan 8) dan pernyataan penanganan per masalah pada lembar konfirmasi. Perlu ditegaskan: Panduan B.1.1.1 poin 8 berbunyi hasil pengujian harus sesuai dengan kebutuhan sistem yang terkait proses bisnis, dan **tidak menyebut uji terima**; yang menyebut uji terima adalah B.1.1.4 untuk Pengembangan Lanjut.

**Q21. Satu perwakilan perusahaan saja, apakah sah?**
Perwakilan itu berkedudukan sebagai pemilik proses, bukan sebagai sampel populasi. Yang dikonfirmasi adalah kebenaran model proses bisnis dan rumusan kebutuhan, bukan sebaran pendapat, sehingga jumlah responden bukan ukuran kesahihannya. Teknik ini dikenal sebagai member checking. Uraian lengkap beserta rujukannya ada di `Bekal Sidang - Pertahanan Lampiran.md` butir 2.

**Q22. Kalau begitu, apa ukuran keberhasilan penelitian ini?**
Bukan besaran perbaikan proses, melainkan tiga hal terukur: proporsi kasus uji black box yang lulus terhadap kebutuhan fungsional yang didefinisikan; nilai V(G) tiap fungsi inti terhadap ambang 10 beserta cakupan uji unitnya; dan hasil lulus-gagal keenam uji injeksi kegagalan beserta klasifikasi sebab kegagalan pengiriman. Ditambah kelengkapan penelusuran, yaitu tiap masalah terpetakan sampai ke kasus uji.

### 3.5 Posisi terhadap penelitian lain

**Q23. Apa bedanya dengan penelitian rekan satu tim pada sistem yang sama?**
Pembagiannya sudah tercatat pada proposal rekan tim yang telah lolos sempro, yaitu bahwa pengembangan backend, basis data, dan dashboard admin menjadi cakupan penelitian rekan satu tim. Penelitian ini mengambil sisi panel admin berbasis web; modul layanan pelanggan berbasis aplikasi bergerak dan penyesuaian peladen yang diperlukannya berada di luar lingkup (batasan nomor 1). Analisis perubahan proses penyampaian informasi kepada pelanggan juga menjadi cakupan rekan tim (batasan nomor 4).

**Q24. Apa kebaruannya dibanding empat penelitian terdahulu di Tabel 2.1?**
Tiga hal. Pertama, domain pelacakan progres pembangunan properti dengan pelanggan sebagai penerima informasi. Kedua, rekonstruksi tahapan Prototyping dari riwayat repositori, bukan pengembangan baru. Ketiga, penilaian kualitas ISO/IEC 25010 yang seluruh angkanya berasal dari perkakas dan catatan sistem, tanpa kuesioner responden.

**Q25. Kenapa Pressman edisi 7 tahun 2010, bukan edisi terbaru?**
Karena seluruh nomor halaman yang disitasi sudah diverifikasi langsung ke berkas yang dimiliki, dan bagian yang dirujuk — paradigma Prototyping, verifikasi dan validasi, EP dan BVA, basis path — tidak berubah substansinya pada edisi berikutnya. Bila pembimbing menghendaki edisi 9 (Pressman dan Maxim, 2020), penyesuaiannya adalah pemetaan ulang nomor halaman, bukan perubahan isi.

### 3.6 Metodologi umum

**Q26. Apa beda verifikasi dan validasi pada penelitian Anda?**
Verifikasi menjawab "apakah sistem dibangun dengan benar", dilaksanakan peneliti dan perkakas melalui black box, white box, dan uji keandalan. Validasi menjawab "apakah sistem yang benar yang dibangun", dilaksanakan lewat penelusuran ke kebutuhan pemilik proses. Landasannya Pressman (2010) halaman 450-451 mengutip Boehm, yang mendefinisikan validasi sebagai *traceable to customer requirements* — kalimat itulah yang mengesahkan matriks penelusuran sebagai alat validasi.

**Q27. Kenapa UML, bukan DFD?**
Pendekatan berorientasi objek dengan UML disetujui pembimbing pada bimbingan 1 September 2026 dan sesuai Panduan Lampiran B.1.1.1 kriteria Keunikan poin 4. Sistemnya sendiri dibangun berorientasi objek, sehingga model dan implementasinya sejalan. Rujukan: Pressman (2010) Appendix 1, halaman 841-862.

**Q28. Kenapa BPMN untuk proses bisnis, bukan flowchart?**
BPMN adalah notasi baku yang juga terbit sebagai ISO/IEC 19510, punya konstruk lane dan pool untuk menyatakan pembagian tanggung jawab antarperan — yang justru menjadi inti masalah di sini, yaitu penyerahan pekerjaan dari Tim Teknis ke Marketing. Rujukan: Object Management Group (2013), BPMN v2.0.2, nomor dokumen formal/2013-12-09.

**Q29. Analisis datanya apa? Ada uji statistik?**
Tidak ada uji hipotesis dan tidak ada inferensi, karena tidak ada populasi yang disampel. Analisisnya kuantitatif deskriptif atas angka hasil pengujian, ditambah analisis kualitatif atas model proses bisnis dan spesifikasi kebutuhan. Ini konsisten dengan tipe penelitian Pengembangan.

**Q30. Apa risiko terbesar penelitian ini gagal, dan bagaimana mitigasinya?**
Risiko terbesar adalah sesi konfirmasi tidak terlaksana atau lembar konfirmasi tidak jadi ditandatangani, karena itulah satu-satunya titik keterlibatan pihak di luar peneliti. Mitigasinya: izin sudah diberikan lisan dan surat sedang diurus, sesi dijadwalkan lebih awal pada Tabel 3.10 yaitu sebelum penyusunan kasus uji, dan dua penyangga lain tidak bergantung pada perusahaan sama sekali, yaitu otomasi black box (PR-2) dan penelaahan instrumen uji oleh pembimbing (PR-1).

---

## 4. Kelemahan nyata — akui, jangan dibela

Aturan umum: **sampaikan lebih dahulu sebagai hal yang sudah diketahui dan sudah ada rencananya.** Kelemahan yang diakui sendiri menjadi kesadaran metodologis; kelemahan yang ketahuan penguji menjadi kecerobohan. Kriteria "Akurasi menjawab pertanyaan" dan "Kemampuan merespon pertanyaan" (Parameter Penilaian, Tabel 15 dan 16) menilai kejujuran ini.

| # | Kelemahan | Status sebenarnya | Kalimat pengakuan |
|---|---|---|---|
| 1 | **Surat izin penelitian belum ada** | Izin sudah lisan, surat menyusul. Panduan Filkom tidak mewajibkannya sebagai lampiran proposal (sudah diperiksa) | "Izin sudah diberikan secara lisan dan surat tertulisnya sedang diurus, dengan tenggat sebelum sesi konfirmasi dilaksanakan. Urutan ini sudah dinyatakan di Subbab 3.15." |
| 2 | **Subkarakteristik keandalan dan keterpeliharaan belum tersitasi lengkap** | Yang tersitasi langsung baru dari preview resmi ISO (Klausa 1, Foreword, Klausa 3.1-3.1.3). Daftar lengkap ada di halaman 4 ke atas, di luar preview | "Struktur sembilan karakteristik dan definisi kesesuaian fungsional sudah disitasi langsung dari dokumen ISO. Sebagian nama subkarakteristik keandalan dan keterpeliharaan masih menunggu akses dokumen penuh, dan tidak saya sitasi sebelum saya baca sendiri." |
| 3 | **Premis KPR di Bab 1.1 belum bersumber** | Kandidat: Survei Harga Properti Residensial Bank Indonesia | "Betul, kalimat pembuka itu masih pernyataan umum. Rencananya diperkuat dengan data resmi komposisi pembiayaan properti." |
| 4 | **Penelitian terdahulu baru empat** | Dua kandidat sudah ditemukan tetapi belum diverifikasi isinya | "Empat yang tercantum semuanya sudah saya baca langsung. Dua kandidat tambahan sudah saya temukan tetapi belum saya masukkan karena belum saya verifikasi isinya." |
| 5 | **Belum ada preseden penelitian rekonstruktif sejenis di jurnal SI Indonesia** | Sudah disadari dan dicatat sendiri | "Saya belum menemukan penelitian sejenis yang merekonstruksi tahapan dari repositori pada jurnal Sistem Informasi di Indonesia. Landasan metodenya saya ambil dari bidang Mining Software Repositories." |
| 6 | **Amatan keandalan masih kecil** | 100 catatan pengiriman, amatan Agustus hanya 23 | "Karena itu naskah sengaja tidak menyatakan kecenderungan naik atau turun antarperiode. Ekstraksi ulang dijadwalkan pada tahap pengujian, dan jumlah amatan tiap periode dilaporkan apa adanya." |
| 7 | **Profil PT PodoRukun belum lengkap** | Sengaja tidak disalin dari naskah lain, menunggu verifikasi langsung | "Saya sengaja tidak menyalin profil dari dokumen penelitian lain tanpa verifikasi ke perusahaan." |

**Yang tidak boleh dilakukan**: menjawab "nanti akan saya perbaiki" tanpa menyebut caranya, atau berdalih "kata pembimbing begitu" untuk keputusan metodologis. Keputusan pembimbing boleh disebut sebagai fakta bimbingan, tetapi alasannya tetap harus bisa dijelaskan sendiri.

---

## 5. Angka dan fakta yang harus hafal

Kalau ragu satu angka, sebut sumbernya dan tawarkan membuka slide cadangan. Menyebut angka yang salah lebih merugikan daripada menjawab "ada di Tabel 3.x, boleh saya buka".

**Sistem dan lingkup**
- Tiga perusahaan pengembang memakai sistem secara operasional; disamarkan sebagai Perusahaan A, B, C.
- Rentang riwayat pengembangan yang direkonstruksi: **Mei sampai Agustus 2026**, kurang lebih tiga bulan.
- Modul yang diteliti: pelacakan progres konstruksi, lini masa, dokumentasi foto, pada panel admin berbasis web.
- Kebutuhan fungsional utama: **tiga** (memenuhi Kompleksitas Sistem B.1.1.1 poin 1).

**Temuan audit 29 Agustus 2026**
- **45 dari 100** catatan pengiriman notifikasi berstatus gagal.
- `audit_logs` hanya mencakup payment, assignment, dan user — modul progres **nol**.
- Modul keluhan masa retensi: **24** catatan, **10** tuntas, durasi identik berpola penyuntingan borongan. Karena itu dilepas.
- Seluruh catatan basis data baru terbentuk **Juli 2026**; sebelumnya hasil pengisian mundur saat migrasi.
- Akun panel admin: **satu per perusahaan**, dipakai bersama, tanpa pencatatan identitas pemakai.

**Kompleksitas siklomatik (pengukuran pendahuluan 3 September 2026)**
- Ambang: **10**, menurut Watson dan McCabe (1996), NIST SP 500-235 bagian 2.5 halaman 15.
- Seluruh `src` backend: **33 fungsi** melampaui ambang.
- Modul progres: 25 fungsi, V(G) 2-12; melampaui ambang hanya `progress.repository.js:24` dengan **V(G)=12**; `progress.service.js:51` tepat di ambang, V(G)=10.
- Modul timelines: 11 fungsi, V(G) 2-6, tidak ada yang melampaui.
- Modul documentation: 12 fungsi, V(G) 2-8, tidak ada yang melampaui.
- `whatsapp.service.js:26`: **V(G)=17** — fungsi pengirim notifikasi, sumber kegagalan.

**Rujukan halaman yang sering ditanya**
- Prototyping: Pressman (2010), Bab 2, halaman 43-45.
- Verifikasi dan validasi: Pressman (2010), halaman 450-451, mengutip Boehm.
- Basis path testing: Pressman (2010), halaman 485-491.
- Equivalence partitioning dan boundary value analysis: Pressman (2010), halaman 497-498.
- UML: Pressman (2010), Appendix 1, halaman 841-862.
- Ambang V(G): NIST SP 500-235, bagian 2.5, halaman 15.
- BPMN: OMG (2013) v2.0.2, formal/2013-12-09, juga terbit sebagai ISO/IEC 19510.
- MSR: Hassan (2008).

**Struktur naskah**
- Tabel Bab 3: **3.1 sampai 3.10**; matriks penelusuran = **Tabel 3.9**; jadwal = **Tabel 3.10**.
- Subbab pengujian: **3.11.1 sampai 3.11.8**.
- Batasan masalah: **delapan** butir. Rumusan masalah dan tujuan: **tiga** butir, sejajar satu-satu.
- Lampiran: **A** lembar konfirmasi (dirujuk dari 3.6.3), **B** lembar penelaahan instrumen uji (dirujuk dari 3.11.8).
- Pengendalian rangkap peran: **PR-1, PR-2, PR-3** (PR-4 dihapus pada keputusan 3 September 2026).
- Uji injeksi kegagalan: **UK-01 sampai UK-06**. Klasifikasi sebab kegagalan: **K1 sampai K4**.

**Perangkat**
- Lenovo LOQ 15APH8, AMD Ryzen 5 7640HS, RAM 16 GB, Windows 11.
- Node.js 25.5.0, PostgreSQL 18.4, Git 2.52.0, Python 3.14.4, Dart SDK ^3.7.2.
- Fastify 5.8.5, Drizzle ORM 0.45.2, React 19.2.6, Vite 8.0.16, **Vitest 3.2.6**, BullMQ 5.79.0, ESLint 10.x dengan aturan `complexity: ["warn", 10]`.

---

## 6. Konsep yang harus dikuasai, bukan dihafal

Penguji sering menguji pemahaman dasar, bukan naskah. Kriteria "Pengetahuan komprehensif aspek teori dan praktis" (Parameter Penilaian, Tabel 18) menilai ini. Pastikan bisa menjelaskan tiap butir dalam dua kalimat tanpa membaca.

1. **Prototyping** — lima tahap berulang: komunikasi, perencanaan cepat, pemodelan perancangan cepat, konstruksi prototipe, penyerahan dan umpan balik. Tepat dipakai saat pemangku kepentingan sudah menetapkan tujuan umum tetapi belum mampu merinci kebutuhan fungsi dan fiturnya.
2. **Beda Prototyping dengan Waterfall dan Spiral** — Waterfall menuntut kebutuhan stabil di muka; Spiral menambahkan analisis risiko tiap putaran; Prototyping berputar pada umpan balik pengguna atas artefak yang dapat dilihat.
3. **Equivalence partitioning** — membagi ranah masukan jadi kelas yang diperlakukan sama, lalu menguji satu wakil tiap kelas. **Boundary value analysis** — menguji nilai tepat di batas, satu di bawah, dan satu di atas, karena kesalahan paling sering terjadi di batas.
4. **Black box vs white box** — black box menguji perilaku terhadap spesifikasi tanpa melihat struktur internal; white box menurunkan kasus uji dari struktur kendali program.
5. **V(G)** — jumlah jalur bebas linear; batas bawah jumlah kasus uji basis path. Dihitung dari graf alir (E - N + 2) atau dari jumlah simpul predikat ditambah satu.
6. **Verifikasi vs validasi** — "dibangun dengan benar" vs "membangun yang benar".
7. **Matriks penelusuran** — rantai masalah, kebutuhan, rancangan, kasus uji; membuktikan tiap kebutuhan berasal dari masalah nyata dan berakhir pada bukti uji.
8. **BPMN pool dan lane** — pool satu entitas peserta, lane pembagian peran di dalamnya.
9. **Mining Software Repositories** — memanfaatkan data sistem kendali versi untuk memahami evolusi dan proses pengembangan.
10. **Member checking** — mengembalikan data atau interpretasi kepada partisipan untuk diperiksa akurasinya; teknik penegakan kredibilitas, bukan pengambilan sampel.
11. **Kenapa ISO 25010 dan bukan McCall atau Boehm** — 25010 standar internasional mutakhir seri SQuaRE dengan definisi karakteristik yang baku dan dapat dirujuk; McCall dan Boehm model klasik yang tidak lagi menjadi rujukan standar.

---

## 7. Ceklis persiapan

**H-7**
- [ ] Naskah final diserahkan ke pembimbing dan minta ACC lisan atas perubahan besar sejak 1 September (uji terima dihapus, ISO 2023, judul, pengendalian rangkap peran, profil perusahaan).
- [ ] Daftar Isi dibangkitkan di Word: Ctrl+A lalu F9.
- [ ] Nomor halaman Daftar Tabel, Daftar Gambar, Daftar Lampiran diisi.
- [ ] Lambang Universitas Brawijaya dipasang di sampul (berkas ada di `Proposal/Gambar/`).

**H-5**
- [ ] Slide selesai, termasuk slide cadangan Bagian 2.
- [ ] Latihan penuh dengan pengatur waktu, minimal tiga kali. Catat menit tiap slide.
- [ ] Cetak Lampiran A dan B, bawa fisiknya.

**H-3**
- [ ] Latihan tanya jawab: minta orang lain membacakan pertanyaan Bagian 3 secara acak.
- [ ] Hafal Bagian 5 sampai bisa disebut tanpa melihat.
- [ ] Baca ulang `Bekal Sidang - Pertahanan Lampiran.md`.

**H-1**
- [ ] Uji proyektor, berkas cadangan slide dalam PDF di dua tempat.
- [ ] Naskah v7 dibuka di laptop, siap dicari dengan Ctrl+F saat tanya jawab.
- [ ] Tidur cukup. Kriteria "Sikap dan perilaku" (Parameter Penilaian, Tabel 12 dan 17) menilai ketenangan.

**Hari H**
- [ ] Datang lebih awal, pastikan urutan penyaji.
- [ ] Bawa: naskah cetak, lampiran cetak, laptop, adaptor, penunjuk laser bila ada.
- [ ] Sampaikan butir kelemahan Bagian 4 nomor 1 dan 2 secara proaktif pada bagian penutup presentasi, jangan menunggu ditanya.

---

## 8. Aturan menjawab

1. **Dengarkan sampai selesai.** Jangan menjawab di tengah pertanyaan.
2. **Ulangi inti pertanyaannya** satu kalimat sebelum menjawab. Ini memberi waktu berpikir sekaligus memastikan tidak salah tangkap.
3. **Jawab pokoknya lebih dahulu, alasannya belakangan.** Bukan sebaliknya.
4. **Tunjuk letaknya di naskah.** "Hal itu ada di Subbab 3.11.1, Tabel 3.2" bernilai lebih tinggi daripada jawaban benar tanpa rujukan.
5. **Kalau tidak tahu, katakan tidak tahu**, lalu sebut cara mencari tahunya. Kriteria penilaian menghargai ini jauh di atas jawaban mengarang.
6. **Jangan berdebat.** Kalau penguji salah tangkap, perbaiki dengan "mungkin penyampaian saya kurang jelas", bukan dengan "bukan begitu".
7. **Catat semua masukan.** Bawa buku catatan dan menulislah saat penguji bicara — ini terlihat dan dinilai.
