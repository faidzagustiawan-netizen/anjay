# Bahan Belajar Bimbingan: Tanya Jawab Baris per Baris

Acuan: `Proposal Skripsi v2 - sitasi Mendeley.docx` (keadaan 16 Oktober 2026). Disusun untuk bimbingan dengan dosen yang menanyakan isi naskah kalimat demi kalimat.

Cara memakai:

1. Hafalkan **Bagian 1** (pitch dan angka). Dosen sering memulai dari sini, dan jawaban yang ragu pada angka langsung melemahkan seluruh naskah.
2. Baca **Bagian 2** sambil membuka naskah. Setiap subbab berisi isi inti, kalimat yang rawan ditanya, dan pembelaannya.
3. Latih **Bagian 3** dengan menutup kolom jawaban. Jawab dengan kata-kata sendiri; jawaban ideal di sini adalah kerangka, bukan naskah hafalan.
4. Baca **Bagian 4** sebelum berangkat: celah yang sebaiknya kamu akui lebih dulu atau perbaiki.

Prinsip menjawab: **(1) jawab langsung, (2) sebut dasarnya (data, kode, atau sumber beserta halaman), (3) akui batasnya bila ada.** Jangan membela kalimat yang memang lemah; katakan "Baik, Bu/Pak, akan saya perjelas di bagian ..." lalu catat.

---

## Bagian 1. Hafalan inti

### 1.1 Pitch satu menit

> PodoRukun Track sudah dipakai tiga anak perusahaan PT PodoRukun. Dari kode dan salinan basis data 12 Oktober 2026, saya menemukan tiga masalah pengendalian. Pertama, semua staf memakai satu peran admin dengan hak yang sama di semua modul, sehingga pembagian tugas tidak ditegakkan dan tindakan tidak tertelusur ke orang. Kedua, progres langsung terbit ke pembeli dan memicu notifikasi tanpa pemeriksaan orang kedua yang direkam sistem. Ketiga, audit belum mencakup progres dan foto, perubahan pembayaran tidak menyimpan nilai lama, dan penghapusan bersifat permanen. Saya mengembangkan lima fitur dalam tiga inkremen: akun per staf dengan matriks hak akses dan penugasan per proyek; alur verifikasi progres yang menolak persetujuan atas ajuan sendiri; serta jejak audit nilai lama-baru dan hapus yang dapat dipulihkan. Semua diuji di staging dengan black box terotomasi dan uji terima per peran, lalu dibandingkan dengan sistem lama memakai lima ukuran kemampuan pengendalian.

### 1.2 Peta masalah, fitur, inkremen

| Masalah | Fitur | Inkremen | Ukuran perbandingan |
|---|---|---|---|
| M1 akun admin dipakai bersama, pembagian tugas tidak tercermin | F1 akun per staf + matriks hak akses; F2 penugasan staf per proyek | 1 (28 Okt-3 Nov) | Keterlacakan tindakan ke orang; penolakan aksi di luar hak |
| M2 progres terbit tanpa pemeriksaan orang kedua | F3 alur verifikasi progres (baru dan revisi) | 2 (5-11 Nov) | Progres yang terbit tanpa persetujuan tercatat |
| M3 perubahan dan penghapusan tidak tertelusur, tidak dapat dipulihkan | F5 jejak audit; F4 hapus yang dapat dipulihkan dengan persetujuan | 3 (12-18 Nov) | Cakupan audit; pemulihan penghapusan |

F6 (pengingat) dikeluarkan dan masuk saran Bab 7.

### 1.3 Angka yang wajib hafal (salinan basis data 12 Oktober 2026)

| Angka | Arti | Jenis bukti |
|---|---|---|
| 5 | akun berperan admin (satu perusahaan 2 akun, lainnya 1) | Fakta |
| 4 | akun admin yang mengisi seluruh progres, foto, pembayaran | Fakta |
| 410 / 2.324 / 1.488 | catatan progres / foto / pembayaran | Fakta |
| 988 dari 1.001 (99%) | catatan audit atas nama akun admin; 13 sisanya peran lain | Fakta |
| 4 Agustus-12 Oktober 2026 | rentang catatan audit (audit baru berjalan Agustus) | Fakta |
| 236 dari 410 (58%) | progres pernah diubah setelah dibuat (selang > 1 menit) | Fakta bahwa berubah; **bukan** bukti progres keliru |
| 261 | perubahan pembayaran tercatat tanpa nilai lama | Fakta |
| 74 | penghapusan pembayaran permanen, tanpa nominal yang dihapus | Fakta |
| 37 | penghapusan yang waktu inputnya tercatat di audit (sisanya dibuat sebelum audit berjalan) | Fakta |
| 31 dari 37 | dihapus kurang dari sehari setelah dicatat | **Indikasi** koreksi salah input |
| 0 | catatan audit untuk progres dan foto | Fakta |
| > 5 orang per akun | keterangan awal, **belum resmi**; dikonfirmasi di A1.1 | Keterangan awal |

### 1.4 Tanggal penting

- 6 Oktober: arah pengembangan lanjut disetujui Pak Mahrus.
- 7 Oktober: hasil hanya untuk skripsi, tidak dipasang di produksi.
- 21-23 Oktober kunjungan 1 · ±26 Oktober tinjauan daring · ±27 Oktober P1 (Bab 1-4) · 4 November kunjungan 2 · 19-20 November kunjungan 3 · ±27 November Bab 5-6.

### 1.5 Kode sumber yang mendukung temuan (bila dosen minta bukti teknis)

- `scopes.js` (`getTenantScope`): admin dan direksi hanya dibatasi per perusahaan (`company_id`), tidak per proyek.
- `authorize('admin')` dipakai untuk seluruh rute tulis: progres, dokumentasi, unit, proyek, klaster, kepemilikan dan pembayaran.
- `recordAudit` tidak dipanggil di controller progres dan dokumentasi; audit bersifat upaya-terbaik (kegagalan ditelan).
- `assignment.controller.js:120-147`: perubahan pembayaran hanya mencatat nilai baru.
- `DELETE FROM` fisik untuk progres, dokumentasi, pembayaran, kepemilikan; komentar pengembang sendiri menyebut tidak ada soft delete.
- `progress.service.js`: notifikasi dikirim saat progres dibuat dan saat tahap/persentase diubah.

---

## Bagian 2. Bahan per bagian naskah

### Judul

**Pengembangan Lanjut Fitur Pengendalian Akses dan Jejak Audit pada Sistem Informasi PT PodoRukun** (13 kata).

- "Pengembangan Lanjut" menandai jenis B.1.1.4 Panduan Filkom v3.0 (hlm. 135-136): sistem sudah berjalan, masalah ada pada proses bisnis yang sudah memakai SI.
- "Pengendalian akses" memayungi F1, F2, dan F3. F3 masuk ke sini karena menolak persetujuan atas ajuan sendiri adalah **pemisahan tugas dinamis**, bentuk kendali akses (Kim, et al., 2020, p.167).
- "Jejak audit" memayungi F5 dan F4 (hapus yang dapat dipulihkan bertumpu pada catatan audit nilai lama).
- Kata "admin" dihapus karena pembatasan akses dan audit berlaku lintas modul, bukan hanya panel admin.
- Rawan: judul menyebut "Sistem Informasi PT PodoRukun", sedangkan isi menyebut "PodoRukun Track". Siapkan jawaban: PodoRukun Track adalah nama sistem informasi perusahaan tersebut; judul memakai nama perusahaan agar konteks organisasi jelas.

### 1.1 Latar Belakang

**Paragraf 1 (teori).** Tiga klaim: SoD mencegah kecurangan dengan mempersempit peluang kolusi; masalah SoD sering menjadi penyebab lemahnya pengendalian internal (Kim, et al., 2020); NIST mensyaratkan identitas unik, membatasi akun bersama, dan isi catatan audit (Joint Task Force, 2020).
- Rawan: Kim membahas sistem **akuntansi**; NIST untuk **lembaga federal AS**. Pembelaan: keduanya dipakai sebagai kerangka tujuan kontrol, bukan klaim kepatuhan. Pembayaran pada PodoRukun Track memang transaksi keuangan, dan progres adalah informasi yang diterbitkan ke pihak luar, sehingga prinsip SoD berlaku.

**Paragraf 2 (objek).** Web + aplikasi bergerak; tiga anak perusahaan; tim teknis mengisi progres dan foto, keuangan mengisi pembayaran, pemasaran mengelola penjualan. Progres yang disimpan langsung tampil dan memicu notifikasi, termasuk saat diubah.
- Rawan: pembagian bidang ini sumbernya apa? Dari keterangan awal dan struktur menu; dikonfirmasi di A1.2 dan A5.3.

**Paragraf 3 (M1).** Satu peran admin, hak ubah dan hapus di semua modul, tanpa pembatasan per proyek. Kalimat kunci: **"Akun per orang saja tidak menyelesaikan masalah ini selama setiap akun memegang hak yang sama."** Inilah alasan F1 dan F2 harus bersama.
- Moh, et al. (2024): banyak sistem dibangun dengan anggapan satu akun satu pengguna, padahal berbagi akun lazim. Jangan klaim Moh meneliti tempat kerja; responden Moh terutama berbagi dengan keluarga.

**Paragraf 4 (M2 dan M3).** "Belum mewajibkan dan merekam" dipilih karena pemeriksaan di luar sistem mungkin ada (A2.1). Angka 236/410, 74 penghapusan, 31 dari 37. M3 diperlakukan sebagai **risiko pengendalian**, bukan kerugian nyata, karena perusahaan belum melaporkan kehilangan data. UU 27/2022 (PDP) dipakai sebagai konteks kewajiban perekaman pemrosesan data pribadi.

**Paragraf 5 (urgensi M2).** UU 8/1999 Pasal 4 huruf c (hak konsumen atas informasi yang benar, jelas, jujur) dan Pasal 7 huruf b (kewajiban pelaku usaha). Shabrina dan Aminah (2022): pada sengketa keterlambatan rumah, hak atas informasi termasuk yang belum terpenuhi. Progres keliru sampai ke pembeli bersama notifikasinya dan tidak dapat ditarik.
- Rawan: "foto dari unit lain" adalah **contoh hipotetis**, bukan temuan. Temuan foto identik lintas proyek masih "perlu konfirmasi" (A2.6). Jangan sebut sebagai bukti.

**Paragraf 6 (celah).** Penelitian terdahulu umumnya membangun sistem baru. Pembanding terdekat Majid, Santoso dan Siswanto (2026): verifikasi untuk pimpinan internal, tanpa jejak audit dan pemulihan. Celah: dalam **delapan** penelitian pada Tabel 2.1, belum ditemukan pemisahan tugas sebelum progres terbit ke pembeli sekaligus jejak audit pada sistem berjalan.
- Klaim celah dibatasi pada delapan penelitian yang dibandingkan, bukan "belum pernah ada di dunia".

**Paragraf 7 dan Tabel 1.1.** Lima fitur, incremental, staging. Tabel 1.1 adalah tulang punggung naskah: setiap masalah punya fitur, inkremen, kriteria uji, dan ukuran perbandingan.

### 1.2 Rumusan Masalah dan 1.3 Tujuan

Empat RM, empat tujuan, satu lawan satu, dan mengikuti siklus SDLC: analisis (Bab 4), rancangan-implementasi (Bab 5), pengujian (Bab 6), perbandingan (Bab 6).
- Tiga masalah, empat RM: RM tidak dibuat per masalah karena setiap RM mencakup ketiga masalah pada satu tahap siklus. Ini sejalan dengan syarat B.1.1.4 (analisis, rancangan, implementasi, black box, uji terima, perbandingan).
- Frasa "agar setiap tindakan pengguna terkendali sesuai perannya dan dapat ditelusuri" adalah sasaran akhir yang dipecah menjadi lima ukuran Tabel 3.2.

### 1.4 Manfaat

- Perusahaan: rancangan dan implementasi yang **sudah teruji di lingkungan uji**, bukan sistem siap produksi.
- Pembeli: dengan syarat "apabila diterapkan". Kata ini sengaja, karena hasil tidak dipasang di produksi.
- Keilmuan: contoh penerapan SoD dan jejak audit melalui pengembangan lanjut pada domain pengembang perumahan.

### 1.5 Batasan Masalah

1. Staging + salinan basis data teranonimkan; keputusan produksi di luar lingkup.
2. Panel admin web + backend. Aplikasi pembeli (Flutter, lingkup Nabil Athaya) tidak diubah, tetapi dampaknya diperiksa lewat uji regresi API dan ukuran progres tanpa persetujuan.
3. Perbandingan mengukur **kemampuan pengendalian**, bukan efisiensi (tidak ada data operasional; menghindari irisan dengan skripsi Dama Saputra Ganatha).

### 2.1 Kajian Pustaka (Tabel 2.1)

- Dua kelompok: **A** (domain perumahan, untuk menunjukkan celah) dan **B** (bidang lain, untuk pola rancangan).
- Kelompok A: Majid (2026), Herdiansah (2025), Ginting (2024), Suharso dan Rahman (2026).
- Kelompok B: Mary dan Febriyani (2025, satu-satunya sistem berjalan), Asrofi (2026, uji akses per peran), Wantah (2026, riwayat persetujuan), Dewi dan Asmunin (2026, log aktivitas + detail perubahan).
- "Dipisah per peran" berarti pengaju dan pemeriksa berperan berbeda, tetapi penolakan persetujuan atas ajuan sendiri tidak dibahas. Tanda "-" berarti tidak dibahas di artikel, **bukan** berarti sistemnya pasti tidak punya.
- Halaman yang dikutip: Majid p.1148, Ginting p.159, Herdiansah p.457, Mary p.479.
- Tiga pembeda: SoD dinamis pada verifikasi; verifikasi sebelum terbit ke **pembeli**; audit nilai lama-baru + hapus yang dapat dipulihkan. Ditambah integrasi dengan sistem lama.
- Rehman, Shafiq dan Ullah (2022): otomasi pemantauan progres berbasis visi komputer masih eksperimental; alasan pemeriksaan tetap oleh manusia.

### 2.2 Pengembangan Lanjut

- Lehman (1997) dan Osborne-Chikofsky (1990), keduanya **disitasi dalam Pressman (2010, pp.762-763)**. Kamu tidak membaca sumber aslinya; bentuk sitasi sekunder ini jujur dan diizinkan.
- Uji regresi (Pressman, 2010, p.462) = menjalankan ulang sebagian pengujian lama untuk memastikan tidak ada efek samping. Dipakai di 3.7 untuk membuktikan integrasi.

### 2.3 Pemisahan Tugas

- NIST AC-5 (p.36): identifikasi tugas yang harus dipisah, lalu tetapkan otorisasi yang menegakkannya.
- **Statis**: membatasi kombinasi peran saat peran diberikan. Matriks hak akses saja belum statis; baru statis bila ada aturan pelarangan kombinasi peran.
- **Dinamis**: membatasi penggunaan hak saat transaksi. Dipakai di F3: staf boleh punya hak ajukan dan setujui, tetapi sistem menolak persetujuan atas ajuannya sendiri.
- Definisi ini dari Botha dan Eloff (2001) **disitasi dalam Kim, et al. (2020, p.167)**.

### 2.4 Identitas Unik dan RBAC

- NIST IA-2 (p.132) identitas unik; AC-2(9) (p.22) akun bersama hanya dengan syarat; AC-6 (p.36) hak minimum.
- RBAC: pengguna dalam peran, peran diberi izin per modul (Yuricha dan Phan, 2023, p.342).
- Anas, Elgamal dan Youssef (2024): broken access control peringkat pertama OWASP Top 10 2021.
- OWASP ASVS: 4.1.1 (ditegakkan di server), 4.1.3 (hak minimum), 4.1.5 (aman saat galat/fail secure), 4.2.1 (melindungi CRUD dari akses data milik pihak lain, IDOR). Ini sumber kasus uji F1-F2.
- Penugasan per proyek (F2) adalah pembatasan **lingkup data** di atas RBAC, sejalan dengan 4.2.1.

### 2.5 Jejak Audit dan Penghapusan yang Dapat Dipulihkan

- NIST AU-3 (p.67): jenis kejadian, waktu, tempat, sumber, hasil, identitas.
- ASVS 7.1.3 (kegagalan akses juga dicatat), 7.1.4 (cukup untuk menelusuri urutan kejadian), 7.3.3 (log terlindung dari perubahan tidak sah).
- Regueiro, et al. (2021): log biasa rentan dimanipulasi. Blockchain **tidak** ditiru; cukup log hanya boleh ditambah dan tidak dapat diubah atau dihapus melalui aplikasi.
- UU PDP Pasal 31 (perekaman pemrosesan), Pasal 43-44 (penghapusan dan pemusnahan; Pasal 44 ayat (1) huruf a: retensi berakhir). Hapus sementara + masa simpan + pemusnahan.

### 2.6 Model Proses Incremental

- Pressman (2010, pp.41-42): setiap inkremen menjalankan komunikasi, perencanaan, pemodelan, konstruksi, penyerahan; inkremen pertama produk inti yang dipakai **atau dievaluasi rinci**. Frasa "dievaluasi rinci" adalah dasar penerapan tanpa produksi.
- Kuhrmann, et al. (2019): 69 praktisi di Eropa; hampir semua memakai perpaduan pendekatan sesuai proyek. Dasar memilih model berdasarkan keadaan kasus.

### 2.7 Analisis dan Pemodelan Proses Bisnis

- Dumas, et al. (2018): penemuan proses menghasilkan as-is (p.17) melalui wawancara, pengamatan, telaah dokumen (pp.165-172); issue register (p.229) memuat nama, uraian, dampak; rancangan ulang menghasilkan to-be (p.21, p.297).
- BPMN 2.0.2 (OMG, 2013): event, activity, gateway (p.25); pool dan lane (p.26). Lane per bidang memperlihatkan siapa mengerjakan apa, sehingga akun bersama dan ketiadaan pemeriksa terlihat di as-is.
- Sulaiman, et al. (2025): contoh perbandingan as-is dan to-be.

### 2.8 Pemodelan Berorientasi Objek

- Panduan B.1.1.4 meminta pilihan pendekatan OO atau terstruktur; dipilih OO dengan UML 2.5.1 (OMG, 2017).
- Use case (pp.639-640): aktor = peran pada matriks hak akses.
- State machine (p.305): status progres (diajukan, dikembalikan, disetujui, terbit) + revisi atas progres terbit.
- Kelas dan sekuens (Pressman, 2010, pp.841-862).

### 2.9 Pengujian Black Box dan Uji Terima

- Verifikasi vs validasi (Pressman, 2010, pp.450-451): black box = verifikasi; uji terima = validasi; sesuai B.1.1.4 poin 6 dan 8.
- EP (p.498): kelas sah dan tidak sah; dipakai untuk kombinasi peran-aksi.
- BVA (p.498): nilai di tepi kelas. Contoh penerapan yang harus siap kamu sebut: batas masa simpan (tepat di hari terakhir vs sehari sesudahnya), persentase 0 dan 100, batas tanggal.
- Pemodelan keadaan hingga (Beizer, 1995 disitasi dalam Pressman, 2010, p.497): setiap transisi sah dan tidak sah.
- Otomasi: Ayu, et al. (2024) dengan alat otomatis. Uji terima oleh pengguna akhir (Pressman, 2010, p.468).
- Putri, Afriansyah dan Prayesy (2025) memakai kuesioner; kamu memakai **skenario per peran** karena yang diuji adalah aksi yang boleh dan tidak boleh.
- ISTQB (2019) CTFL-AT: pendekatan berbasis kebutuhan (pp.15-16), proses bisnis dan aturan bisnis untuk memilih jalur (p.20).

### 2.10 Penilaian Kemampuan Pengendalian

- NIST SP 800-53A Rev. 5 (Joint Task Force, 2022, pp.11-12): examine, interview, test. Yang dipakai untuk perbandingan: **examine dan test**. Interview sudah terjadi di sesi konfirmasi.
- Temuan: satisfied vs other than satisfied (p.31), termasuk "bukti belum cukup".
- SP 800-53 = tujuan kontrol (2.3-2.5); SP 800-53A = prosedur penilaian; ukuran dan target = operasionalisasi peneliti (3.9).

### 3.1 Tipe dan Strategi

Implementatif, pengembangan lanjut, bidang PSI. Dua syarat: SI sudah dipakai dalam proses bisnis; minimal dua masalah yang dapat diperbaiki (ada tiga).

### 3.2 Subjek, Lokasi, Lingkungan

- Perusahaan induk mewakili A, B, C karena pengawasnya mengawasi ketiganya dan memantau catatan audit.
- Tiga kunjungan + satu tinjauan daring. To-be **tidak** dibawa ke kunjungan 1 agar tidak menggiring jawaban.
- Staging: salinan kode + salinan basis data 12 Oktober 2026 teranonimkan.

### 3.3 Model Proses dan Alur

- Tujuh keadaan kasus (S1-S7): kebutuhan jelas tapi bisa berubah; pengguna hanya tiga kali + daring; satu pengembang, tenggat tetap; integrasi dengan sistem berjalan; ketergantungan antarfitur; Panduan mensyaratkan iterasi sesuai kasus; analisis kebutuhan di awal.
- Tabel 3.1: enam model, prasyarat menurut sumber vs keadaan kasus. Waterfall pembanding terdekat. Alasan utama incremental: **satu pengembang + tenggat tetap** (Pressman, 2010, p.42). Alasan kedua: evaluasi produk inti (p.41).
- Kalimat penting: "bila waktu habis, inkremen yang sudah selesai tetap utuh dan teruji."
- Penyerahan = pemasangan di staging + evaluasi.
- Syarat selesai inkremen (titik henti iterasi, Gambar 3.2): (1) black box inkremen lulus dan terotomasi; (2) regresi lulus; (3) evaluasi dicatat sebagai bahan inkremen berikutnya.

### 3.4 Pengumpulan Data

Empat cara: telaah basis data; telaah dokumen dan kode (DatabaseSchema.md, APISpecification.md, SystemArchitecture.md, dicocokkan dengan kode); sesi konfirmasi dan validasi (Lampiran A + tinjauan daring); evaluasi per inkremen.

### 3.5 Analisis Kebutuhan

Enam langkah: as-is tiga proses kunci (pelaporan progres, pencatatan pembayaran, koreksi dan penghapusan data); issue register; to-be; aktor dan matriks hak akses; kebutuhan fungsional dan nonfungsional; use case.

### 3.6 Perancangan

Per inkremen: diagram kelas, sekuens alur utama, skema data + migrasi. Inkremen 2 + state machine. Revisi atas progres terbit: pembeli tetap melihat versi terbit terakhir, notifikasi setelah revisi disetujui.

### 3.7 Implementasi dan Integrasi

- Teknologi yang sama dengan sistem (Fastify, Drizzle, PostgreSQL, React).
- Integrasi dibuktikan dua cara: (1) migrasi pada salinan data lama lalu bandingkan jumlah baris, relasi, dan total pembayaran per kepemilikan; (2) regresi fitur lama lulus setiap inkremen, termasuk API yang dipakai aplikasi pembeli.
- Data lama: status progres lama dan pemetaan akun admin ke peran baru ditetapkan sebagai kebutuhan nonfungsional kompatibilitas. Progres lama dimigrasi berstatus terbit **tanpa riwayat pemeriksaan**, bukan "disetujui".

### 3.8 Pengujian

- Black box: EP, BVA, state; mencakup revisi progres, otorisasi dan persetujuan hapus, pemulihan dan batas masa simpan, upaya mengubah/menghapus audit. Vitest; lulus/gagal ditentukan test runner.
- Uji terima: staf per peran, aksi yang boleh dan yang harus ditolak; diterima bila semua skenario sesuai; yang gagal dicatat dan diperbaiki sebelum perbandingan; bila staf tidak hadir, pengawas menggantikan dan dicatat sebagai keterbatasan.
- Instrumen: kode kebutuhan, kode skenario, peran, prasyarat, langkah, hasil diharapkan, hasil aktual, status, catatan.
- Rangkap peran: dibatasi dengan otomasi dan rekaman pelaksanaan.

### 3.9 Analisis Perbandingan

- Skenario dengan tujuan bisnis sama pada sistem lama dan baru; data disetarakan dan dikembalikan ke kondisi awal tiap skenario.
- Tabel 3.2, lima ukuran (target 100% atau 0). Tabel 3.3, dasar penurunan dari NIST IA-2, AU-3, AC-5, AC-6 dan ASVS.
- Pengimbang: aksi yang diizinkan juga diuji (agar "tolak semua" tidak dianggap berhasil); ajuan yang disetujui harus tampil dan memicu notifikasi.
- Lima skenario kesalahan dari pola basis data.
- Batas: hanya menilai **adanya** persetujuan tercatat, bukan mutu pemeriksaan; kolusi pengaju-pemeriksa di luar jangkauan; tidak menyimpulkan penurunan kesalahan operasional; data historis tidak dibandingkan langsung dengan hasil skenario.
- BPMN as-is vs to-be dibandingkan untuk pembagian tugas.

### 3.10-3.12 Etika, Peralatan, Jadwal

- Izin perusahaan; anonimisasi sebelum dipakai; tidak dibagikan; tidak di repositori publik (`*.sql` di `.gitignore`); nama anak perusahaan disamarkan.
- Node.js 25.5.0, Fastify 5.8.5, Drizzle 0.45.2, BullMQ 5.79.0, PostgreSQL 18.4, React 19.2.6, Vite 8.0.16, Vitest 3.2.6, Camunda Modeler, PlantUML, Git 2.52.0.
- Satu inkremen satu minggu.

### Lampiran A dan B

- A: A1 akun, A2 pemeriksaan progres, A3 perubahan dan penghapusan, A4 pernyataan atas masalah, A5 konfirmasi as-is (diisi **setelah** A1-A4 agar jawaban tidak dipengaruhi draf), A6 kesediaan, A7 persetujuan. Kolom kewenangan mewakili A, B, C.
- B: setiap temuan diberi label fakta atau indikasi beserta cara memperolehnya.

---

## Bagian 3. Daftar pertanyaan dan jawaban ideal

Tanda **[!]** = pertanyaan yang paling mungkin muncul atau paling berbahaya bila dijawab lemah.

### A. Arah, jenis skripsi, dan judul

**A1 [!]. Kenapa jenis skripsimu berubah dari Pengembangan menjadi Pengembangan Lanjut?**
Jawaban ideal: Sistemnya sudah berjalan di tiga perusahaan, jadi yang tepat adalah B.1.1.4: masalah ada pada proses bisnis yang sudah memakai SI berbasis perangkat lunak dan diselesaikan dengan teknologi tertentu. Arah ini disetujui Pak Mahrus pada 6 Oktober. Konsekuensinya, saya wajib menyertakan uji terima dan analisis perbandingan dengan sistem lama, dan keduanya sudah ada di 3.8 dan 3.9.

**A2 [!]. Apakah ini perlu seminar proposal ulang?**
Jawaban ideal: Itu keputusan pembimbing dan prodi, Bu. Yang bisa saya sampaikan: objek tetap PodoRukun Track, tetapi jenis, judul, dan masalahnya berubah. Saya mohon arahan Ibu dan akan mengikuti ketentuan prodi.

**A3. Apa yang membuat ini "lanjut", bukan sekadar menambah fitur?**
Jawaban ideal: Fiturnya harus hidup berdampingan dengan data dan fungsi lama. Karena itu integrasi menjadi bagian masalah: migrasi pada data lama, pemetaan akun admin ke peran baru, status progres lama, dan regresi atas API yang dipakai aplikasi pembeli. Pada sistem baru semua itu tidak ada.

**A4. Kenapa judulnya "Sistem Informasi PT PodoRukun", bukan "PodoRukun Track"?**
Jawaban ideal: PodoRukun Track adalah nama sistem informasi milik PT PodoRukun. Judul memakai nama perusahaan agar konteks organisasi terbaca; nama sistem dipakai di isi naskah. Bila Ibu lebih suka nama sistem di judul, saya bisa menyesuaikan.

**A5. Kenapa verifikasi progres masuk "pengendalian akses"?**
Jawaban ideal: Larangan menyetujui ajuan sendiri adalah pemisahan tugas dinamis, yaitu pembatasan penggunaan hak saat transaksi diproses (Botha dan Eloff, 2001 disitasi dalam Kim, et al., 2020, p.167). Itu bentuk kendali akses, jadi F3 tidak perlu disebut terpisah di judul.

**A6. Kenapa kata "admin" dihapus dari judul?**
Jawaban ideal: Pembatasan akses dan jejak audit berlaku di semua modul dan di layanan backend, bukan hanya tampilan panel admin. "Admin" di judul akan menyempitkan lingkup yang sebenarnya.

**A7. Apa kebaruan penelitianmu?**
Jawaban ideal: Dibandingkan delapan penelitian pada Tabel 2.1, ada tiga pembeda: pemisahan tugas dinamis pada verifikasi, verifikasi sebelum progres terbit ke pembeli (bukan ke pimpinan internal), dan jejak audit nilai lama-baru dengan hapus yang dapat dipulihkan. Semuanya diterapkan pada sistem yang sudah berjalan, sehingga integrasi juga diselesaikan. Saya tidak mengklaim teknik baru; kebaruannya ada pada penerapan gabungan di kasus ini.

### B. Latar belakang: teori pembuka

**B1 [!]. Kim, et al. (2020) itu tentang sistem akuntansi. Relevansinya untuk pengembang perumahan apa?**
Jawaban ideal: Prinsip SoD berlaku pada proses apa pun yang datanya diisi beberapa bidang dan rawan kesalahan atau kecurangan. Di PodoRukun Track ada transaksi keuangan (pembayaran) dan informasi yang terbit ke pihak luar (progres). Saya memakai Kim untuk dua klaim: SoD mempersempit kolusi, dan masalah SoD sering menjadi penyebab kelemahan pengendalian internal (pp.165-166).

**B2 [!]. NIST itu standar pemerintah Amerika. Apakah PT PodoRukun wajib mematuhinya?**
Jawaban ideal: Tidak wajib, dan saya tidak mengklaim kepatuhan. NIST SP 800-53 saya pakai sebagai katalog tujuan kontrol (IA-2, AC-2(9), AC-5, AC-6, AU-3) karena rinci dan dapat diuji. Dari situ saya turunkan ukuran sendiri yang targetnya disepakati perusahaan (Tabel 3.3). Pelajaran dari sempro v1: saya tidak menyebut standar yang tidak dipakai utuh.

**B3. Kenapa tidak memakai COSO atau ISO 27001?**
Jawaban ideal: COSO bersifat prinsip tingkat organisasi dan tidak merinci kontrol sistem yang bisa diuji. ISO 27001 menuntut sistem manajemen keamanan menyeluruh, di luar lingkup. NIST SP 800-53 dan 800-53A menyediakan kontrol dan prosedur penilaian yang langsung bisa saya operasionalisasikan.

**B4. Apa itu "akuntabilitas" yang hilang karena akun bersama?**
Jawaban ideal: Kemampuan mengaitkan suatu tindakan ke satu orang yang dapat dimintai pertanggungjawaban. Dengan akun bersama, catatan audit hanya menunjuk akun, padahal akun itu dipakai beberapa orang (NIST AC-2(9), p.22).

### C. Latar belakang: objek dan masalah

**C1 [!]. Dari mana kamu tahu satu akun dipakai lebih dari lima orang?**
Jawaban ideal: Itu keterangan awal dari pihak perusahaan, belum resmi, dan naskah menulisnya sebagai "diperkirakan" yang akan dikonfirmasi pada kunjungan pertama (A1.1, A1.4). Yang sudah fakta dari data: seluruh 410 progres, 2.324 foto, dan 1.488 pembayaran diisi lewat empat akun admin, dan 99% catatan audit atas nama akun admin.

**C2. Ada lima akun admin, tapi yang mengisi empat. Kenapa?**
Jawaban ideal: Satu perusahaan punya dua akun admin, tiga lainnya masing-masing satu; satu akun tidak tercatat mengisi data operasional. Penyebabnya akan saya tanyakan di kunjungan 1. Ini tidak mengubah temuan bahwa pengisian terpusat pada akun berperan admin.

**C3. 99% catatan audit atas nama admin. Siapa 1% sisanya?**
Jawaban ideal: 13 dari 1.001 catatan atas nama peran lain, misalnya super_admin, untuk aksi seperti pengelolaan pengguna. Intinya, hampir seluruh jejak yang ada tidak dapat dibedakan per orang.

**C4 [!]. Kalau masalahnya akun bersama, kenapa tidak cukup membuat akun per orang?**
Jawaban ideal: Sistem sebenarnya sudah mendukung banyak akun. Masalahnya, satu-satunya peran operasional adalah admin dengan hak ubah dan hapus di semua modul dan hanya dibatasi per perusahaan (`scopes.js`). Akun per orang dengan peran yang sama tetap membiarkan staf teknis menghapus pembayaran. Karena itu F1 butuh matriks hak akses dan F2 butuh penugasan per proyek. Kalimat ini ada di 1.1 paragraf 3.

**C5. Bagaimana kamu tahu tidak ada pembatasan per proyek?**
Jawaban ideal: Dari kode: `getTenantScope` di `scopes.js` membatasi admin dan direksi hanya dengan `company_id`. Di basis data tidak ada tabel penugasan staf ke proyek; `property_assignments` adalah kepemilikan unit oleh pembeli.

**C6 [!]. 236 dari 410 progres diubah setelah terbit. Apakah itu berarti 58% progres salah?**
Jawaban ideal: Tidak. Angka itu hanya menunjukkan baris berubah (waktu ubah lebih dari satu menit setelah dibuat). Perubahan bisa berupa pembaruan rutin. Temuannya justru bahwa isi, alasan, dan pelaku perubahan **tidak dapat diketahui** karena progres tidak diaudit. Apa yang biasanya diubah akan ditanyakan di A2.4.

**C7. Kenapa ambangnya satu menit?**
Jawaban ideal: Untuk menyingkirkan perbedaan waktu yang muncul dari proses simpan yang sama, misalnya unggahan foto susulan. Ambang ini konservatif; tujuannya menghitung perubahan yang betul-betul terjadi kemudian.

**C8 [!]. Apa artinya "31 dari 37 penghapusan terjadi kurang dari sehari"? Kenapa 37, bukan 74?**
Jawaban ideal: Dari 74 penghapusan pembayaran, hanya 37 yang waktu pembuatannya tercatat di audit; sisanya dibuat sebelum audit mulai berjalan 4 Agustus. Dari 37 itu, 31 dihapus kurang dari sehari setelah dicatat. Saya menyebutnya **indikasi** koreksi salah input, bukan bukti, dan penyebabnya ditanyakan di A3.5.

**C9 [!]. Perusahaan belum pernah kehilangan data. Lalu urgensi M3 di mana?**
Jawaban ideal: M3 saya tulis sebagai risiko pengendalian, bukan kerugian. Faktanya, 74 penghapusan permanen tanpa nominal dan 261 perubahan tanpa nilai lama. Kalau penghapusan itu keliru, sistem tidak punya cara mengetahui nilai aslinya atau memulihkannya. Pengendalian dibuat sebelum kerugian terjadi. Ditambah, UU PDP Pasal 31 mewajibkan perekaman pemrosesan data pribadi.

**C10. Kenapa M2 disebut paling penting?**
Jawaban ideal: Karena M2 paling langsung menyentuh pihak luar. Progres yang keliru sampai ke pembeli bersama notifikasinya dan tidak dapat ditarik. Ini terkait hak konsumen atas informasi yang benar, jelas, dan jujur (UU 8/1999 Pasal 4 huruf c) dan kewajiban pelaku usaha (Pasal 7 huruf b).

**C11 [!]. Ada bukti progres keliru pernah sampai ke pembeli?**
Jawaban ideal: Belum ada bukti, dan naskah tidak mengklaimnya. "Persentase berlebih atau foto unit lain" di paragraf 5 adalah contoh risiko. Pertanyaan A2.5 menanyakan langsung apakah pernah terjadi dan apakah ada keluhan. Ada temuan foto identik lintas proyek, tetapi isinya belum dilihat dan bisa sah (A2.6), jadi tidak saya pakai sebagai bukti.

**C12. Kenapa yakin tidak ada pemeriksaan sebelum progres terbit?**
Jawaban ideal: Saya tidak menulis "tidak ada pemeriksaan". Saya menulis "sistem belum mewajibkan dan merekam pemeriksaan orang kedua". Pemeriksaan di luar sistem, misalnya lewat pesan, mungkin ada dan ditanyakan di A2.1. Yang pasti dari kode: progres yang disimpan langsung tampil dan memicu notifikasi (`progress.service.js`).

**C13. Kenapa kamu memasukkan undang-undang? Apakah fiturmu diwajibkan UU?**
Jawaban ideal: Tidak. UU dipakai sebagai konteks kewajiban, bukan dasar bahwa fitur tertentu diwajibkan. UU 8/1999 untuk hak informasi pembeli (M2), UU 27/2022 untuk perekaman pemrosesan data pribadi (M3) serta perlakuan data di penelitian.

**C14. Siapa Shabrina dan Aminah (2022), dan kenapa dipakai?**
Jawaban ideal: Kajian hukum sengketa keterlambatan penyerahan rumah. Dipakai untuk menunjukkan bahwa hak konsumen atas informasi termasuk hak yang belum terpenuhi dalam sengketa perumahan, sehingga informasi progres yang benar relevan bagi pembeli.

**C15. Data yang kamu pakai salinan 12 Oktober. Kenapa bukan data terbaru saat penulisan Bab 4?**
Jawaban ideal: Salinan itu dipakai naskah dan lingkungan uji sejak 12 Oktober agar angka konsisten dari Bab 1 sampai Bab 6. Saya juga membandingkannya dengan salinan 29 Agustus: semua pola berlanjut dengan jumlah lebih besar, jadi temuan bukan kebetulan satu waktu.

### D. Rumusan masalah, tujuan, manfaat, batasan

**D1 [!]. Masalahmu tiga, kenapa rumusan masalahnya empat?**
Jawaban ideal: Rumusan masalah saya susun per tahap siklus, bukan per masalah. Setiap RM mencakup ketiga masalah: RM1 analisis (Bab 4), RM2 rancangan-implementasi (Bab 5), RM3 pengujian (Bab 6), RM4 perbandingan (Bab 6). Ini mengikuti syarat penerapan metode B.1.1.4. Pemetaan per masalah ada di Tabel 1.1.

**D2. RM1 "Bagaimana hasil analisis..." terdengar seperti pertanyaan prosedural. Apa jawabannya nanti?**
Jawaban ideal: Jawabannya berupa artefak Bab 4: BPMN as-is dan to-be, issue register, matriks hak akses, kebutuhan fungsional dan nonfungsional, dan use case. Kesimpulan RM1 di Bab 7 akan merangkum kebutuhan pokok yang ditemukan.

**D3. Ukuran keberhasilan tujuan 4 apa?**
Jawaban ideal: Lima ukuran pada Tabel 3.2 dengan target yang disepakati perusahaan: keterlacakan 100%, progres tanpa persetujuan 0, cakupan audit 100%, pemulihan 100%, penolakan aksi di luar hak 100%.

**D4 [!]. Kalau tidak dipakai di produksi, apa manfaat nyatanya bagi perusahaan?**
Jawaban ideal: Perusahaan mendapat rancangan dan implementasi yang sudah teruji pada data mereka sendiri (salinan teranonimkan) dan sudah diuji staf mereka. Keputusan penerapan ada di tangan perusahaan; naskah sengaja menulis manfaat bagi pembeli dengan syarat "apabila diterapkan".

**D5. Kenapa aplikasi bergerak tidak termasuk?**
Jawaban ideal: Aplikasi pembeli adalah lingkup rekan, Nabil Athaya, dan tidak saya ubah. Dampaknya tetap saya periksa: regresi atas API yang dibaca aplikasi pembeli, dan ukuran progres yang terbit tanpa persetujuan yang diamati dari tampilan pembeli.

**D6. Kenapa tidak mengukur efisiensi?**
Jawaban ideal: Tidak ada data operasional yang memadai, dan fitur pengendalian justru menambah langkah. Efisiensi juga beririsan dengan skripsi rekan (Dama) di perusahaan yang sama. Yang diukur adalah kemampuan pengendalian.

**D7. Apakah alur verifikasi tidak memperlambat penerbitan progres?**
Jawaban ideal: Ya, ada tambahan satu langkah, dan itu biaya pengendalian yang disengaja. Siapa pemeriksanya dan apakah perusahaan menghendakinya ditanyakan di A2.2 dan A5.5. Bila perusahaan tidak menghendaki F3, F3 dikeluarkan dari lingkup.

### E. Kajian pustaka

**E1 [!]. Kenapa hanya delapan penelitian? Apakah cukup untuk mengklaim celah?**
Jawaban ideal: Delapan dipilih karena paling relevan: empat dari domain perumahan untuk melihat celah dan empat dari bidang lain sebagai sumber pola. Klaim celah saya batasi: "dalam delapan penelitian yang dibandingkan, belum ditemukan". Saya tidak mengklaim belum pernah ada sama sekali.

**E2. Bedanya kelompok A dan B apa fungsinya?**
Jawaban ideal: A menunjukkan apa yang belum ada di domain perumahan; B menunjukkan bahwa pola pengendalian yang saya butuhkan sudah diterapkan di bidang lain, sehingga rancangan saya punya pijakan: uji akses per peran (Asrofi), riwayat persetujuan (Wantah), log aktivitas dengan detail perubahan (Dewi dan Asmunin).

**E3 [!]. Tanda "-" di tabel berarti sistem mereka tidak punya fitur itu?**
Jawaban ideal: Tidak. "-" berarti tidak dibahas dalam artikelnya. Ini dijelaskan di paragraf setelah tabel.

**E4. Apa beda penelitianmu dengan Majid, Santoso dan Siswanto (2026)?**
Jawaban ideal: Majid memverifikasi laporan mandor oleh staf konstruksi sebelum disajikan ke pimpinan internal (p.1148). Penelitian saya memverifikasi sebelum terbit ke pembeli, menolak persetujuan atas ajuan sendiri secara eksplisit, dan menambah jejak audit nilai lama-baru serta pemulihan. Majid juga membangun sistem baru.

**E5. Wanita, et al. (2023) disitasi di latar belakang tetapi tidak ada di Tabel 2.1. Kenapa?**
Jawaban ideal: Wanita dipakai di 1.1 hanya untuk pola umum bahwa penelitian terdahulu membangun sistem baru menggantikan pelaporan lewat aplikasi pesan. Saya keluarkan dari tabel agar tabel muat satu halaman dan karena artikelnya tidak membahas kemampuan pengendalian yang dibandingkan. (Bila dosen menganggap ini tidak konsisten, terima dan tawarkan memasukkannya kembali atau menghapusnya dari 1.1.)

**E6 [!]. Herdiansah (2025) memakai RAD untuk kasus serupa. Kenapa kamu menolak RAD?**
Jawaban ideal: RAD menurut McLeod dan Schell (2007, pp.203-208) mensyaratkan empat unsur: dukungan manajemen, tim khusus terampil dengan perkakas canggih, metodologi, dan perangkat; paling sesuai untuk sistem besar. Saya bekerja sendiri dan akses pengguna terbatas, jadi prasyarat itu tidak terpenuhi. Pemilihan model bergantung pada keadaan kasus, bukan pada domain.

**E7. Mary dan Febriyani (2025) itu website sekolah. Kenapa relevan?**
Jawaban ideal: Karena satu-satunya penelitian di tabel yang secara eksplisit menguatkan sistem yang sudah berjalan, dengan RBAC dan pembatasan laju. Mereka mencatat bahwa aksi admin belum dicatat (p.479), dan itu menunjukkan jejak audit belum tersentuh bahkan pada penguatan sistem berjalan.

**E8. Kenapa tidak mengotomasi pemeriksaan progres dengan AI atau visi komputer?**
Jawaban ideal: Tinjauan Rehman, Shafiq dan Ullah (2022) menunjukkan teknik itu masih eksperimental dan butuh keterlibatan manusia. Lagi pula masalahnya pengendalian (siapa memeriksa dan tercatat), bukan pengenalan gambar.

**E9. Apakah penelitian terdahulu yang kamu pakai terindeks SINTA?**
Jawaban ideal: Sebagian sudah saya cek; yang belum (misalnya BINER untuk Wantah) masih dalam daftar periksa saya. Bila ada yang tidak terakreditasi dan Ibu keberatan, saya ganti. (Cek dulu status setiap jurnal sebelum bimbingan.)

### F. Landasan teori

**F1 [!]. Jelaskan beda pemisahan tugas statis dan dinamis, lalu mana yang kamu terapkan.**
Jawaban ideal: Statis membatasi kombinasi peran saat peran diberikan; dinamis membatasi penggunaan hak saat transaksi. Saya pasti menerapkan yang dinamis di F3: staf boleh punya hak ajukan dan setujui, tetapi sistem menolak persetujuan atas ajuannya sendiri. Matriks hak akses saja belum statis; aturan larangan kombinasi peran akan ditetapkan di Bab 4 bila perusahaan membutuhkannya.

**F2. Kenapa memilih dinamis untuk F3, bukan statis?**
Jawaban ideal: Staf perusahaan sedikit. Bila dipaksa statis (pengaju dan pemeriksa tidak boleh orang yang punya kedua hak), perusahaan mungkin kekurangan pemeriksa. Dinamis tetap menjamin satu progres tidak diajukan dan disetujui orang yang sama, tanpa mengunci staf pada satu peran.

**F3. Kamu menyitasi Botha dan Eloff lewat Kim. Kenapa tidak membaca sumber aslinya?**
Jawaban ideal: Sumber asli belum saya dapatkan, jadi saya memakai bentuk sitasi sekunder sesuai Panduan. Saya tidak mengklaim membaca langsung.

**F4. RBAC yang kamu pakai model apa? Core, hierarkis, atau bersyarat?**
Jawaban ideal: Dasarnya RBAC inti: pengguna diberi peran, peran diberi izin per modul dan aksi. Ditambah pembatasan lingkup data per proyek melalui penugasan (F2), sesuai ASVS 4.2.1 tentang perlindungan akses ke data milik pihak lain. Hierarki peran akan ditentukan di Bab 4 setelah bidang dikonfirmasi.

**F5. Penugasan per proyek itu masih RBAC atau sudah ABAC?**
Jawaban ideal: Secara konsep itu pembatasan berbasis atribut (proyek) di atas RBAC. Saya tidak menamainya ABAC karena tidak membangun mesin kebijakan atribut umum; cukup aturan "staf hanya mengakses proyek yang ditugaskan". Di naskah saya menyebutnya penugasan staf per proyek.

**F6 [!]. Apa itu OWASP ASVS dan kenapa memakai butir 4.1.1, 4.1.3, 4.1.5, 4.2.1?**
Jawaban ideal: ASVS adalah standar verifikasi keamanan aplikasi web dari OWASP. Saya hanya memakai butir yang langsung terkait: 4.1.1 kendali akses ditegakkan di server, 4.1.3 hak minimum, 4.1.5 tetap aman saat galat, 4.2.1 perlindungan CRUD dari akses data milik pihak lain. Butir audit 7.1.3, 7.1.4, 7.3.3. Butir ini menjadi sumber kasus uji, dan saya tidak mengklaim memenuhi ASVS seutuhnya.

**F7. "Tetap aman ketika terjadi galat" maksudnya apa di sistemmu?**
Jawaban ideal: Fail secure: bila pemeriksaan hak gagal, misalnya peran tidak terbaca atau data penugasan hilang, sistem menolak aksi, bukan mengizinkannya. Ini akan ada kasus ujinya.

**F8 [!]. Audit di sistem lama "upaya-terbaik", kegagalan ditelan. Di sistemmu bagaimana?**
Jawaban ideal: Itu keputusan rancangan di Bab 5. Arah saya: catatan audit ditulis dalam transaksi yang sama dengan perubahan data, sehingga bila audit gagal, perubahan juga dibatalkan. Dengan begitu tidak ada perubahan yang lolos tanpa jejak. Biayanya, operasi bisa gagal karena audit; ini akan dibahas sebagai kebutuhan nonfungsional.

**F9 [!]. Bagaimana menjamin catatan audit tidak dapat diubah? Admin basis data tetap bisa.**
Jawaban ideal: Di tingkat aplikasi, tidak ada endpoint ubah atau hapus audit, dan percobaan melalui API diuji harus ditolak. Di tingkat basis data, pengguna basis data aplikasi bisa dicabut hak UPDATE dan DELETE pada tabel audit atau dijaga trigger. Admin basis data dengan akses penuh memang di luar jangkauan; naskah menulis "tidak dapat diubah atau dihapus melalui aplikasi". Regueiro (2021) mengusulkan blockchain, tetapi itu berlebihan untuk kasus ini.

**F10. Soft delete kan menyimpan data lebih lama. Apakah tidak bertentangan dengan UU PDP?**
Jawaban ideal: Karena itu ada masa simpan. Data terhapus disimpan sementara agar kesalahan dapat dipulihkan, lalu dimusnahkan setelah masa simpan berakhir, sejalan dengan Pasal 43-44, termasuk kondisi retensi berakhir pada Pasal 44 ayat (1) huruf a. Lama masa simpan ditanyakan ke perusahaan (A3.3).

**F11. Kenapa penghapusan butuh persetujuan? Bukankah sudah bisa dipulihkan?**
Jawaban ideal: Pemulihan menangani kesalahan setelah terjadi; persetujuan mencegah penghapusan yang tidak berwenang sebelum terjadi. Siapa yang menyetujui ditanyakan di A3.2 dan A5.6. Bila perusahaan menganggap persetujuan terlalu berat, ini dapat dibatasi pada entitas tertentu, misalnya pembayaran.

**F12. Dalam sistemmu, apa saja isi satu catatan audit?**
Jawaban ideal: Mengikuti AU-3: jenis kejadian, waktu, sumber (modul/endpoint), hasil (berhasil atau ditolak), identitas pelaku, dan identitas data; ditambah nilai baru untuk pembuatan, nilai lama dan baru untuk perubahan, nilai lama untuk penghapusan. Kegagalan akses juga dicatat (ASVS 7.1.3). Definisi kelengkapannya ada di Tabel 3.2.

**F13. Pengembangan lanjut menurut teori yang kamu pakai apa?**
Jawaban ideal: Perangkat lunak di lingkungan nyata harus terus diadaptasi dan ditambah fungsinya (Lehman, 1997 disitasi dalam Pressman, 2010, p.762), termasuk peningkatan untuk kebutuhan baru (Osborne dan Chikofsky, 1990 disitasi dalam Pressman, 2010, p.763). Yang membedakannya dari membangun baru adalah kewajiban menjaga fungsi lama, yang dibuktikan dengan uji regresi.

**F14. Kenapa memilih berorientasi objek, padahal kodenya JavaScript dan tidak berbasis kelas?**
Jawaban ideal: Panduan meminta pilihan pendekatan analisis dan perancangan, bukan paradigma bahasa. UML cocok karena entitas sistem (pengguna, peran, proyek, progres, catatan audit) dan perilakunya (status progres) paling jelas dimodelkan sebagai objek dan state machine. Kodenya sudah berlapis controller, service, repository, dan skema Drizzle yang memetakan langsung ke diagram kelas. Pendekatan terstruktur dengan DFD kurang pas untuk memodelkan transisi status.

**F15. Kenapa memakai state machine, bukan activity diagram?**
Jawaban ideal: Yang perlu ditetapkan adalah status progres dan transisi yang sah, termasuk yang harus ditolak. State machine menyatakan itu secara formal (OMG, 2017, p.305), dan langsung menjadi dasar kasus uji pemodelan keadaan hingga. Alur antarpelaku sudah digambar di BPMN.

**F16. BPMN dan use case sama-sama memodelkan pengguna. Kenapa dua-duanya?**
Jawaban ideal: BPMN memodelkan proses bisnis lintas pelaku, termasuk yang terjadi di luar sistem, dan lane menunjukkan pembagian tugas. Use case memodelkan perilaku sistem dari sudut aktor. BPMN untuk analisis masalah dan perbandingan as-is/to-be; use case untuk kebutuhan sistem.

**F17. Apa itu issue register?**
Jawaban ideal: Tabel masalah yang memuat nama, uraian, dan dampak setiap masalah (Dumas, et al., 2018, p.229). Saya menambahkan kolom bukti, karena setiap masalah saya dukung data atau kode.

### G. Model proses (SDLC)

**G1 [!]. Kenapa incremental, bukan waterfall?**
Jawaban ideal: Waterfall memang pembanding terdekat karena kebutuhan sebagian besar jelas. Alasan utama saya: pengembangan dikerjakan satu orang dengan tenggat tetap, keadaan yang menurut Pressman (2010, p.42) membuat incremental sangat berguna. Setiap inkremen selesai, terintegrasi, dan teruji sebelum lanjut, jadi bila waktu habis yang sudah selesai tetap utuh. Alasan kedua: inkremen 1 adalah fondasi, dan evaluasi pengawas atasnya masih bisa mengubah rencana dua inkremen berikutnya (p.41).

**G2 [!]. Alasan "satu orang dan tenggat" bukankah juga cocok untuk prototyping atau RAD?**
Jawaban ideal: Saya tidak memilih dari satu alasan, tetapi membandingkan prasyarat setiap model dengan tujuh keadaan kasus (Tabel 3.1). Prototyping mensyaratkan kebutuhan belum rinci dan pengguna terlibat berulang; kebutuhan saya relatif jelas dan pengguna hanya tiga kali. RAD mensyaratkan tim khusus dan dukungan perkakas; saya sendiri. Spiral menuntut analisis risiko formal; Scrum dan XP menuntut tim dan pemilik produk.

**G3. Waterfall juga bisa iterasi. Kenapa tetap kurang sesuai?**
Jawaban ideal: Benar, Pressman (p.40) menyebut iterasi dapat diakomodasi secara tidak langsung, dan naskah mengakuinya. Yang saya butuhkan adalah penyerahan, integrasi, dan regresi per bagian pada sistem berjalan, serta evaluasi produk inti sebelum fitur berikutnya dibangun. Waterfall menyerahkan di akhir.

**G4 [!]. Incremental menurut Pressman berarti inkremen diserahkan ke pelanggan. Kamu tidak menyerahkan ke produksi. Apakah masih incremental?**
Jawaban ideal: Pressman menulis inkremen pertama dipakai pelanggan **atau dievaluasi secara rinci** (pp.41-42). Penyerahan dalam penelitian ini adalah pemasangan di staging lalu evaluasi: inkremen 1 dievaluasi pengawas di kunjungan 2, semua inkremen ditelaah pembimbing. Ini ditulis terbuka di 3.3.

**G5. Kenapa urutan inkremennya 1 = F1+F2, 2 = F3, 3 = F5+F4?**
Jawaban ideal: Mengikuti ketergantungan. F3 butuh peran dan identitas perorangan dari F1, dan pemeriksa yang ditugaskan per proyek dari F2. F4 dan F5 dipasangkan karena pemulihan bertumpu pada catatan nilai lama dan persetujuan penghapusan yang dicatat di audit.

**G6. Kenapa jejak audit di inkremen terakhir? Bukankah audit dibutuhkan sejak awal?**
Jawaban ideal: Audit lama tetap berjalan selama inkremen 1 dan 2 karena saya tidak mematikannya. Inkremen 3 memperluas cakupan dan isi audit ke seluruh entitas dan operasi yang ditetapkan, termasuk aksi baru dari F1-F3 (persetujuan, penolakan). Bila audit dibuat lebih dulu, entitas dan aksi barunya belum ada.

**G7 [!]. Apa titik henti iterasinya?**
Jawaban ideal: Ada dua tingkat (Gambar 3.2). Di dalam inkremen: ulangi perbaikan sampai kasus uji black box dan regresi lulus. Antarinkremen: setelah evaluasi dicatat, lanjut sampai inkremen terakhir (inkremen 3). Tiga syarat selesai inkremen ada di 3.3.

**G8. Satu inkremen satu minggu. Realistis?**
Jawaban ideal: Ketat tetapi terukur, karena teknologinya sama dengan sistem lama dan analisis seluruh fitur sudah selesai di Bab 4. Justru karena ketat saya memilih incremental: bila inkremen 3 tidak selesai, inkremen 1 dan 2 tetap utuh dan teruji. Penyesuaian jadwal akan saya laporkan ke pembimbing.

**G9. Bagaimana bila evaluasi pengawas di kunjungan 2 mengubah kebutuhan?**
Jawaban ideal: Itu memang fungsi evaluasi produk inti. Perubahan dicatat sebagai bahan rencana inkremen 2 dan 3, kebutuhan di Bab 4 diperbarui dengan catatan perubahan, dan perubahan besar saya konsultasikan ke pembimbing.

**G10. Kuhrmann, et al. (2019) dipakai untuk apa?**
Jawaban ideal: Untuk dasar bahwa model dipilih sesuai keadaan proyek: dari 69 praktisi di Eropa, hampir semua memakai perpaduan pendekatan sesuai proyek. Itu sebabnya saya membandingkan prasyarat model dengan keadaan kasus, bukan memilih karena model itu populer.

**G11. Gambar 3.1 itu gambar asli Pressman atau kamu buat ulang?**
Jawaban ideal: Diambil dari Pressman (2010, p.42) Figure 2.5, dengan sumber dicantumkan di bawah gambar. Penyesuaian ke kasus saya ada di Gambar 3.2.

### H. Subjek, data, dan analisis kebutuhan

**H1 [!]. Kenapa hanya berkunjung ke perusahaan induk, padahal pengguna di tiga anak perusahaan?**
Jawaban ideal: Pengawas di perusahaan induk mengawasi ketiga anak perusahaan dan sudah memantau catatan audit, jadi dia dapat mewakili. Kewenangannya mewakili dicatat di Lampiran A (kolom kewenangan dan dasarnya). Sistemnya juga satu untuk ketiganya.

**H2. Kenapa model to-be tidak dibawa ke kunjungan 1?**
Jawaban ideal: Agar jawaban narasumber tentang kondisi saat ini tidak digiring oleh usulan saya. To-be disusun setelah kunjungan, lalu divalidasi pengawas lewat tinjauan daring. Dengan alasan yang sama, A5 (konfirmasi draf as-is) diisi setelah A1-A4.

**H3. Kenapa pemeriksa progres kandidatnya pengawas?**
Jawaban ideal: Itu baru kandidat. Pengawas sudah memantau dan mewakili tiga perusahaan. Siapa yang paling tepat ditanyakan di A2.2 dan A5.5, termasuk apakah satu pemeriksa untuk tiga perusahaan atau per perusahaan.

**H4 [!]. Bagaimana kalau perusahaan tidak menghendaki verifikasi progres?**
Jawaban ideal: F3 dikeluarkan dari lingkup. Masih tersisa dua masalah utama (M1 dan M3), dan itu tetap memenuhi syarat minimal dua masalah pada B.1.1.4. Rancangan dan pengujian disesuaikan.

**H5. Tiga proses kunci as-is: kenapa tiga itu?**
Jawaban ideal: Karena ketiga proses itu yang memuat masalah: pelaporan progres (M1, M2), pencatatan pembayaran (M1, M3), koreksi dan penghapusan data (M3). Proses lain, misalnya penjualan unit, tersentuh oleh matriks hak akses tetapi tidak dimodelkan terpisah.

**H6. Kebutuhan nonfungsional apa saja yang kamu perkirakan?**
Jawaban ideal: Kompatibilitas dengan data dan API lama (pemetaan akun admin ke peran baru, status progres lama), keamanan (kendali akses di server, fail secure), integritas audit (tidak dapat diubah lewat aplikasi, ditulis dalam transaksi), dan masa simpan data terhapus. Daftar final ditetapkan di Bab 4.

**H7. Dokumen DatabaseSchema.md dan lainnya itu dari mana?**
Jawaban ideal: Dokumentasi pengembang sistem. Karena dokumentasi bisa tertinggal dari kode, isinya saya cocokkan dengan kode sumber dan salinan basis data sebelum dipakai.

**H8 [!]. Apakah salinan kode yang kamu telaah sama dengan yang berjalan di produksi?**
Jawaban ideal: Salinan kode yang saya telaah terakhir diubah 5 Oktober 2026. Kesamaannya dengan produksi perlu saya pastikan ke pengembang; perilaku kunci seperti notifikasi langsung dan penghapusan permanen juga konsisten dengan pola di basis data. (Jujur: ini masih perlu dikonfirmasi.)

**H9. Kamu sendiri dulu terlibat membangun sistem ini? Kenapa dulu tidak dibuat benar?**
Jawaban ideal (sesuaikan dengan faktanya): Sistem dibangun untuk kebutuhan operasional awal, dan pengendalian akses rinci belum menjadi prioritas. Setelah sistem dipakai beberapa bulan, data menunjukkan pola yang memerlukan pengendalian; itulah inti pengembangan lanjut: kebutuhan baru muncul setelah sistem berjalan (Lehman, dalam Pressman, 2010, p.762).

### I. Perancangan dan implementasi

**I1 [!]. Bagaimana pembeli tetap melihat versi lama selama revisi diperiksa? Datanya disimpan bagaimana?**
Jawaban ideal: Rinciannya di Bab 5, tetapi arahnya: revisi disimpan sebagai versi atau ajuan terpisah yang berstatus diajukan, sementara versi terbit tetap menjadi yang dibaca API pembeli. Saat revisi disetujui, versi baru menjadi versi terbit dan notifikasi dikirim. Ini akan tergambar di diagram kelas dan state machine.

**I2. Status progres lama saat migrasi jadi apa?**
Jawaban ideal: Terbit tanpa riwayat pemeriksaan, bukan "disetujui", agar tidak memalsukan riwayat. Perlakuan ini ditetapkan sebagai kebutuhan nonfungsional kompatibilitas di Bab 4.

**I3. Akun admin lama dipetakan ke mana?**
Jawaban ideal: Ditentukan setelah kunjungan 1. Arahnya: akun bersama tidak dipecah otomatis karena sistem tidak tahu siapa di baliknya; akun per staf dibuat baru sesuai bidang, dan akun lama dinonaktifkan atau dipetakan ke peran yang paling sempit. Riwayat lama tetap atas nama akun lama.

**I4 [!]. Bagaimana kamu membuktikan integrasi tidak merusak data lama?**
Jawaban ideal: Dua cara (3.7). Pertama, migrasi dijalankan pada salinan data lama, lalu jumlah baris, relasi antartabel, dan total pembayaran per kepemilikan dibandingkan sebelum dan sesudah; harus sama. Kedua, seluruh uji regresi fitur lama, termasuk API yang dipakai aplikasi pembeli, harus lulus setelah setiap inkremen.

**I5. Kenapa total pembayaran per kepemilikan yang dipakai sebagai pembanding?**
Jawaban ideal: Itu angka paling sensitif secara bisnis dan sudah dijaga trigger di basis data lama (285 dari 285 konsisten). Bila migrasi atau soft delete salah menangani pembayaran, angka ini akan langsung berbeda.

**I6. Soft delete akan memengaruhi trigger total pembayaran. Sudah dipikirkan?**
Jawaban ideal: Ya, ini titik integrasi penting. Pembayaran yang dihapus sementara tidak boleh dihitung dalam total, dan saat dipulihkan harus dihitung kembali. Ini akan masuk kasus uji dan pembanding migrasi.

**I7. Kenapa memakai teknologi yang sama, bukan yang lebih baik?**
Jawaban ideal: Syarat integrasi: fitur baru harus hidup di sistem yang sama. Mengganti teknologi berarti membangun ulang, dan itu bukan pengembangan lanjut.

### J. Pengujian

**J1 [!]. Vitest itu alat unit test. Kok kamu sebut black box?**
Jawaban ideal: Vitest hanya pelari ujinya. Kasus uji saya memanggil endpoint API dengan peran dan masukan tertentu lalu memeriksa respons dan perubahan data, tanpa memeriksa struktur internal kode. Kasus uji diturunkan dari kebutuhan dan matriks hak akses, bukan dari jalur kode. Itu definisi black box.

**J2. Contoh kasus uji equivalence partitioning untuk matriks hak akses?**
Jawaban ideal: Untuk aksi "hapus pembayaran": kelas sah = peran yang diizinkan matriks pada proyek yang ditugaskan; kelas tidak sah = peran tidak berhak (misalnya staf teknis), peran berhak pada proyek yang tidak ditugaskan, dan pengguna tanpa sesi. Satu wakil dari tiap kelas diuji.

**J3 [!]. Boundary value analysis dipakai di mana? Sistemmu kebanyakan hak akses, bukan angka.**
Jawaban ideal: Pada nilai berbatas: masa simpan data terhapus (pemulihan tepat di hari terakhir masa simpan harus berhasil, sehari sesudahnya harus ditolak), persentase progres (0, 100, dan di luar rentang), dan tanggal progres. Untuk hak akses dipakai EP dan keadaan hingga.

**J4. Contoh kasus uji pemodelan keadaan hingga?**
Jawaban ideal: Transisi sah: diajukan ke disetujui oleh pemeriksa lain; diajukan ke dikembalikan; dikembalikan ke diajukan ulang; terbit ke revisi diajukan. Transisi tidak sah: diajukan ke disetujui oleh pengaju sendiri; dikembalikan langsung ke terbit; menyetujui progres yang sudah terbit tanpa revisi. Semua yang tidak sah harus ditolak dan dicatat.

**J5 [!]. Kamu pengembang sekaligus penguji. Bagaimana objektivitasnya?**
Jawaban ideal: Tiga penyangga. Pertama, kasus uji diturunkan dari kebutuhan dan matriks yang divalidasi pengawas, bukan dari kode. Kedua, lulus atau gagal ditentukan test runner dan pelaksanaannya direkam. Ketiga, validasi dilakukan staf perusahaan per peran dalam uji terima, bukan saya.

**J6 [!]. Kenapa uji terima dengan skenario, bukan kuesioner seperti penelitian lain?**
Jawaban ideal: Yang divalidasi adalah perilaku pengendalian: aksi yang boleh dan yang harus ditolak per peran. Kuesioner mengukur persepsi, misalnya kemudahan, dan tidak membuktikan staf teknis benar-benar tidak bisa menghapus pembayaran. Skenario berbasis kebutuhan sesuai ISTQB (2019, pp.15-16).

**J7. Kriteria diterima "seluruh skenario lulus". Tidak terlalu keras?**
Jawaban ideal: Untuk pengendalian, satu celah sudah berarti kontrol gagal; tidak masuk akal menerima "90% aksi terlarang ditolak". Skenario yang gagal dicatat beserta alasannya dan diperbaiki sebelum perbandingan. Kriteria ini disepakati perusahaan sebelum pelaksanaan.

**J8. Kalau setelah perbaikan masih gagal?**
Jawaban ideal: Dilaporkan apa adanya sebagai kebutuhan yang belum diterima beserta alasannya, dan dibahas di Bab 6 dan 7. Saya tidak akan menyatakan diterima bila tidak.

**J9. Kalau staf suatu peran tidak hadir saat uji terima?**
Jawaban ideal: Pengawas menjalankan skenario peran itu, dan keadaan ini dilaporkan sebagai keterbatasan uji terima. Kesediaannya ditanyakan di A6.3.

**J10. Berapa jumlah kasus uji?**
Jawaban ideal: Belum bisa ditetapkan karena bergantung pada matriks hak akses dan kebutuhan di Bab 4. Rumusnya: kombinasi peran × aksi × kondisi proyek untuk matriks, setiap transisi sah dan tidak sah untuk state machine, ditambah kasus batas dan kasus audit.

**J11. Regresi fitur lama: dari mana kasus ujinya kalau sistem lama belum punya tes?**
Jawaban ideal: Vitest sudah ada di backend dan frontend sistem lama. Tes yang ada dijalankan ulang, dan untuk fungsi penting yang belum diuji, terutama API yang dibaca aplikasi pembeli, saya tambahkan tes karakterisasi sebelum inkremen 1 dimulai, sehingga perilaku lama terekam sebagai pembanding. (Cek dulu cakupan tes yang ada.)

### K. Analisis perbandingan

**K1 [!]. Sistem lama jelas akan dapat 0%, sistem baru 100%. Bukankah perbandingan ini sudah pasti hasilnya?**
Jawaban ideal: Hasilnya tidak diasumsikan; diisi dari pelaksanaan skenario. Sistem lama juga tidak pasti nol: misalnya penolakan aksi di luar hak bisa sebagian berhasil karena ada pembatasan per perusahaan, dan cakupan audit lama tidak nol untuk pembayaran. Yang penting, ada pengimbang: aksi yang diizinkan juga diuji agar "menolak semua" tidak dianggap berhasil, dan ajuan yang disetujui harus tampil dan memicu notifikasi. Perbandingan ini memang perbandingan kemampuan, sesuai poin 9 B.1.1.4.

**K2 [!]. Target 100% itu dari mana? NIST menetapkannya?**
Jawaban ideal: Bukan dari NIST. Definisi, rumus, dan target adalah operasionalisasi saya untuk kasus ini, diturunkan dari tujuan kontrol di 2.3-2.5 dan kebutuhan yang dikonfirmasi di Bab 4. Target menjadi kriteria keberhasilan yang disepakati perusahaan. Ini tertulis eksplisit setelah Tabel 3.2.

**K3. Kenapa tidak membandingkan data historis lama dengan hasil sistem baru?**
Jawaban ideal: Tidak setara. Data historis adalah kondisi operasional berbulan-bulan, hasil sistem baru adalah skenario uji. Membandingkan "74 penghapusan lama tak dapat dipulihkan" dengan "penghapusan uji dapat dipulihkan" menyesatkan. Data historis hanya menggambarkan kondisi awal; perbandingan memakai skenario yang sama pada kedua sistem.

**K4. Sistem lama tidak punya aksi pengajuan. Bagaimana skenario yang sama dijalankan?**
Jawaban ideal: Yang disamakan adalah tujuan bisnis dan kondisi awal, bukan langkah tombolnya. Pada sistem lama, "mengajukan progres" setara dengan menyimpan progres langsung. Lalu diamati apakah progres itu tampil ke pembeli tanpa persetujuan tercatat.

**K5 [!]. Alur verifikasi hanya menjamin ada persetujuan. Kalau pemeriksa asal klik setuju?**
Jawaban ideal: Benar, dan naskah mengakuinya sebagai keterbatasan: ukuran hanya menilai adanya persetujuan tercatat, bukan mutu pemeriksaan isi. Kolusi pengaju dan pemeriksa juga di luar jangkauan sistem. Yang dijamin sistem: progres tidak terbit tanpa orang kedua, dan siapa yang menyetujui tercatat, sehingga tanggung jawab jelas.

**K6. Kenapa memakai NIST SP 800-53A? Bukankah itu untuk asesor profesional?**
Jawaban ideal: Saya hanya mengadaptasi dua metodenya, penelaahan dan pengujian, sebagai cara terstruktur mengumpulkan bukti: telaah matriks, aturan verifikasi, struktur audit; uji dengan menjalankan skenario dan mencocokkan respons, perubahan data, dan catatan audit. Saya tidak mengklaim melakukan asesmen 800-53A penuh.

**K7. Kenapa metode wawancara 800-53A tidak dipakai?**
Jawaban ideal: Untuk membandingkan kemampuan sistem, bukti terkuat adalah perilaku sistem yang diuji dan artefak yang ditelaah. Wawancara sudah dipakai di sesi konfirmasi untuk kebutuhan, bukan untuk menilai kemampuan kontrol.

**K8. "Satisfied/other than satisfied" dipakai bagaimana?**
Jawaban ideal: Setiap ukuran pada setiap sistem dinyatakan terpenuhi bila mencapai target, atau belum terpenuhi beserta alasannya, termasuk bila buktinya belum cukup (Joint Task Force, 2022, p.31).

**K9. Lima skenario kesalahan itu dari mana?**
Jawaban ideal: Dari pola di basis data: progres yang diubah setelah terbit, penghapusan pembayaran yang cepat lalu diinput ulang, perubahan nominal tanpa nilai lama, dan hak admin lintas bidang. Ditambah satu skenario SoD (menyetujui ajuan sendiri) yang tidak mungkin ditolak sistem lama.

**K10. Apa yang dicatat untuk setiap skenario kesalahan?**
Jawaban ideal: Tiga hal: apakah kesalahan sampai ke pembeli, apakah tindakan tertelusur ke orang beserta nilai lama dan barunya, dan apakah data dapat dipulihkan.

**K11. Perbandingan BPMN as-is dan to-be menunjukkan apa?**
Jawaban ideal: Perubahan pembagian tugas: di as-is satu lane admin mengerjakan semua; di to-be ada lane per bidang dan lane pemeriksa, dengan gateway persetujuan sebelum progres terbit.

### L. Etika, peralatan, jadwal, lampiran

**L1 [!]. Anonimisasinya bagaimana? Kolom apa saja?**
Jawaban ideal: Data pribadi pembeli dan staf, seperti nama, nomor telepon, email, NIK bila ada, dan alamat, diganti dengan nilai buatan yang konsisten sebelum salinan dipakai di staging; relasi dan nominal dipertahankan agar uji integrasi dan total pembayaran tetap bermakna. Salinan asli tidak di-commit ke repositori. (Siapkan daftar kolom pastinya; dosen bisa meminta.)

**L2. Kenapa nominal pembayaran tidak dianonimkan?**
Jawaban ideal: Nominal bukan data identitas bila nama dan kontak sudah diganti, dan nominal dibutuhkan untuk membuktikan total pembayaran per kepemilikan tidak berubah setelah migrasi. Bila perusahaan meminta, nominal bisa digeser dengan faktor tetap tanpa merusak perbandingan.

**L3. Node.js 25 itu bukan versi LTS. Kenapa dipakai?**
Jawaban ideal: Versi yang terpasang di lingkungan pengembangan saya. Untuk staging, saya akan menyamakan dengan versi yang dipakai sistem berjalan bila berbeda, karena integrasi harus diuji pada lingkungan yang setara. (Cek versi Node di produksi.)

**L4. Kenapa Camunda Modeler dan PlantUML?**
Jawaban ideal: Camunda Modeler mendukung BPMN 2.0 sesuai OMG; PlantUML mendukung UML 2.5 berbasis teks sehingga diagram dapat dilacak perubahannya di Git.

**L5. Jadwal Bab 4 selesai 27 Oktober padahal kunjungan baru 21-23 Oktober. Cukup?**
Jawaban ideal: Draf as-is dan matriks hak akses saat ini sudah saya siapkan sebelum kunjungan, jadi setelah kunjungan tinggal menyesuaikan dan menyusun to-be, lalu tinjauan daring ±26 Oktober. Kunjungan 1 adalah jalur kritis; bila mundur, Bab 4 ikut mundur dan akan saya laporkan.

**L6. Lampiran A: kenapa ada kolom kewenangan mewakili?**
Jawaban ideal: Agar jelas bahwa jawaban pengawas berlaku untuk Perusahaan A, B, dan C, beserta dasar kewenangannya. Tanpa itu, konfirmasi dari satu orang bisa dipertanyakan.

**L7. Lampiran B: bedanya fakta dan indikasi?**
Jawaban ideal: Fakta langsung terbaca dari data atau kode, misalnya 74 penghapusan permanen. Indikasi adalah pola yang mengarah pada kesalahan tetapi belum membuktikannya, misalnya 31 penghapusan kurang dari sehari. Indikasi dikonfirmasi di kunjungan 1 dan tidak saya tulis sebagai kesalahan.

**L8. Skrip analisis basis datamu bisa diperiksa?**
Jawaban ideal: Bisa. Skripnya `analisis_basis_data.py`, `analisis_basis_data_lanjut.py`, dan `analisis_pasangan_pembayaran.py`, menerima path berkas SQL dan hanya mengeluarkan angka agregat. Saya bisa menunjukkannya atau menjalankannya ulang.

### M. Referensi dan sitasi

**M1 [!]. Semua referensi sudah kamu baca langsung?**
Jawaban ideal: Yang disitasi langsung sudah saya baca pada halaman yang dirujuk. Yang tidak saya baca langsung ditulis sebagai sitasi sekunder, misalnya Lehman, Osborne dan Chikofsky, Botha dan Eloff, Beizer, dan Boehm yang disitasi dalam Pressman atau Kim. (Pastikan ini benar untuk setiap entri sebelum bimbingan.)

**M2. Kenapa Pressman edisi 2010? Sudah ada edisi lebih baru.**
Jawaban ideal: Buku teks dikecualikan dari batas tahun, dan halaman yang saya rujuk sudah saya verifikasi pada edisi ketujuh yang saya miliki. Konsep incremental, black box, dan regresi tidak berubah substansinya di edisi berikutnya. Bila diminta, saya bisa mencocokkan dengan edisi terbaru.

**M3. McLeod dan Schell 2007 juga lama.**
Jawaban ideal: Buku teks, dipakai hanya untuk prasyarat RAD. Ini sumber yang merinci empat unsur RAD.

**M4. Gaya sitasi apa yang dipakai?**
Jawaban ideal: Harvard-Anglia adaptasi Filkom sesuai Panduan 3.6.6, dikelola dengan Mendeley dan CSL yang disesuaikan. "et al." hanya untuk empat penulis atau lebih; tiga penulis ditulis lengkap, misalnya Majid, Santoso dan Siswanto (2026).

**M5. Panduan Skripsi Filkom v3.0 tahun 2018?**
Jawaban ideal: Mengikuti tahun yang tercantum pada dokumen Panduan versi 3.0 yang saya pakai. (Cek tahun di sampul atau metadata PDF Panduan.)

---

## Bagian 4. Celah yang sebaiknya kamu siapkan atau perbaiki

Diurutkan dari yang paling mungkin dipersoalkan. Untuk setiap butir: akui, jelaskan, tawarkan perbaikan.

1. **Bukti dampak nyata belum ada.** M2 dan M3 bertumpu pada risiko, bukan kerugian. Pembelaan sudah ada di naskah (risiko pengendalian, kata "indikasi"), tetapi dosen bisa tetap menilai urgensi lemah. Siapkan kalimat: "Urgensi tidak bergantung pada bukti kerugian; pengendalian dibuat sebelum kerugian terjadi, dan kunjungan 1 akan menguji apakah ada kejadian nyata."
2. **"Lebih dari lima orang per akun" belum resmi.** Selalu sebut "keterangan awal".
3. **Wanita (2023) di 1.1 tetapi tidak di Tabel 2.1.** Siapkan jawaban E5, atau sesuaikan naskah.
4. **SoD statis belum jelas diterapkan atau tidak.** 2.3 menjelaskan statis, tetapi rencana hanya menegaskan dinamis. Bila ditanya, jawab sesuai F1 (ditetapkan di Bab 4). Pertimbangkan menambah satu kalimat di 2.3 atau 3.5.
5. **BVA belum punya contoh penerapan di naskah.** 2.9 hanya mendefinisikan BVA; 3.8 menyebut "batas masa simpan". Hafalkan contoh di J3.
6. **Integritas audit di tingkat basis data.** Naskah menulis "melalui aplikasi". Siapkan F9.
7. **Kesamaan salinan kode dengan produksi belum dipastikan.** Tanyakan ke pengembang atau perusahaan sebelum Bab 4.
8. **Status SINTA sebagian jurnal** (misalnya BINER untuk Wantah, 2026) masih perlu dicek.
9. **Rincian anonimisasi** belum tertulis. Siapkan daftar kolom (L1).
10. **Cakupan tes lama untuk regresi** belum diketahui. Cek jumlah dan cakupan tes Vitest yang sudah ada (J11).
11. **Versi Node.js** staging vs produksi (L3).
12. **Konsistensi nama sistem** di judul vs isi (A4).

## Bagian 5. Teknik menghadapi pertanyaan baris per baris

- **Tunjuk kalimatnya.** Saat ditanya, baca ulang kalimat itu keras-keras, lalu jawab. Ini memberi waktu berpikir dan memastikan kamu menjawab yang ditanya.
- **Bedakan tiga jenis dasar:** data (angka dari salinan 12 Oktober), kode (nama berkas), sumber (penulis, tahun, halaman). Sebut jenisnya: "Ini dari data, Bu" atau "Ini dari Pressman halaman 42".
- **Jangan menaikkan klaim saat ditekan.** Bila dosen mendorong "jadi progresnya banyak yang salah, ya?", tetap pada "belum diketahui; itulah masalahnya".
- **Bila tidak tahu:** "Saya belum memeriksa itu, Bu. Akan saya cek dan saya cantumkan di revisi." Lebih baik daripada menebak.
- **Catat setiap permintaan revisi** dengan nomor halaman dan subbab, lalu ulangi di akhir bimbingan untuk memastikan pemahaman sama.
- **Bawa:** naskah cetak, Lampiran B, ringkasan `Temuan Basis Data.md`, PDF halaman Pressman 41-42 dan 497-498, dan laptop berisi salinan kode bila diminta menunjukkan bukti.
