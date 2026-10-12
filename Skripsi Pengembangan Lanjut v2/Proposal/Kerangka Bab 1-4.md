# Kerangka Bab 1-4 (Tahap 4)

Draf 7 Oktober 2026, menunggu persetujuan. Kerangka ini menetapkan **isi dan sumber tiap subbab**, bukan jumlah halaman. Aturan tulis: satu gagasan satu tempat; teori Bab 2 harus terpakai di Bab 3-4; tabel tidak diparafrasekan.

Acuan Panduan Filkom v3.0: 3.4.1 (Pendahuluan), 3.4.2 (Landasan Kepustakaan), 3.4.3 (Metodologi; **tidak boleh memuat daftar kebutuhan atau hasil rancangan**), 3.8.2 (proposal wajib Jadwal Penelitian), B.1.1.4 (syarat Pengembangan Lanjut).

## 0. Judul

**Judul kerja (disepakati 7 Oktober 2026, 13 kata):**
> Pengembangan Lanjut Fitur Pengendalian Akses dan Jejak Audit pada Sistem Informasi PT PodoRukun

- Lingkup **seluruh sistem**: pembatasan hak akses dan jejak audit berlaku di semua modul (progres, foto, pembayaran, penjualan, unit, pengguna).
- Tepat disebut pengembangan lanjut: sistem berjalan sudah memiliki pengendalian akses (`shared/utils/scopes.js`) dan pencatatan audit (`shared/utils/audit.js`, `audit_logs` 3 entitas), tetapi belum lengkap. Perlu diverifikasi ulang ke kode saat Bab 4.
- Verifikasi progres (F3) tidak disebut di judul; diposisikan sebagai pemisahan tugas dinamis, bagian dari pengendalian akses (kim2020; nist2020 AC-5). Bab 2.3-2.4 wajib menjelaskan kaitan ini.
- Berbeda dari judul di bahan bimbingan Pak Mahrus; **sampaikan pada bimbingan berikutnya**.

## 1. Tulang punggung naskah

Tabel ini menjadi Tabel 1.1 dan dirujuk dari Bab 3, Bab 4, dan bab pengujian. Isinya tidak ditulis ulang di tempat lain.

| Masalah | Bukti (Bab 4) | Fitur | Inkremen | Kriteria uji | Ukuran perbandingan (existing ke usulan) |
|---|---|---|---|---|---|
| **M1** Satu akun admin dipakai banyak orang lintas bidang; pembagian tugas tidak tercermin | 5 akun admin; progres, foto, pembayaran diinput 4 akun; keterangan perusahaan: satu akun dapat dipakai lebih dari 5 orang dari berbagai bidang | F1 akun per staf + matriks hak akses; F2 penugasan staf per proyek | 1 | Setiap peran hanya dapat menjalankan aksi sesuai matriks; staf hanya melihat proyek tugasnya | Aksi yang tertelusur ke orang: akun bersama ke individu; aksi di luar wewenang yang tertolak |
| **M2** Progres langsung terbit ke pembeli tanpa pemeriksaan orang kedua | Notifikasi terkirim seketika setelah disimpan; keterangan perusahaan: tidak ada pemeriksaan | F3 alur verifikasi (diajukan, disetujui/ditolak, terbit; pengaju tidak boleh menyetujui ajuannya sendiri) | 2 | Transisi status sah dan tidak sah; notifikasi hanya setelah disetujui | Progres yang diperiksa sebelum terbit: 0% ke 100% |
| **M3** Perubahan dan penghapusan tidak tertelusur dan tidak dapat dipulihkan | `audit_logs` hanya 3 entitas sejak Agustus 2026; 43 penghapusan pembayaran permanen; keterangan perusahaan: belum ada laporan kehilangan, jadi ditulis sebagai **risiko pengendalian, bukan keluhan** | F5 jejak audit seluruh entitas (siapa, kapan, nilai lama dan baru); F4 hapus sementara, persetujuan hapus, pemulihan | 3 | Setiap operasi tercatat lengkap; data terhapus dapat dipulihkan; hapus permanen hanya lewat persetujuan | Entitas teraudit: 3 ke seluruhnya; data terhapus yang dapat dipulihkan: 0 ke seluruhnya |

## 2. Bab 1 Pendahuluan

| Subbab | Isi | Sumber |
|---|---|---|
| 1.1 Latar belakang | Piramida terbalik dalam 5-6 paragraf: (1) sistem informasi perusahaan pengembang perumahan menyimpan data yang dipakai bersama oleh banyak bidang dan sebagian diterbitkan ke pembeli, sehingga perlu pengendalian internal (pemisahan tugas, identitas unik, jejak audit); (2) PodoRukun Track sudah berjalan di tiga perusahaan dan sudah memiliki pengendalian akses serta pencatatan audit, tetapi terbatas; (3) temuan basis data M1-M3 secara ringkas, rinciannya di Bab 4; (4) dampak yang paling terasa bagi pembeli: progres terbit tanpa pemeriksaan, padahal pembeli rumah inden tidak dapat memeriksa bangunan; (5) penelitian terdahulu membangun sistem baru, dan yang paling dekat (Majid dkk., 2026) memakai RBAC dan verifikasi untuk pimpinan internal, tanpa jejak audit dan hapus aman; (6) kalimat jembatan ke pengembangan lanjut | coso2013, nist2020, moh2024, kim2020, wong2020, uu8-1999, majid2026, herdiansah2025 |
| 1.2 Rumusan masalah | Empat pertanyaan (lihat bagian 6); substansi M1-M3 cukup dirujuk ke Tabel 1.1 | |
| 1.3 Tujuan | Mencerminkan rumusan masalah satu per satu | |
| 1.4 Manfaat | Bagi perusahaan (rancangan pengendalian siap diterapkan), bagi pembeli (informasi terverifikasi), bagi keilmuan (penerapan pemisahan tugas pada SI konstruksi skala kecil). Tanpa "syarat kelulusan" (dilarang Panduan) | |
| 1.5 Batasan masalah | Hanya batasan yang memengaruhi pembacaan hasil: (1) hasil diimplementasikan dan dievaluasi di lingkungan uji dengan salinan basis data teranonimkan, keputusan penerapan di luar lingkup; (2) sisi panel admin web, aplikasi bergerak pembeli adalah lingkup Nabil; (3) perbandingan mengukur kemampuan pengendalian, bukan efisiensi operasional (lingkup Dama) | |
| 1.6 Sistematika pembahasan | Satu kalimat per bab | |

## 3. Bab 2 Landasan Kepustakaan

Hanya teori yang dipakai di Bab 3-4. Tidak ada definisi umum seperti "pengertian sistem" atau "pengertian informasi".

| Subbab | Isi | Dipakai di | Sumber |
|---|---|---|---|
| 2.1 Kajian pustaka | **Tabel 2.1** delapan penelitian dalam dua kelompok (A objek perumahan, B pola pengendalian dari bidang lain); kolom: objek dan metode, kendali akses, verifikasi (oleh, untuk), penolakan persetujuan atas ajuan sendiri, jejak audit, penghapusan, pengujian; lalu tiga paragraf: celah kelompok A, pola dan batas kelompok B, posisi penelitian | 1.1, 4.2 | majid2026, herdiansah2025, wanita2023, ginting2024, suharso2026, mary2025, asrofi2026, wantah2026, dewi2026, rehman2022 |
| 2.2 Pengembangan lanjut sebagai pemeliharaan perfektif | Jenis pemeliharaan; syarat integrasi dengan sistem berjalan | 3.1, 3.7 | swebok2024 atau iso14764, pressman2010 |
| 2.3 Pengendalian internal dan pemisahan tugas | Prinsip pemisahan tugas yang tidak sejalan; SoD statis (F1) dan dinamis (F3) | 4.2, 4.5 | coso2013, kim2025, kim2020, nist2020 (AC-5) |
| 2.4 Identitas unik dan kendali akses berbasis peran | Larangan akun bersama, identitas unik, matriks hak akses, akses yang tidak terkendali sebagai kerentanan | 4.2, 4.4 | nist2020 (AC-2(9), IA-2), moh2024, anas2024, owasp2021 (V4) |
| 2.5 Jejak audit dan penghapusan aman | Isi minimum catatan audit (siapa, kapan, apa, nilai lama dan baru), hapus sementara dan pemulihan, batas penyimpanan data pribadi | 4.5 | nist2020 (AU-2, AU-3), owasp2021 (V7), regueiro2021, uu27-2022 |
| 2.6 Model proses Incremental | Alur inkremen, syarat penerapan, evaluasi sebagai pengganti pemakaian (hlm. 41) | 3.3 | pressman2010, kuhrmann2019 |
| 2.7 Analisis dan pemodelan proses bisnis | Penemuan proses, analisis kualitatif, perancangan ulang; notasi BPMN | 4.1-4.3 | dumas2018, omg2013 |
| 2.8 Pemodelan berorientasi objek | Use case, kelas, sekuens, state machine (alur status F3) | 4.6, bab perancangan | omg2017, pressman2010 |
| 2.9 Pengujian black box dan uji terima | Equivalence partitioning, boundary value, regresi; uji terima oleh pengguna per peran | 3.8 | pressman2010, fedianto2024, ayu2024, putri2025 |

## 4. Bab 3 Metodologi Penelitian

Hanya cara meneliti. Daftar kebutuhan dan hasil rancangan **tidak** masuk sini.

| Subbab | Isi |
|---|---|
| 3.1 Tipe dan strategi penelitian | Implementatif-Pengembangan Lanjut (B.1.1.4), pembuatan artefak TI pada sistem yang berjalan |
| 3.2 Subjek, lokasi, dan lingkungan | Tiga perusahaan pengguna (disamarkan A, B, C); lingkungan uji staging; salinan basis data 29 Agustus 2026 teranonimkan |
| 3.3 Model proses dan alur penelitian | **Gambar 3.1** alur penelitian (analisis sekali, lalu tiga inkremen dengan belah ketupat syarat selesai); **Tabel 3.1** perbandingan model proses (Waterfall, Prototyping, RAD, Scrum/XP, Spiral, Incremental) beserta prasyarat dan keadaan kasus S1-S7; syarat selesai inkremen |
| 3.4 Pengumpulan data | Studi data basis data, studi dokumen dan kode sistem, sesi konfirmasi (lembar konfirmasi, Lampiran A), demo per inkremen |
| 3.5 Analisis kebutuhan | Langkah: BPMN as-is, analisis masalah, BPMN to-be, aktor dan peran, kebutuhan fungsional dan nonfungsional, use case. Teknik saja, hasilnya di Bab 4 |
| 3.6 Perancangan | Pendekatan berorientasi objek (B.1.1.4 keunikan poin 4); artefak: kelas, sekuens, state machine, skema data dan migrasi |
| 3.7 Implementasi dan integrasi | Stack yang ada (Fastify, Drizzle, PostgreSQL, React); integrasi dibuktikan dengan migrasi data lama dan regresi |
| 3.8 Pengujian | Black box EP/BVA terotomasi (Vitest) per inkremen + regresi; uji terima per peran oleh staf; pengendalian rangkap peran peneliti (otomasi, rekaman, telaah instrumen oleh pembimbing) |
| 3.9 Analisis perbandingan | Ukuran pada kolom terakhir Tabel 1.1, diukur dengan skenario yang sama pada sistem existing dan usulan; BPMN as-is vs to-be |
| 3.10 Etika dan perlindungan data | Izin perusahaan, anonimisasi, data tidak dibagikan, UU PDP |
| 3.11 Peralatan | Spesifikasi perangkat keras dan perangkat lunak (sebagian dari v1, diperbarui) |
| 3.12 Jadwal penelitian | Tabel atau Gantt (wajib untuk proposal) |

## 5. Bab 4 Analisis Kebutuhan

Untuk P1 sekitar 27 Oktober (mundur dari 20 Oktober karena kunjungan 1 pada 21-23 Oktober). Memenuhi B.1.1.4 penerapan metode poin 1-3.

| Subbab | Isi | Masukan |
|---|---|---|
| 4.1 Sistem dan proses bisnis existing | Gambaran singkat PodoRukun Track beserta pengendalian akses dan audit yang sudah ada; **BPMN as-is** untuk tiga proses kunci saja: pelaporan progres, pencatatan pembayaran, serta koreksi dan penghapusan data | Kode sistem, sesi konfirmasi |
| 4.2 Analisis permasalahan | M1-M3 dengan bukti data, **penyebab** (keterbatasan sistem, prosedur, atau kualitas data), dan dampak pengendaliannya (urgensi, 2.5.1.2); dasar: `Analisis/Temuan Basis Data 29 Agustus 2026.md` | Basis data 29 Agustus, Bab 2.3-2.5 |
| 4.3 Proses bisnis usulan | **BPMN to-be**; letak perubahan dibanding as-is | Dumas |
| 4.4 Aktor, peran, dan matriks hak akses | Peran dari sesi konfirmasi (misalnya Tim Teknis, Keuangan, Pemasaran, Pemeriksa, Admin); matriks peran terhadap aksi **di seluruh modul** | Sesi konfirmasi, kode `scopes.js` |
| 4.5 Kebutuhan fungsional dan nonfungsional | Kode KF per inkremen; nonfungsional terbatas pada yang diuji (keterlacakan, integrasi tanpa regresi, kompatibilitas data lama dan API aplikasi pembeli). **Keputusan data lama** sebagai kebutuhan nonfungsional: (1) 382 progres lama berstatus terbit tanpa riwayat pemeriksaan (bukan "disetujui"); (2) 5 akun admin lama dipetakan ke peran baru atau dinonaktifkan setelah akun per staf dibuat; (3) 572 catatan `audit_logs` lama dipertahankan dengan nilai lama kosong; (4) penghapusan pembayaran, progres, dan dokumentasi menjadi hapus sementara, dan trigger `update_total_dibayar` mengabaikan baris terhapus; (5) notifikasi progres dikirim saat terbit, bukan saat disimpan atau diubah; (6) API yang dibaca aplikasi pembeli hanya mengembalikan progres terbit | Temuan basis data, kode |
| 4.6 Pemodelan kebutuhan | Diagram use case + skenario use case utama | |
| 4.7 Pembagian inkremen dan matriks penelusuran awal | Kebutuhan ke inkremen; masalah ke kebutuhan ke kasus uji (diisi bertahap) | |

## 6. Rumusan masalah dan tujuan (draf)

| No | Rumusan masalah | Tujuan |
|---|---|---|
| 1 | Bagaimana hasil analisis proses bisnis dan kebutuhan pengembangan lanjut fitur pengendalian akses dan jejak audit pada Sistem Informasi PT PodoRukun untuk mengatasi akun bersama, progres yang terbit tanpa verifikasi, serta perubahan dan penghapusan data yang tidak tertelusur? | Menganalisis proses bisnis dan menyusun kebutuhan pengembangan lanjut fitur pengendalian akses dan jejak audit ... |
| 2 | Bagaimana rancangan dan implementasi pengembangan lanjut yang memenuhi kebutuhan tersebut dan terintegrasi dengan sistem yang berjalan? | Merancang dan mengimplementasikan ... (digabung karena pada model Incremental keduanya dikerjakan per inkremen) |
| 3 | Bagaimana hasil pengujian black box dan uji terima pengembangan lanjut tersebut? | Menguji ... (B.1.1.4 poin 6 dan 8) |
| 4 | Bagaimana perbandingan kemampuan pengendalian sistem sebelum dan sesudah pengembangan lanjut? | Membandingkan ... (B.1.1.4 poin 9) |

## 7. Lampiran yang direncanakan

- Lampiran A: Lembar konfirmasi proses bisnis dan kebutuhan (draf terpisah: `Lembar Konfirmasi Perusahaan.md`).
- Lampiran B: Ringkasan temuan basis data (teranonimkan).
- Lampiran C: Instrumen uji terima per peran (menyusul setelah Bab 4).
