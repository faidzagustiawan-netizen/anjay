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
- **Asal:** kritik dosen, dicatat 8 November 2026 (Daftar Perubahan Berikutnya).
- **Aturan:** naskah harus menunjukkan unsur penelitian: alur penelitian
  berdasar *design science* (Peffers, et al., 2007), strategi evaluasi (Venable,
  Pries-Heje dan Baskerville, 2016), dan pemetaan RM ke tahap serta bukti.
- **Periksa:** Bab 3 masih menyebut dasar alur penelitian dan jenis evaluasi
  (formatif/sumatif); RM terjawab oleh bukti, bukan oleh "sistem sudah jadi".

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
