# Daftar Revisi Dosen (skripsi v2)

Sumber kebenaran isi skill `revisi-dosen`. Setiap butir memuat asal, tanggal,
aturan, pengecualian, dan contoh. Butir bertanda **(disimpulkan)** tidak diambil
dari catatan tertulis dosen, melainkan dari perubahan yang dikerjakan sesudah
revisi; perlakukan sebagai ⚠, bukan ✗, dan cocokkan dengan catatan asli bila ada.

Revisi v1 yang sudah tidak berlaku (metode kualitatif bersampel kecil,
retrospective pretest-posttest, ISO/IEC 25010 edisi 2023, rujukan gambar
Prototyping McLeod) sengaja tidak dimasukkan.

## A. Istilah dan judul

### R01 Jangan memakai "audit"
- **Asal:** dosen pembimbing, 4 November 2026 (commit cb7d51f).
- **Aturan:** "jejak audit", "catatan audit", "cakupan audit" diganti "*log*
  aktivitas", "catatan *log* aktivitas", "cakupan *log* aktivitas".
- **Pengecualian:** nama resmi (NIST AU *Audit and Accountability*), judul karya
  orang lain di Tabel 2.1 dan Daftar Pustaka, kutipan pertanyaan wawancara di
  Lampiran A, nama tabel basis data (`audit_logs`).
- **Contoh:** ✗ "tanpa jejak audit, pengguna dapat ..." → ✓ "tanpa *log*
  aktivitas, pengguna dapat ...".

### R02 Jangan memakai "integrasi" untuk pengembangan satu sistem
- **Asal:** dosen pembimbing, 4 November 2026. Menurut dosen, integrasi berarti
  menyatukan dua sistem.
- **Aturan:** untuk penambahan fitur pada sistem yang sama, pakai "pengembangan
  lanjut", "penambahan modul", "bagian sistem yang diubah", "kompatibel dengan
  sistem yang berjalan".
- **Pengecualian:** istilah teknis model *incremental* ("setiap inkremen
  diintegrasikan dan diuji", "integrasi dan pengujian per inkremen").
- **Contoh:** ✗ "titik integrasi fitur baru" → ✓ "bagian sistem yang perlu
  diubah untuk fitur baru"; ✗ "KNF-03 Integrasi tanpa regresi" → ✓ "Tanpa
  regresi".

### R03 Tidak ada kata "admin" pada judul
- **Asal:** penguji seminar proposal, 14 September 2026 (Lembar Revisi Seminar
  Proposal, v1); ditegaskan lagi pada judul v2 8 November ("pengguna", bukan
  "admin", karena peran admin diganti tim teknis dan CS).
- **Aturan:** judul, RM, dan tujuan tidak menamai objek dengan "admin".
- **Pengecualian:** "panel admin" atau "peran admin" di latar belakang, batasan,
  dan analisis, karena di sana menyebut kondisi sistem, bukan menamai objek.

## B. Rumusan masalah

### R04 RM bernada penelitian, bukan daftar pekerjaan proyek
- **Asal:** dosen pembimbing, 4 November 2026 ("Masih masalah project
  perusahaan, bukan penelitian").
- **Aturan:** RM menanyakan sesuatu yang dijawab dengan temuan (kondisi, faktor
  penyebab, efektivitas), bukan langkah kerja. "Bagaimana rancangan dan
  implementasi ..." ditolak.
- **Tanda bahaya:** RM diawali "Bagaimana merancang/membangun/membuat",
  "Bagaimana rancangan dan implementasi", atau hanya menyebut nama fitur.

### R05 Analisis kebutuhan bukan RM
- **Asal:** dosen pembimbing, 4 November 2026.
- **Aturan:** analisis kebutuhan cukup diuraikan di metodologi (Bab 3) dan
  dilaporkan di Bab 4; tidak dijadikan RM atau tujuan tersendiri.

### R06 Tidak "lebih mirip laporan PKL"
- **Asal:** kritik dosen, dicatat 8 November 2026.
- **Revisi terbaru (21 Desember 2026, dikonfirmasi penulis):** DSR dan kerangka evaluasi tambahan tidak diperlukan karena penelitian pengembangan telah terwakili model *incremental*. Ketentuan lama yang mengharuskan DSR tidak berlaku lagi.
- **Aturan aktif:** unsur penelitian tetap ditunjukkan melalui temuan masalah, justifikasi kebutuhan, pelaksanaan siklus SDLC, hasil pengujian dan uji penerimaan, analisis perbandingan, serta jawaban RM berbasis bukti. Jangan menambahkan layanan atau teori hanya untuk memperbanyak metode.
- **Periksa:** Bab 3 memetakan RM ke tahap dan bukti; Bab 4 memisahkan analisis kebutuhan tiap inkremen.

## C. Metode

### R07 Pemilihan SDLC berupa perbandingan berbasis kriteria
- **Asal:** penguji seminar proposal, 14 September 2026.
- **Aturan:** alasan "model X cocok untuk kondisi Y" tidak cukup, karena alasan
  semacam itu juga meloloskan RAD. Bandingkan beberapa model dengan kriteria yang
  sama, termasuk RAD, dan tulis jujur kekalahan model terdekat.

### R08 Gambar metode punya titik henti iterasi
- **Asal:** penguji seminar proposal, 14 September 2026.
- **Aturan:** gambar alur penelitian/metode memuat percabangan yang mengakhiri
  perulangan (mis. belah ketupat "Inkremen terakhir?").

### R09 Penyangga rangkap peran peneliti-pengembang-penguji
- **Asal:** kekhawatiran pembimbing (v1, CONTEXT pelajaran 5), masih relevan.
- **Aturan:** naskah menyebut cara membatasi subjektivitas: pengujian
  terotomasi, uji terima oleh staf perusahaan per peran, rekaman pelaksanaan.

## D. Klaim dan standar

### R10 Jangan menyebut standar yang tidak dipakai utuh
- **Asal:** penguji seminar proposal, 14 September 2026 (ISO/IEC 25010).
- **Aturan:** sebut kriteria yang benar-benar diuji. Standar boleh dirujuk
  sebagai sumber kontrol tertentu (mis. NIST SP 800-53 AC-2, AU-3) asal tidak
  diklaim dipenuhi seluruhnya.
- **Tanda bahaya:** "ISO", "sesuai standar", "memenuhi standar", "berstandar".

## E. Penulisan dan struktur (Bu Faiz)

### R11 Titik dua di tengah kalimat diganti kata hubung
- **Asal:** dosen menegaskan (Persiapan Bimbingan).
- **Aturan:** pakai *yaitu* (penjelasan), *antara lain* atau *seperti* (contoh),
  *berupa* (wujud), atau pecah menjadi dua kalimat.
- **Pengecualian:** titik dua di akhir kalimat pengantar sebelum daftar
  bernomor; label di dalam tabel; jam, rasio, dan multiplisitas (`0..*`).
- **Contoh:** ✗ "mengikuti prinsip hak minimum: pengguna hanya mendapat akses"
  → ✓ "mengikuti prinsip hak minimum, yaitu pengguna hanya mendapat akses".

### R12 Sitasi di naskah tanpa nomor halaman
- **Asal:** revisi penulisan Bu Faiz no. 10 (komentar Draf Bab 1-2).
- **Aturan:** naskah menulis (Pressman, 2010), bukan (Pressman, 2010, p.41)
  atau (..., hlm. 41). Nomor halaman dicatat di komentar draf untuk pengecekan.
- **Pengecualian:** kutipan langsung bila pedoman kampus mewajibkan halaman
  (Panduan Filkom butir 26); tanyakan dulu ke penulis.

### R13 Daftar referensi rata kiri dan seragam
- **Asal:** "perbaiki penulisan" daftar referensi (Persiapan Bimbingan).
- **Aturan:** paragraf daftar referensi rata kiri (bukan rata kiri-kanan) dan
  bentuk entri seragam (DOI vs "[online] Tersedia di ..." tidak dicampur tanpa
  alasan). Diperiksa pada DOCX hasil rakitan.

### R14 Bab 3 tanpa teori (disimpulkan)
- **Asal:** revisi teori Bu Faiz, diterapkan 29 Oktober 2026 (commit 6b5f6e2).
- **Aturan:** definisi dan penjelasan teori hanya di Bab 2. Bab 3 merujuk subbab
  Bab 2 ("subbab 2.2.6") dan menjelaskan cara pemakaiannya.
- **Tanda bahaya:** kalimat definisi ("X adalah ...", "X merupakan ...") disertai
  sitasi di Bab 3.

### R15 Teori pengujian dan metode di Bab 2 terpisah (disimpulkan)
- **Asal:** revisi teori Bu Faiz, 29 Oktober 2026.
- **Aturan:** Bab 2 memuat SDLC dan perbandingan metode, teori wawancara, serta
  pengujian *white box*, *black box*, dan uji terima dalam subbab tersendiri.

### R16 Judul subbab Bab 2 menyebut nama teori (disimpulkan)
- **Asal:** Daftar Perbaikan Lanjutan, 29 Oktober 2026.
- **Aturan:** mis. "2.2.3 *Role-Based Access Control* (RBAC)", bukan judul
  umum seperti "Pengendalian Akses".

### R17 Gambar 3.1 satu kolom, subbab Bab 3 satu per tahap (disimpulkan)
- **Asal:** Daftar Perbaikan Lanjutan, 29 Oktober 2026.
- **Aturan:** label tahap umum tanpa rincian dalam kurung; setiap kotak gambar
  punya subbab sendiri di Bab 3 dengan urutan yang sama.

### R18 Tidak ada halaman setengah kosong
- **Asal:** Bu Faiz, ditambahkan 9 November 2026 (contoh: proposal v4 halaman 25
  dan 26).
- **Aturan:** tidak boleh ada halaman yang isinya berhenti di sekitar separuh
  halaman atau kurang, termasuk halaman terakhir sebuah bab.
- **Dua penyebab yang sudah terjadi:**
  1. *Sisa paragraf di akhir bab.* Halaman 25 hanya berisi lima baris penutup
     Bab 2, lalu kosong karena Bab 3 dimulai di halaman baru. Perbaikan:
     padatkan atau pindahkan isi sebelumnya (mis. tabel/gambar di halaman
     sebelumnya, paragraf yang bisa diringkas) agar sisa itu naik ke halaman
     sebelumnya, atau tambahkan isi yang memang diperlukan sehingga halaman
     terakhir terisi.
  2. *Gambar atau tabel terdorong ke halaman berikutnya.* Halaman 26 kosong
     separuh bawah karena Gambar 3.1 tidak muat. Perbaikan: letakkan paragraf
     sesudah gambar (penjelasan gambar) sebelum gambar dalam urutan naskah agar
     mengisi ruang, perkecil gambar dalam batas terbaca, atau pindahkan gambar
     ke akhir paragraf yang merujuknya.
- **Pengecualian:** halaman bagian awal (sampul, pengesahan, kata pengantar,
  daftar isi/tabel/gambar) dan halaman terakhir naskah. Tetap laporkan bila
  ragu.
- **Cara cek:** `scripts/cek_halaman.py` pada PDF hasil rakitan; ukur sampai
  mana isi halaman berakhir.

## F. Urutan kerja dan sumber kebutuhan (akhir November 2026)

### R19 Kerjakan inkremen dahulu, baru tulis naskah
- **Asal:** teguran dosen pembimbing, dicatat 30 November 2026.
- **Aturan:** naskah tidak mendahului pengerjaan. Setiap inkremen menjalankan
  siklusnya sendiri, yaitu komunikasi dengan perusahaan, perencanaan, pemodelan
  (analisis kebutuhan dan rancangan), konstruksi, serta penyerahan dan evaluasi.
  Kebutuhan inkremen berikutnya baru ditetapkan sesudah komunikasinya. Susunan
  bab tetap (Bab 4 analisis, Bab 5 perancangan dan implementasi per inkremen,
  Bab 6 pengujian, Bab 7 penutup).
- **Cek:** naskah tidak menyatakan hasil, kebutuhan, atau rancangan inkremen yang
  belum dikerjakan sebagai hal yang sudah ditetapkan; bagian yang menunggu
  diberi penanda [MENUNGGU ...].

### R20 Setiap kebutuhan fungsional tertelusur ke hasil wawancara
- **Asal:** pertanyaan dosen atas KF inkremen 1 yang tidak berhubungan dengan
  hasil wawancara, dicatat 16 Desember 2026.
- **Aturan:** setiap KF memiliki kolom Sumber berisi kode jawaban wawancara
  (A..., B...). Keputusan peneliti yang tidak berasal dari narasumber tidak
  dimasukkan ke KF, melainkan dicatat terpisah sebagai keputusan perancangan
  beserta dasarnya.
- **Cek:** tabel KF Bab 4 dan Bab 5 tidak memuat baris dengan Sumber kosong atau
  hanya "analisis peneliti".

## G. Revisi tertulis bimbingan 20 November 2026

Butir R21-R31 berasal dari coretan dosen pada naskah proposal yang dibimbingkan
20 November 2026. Kolom **Catatan kritis** memuat penilaian penulis atas setiap
revisi. Revisi tetap dijalankan, tetapi butir yang bertentangan dengan rujukan
resmi atau maksudnya belum pasti dikonfirmasi ulang kepada dosen.

### R21 Tabel lanjutan memuat nama tabel lengkap
- **Aturan:** potongan tabel di halaman berikutnya diberi identitas
  "Tabel x.y Judul tabel (lanjutan)", bukan hanya "(lanjutan)".
- **Status:** sudah diterapkan otomatis oleh `tabel_lanjutan()` pada
  `Alat/rakit_proposal.py` (sesuai Panduan hlm. 49).
- **Catatan kritis:** cukup cek PDF hasil rakitan. Lebih baik lagi bila tabel
  pendek tidak sampai terpenggal (pindahkan paragraf atau atur letak tabel).

### R22 Sitasi paragraf pertama latar belakang
- **Aturan:** paragraf 1 subbab 1.1 yang bersitasi (Joint Task Force, 2020)
  direvisi.
- **Rincian dari penulis (16 Desember 2026):** yang dipersoalkan adalah letak
  sitasi di akhir paragraf dan nama penulis "Joint Task Force".
- **Catatan kritis:** coretan tidak menyebut apa yang salah, jadi ada tiga
  kemungkinan. (a) Empat klaim berbeda (identitas unik, akun bersama, pembagian
  tugas, isi catatan kejadian) ditopang satu sitasi di akhir paragraf. Perbaikan:
  sitasi per klaim atau sebut kontrolnya di kalimat. (b) Nama penulis lembaga
  "Joint Task Force" asing bagi pembaca. Perbaikan: sebut "NIST SP 800-53" di
  kalimat dan seragamkan entri pustaka. (c) Latar belakang dibuka dengan standar,
  bukan dengan masalah perusahaan. Perbaikan: buka dengan kondisi perusahaan,
  lalu standar sebagai pembanding. Pastikan maksud dosen sebelum menulis ulang;
  pilihan (a) paling aman dan dapat digabung dengan (b).

### R23 "pelindungan" diganti "perlindungan"
- **Aturan:** dosen meminta "pelindungan" diganti "perlindungan".
- **Catatan kritis:** revisi ini tidak bisa diterapkan buta. Nama resmi
  undang-undangnya adalah "Undang-Undang Nomor 27 Tahun 2022 tentang
  **Pelindungan** Data Pribadi", dan KBBI membedakan *pelindungan* (proses, cara,
  perbuatan melindungi) dari *perlindungan* (tempat berlindung; hal
  melindungi). Usul: nama undang-undang tetap ditulis sesuai aslinya, sedangkan
  pemakaian umum di luar judul undang-undang memakai "perlindungan" sesuai
  permintaan dosen. Sampaikan alasan ini bila dosen menanyakan.
- **Keputusan penulis (16 Desember 2026):** tidak diganti. Seluruh "pelindungan"
  dipertahankan sesuai KBBI dan nama resmi UU 27/2022. Siapkan alasan ini bila
  dosen menanyakan kembali.
- **Cek:** tidak ada; skrip tidak lagi menandai "pelindungan".

### R24 Satu subbab Bab 2 satu teori, tanpa "dan"
- **Aturan:** judul subbab landasan teori tidak menggabungkan dua teori dengan
  "dan". Melengkapi R16.
- **Temuan saat dicatat:** 2.2.1 Profil Perusahaan dan PodoRukun Track,
  2.2.5 *Design Science Research* dan Strategi Evaluasi, 2.2.8
  *Interview-Based Discovery* dan Analisis Tematik.
- **Catatan kritis:** pemecahan tidak harus menambah subbab. Strategi evaluasi
  (FEDS) adalah bagian dari kegiatan evaluasi DSR, sehingga cukup judul
  "*Design Science Research*" dengan strategi evaluasi sebagai isinya. Analisis
  tematik adalah teori tersendiri yang dipakai di 3.4 dan 3.5, jadi layak menjadi
  subbab sendiri. Profil perusahaan bukan teori; pertimbangkan judul "Profil
  PT PodoRukun" dengan PodoRukun Track sebagai isi. Hati-hati: memecah subbab
  menggeser nomor 2.2.x yang dirujuk Bab 3-6.

### R25 "Uji terima" menjadi "uji penerimaan" dan UAT dilengkapi
- **Asal:** coretan pada 2.2.14 (kata "terima" dilingkari, ditulis
  "penerimaan") dan 3.7 (judul serta kata pertama dilingkari), dengan catatan
  "lengkapi yang seperti apa".
- **Aturan:** istilah "uji terima" diganti "uji penerimaan" di seluruh naskah,
  termasuk Gambar 3.1, Tabel 3.4, Bab 6.3, dan kode UT. Subbab 2.2.14 dilengkapi
  dengan jenis UAT yang dipakai dan bentuk pelaksanaannya.
- **Catatan kritis:** penggantian istilah harus serentak; satu sisa "uji terima"
  akan tampak tidak konsisten. "Lengkapi yang seperti apa" paling masuk akal
  dibaca sebagai: jelaskan bentuk UAT yang dipakai, yaitu pengujian oleh
  pengguna akhir di lingkungan uji berdasarkan skenario per peran dengan
  kriteria lulus, dibedakan dari jenis lain (uji penerimaan operasional,
  kontrak, alfa/beta) menurut ISTQB. Jangan menambah jenis yang tidak
  dijalankan. Catatan Bab 3.1: hasil tidak dipasang di produksi, sehingga UAT
  ini berupa uji penerimaan di *staging*; sebutkan hal ini terus terang.
- **Cek:** skrip menandai "uji terima".

### R26 Tidak ada halaman kosong seperti halaman 30
- **Aturan:** sama dengan R18; contoh baru halaman 30 proposal 20 November.
- **Catatan kritis:** sumber masalah berulang adalah gambar atau tabel besar
  yang terdorong dan sisa akhir bab. Jalankan `scripts/cek_halaman.py` setiap
  sesudah merakit, bukan hanya sebelum bimbingan. Halaman akhir bab di bawah
  50% tetap perlu dinilai satu per satu, karena Bab baru selalu mulai di
  halaman baru.

### R27 Uji terima 3.7
- Digabung ke R25.

### R28 Subbab Jadwal Penelitian (3.10) dihapus
- **Aturan:** naskah skripsi tidak memuat subbab jadwal penelitian.
- **Catatan kritis:** setuju untuk naskah skripsi, karena jadwal adalah rencana
  dan pelaksanaannya sudah terbaca di Bab 5. Bila proposal masih harus
  dikumpulkan ulang, periksa dahulu apakah Panduan mewajibkan jadwal pada
  proposal. Tabel 3.7 ikut terhapus, sehingga nomor tabel sesudahnya bergeser.

### R29 Bab 3 tanpa sitasi
- **Aturan:** Bab 3 tidak menyebut sitasi apa pun. Teori dan sumbernya hanya di
  Bab 2; Bab 3 merujuk subbab 2.2.x. Menegaskan R14.
- **Temuan saat dicatat:** (Peffers, et al., 2007) dan (Venable, Pries-Heje dan
  Baskerville, 2016) di Bab 3.
- **Catatan kritis:** setuju, asalkan setiap klaim metode di Bab 3 yang
  sebelumnya bersitasi kini merujuk subbab Bab 2 yang memuat sumber tersebut.
  Bila klaim itu belum ada di Bab 2, pindahkan dahulu ke Bab 2, jangan dihapus
  begitu saja.
- **Cek:** skrip menandai setiap sitasi pada berkas Bab 3.

### R30 Kebutuhan nonfungsional dijelaskan berdasarkan sifat yang dibutuhkan
- **Asal:** revisi tertulis 20 November 2026; diperbarui 21 Desember 2026 (dikomunikasikan penulis).
- **Aturan aktif:** jangan memakai FURPS sebagai teori atau klasifikasi wajib. Sebutkan langsung kebutuhan nonfungsional utama yang digunakan, misalnya keamanan, keandalan, dan kompatibilitas. Jelaskan alasan kebutuhan, kriteria pemenuhan, dan cara pengujiannya.
- **Cek:** setiap KNF terkait kondisi sistem dan mempunyai cara pembuktian yang jelas; jangan menambah sifat yang tidak diuji atau mengklaim standar dipenuhi secara utuh (R10).
- **Pengecualian:** catatan historis revisi boleh menyebut FURPS sebagai pendekatan yang dibatalkan.

### R31 Use case UC01, UC02, UC03
- **Asal:** kode UC02, UC03, UC01 dilingkari, tanpa keterangan.
- **Catatan kritis:** maksudnya belum pasti. Dua dugaan, keduanya cocok dengan
  naskah. (a) Ketiga nama *use case* itu satu-satunya yang memuat "dan"
  ("Kelola akun staf dan peran", "Catat dan perbarui progres", "Catat dan ubah
  pembayaran"), sejalan dengan R24: satu *use case* satu tujuan. Dugaan ini
  paling kuat karena tepat tiga kode itu yang dilingkari. (b) Paragraf
  Gambar 4.7 menyebut UC02 dan UC03 sebelum UC01, sehingga urutannya tidak
  runtut. Perbaikan yang aman mencakup keduanya: nama *use case* satu tujuan
  tanpa "dan" dan uraian berurutan UC01, UC02, UC03. Memecah *use case*
  mengubah nomor UC yang dirujuk Bab 5 dan kasus uji; konfirmasi dulu kepada
  dosen bila ingin memecah, atau cukup ganti nama tanpa memecah.
- **Cek:** skrip menandai judul skenario UC yang memuat "dan".


### R32 Penyajian analisis kebutuhan per inkremen
- **Asal:** arahan terbaru dosen, dikomunikasikan penulis 21 Desember 2026.
- **Aturan:** Bab 4 dipisahkan berdasarkan inkremen; kebutuhan rinci inkremen kedua ditetapkan setelah komunikasi sesudah evaluasi inkremen pertama. Analisis masalah dipertahankan sebagai substansi, tetapi dapat digabung dengan pengumpulan data dan analisis awal. Bab 5 tidak mengulang analisis kebutuhan. Model dan bukti pengujian harus tetap konsisten dengan SDLC *incremental*.
