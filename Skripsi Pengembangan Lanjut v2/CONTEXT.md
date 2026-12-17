# Konteks Skripsi v2 — Baca Ini Dulu

Sumber kebenaran status skripsi v2. Ringkas sengaja: hanya yang memengaruhi keputusan. Arsip lengkap v1 ada di `../Skripsi Pengembangan SI v1/CONTEXT.md` (dibaca hanya bila perlu).

## Peta folder (dirapikan 17 Desember 2026)

| Folder | Isi |
|---|---|
| `Proposal/` | Naskah aktif saja: Draf Bab 1-6, Lampiran B-D, Matriks Hak Akses, Daftar Perubahan Berikutnya, `Draf Skripsi v2 - Bab 1-6` (.docx/.pdf hasil `Alat/rakit_skripsi.py`, beserta versi `_bersih`) |
| `Proposal/Gambar/` | Gambar yang dipakai naskah; `BPMN/` (AS-IS dan TO-BE), `Notasi/`, `Lama/` (gambar yang sudah tidak dipakai) |
| `Proposal/Versi Lama/` | Proposal versi sebelumnya (16 Okt, sitasi Mendeley 14 Okt, v3, v4), QA Mendeley, dan `Catatan/` (kerangka, pemeriksaan kalimat, usulan 2.1 yang sudah selesai) |
| `Bimbingan/` | Bahan dan catatan bimbingan dengan Pak Mahrus dan Bu Faiz |
| `Kunjungan Perusahaan/` | Panduan wawancara, lembar konfirmasi, bahan cetak, hasil wawancara kunjungan 1 |
| `Analisis/` | Temuan basis data, audit sitasi, salinan basis data (lokal, tidak di-commit) |
| `Referensi/` | Daftar referensi, BibTeX, PDF sumber, gaya sitasi Filkom |
| `Sistem/` | Lingkungan uji PodoRukun Track (backend/frontend lokal, tidak di-commit) |
| `Alat/` | Skrip perakit naskah dan analisis; `Lama/` berisi skrip yang tidak dipakai lagi (sekali pakai Oktober di `Lama/Riwayat Proposal/`, pembangkit dan perender diagram) |
| `Dokumen/`, `Template/`, `Panduan/` | Formulir dospem, templat Filkom, pedoman kampus |
| `Arsip/` | Cadangan lokal (tidak di-commit) |

## Identitas dan arah

- Muhammad Faidz Agustiawan, NIM 235150400111013. Pembimbing 1: Pak Mahrus. Pembimbing 2: Bu Faiz.
- Bidang: PSI, **Implementatif-Pengembangan Lanjut** (Panduan Filkom v3.0, B.1.1.4 hlm. 135-136; kriteria umum 2.5.1.2 hlm. 22-23).
- Objek: PodoRukun Track (panel admin, sistem yang sudah berjalan di tiga perusahaan).
- Arah disetujui Pak Mahrus 6 Oktober 2026, boleh dikembangkan lagi. Dasar: `Bimbingan/Bahan Bimbingan - Usulan Pengembangan Lanjut (Pak Mahrus).docx`.
  - M1 akun admin dipakai bersama, pembagian tugas tidak tercermin; M2 progres terbit ke pembeli tanpa pemeriksaan; M3 hapus permanen dan audit belum mencakup fitur inti.
  - F1 akun per staf + matriks hak akses; F2 penugasan staf per proyek; F3 alur verifikasi progres; F4 hapus aman; F5 jejak audit seluruh entitas; F6 (opsional) pengingat.
  - **Hasil pengembangan hanya untuk skripsi, tidak dipakai perusahaan di produksi** (7 Oktober 2026). Implementasi, pengujian, uji terima, dan analisis perbandingan dilakukan di lingkungan uji (staging) dengan salinan basis data teranonimkan. Keputusan penerapan ke produksi di luar lingkup.
  - Keterangan awal penulis (7 Oktober 2026, belum resmi): satu akun admin bisa dipakai lebih dari 5 orang lintas bidang; tidak ada pemeriksaan progres sebelum terbit; tidak ada laporan data terhapus/salah ubah (M3 ditulis sebagai risiko pengendalian, bukan keluhan); uji terima dan demo per inkremen "perlu diusahakan"; salinan basis data boleh dipakai. Dikonfirmasi resmi lewat `Kunjungan Perusahaan/Lembar Konfirmasi Perusahaan.md`. Bila F3 tidak dikehendaki perusahaan (B2), F3 dikeluarkan.

## Judul kerja (diganti 8 November 2026)

**Pengembangan Lanjut Modul Pengelolaan Aktivitas Pengguna pada Sistem Informasi Progres Konstruksi PT PodoRukun Menggunakan Model Incremental** (15 kata). Dipilih penulis karena "log aktivitas" hanya mewakili satu fitur, padahal pengendalian akses juga dikembangkan. Nama modul satu frasa tanpa "dan"; "pengguna", bukan "admin", karena peran admin diganti tim teknis dan CS pada matriks to-be. Definisi operasional di Bab 1 (paragraf penutup 1.1): pembatasan aktivitas sesuai peran dan proyek, pencatatan perubahan dan penghapusan di log aktivitas, pemulihan data terhapus. Istilah "log aktivitas" tetap dipakai untuk fitur pencatatan.

**Lingkup dan RM (8 November 2026):** penugasan staf per proyek (F2) **dikeluarkan**; pembatasan hanya pada pemakaian fitur per bidang melalui peran, pembatasan per perusahaan yang sudah ada tetap (alasan: staf memegang proyek mana pun sesuai kebutuhan, A7.8). Inkremen 1 = akun per staf + matriks hak akses; inkremen 2 = log aktivitas + hapus sementara/pemulihan. KF-04/05 dan UC02 dihapus (KF-04..09, UC01..06). RM: (1) kondisi dan faktor penyebab lemahnya pengelolaan aktivitas pengguna (analisis tematik, Bab 4.2 Tabel 4.2); (2) pengembangan berdasarkan faktor penyebab agar kompatibel dengan data dan fungsi lama (Bab 5); (3) efektivitas berdasarkan pengujian dan perbandingan (Bab 6). F1 dan F5 Tabel 4.2 berstatus indikasi, perlu konfirmasi pengawas.

Judul 4 November 2026 (revisi dosen pembimbing):
**Pengembangan Lanjut Modul Pengelolaan Log Aktivitas pada Sistem Informasi Progres Konstruksi PT PodoRukun Menggunakan Metode Incremental.** Dosen tidak setuju istilah "audit" (pakai "log aktivitas") dan "integrasi" untuk pengembangan satu sistem. Akun per staf, hak akses, dan penugasan proyek tetap dikembangkan sebagai prasyarat log aktivitas (dua masalah tetap). RM menjadi tiga: (1) bagaimana modul dikembangkan agar setiap perubahan/penghapusan tercatat atas nama staf beserta nilai lama-baru; (2) tingkat penerimaan pengguna dari uji terima; (3) sejauh mana kemampuan menelusuri dan memulihkan meningkat dibanding sistem lama. RM analisis kebutuhan dihapus (cukup di Bab 3).

Judul sebelumnya:
**Pengembangan Lanjut Pengendalian Akses dan Jejak Audit Sistem Informasi Progres Konstruksi PT PodoRukun Menggunakan Metode Incremental** (16 kata; diganti 29 Oktober 2026, sebelumnya "Pengembangan Lanjut Fitur Pengendalian Akses dan Jejak Audit pada Sistem Informasi PT PodoRukun"). Lingkup seluruh sistem, karena pembatasan akses dan jejak audit berlaku di semua modul. F3 verifikasi progres diposisikan sebagai pemisahan tugas dinamis di dalam pengendalian akses. Berbeda dari judul bahan bimbingan; sampaikan ke Pak Mahrus.

## Tenggat

- ~~Minggu 13-16 Oktober 2026: bimbingan proposal (Bab 1-3) dengan Bu Faiz~~ selesai; catatan revisi menyusul, Bab 4 (pengambilan data) boleh dimulai. **Fokus saat ini: kunjungan 1 perusahaan 21-23 Oktober.**
- **±27 Oktober 2026: P1, Bab 1-4 selesai** (mundur dari 20 Oktober, diputuskan 12 Oktober). Bab 4 = bab hasil pertama, yaitu analisis (proses bisnis existing, analisis masalah, kebutuhan dan pemodelannya).
- Jalur kritis: sesi konfirmasi kebutuhan dengan perusahaan harus terjadi sebelum Bab 4 dapat diselesaikan.

## Syarat kecukupan B.1.1.4 (daftar periksa)

Keunikan: (1) masalah pada proses bisnis yang sudah memakai SI berbasis perangkat lunak; (2) masalah spesifik yang diselesaikan teknologi tertentu; (3) pemilihan platform; (4) pemilihan pendekatan berorientasi objek atau terstruktur.

Penerapan metode: (1) model proses bisnis existing; (2) analisis masalah existing; (3) pernyataan dan pemodelan kebutuhan beserta metodenya; (4) model perancangan data dan proses/perilaku; (5) implementasi sesuai rancangan; (6) black box sesuai kebutuhan fungsi; (7) keselarasan analisis-rancangan-implementasi; (8) **pengujian sistem dan uji terima** sesuai kebutuhan; (9) **analisis perbandingan** hasil pengembangan lanjut dengan sistem existing; (10) proses sesuai SDLC yang dipakai.

Kompleksitas: minimal 2 masalah utama; seluruh siklus SDLC; pustaka/perkakas dijelaskan beserta referensinya. Analisis harus menunjukkan **urgensi** perbaikan atas sistem yang sudah ada, dan rancangan harus menjamin **integrasi** dengan sistem lama (2.5.1.2).

Catatan: berbeda dengan v1, uji terima dan analisis perbandingan **wajib** di v2.

## Gaya kerja (disepakati 6-7 Oktober 2026)

- Padat, fokus isi; tidak ada target halaman.
- Satu gagasan satu tempat; setiap teori Bab 2 harus terpakai di bab lain; tidak ada definisi umum; penelitian terdahulu berbentuk tabel perbandingan + satu paragraf posisi; tabel dan gambar tidak diparafrasekan.
- Tulang punggung naskah: tabel pemetaan masalah - fitur - tujuan - kriteria uji.
- Bertahap, tiap tahap disetujui penulis.
- Referensi secukupnya (30 hanya keinginan, bukan target), terbitan 2016 ke atas (buku teks dan standar dikecualikan), nasional SINTA dan internasional bereputasi. Yang tidak dapat diakses cukup didaftar. Keluaran: tabel Markdown + BibTeX di `Referensi/`.

## Pelajaran dari v1 (yang tetap berlaku)

1. **Jangan menyitasi yang belum dibaca langsung.** Perujukan sekunder diizinkan dengan bentuk "(A, 1999 disitasi dalam B, 2004, p.25)".
2. **Gaya sitasi Harvard-Anglia adaptasi Filkom** (Panduan 3.6.6, hlm. 54 dan 59): `Nama, Inisial., Tahun. Judul huruf kecil. Kota: Penerbit.` Tiga penulis ditulis lengkap; "et al." hanya untuk empat penulis atau lebih. v1 sempat salah memakai Cite Them Right.
3. **Jangan mengklaim standar yang tidak dipakai utuh.** Penguji sempro menolak penyebutan ISO/IEC 25010 karena tidak semua karakteristik diuji. Sebut kriteria yang diuji secara langsung.
4. **Pemilihan SDLC harus berupa perbandingan berbasis kriteria**, bukan "metode X cocok untuk kondisi Y" (alasan seperti itu juga meloloskan RAD). Gambar metode harus punya titik henti iterasi. Kerangka yang terbukti kuat: prasyarat model menurut sumber + faktor situasional Clarke dan O'Connor (2012).
5. **Rangkap peran pengembang-penguji-peneliti** dikhawatirkan pembimbing. Penyangga: black box terotomasi, uji terima oleh staf perusahaan per peran (kini mungkin karena akun tidak lagi dipakai bersama).
6. Jangan memakai argumen volume (data notifikasi hanya 100 pengiriman). Kegagalan WhatsApp ternyata hanya pada nomor dummy.
7. Lingkup rekan: Nabil Athaya (aplikasi mobile layanan pelanggan, sudah sempro, menyatakan backend dan dashboard admin adalah lingkup rekan satu tim); Dama Saputra Ganatha (TKMSI, analisis efisiensi sebelum-sesudah pada perusahaan yang sama). Batas lingkup harus tegas.
8. Data: salinan basis data 29 Agustus 2026 ada di `../Skripsi Pengembangan SI v1/Data project/`; salinan **12 Oktober 2026** (dipakai naskah dan lingkungan uji sejak 12 Oktober) ada di `Analisis/database-backups_podorukuntrack_backup_20261012_032452.sql/`. Keduanya tidak di-commit (`*.sql` di .gitignore) karena memuat data pelanggan. Nama perusahaan disamarkan menjadi Perusahaan A, B, C.
9. Profil PT PodoRukun dari proposal Nabil **belum diverifikasi**; jangan disalin tanpa konfirmasi.
10. Teknis .docx: jangan sunting dengan ElementTree tanpa mendaftarkan namespace; uji buka dengan Word COM, bukan hanya python-docx. Daftar Isi naskah v1 berupa teks statis; untuk v2 pakai field TOC dari Template.

## Fakta sistem yang dapat dipakai ulang

- Stack: Fastify 5, Drizzle ORM, PostgreSQL, BullMQ (antrean notifikasi), React 19 + Vite, Vitest sudah ada di backend dan frontend. Aplikasi pembeli: Flutter (lingkup Nabil). Repo: `D:\Podorukuntrack` (tidak selalu ada di mesin ini).
- Temuan basis data (12 Oktober 2026; rincian dan perbandingan dengan 29 Agustus di `Analisis/Temuan Basis Data.md`): 5 akun admin; progres 410, foto 2.324, pembayaran 1.488 diinput oleh 4 akun admin; `audit_logs` 4 Agustus-12 Oktober hanya mencakup pembayaran, penjualan, pengguna (988 dari 1.001 atas nama admin); 74 penghapusan pembayaran permanen; notifikasi terkirim seketika setelah progres disimpan atau diubah.

## Referensi v1 yang layak dipakai ulang (PDF ada di `../Skripsi Pengembangan SI v1/Referensi/Daftar Pustaka/`)

| Sumber | Untuk | Catatan |
|---|---|---|
| OMG (2013) BPMN 2.0.2 | notasi proses bisnis | standar, dikecualikan dari batas tahun |
| Pressman (2010) edisi 7 | model proses, UML (App. 1 hlm. 841-862), black box (hlm. 497-498), V&V (hlm. 450-451) | buku teks; halaman sudah terverifikasi |
| McLeod dan Schell (2007; terjemahan 2008) | kandidat SDLC (prototipe evolusioner, RAD, berfase), hlm. 200-209 | foto halaman ada |
| Clarke dan O'Connor (2012) | kerangka pemilihan SDLC | jurnal >10 tahun; perlu izin pengecualian atau pengganti terbaru |
| Motiwalla dan Thompson (2012) | sistem enterprise, kemungkinan pengendalian internal | buku; isi belum dibaca untuk v2 |
| Herdiansah dkk. (2025) | penelitian terdahulu monitoring pembangunan | JIKA 9(4) |
| Aprilisa dan Aulia (2024) | penelitian terdahulu prototyping | Jutin 7(1) |
| Ayu dkk. (2024), Fedianto dkk. (2024) | penelitian terdahulu black box | |
| Beynon-Davies dkk. (1999) | RAD bila dibandingkan | jurnal lama, pakai hanya bila perlu |

Tidak dipakai lagi: Hassan (2008), Hindle (2010) (khusus rekonstruksi), NIST SP 500-235 (white box), ISO/IEC 25010 preview, Sibthorp dkk.

## Keputusan metode (Tahap 3, 7 Oktober 2026)

- **SDLC: Incremental** (Pressman 2010, hlm. 41-42; diperiksa langsung dari PDF). Sejak 6 Desember 2026: analisis permasalahan sekali di awal (Bab 3.5, Bab 4), lalu setiap inkremen menjalankan analisis kebutuhan (diawali komunikasi), perancangan, implementasi, pengujian, evaluasi (Bab 3.6.1-3.6.5; Gambar 3.1 baru). Semula analisis kebutuhan seluruh fitur di awal. **Alasan utama sejak 7 Oktober: S3 satu pengembang + tenggat tetap (Pressman hlm. 42, "particularly useful when staffing is unavailable for a complete implementation by the business deadline")**; alasan kedua: evaluasi produk inti (inkremen 1) oleh pengawas, Pressman hlm. 41.
- Dasar tanpa produksi: Pressman hlm. 41, "*core product is used by the customer (or undergoes detailed evaluation)*". "Pengiriman" inkremen = pemasangan ke staging + evaluasi; ditulis terbuka di Bab 3.
- Kondisi penentu: S1 kebutuhan sebagian besar jelas tetapi bisa berubah; S2 pengguna hanya dua sesi resmi; S3 pengembang satu orang; S4 harus terintegrasi dengan sistem yang berjalan; S5 ketergantungan antarfitur; S6 Panduan poin 10 (iterasi sesuai kasus); S7 Bab 4 lebih dulu.
- Ditolak: Prototyping (kebutuhan relatif jelas, akses pengguna terbatas), RAD (tim dan JAD; McLeod hlm. 208), Scrum/XP (tanpa tim/PO), Spiral (analisis risiko formal). Waterfall paling dekat; kalah pada S1, S5, S6. Tulis perbandingannya jujur.
- **Inkremen:** 1 = F1 + F2 (M1, fondasi); 2 = F3 (M2); 3 = F5 + F4 (M3). **F6 dikeluarkan**, masuk saran di Bab Penutup.
- **Syarat selesai inkremen:** kasus uji black box lulus (terotomasi) + regresi lulus + evaluasi dicatat sebagai rencana inkremen berikutnya (inkremen 1 oleh pengawas di kunjungan 2; semua inkremen ditelaah pembimbing).
- **Tiga kunjungan** (diperbarui 12 Oktober): (1) 21-23 Okt konfirmasi as-is dan kebutuhan saja; BPMN to-be, matriks hak akses, dan sketsa layar disusun sesudahnya lalu ditinjau pengawas secara daring ±26 Okt (to-be tidak dibawa ke kunjungan 1 agar tidak menggiring jawaban); (2) ±4 Nov evaluasi inkremen 1 (produk inti) oleh pengawas + tinjauan sketsa F3; (3) ±19-20 Nov demo seluruh inkremen + uji terima per peran. Luring.
- **Semua kunjungan ke perusahaan utama saja** (7 Oktober): pengawasnya mewakili ketiga perusahaan dan sudah memantau audit. Pengawas = kandidat peran pemeriksa (F3) dan pembaca jejak audit (F5); pastikan di butir A2.2 dan A3.4.
- **Tenggat:** Bab 4 selesai ±27 Oktober; **Bab 6 selesai ±27 November** (satu inkremen = satu minggu, jadwal di Draf Bab 3 Tabel 3.4).
- **Alat:** Camunda Modeler (BPMN 2.0), PlantUML (UML 2.5; Java 21 sudah ada).
- **Integrasi** dibuktikan pada salinan kode dan basis data sistem berjalan (migrasi data lama + uji regresi).
- **Analisis perbandingan (poin 9):** kemampuan pengendalian sistem lama vs baru dengan skenario sama (entitas teraudit, aksi tertelusur ke orang, progres terverifikasi sebelum terbit, data terhapus yang dapat dipulihkan) + BPMN as-is vs to-be. Bukan dampak efisiensi (tidak ada data operasional; menghindari irisan dengan Dama).
- **Uji terima:** staf perusahaan per peran di staging; perusahaan kemungkinan bersedia, dipastikan di sesi konfirmasi.

## Status tahapan

- [x] Tahap 0: saring arsip v1 (7 Oktober 2026)
- [x] Tahap 1: peta kebutuhan referensi (K1-K4 disetujui 7 Oktober; peraturan di luar hitungan)
- [x] Tahap 2: 36 referensi + 5 peraturan, `Referensi/Daftar Referensi v2.md` + `referensi-v2.bib` (7 Oktober). Sisa: cek SINTA dan butir di bagian "Hal yang masih harus dicek"; seluruhnya belum dibaca
- [x] Bimbingan proposal dengan Bu Faiz (selesai, dicatat 18 Oktober): Bu Faiz memeriksa proposal secara rinci, catatan revisi menyusul. Sudah diizinkan mulai Bab 4, terutama pengambilan data.
- [ ] Kunjungan 1 perusahaan (21-23 Oktober); bahan: lembar konfirmasi (A1.5 dan A5.7 ditambah 18 Oktober; Lampiran A proposal belum disamakan), `Kunjungan Perusahaan/Bahan Cetak Kunjungan 1 - Kondisi Saat Ini.pdf` (matriks bagian A bahasa awam + BPMN AS-IS 1-3, dari `Alat/cetak_bahan_kunjungan.py`)
- [x] Tahap 3: pemilihan SDLC (Incremental, 7 Oktober)
- [x] Tahap 4: kerangka bab (`Proposal/Versi Lama/Catatan/Kerangka Bab 1-4.md`, 4 rumusan masalah) + lembar konfirmasi md/docx (7 Oktober)
- [ ] Tahap 5: penulisan Bab 1-4
  - [x] Bab 1 draf 2 (`Proposal/Draf Bab 1.md`, 7 Oktober): disetujui setelah 8 temuan penilaian diterapkan. Sisa penanda: [KONFIRMASI A1/B1/C1] (sesi perusahaan), [VERIFIKASI KODE] (pengendalian akses dan audit yang sudah ada).
  - [x] Bab 2 draf 1 (`Proposal/Draf Bab 2.md`, 7 Oktober). 2.2 masih bertanda [TAMBAH BILA DIDAPAT] untuk ISO 14764/SWEBOK.
  - Daftar referensi hanya memuat yang disitasi (Panduan). Tersitasi di Bab 1-3: 29 (per 12 Oktober). Angka 30 bukan target; jangan menambah sitasi yang tidak dibutuhkan isi naskah.
  - Pelajaran: halaman tercetak PDF tidak selalu = nomor halaman PDF dikurangi tetap (Dumas offset 21-28, Moh ada sampul). Selalu cek angka tercetak di halaman itu sendiri.
  - Susunan bab skripsi disetujui: Bab 4 Analisis Kebutuhan; Bab 5 Perancangan dan Implementasi (per inkremen); Bab 6 Pengujian dan Analisis Perbandingan; Bab 7 Penutup.
