# Konteks Skripsi — Baca Ini Dulu

File ini adalah sumber kebenaran (source of truth) status pengerjaan skripsi, dipakai supaya kerja di device manapun (dan sesi Claude manapun) selalu punya konteks yang sama. Folder ini adalah git repo lokal.

**Remote GitHub**: https://github.com/faidzagustiawan-netizen/anjay.git (branch `main`, sudah tersambung & ter-push per 2026-08-11).

**Kebiasaan wajib setiap mulai/selesai kerja di folder ini:**
1. Sebelum mulai: `git status` dan `git pull` — pastikan tidak ada perubahan dari device lain yang belum ditarik.
2. Setelah selesai: `git add -A && git commit -m "..."` lalu `git push` — supaya device lain bisa `git pull` dan dapat versi terbaru.
3. Kalau ada konflik/keraguan file mana yang terbaru, cek riwayat commit (`git log --oneline`) sebagai acuan, bukan tanggal modifikasi file.

---

## Status per 2026-09-22: SEMINAR PROPOSAL SUDAH DILAKSANAKAN (14 September 2026) dengan banyak revisi. Dua revisi mayor tercatat: (1) penyebutan ISO/IEC 25010 harus dilepas dari klaim karena tidak seluruh karakteristik diuji, (2) dasar pemilihan metode Prototyping dinilai lemah dan harus disertai perbandingan model SDLC. Rinciannya di bagian "Hasil Seminar Proposal 14 September 2026". Naskah yang diseminarkan: `Proposal/Proposal Skripsi - PodoRukunTrack v9.docx`.

## Status per 2026-09-01: Bimbingan sudah dilaksanakan. Black box & white box DISETUJUI dosen. Dua PR terbuka: (a) perkuat alasan pemilihan domain, (b) atasi rangkap peran pengembang-penguji-peneliti. Arah penelitian sudah dirombak besar setelah audit data 29 Agustus (lihat Keputusan final).

### Riwayat status
- 2026-08-11: draf Praproposal v3 final (judul & metode revisi dosen), belum diajukan.
- 2026-08-12: identitas mahasiswa diisi di draf praproposal v3; draf praproposal lama & satu PDF referensi dobel dihapus dari folder kerja (dikerjakan di device lain).
- 2026-08-24: praproposal sudah diajukan; mulai menyusun draf Proposal Bab 1-3.
- 2026-08-30: skill penyunting Bahasa Indonesia ditambahkan di `.claude/skills/bahasa-indonesia-skripsi/`.
- 2026-08-29: audit basis data (salinan per 29 Agustus 2026) + audit struktur berkas kerja lama. Hasilnya membatalkan rencana evaluasi dampak (lihat Keputusan final).
- 2026-08-30/31: draf v2 (fokus modul progres) lalu v3 (tiga karakteristik ISO/IEC 25010) disusun; Bahan Bimbingan, Catatan Audit Data, dan Catatan Celah Praproposal untuk Dama Saputra Ganatha dibuat.
- 2026-09-01: BIMBINGAN. Hasil dicatat di bagian "Hasil bimbingan 1 September 2026" di bawah.
- 2026-09-14: SEMINAR PROPOSAL. Naskah v9 diseminarkan (`Proposal/Proposal Skripsi - PodoRukunTrack v9 sempro.pdf`). Hasil dicatat di bagian "Hasil Seminar Proposal 14 September 2026" di bawah.

## Hasil Seminar Proposal 14 September 2026

Dicatat 22 September 2026 dari keterangan user. **Baru dua revisi mayor yang tercatat; daftar revisi minor belum dikumpulkan.** Belum ada berita acara yang dibaca, belum ada tenggat pengumpulan revisi yang tercatat.

### Revisi mayor 1 - penyebutan ISO/IEC 25010 harus dilepas dari klaim

Catatan penguji: jangan menyebut ISO kalau tidak memakai seluruh karakteristiknya. Kalau ingin berstandar ISO, seluruh kriteria harus tercakup. Pada rumusan masalah cukup sebutkan kriteria kualitas apa yang hendak diperiksa, tanpa menyebut ISO.

Catatan analisis (belum dieksekusi, menunggu konsultasi pembimbing):
- Premis penguji secara teknis tidak tepat. ISO/IEC 25010 tidak mensyaratkan seluruh karakteristik dievaluasi, dan proses evaluasi seri SQuaRE justru memerintahkan penetapan karakteristik yang relevan lebih dahulu. Naskah v9 sudah menyatakan hal itu pada 3.11.1 dan pada alinea setelah Tabel 3.1. **Tetapi berdebat berisiko**, sedangkan patuh nyaris tidak berbiaya.
- **KONFLIK dengan pembimbing**: pada bimbingan 1 September pembimbing MEWAJIBKAN pemakaian ISO/IEC 25010:2023 dan meminta dasar pemilihan karakteristik diperkuat. Jadi revisi ini TIDAK BOLEH dieksekusi sebelum dikonsultasikan ke pembimbing.
- Jalan tengah yang diusulkan: ISO dilepas dari seluruh pernyataan yang menanggung klaim (rumusan masalah, tujuan, judul subbab), tetapi dipertahankan sebagai sumber definisi baku tiga atribut yang diuji. Tambahkan satu kalimat pelindung yang menyatakan bahwa penelitian ini tidak melakukan evaluasi kualitas menyeluruh menurut ISO/IEC 25010.
- Titik sentuh di naskah v9 yang harus diubah kalau jalan tengah dipakai: rumusan masalah butir 3, tujuan butir 3, judul dan isi 2.2.10, Tabel 3.1 (sembilan baris karakteristik beserta alasan pengecualian - inilah yang paling membuat naskah tampak mengklaim cakupan penuh), 3.11.1, batasan masalah nomor 3, Bab 1.1 alinea pengujian, 1.6, dan 3.4.

### Revisi mayor 2 - dasar pemilihan metode Prototyping dinilai lemah

Catatan penguji: alasan yang dipakai (kecepatan iterasi dan kurangnya wawasan klien atas kebutuhannya) juga dipenuhi RAD, jadi tidak membedakan. Selain itu gambar siklus Prototyping memperlihatkan iterasi yang berlangsung terus tanpa titik henti, sehingga ambigu kapan iterasi dinyatakan selesai. Diminta mempelajari model SDLC yang ada dan menyertakan perbandingan atau alasan pemilihan yang memang kuat.

Hasil verifikasi langsung ke PDF Pressman (2010) edisi 7 di `Referensi/Daftar Pustaka/Pra proposal/`:
- Nomor halaman tercetak = nomor halaman PDF dikurangi 29.
- Waterfall hlm. 39-40; Incremental hlm. 41-42; Evolutionary Process Models mulai hlm. 42; **Prototyping hlm. 43-44**; Spiral hlm. 45-46; Concurrent hlm. 47. Agile, Extreme Programming, dan Scrum ada di Bab 3 (XP sekitar hlm. 72-78, Scrum sekitar hlm. 80-84).
- **KOREKSI**: catatan lama di file ini menyebut Prototyping pada hlm. 43-45. Yang benar hlm. 43-44.
- **RAD TIDAK ADA di Pressman (2010) edisi 7.** Pencarian seluruh 930 halaman tidak menemukan pembahasan Rapid Application Development; satu-satunya kecocokan teks adalah potongan kata "TRADITIONAL". Artinya RAD tidak bisa dibandingkan memakai sumber yang sekarang dipegang - **perlu sumber baru** (Kendall & Kendall, Martin 1991, atau Pressman edisi 6 yang masih memuatnya). Jangan sitasi sebelum dibaca langsung.
- Syarat penerapan Prototyping menurut Pressman hlm. 43: pelanggan menetapkan sekumpulan tujuan umum tetapi tidak mengidentifikasi kebutuhan rinci fungsi dan fiturnya, atau pengembang belum yakin pada bentuk interaksi manusia-mesin yang paling sesuai.
- Pressman hlm. 43 juga menyatakan Prototyping dapat dipakai sebagai model proses mandiri maupun sebagai teknik di dalam model proses lain. Nuansa ini perlu dinyatakan supaya tidak dianggap salah kamar.
- **Jawaban atas keberatan "iterasi tidak ada habisnya" sudah ada di Pressman sendiri**: iterasi berlangsung sampai prototipe memenuhi kebutuhan pemangku kepentingan (hlm. 43-44), dan Pressman menegaskan bahwa aturan permainan harus ditetapkan sejak awal (hlm. 44). Jadi titik henti adalah bagian dari metode, bukan yang hilang darinya. Yang kurang adalah gambar dan naskahnya, bukan metodenya.
- Prasyarat model lain yang gugur untuk kasus ini: Waterfall menuntut kebutuhan lengkap dan mantap sejak awal; Incremental bertumpu pada penyerahan produk operasional per inkremen dengan kebutuhan inti yang sudah dipahami; Spiral menuntut analisis risiko dan anchor point milestone tiap putaran, yang tidak pernah ada dokumennya pada riwayat pengembangan; Agile dan Scrum menuntut artefak serta ritual yang tidak pernah dijalankan. Merekonstruksi yang tidak pernah dipraktikkan sama dengan mengarang.

Argumen inti yang diusulkan untuk menggantikan alasan lemah tersebut: **kriteria pemilihan bukan preferensi, melainkan kesesuaian dengan bukti**. Modul sudah selesai dibangun Mei sampai Agustus 2026 sebelum penelitian dimulai, sehingga model proses tidak dipilih untuk memandu pekerjaan, melainkan dipilih sebagai kerangka yang paling cocok dengan pola pengembangan yang terbukti pada riwayat commit. Kriteria ini dapat diperiksa ulang dari repositori, dan sekaligus mematikan RAD karena prasyarat RAD (modularisasi untuk beberapa tim paralel dan kotak waktu yang ketat) tidak terpenuhi pada pengembangan yang dikerjakan dua orang secara berurutan.

### Pekerjaan yang harus dilakukan untuk revisi mayor 2

1. Subbab baru berisi perbandingan model proses perangkat lunak beserta tabel: model, prasyarat penerapan menurut sumber, kondisi nyata pengembangan PodoRukun Track, dan putusan dipakai atau ditolak. Baris minimal: Waterfall, Incremental, RAD, Spiral, Agile/Scrum/XP, Prototyping.
2. **Gambar 2.1 digambar ulang** dengan cabang keluar iterasi beserta syarat keluarnya. Gambar sekarang berupa lingkaran tertutup salinan Figure 2.6 Pressman, dan justru itu yang memicu keberatan penguji.
3. **Aturan penutupan iterasi** dinyatakan operasional pada 3.6.1, sehingga pengelompokan commit menjadi iterasi dan penutupan tiap iterasi dapat ditelusuri ulang orang lain.
4. Nomor halaman sitasi Pressman untuk Prototyping diperbaiki menjadi hlm. 43-44.

### Sumber yang harus dicari sebelum revisi mayor 2 bisa ditulis

- Sumber RAD yang dibaca langsung. Pressman edisi 7 tidak memuatnya.
- Sumber kedua untuk perbandingan model proses, supaya perbandingan tidak bertumpu pada satu pengarang. Kandidat: Sommerville, Software Engineering.

## Dikerjakan 22 September 2026 - naskah v10 dan riset dasar pemilihan metode

Berkas baru: `Proposal/Proposal Skripsi - PodoRukunTrack v10.docx`, turunan v9.

### Judul diubah (revisi minor penguji)

Kata "ADMIN" dihapus. Judul sekarang: **"PENERAPAN METODE PROTOTYPING UNTUK PENGEMBANGAN FITUR PELACAKAN PROGRES KONSTRUKSI PADA SISTEM INFORMASI PT PODORUKUN"** - 14 kata, masih di dalam anjuran Panduan Filkom 10-15 kata.

Frasa "fitur admin" juga dihapus dari rumusan masalah, tujuan, alinea penutup Bab 1.1, dan Bab 2.1, supaya sejajar dengan judul. Frasa "panel admin" **sengaja dipertahankan** pada batasan masalah, 2.2.2, 3.1, dan 3.5, karena di sana fungsinya menyatakan batas lingkup (sisi panel admin, bukan aplikasi bergerak), bukan menamai objek.

### ISO dilepas dari klaim (revisi mayor 1, atas persetujuan user)

Belum dikonsultasikan ke pembimbing. Pembimbing mewajibkan ISO/IEC 25010:2023 pada bimbingan 1 September, jadi perubahan ini masih harus dibicarakan dengan beliau. Yang dikerjakan:

- **Rumusan masalah butir 3** dan **tujuan butir 3** kini menyebut langsung **kesesuaian fungsional, keandalan, dan keterpeliharaan**, tanpa menyebut ISO.
- **Kalimat pelindung** ditambahkan di 2.2.10: penelitian ini tidak melakukan evaluasi kualitas produk secara menyeluruh menurut standar tersebut dan tidak menyatakan dirinya memenuhi standar tersebut; standar dirujuk terbatas sebagai sumber definisi baku bagi ketiga atribut yang diuji.
- **2.2.10** berganti judul jadi "Atribut Kualitas Perangkat Lunak yang Diuji". Alinea pembuka ditulis ulang. **Alinea daftar perubahan Foreword edisi 2023 DIHAPUS** (penambahan safety, usability jadi interaction capability, portability jadi flexibility, dan seterusnya) - alinea itulah yang paling menyerupai klaim cakupan penuh.
- **Daftar sembilan karakteristik dihapus** dari alinea pembuka 2.2.10.
- **3.11.1** berganti judul jadi "Dasar Pemilihan Atribut Kualitas yang Diuji". Alinea yang berdalih bahwa ISO tidak mensyaratkan seluruh karakteristik dievaluasi **dihapus** - berdalih dengan isi standar justru memperpanjang perdebatan yang tidak perlu. Penggantinya menyatakan bahwa pemilihan adalah penetapan batas penilaian yang dilakukan sebelum rancangan pengujian disusun dan dinyatakan terbuka. **Tiga saringan S1/S2/S3 tetap utuh**, karena itulah substansi yang diminta pembimbing.
- **Batasan masalah nomor 3** tidak lagi memakai taksonomi ISO (product quality lawan quality in use, interaction capability). Sekarang menyatakan penilaian terbatas pada tiga aspek dan bukan penilaian menyeluruh.
- **Tabel 3.1** tetap sembilan baris, hanya judul dan kepala kolomnya diganti dari "karakteristik kualitas produk" jadi "atribut kualitas perangkat lunak". **KEPUTUSAN YANG MASIH BISA DIPERSOALKAN**: pembaca yang mengenal ISO tetap akan mengenali kesembilan barisnya. Barisnya dipertahankan karena memperlihatkan bahwa lingkup ditetapkan dengan sengaja, bukan dikurangi diam-diam - dan itu yang diminta pembimbing. Kalau penguji tetap keberatan, baris yang tidak diuji tinggal dipindah jadi prosa.
- Sitasi ISO yang **tetap ada** dan alasannya: definisi kesesuaian fungsional beserta tiga subkarakteristiknya (2023, pp.1-2), subkarakteristik keandalan dan keterpeliharaan (p.iv dan lewat Gobov dan Zuieva 2025), pernyataan bahwa standar tidak menetapkan ambang (p.vi), penjelasan penelitian Ayu dkk. (2024) yang memang memakai ISO, dan entri daftar referensi. Semuanya definisional atau deskriptif, tidak satu pun berupa klaim pemenuhan standar.
- Bab 1.1, 1.6, dan 3.4 tidak lagi menyebut "kualitas produk perangkat lunak menurut ISO/IEC 25010".

Naskah v10 sudah dibuka dengan python-docx tanpa galat dan sudah dipindai pemeriksa bahasa; temuan yang tersisa seluruhnya sudah ada sejak v9 (konsistensi huruf besar pada judul tabel, tab Daftar Isi terbaca sebagai spasi ganda, kata "analisa" di dalam judul artikel yang disitasi sehingga harus apa adanya).

### Sumber untuk dasar pemilihan metode - hasil penelusuran 22 September 2026

**Sudah dibaca langsung dan siap disitasi:**

1. **Clarke, P. dan O'Connor, R.V., 2012.** The situational factors that affect the software development process: towards a comprehensive reference framework. *Information and Software Technology*, 54(5), pp.433-447. DOI 10.1016/j.infsof.2011.12.003. PDF terbuka: https://doras.dcu.ie/16823/1/ClarkeAndOConnor-Vol54No5-pp433-447.pdf
   - Kerangka acuan **8 klasifikasi, 44 faktor, 170 subfaktor**, disusun dengan teknik pengodean Grounded Theory dari 22 sumber, lalu ditelaah dua praktisi berpengalaman lebih dari 15 tahun.
   - Delapan klasifikasi (terbaca dari Fig. 2, hlm. 441): **Personnel** (Skill, Cohesion, Experience, Culture, Team Size, Turnover, Productivity, Disharmony, Commitment), **Requirements** (Changeability, Standard, Rigidity, Feasibility, Emergent), **Application** (Performance, Predictability, Application Size, Type, Complexity, Connectivity, Component Reuse, **Development Phase**, Deployment Profile, Quality), **Technology** (Knowledge, Emergent), **Organisation** (Mgmt. Commitment, Maturity, Stability, Structure, Facilities, Organisation Size), **Operation** (End-users, Prerequisites), **Management** (Accomplishment, Expertise, Continuity, Quality), **Business** (Ext. Dependencies, Business Drivers, Time to Market, Customer Satisfaction, Payment Terms, Opportunities, Potential Loss, Degree of Risk).
   - **Inilah yang mengubah pemilihan metode dari selera menjadi penerapan kerangka terbitan.** Faktor yang langsung mengena pada kasus ini: Requirements-Changeability dan Requirements-Emergent (kebutuhan berubah dan muncul selama pengembangan), Personnel-Team Size (dua orang), **Application-Development Phase** (aplikasinya sudah jadi dan beroperasi - fase pengembangan memang terdaftar sebagai faktor situasional yang menentukan proses), Operation-End-users.
   - Kalau perlu kalimat pendukung: makalah ini memberi contoh bahwa syarat pembayaran yang terikat ketat pada kontrak membuat proses agile kurang cocok, sedangkan kebutuhan yang tidak pasti membuat waterfall ketat kurang cocok (hlm. 439-440 pada berkas PDF-nya) - bukti bahwa pemilihan proses memang ditentukan faktor situasional.

2. **Hindle, A., 2010.** *Evidence-based software process recovery*. Disertasi doktor, University of Waterloo. Handle: http://hdl.handle.net/10012/5608
   - Memulihkan proses pengembangan lewat pemeriksaan artefak setelah kejadian (post-hoc), bukan pengamatan langsung, dengan sumber berupa sistem kendali versi, pelacak galat, dan arsip surel. Sinyal proses yang diperoleh **dipetakan ke kerangka proses baku (Unified Process)**, lalu disajikan sebagai Recovered Unified Process Views.
   - **Persis sejajar dengan yang dikerjakan penelitian ini**, yaitu memetakan riwayat commit ke tahapan Prototyping. Disertasi doktor, jadi sumbernya sah. Hindle berada di lingkungan penelitian yang sama dengan Hassan (2008) yang sudah disitasi naskah.
   - Berkas PDF-nya belum diunduh ke `Referensi/`.

3. **Pressman, R.S., 2010.** Halaman sudah terverifikasi: Waterfall 39-40, Incremental 41-42, Prototyping 43-44, Spiral 45-46, Concurrent 47, XP sekitar 72-78, Scrum sekitar 80-84.

**Belum bisa disitasi, masih perlu dicari:**

4. **Sumber RAD.** Pressman edisi 7 tidak memuat RAD sama sekali. Kandidat, berurut dari yang paling layak:
   - **Beynon-Davies, P., Carne, C., Mackay, H. dan Tudhope, D., 1999.** Rapid application development (RAD): an empirical review. *European Journal of Information Systems*, 8(3), pp.211-223. DOI 10.1057/palgrave.ejis.3000325. **Tidak terbuka**; perlu akses perpustakaan universitas. Tujuh studi kasus proyek RAD, dinilai terhadap prinsip RAD sebagaimana dirumuskan DSDM.
   - **Kendall, K.E. dan Kendall, J.E.**, *Systems analysis and design* - memuat empat fase RAD versi Martin (requirements planning, user design, construction, cutover). Buku wajib banyak prodi Sistem Informasi, kemungkinan ada di perpustakaan.
   - **Martin, J., 1991.** *Rapid application development*. Sumber aslinya.
   - Cadangan lemah (praterbitan, tanpa telaah sejawat, pakai hanya kalau terpaksa): Shaydulin, R. dan Sybrandt, J., 2017. To agile, or not to agile: a comparison of software development methodologies. arXiv:1704.07469. Bagian 4.5 menyebut RAD berasal dari Martin, berfase empat, mengutamakan prototipe di atas keluaran setengah jadi, dan **bergantung pada peran pengguna yang dibakukan** (visionary, ambassador, advisor) sehingga "RAD results seem to be limited by the quality and commitment of the users a software team has access to".

**Argumen pematah RAD yang paling kuat untuk kasus ini** (bertumpu pada bukti, bukan pada pendapat): perangkat RAD yang menjadi cirinya - tim paralel dengan kotak waktu ketat, lokakarya perancangan bersama, dan peran pengguna yang dibakukan - **tidak pernah ada pada riwayat pengembangan PodoRukun Track**. Pengembangan dikerjakan dua orang secara berurutan, dan akun panel admin dipakai bersama tanpa pencatatan identitas sehingga peran pengguna yang dibakukan bahkan tidak mungkin dibentuk. Merekonstruksi RAD berarti mengarang proses yang tidak pernah dijalankan. Alasan ini sebangun dengan alasan menolak Spiral (tidak ada dokumen analisis risiko maupun anchor point milestone) dan menolak Agile/Scrum (tidak ada artefak maupun ritualnya).

### Belum dikerjakan untuk revisi mayor 2

Subbab perbandingan model proses, gambar 2.1 yang digambar ulang dengan cabang keluar iterasi, dan aturan penutupan iterasi pada 3.6.1 **belum ditulis** - menunggu sumber RAD didapat, dan menunggu keputusan user mengenai kedalaman subbabnya.

## Dikerjakan 25 September 2026 - analisis pemilihan metode dan dua sumber baru

### Dua PDF sudah masuk `Referensi/Daftar Pustaka/Proposal/`

- `Clarke & O'Connor (2012) - Situational Factors Affecting the Software Development Process (IST).pdf` - 24 halaman.
- `Hindle (2010) - Evidence-based Software Process Recovery (PhD thesis UWaterloo).pdf` - 207 halaman, diunduh dari UWSpace (handle 10012/5608).

Keduanya sudah dibaca langsung, jadi boleh disitasi.

### Berkas baru: `Proposal/Analisis Pemilihan Metode Pengembangan.md`

Dokumen kerja lengkap untuk menjawab revisi mayor 2. Isinya sembilan bagian: keberatan penguji, pembongkaran kelemahan argumen v9, kerangka penilaian tiga lapis, karakterisasi situasi berbukti, penilaian enam model kandidat, bagian khusus RAD, jawaban atas keberatan titik henti iterasi, rumusan alinea siap pindah ke naskah, dan daftar yang masih kurang. Bagian 8 memuat kalimat jadi untuk 2.2.5 dan 3.2.1.

### Kerangka argumen yang dipakai

Kelemahan v9 bukan pada pilihan Prototyping-nya, melainkan pada bentuk argumennya. Pola "metode X cocok untuk kondisi Y" meloloskan lima kandidat sekaligus, tidak menyatakan kriteria lebih dahulu, dan mengandaikan metode dipilih sebelum pengembangan - padahal modulnya sudah selesai dibangun.

Gantinya, penilaian **tiga lapis**: (1) prasyarat penerapan model menurut sumbernya; (2) faktor situasional menurut kerangka Clarke dan O'Connor (2012); (3) **ketersediaan bukti pelaksanaan pada artefak**, dilandasi Hindle (2010). Lapis ketiga yang menentukan, dan hanya ada karena penelitiannya rekonstruktif. Tanpa lapis ketiga, Prototyping dan Scrum sama-sama lolos dan pemilihan kembali jadi selera.

Clarke dan O'Connor (2012) memberi 8 klasifikasi dan 44 faktor. Faktor **Application-Development Phase** mengesahkan posisi rekonstruktif: fase pengembangan aplikasi memang terdaftar sebagai faktor situasional penentu proses.

Hindle (2010) memberi landasan metodologis untuk memulihkan proses dari artefak setelah kejadian, lalu memetakannya ke model proses baku (pada Hindle: Unified Process; pada penelitian ini: Prototyping). Hindle sebangun dengan Hassan (2008) yang sudah disitasi naskah.

### Bukti dari repositori sistem (diambil 25 September 2026 dari `D:\Podorukuntrack`)

- Backend `proptrack-api`: **213 commit**, 17 Mei sampai 9 Agustus 2026. Menyentuh modul progres/lini masa/dokumentasi: **38 commit**.
- Frontend `proptrack-frontend`: **218 commit**, 10 Mei sampai 9 Agustus 2026. Menyentuh halaman progres/lini masa/dokumentasi: **59 commit**.
- **Penulis commit pada modul yang diteliti**: backend faidz 37 dan nabil142 1; frontend faidz 54 dan fikrihidayah 5. **Modul ini dikerjakan satu orang.** Inilah pematah RAD yang paling keras, dan bentuknya hitungan, bukan pendapat.
- **Tidak ada** sprint backlog, dokumen analisis risiko, catatan anchor point milestone, catatan retrospektif, dokumen kebutuhan awal yang lengkap, maupun catatan lokakarya perancangan bersama. Penelusuran berkas tidak menemukan satu pun. Ini yang menggugurkan Spiral, Scrum, XP, dan Waterfall pada lapis ketiga.
- **Bukti kebutuhan berubah selama pengembangan**: `rubah progress service` dan `rubah progress serviceee` (20 Mei), `rubah desain` (19 Mei), `fix: revert unit status to belum_mulai when progress is zero` (17 Juli), `fix: validasi edit auto-inject ... + migrasi catatan lama sudah dijalankan (65 records)` (31 Juli).

### Aturan penutupan iterasi (usulan, sudah diuji jalan)

Commit modul progres diurutkan menurut waktu; jeda **lebih dari tujuh hari** antara dua hari aktif memisahkan dua iterasi; iterasi ditutup pada commit terakhir sebelum jeda; iterasi terakhir ditutup pada batas lingkup, yaitu 9 Agustus 2026.

Hasil penerapan pada berkas backend saja: **lima klaster** - 17-22 Mei (12 commit), 8 Juni (1), 19-26 Juni (4), 13-21 Juli (17), 2-9 Agustus (4). Jeda pemisahnya 17, 11, 17, dan 12 hari. **Pengelompokannya tidak sensitif terhadap ambang** - ambang 5 maupun 10 hari memberi kelima klaster yang sama, dan sifat ini perlu dilaporkan karena menjawab tuduhan ambang dipilih supaya hasilnya rapi.

**PERINGATAN**: kelima iterasi itu dihitung dari backend saja dan merupakan pembuktian bahwa aturannya berjalan, **bukan hasil penelitian**. Rekonstruksi sebenarnya harus menggabungkan backend dan frontend. Jangan dimasukkan ke naskah proposal sebagai temuan.

### Sisa pekerjaan

1. **Sumber RAD masih belum ada** dan ini pemblokir tunggal. Alinea RAD pada bagian 8.2 dokumen analisis masih bertanda `[SUMBER RAD]`. Urutan kelayakan: Kendall dan Kendall *Systems analysis and design* (empat fase RAD versi Martin, buku wajib banyak prodi Sistem Informasi, besar kemungkinan ada di perpustakaan); Beynon-Davies dkk. (1999) *EJIS* 8(3) hlm. 211-223 (tidak terbuka, perlu akses perpustakaan); Martin (1991).
2. Subbab baru 2.2.4 Model Proses Perangkat Lunak dan 3.2.1 Dasar Pemilihan Model Proses belum ditulis ke naskah. Penyisipan 2.2.4 menggeser penomoran 2.2.4 sampai 2.2.13 yang sekarang, dan seluruh rujukan silang harus ikut diperiksa.
3. Gambar 2.1 masih lingkaran tertutup, harus digambar ulang dengan cabang keluar beserta syaratnya. Gambar 3.1 belum diperiksa terhadap syarat keluar yang sama.
4. Aturan penutupan iterasi belum dimasukkan ke 3.6.1.

**Risiko yang tersisa**: seluruh bangunan argumen bertumpu pada posisi rekonstruktif yang dinyatakan terbuka dan konsisten. Kalau ada satu tempat di naskah yang masih berbunyi seolah-olah metode dipilih untuk memandu pengembangan, lapis ketiga runtuh dan pemilihan kembali jadi selera. Periksa seluruh kalimat tentang pemilihan metode sebelum naskah diserahkan.

## Keputusan gambar 25 September 2026 - Gambar 2.1 diambil dari sumber

User meminta gambar tidak dibuat sendiri, melainkan diambil dari sumber referensi yang sah.

### Temuan penelusuran

**Tidak ada satu pun diagram siklus Prototyping terbitan yang memuat cabang keluar.**

| Sumber | Bentuk | Cabang keluar |
|---|---|---|
| Pressman (2010) Figure 2.6, hlm. 43 | siklus tertutup lima tahap | tidak ada |
| Aprilisa dan Aulia (2024) Gambar 1, hlm. 335 | gambar ulang berbahasa Indonesia dari yang sama, mutu pindaian buruk | tidak ada |
| Pressman dan Maxim (2020), lewat proposal Nabil | siklus tertutup | tidak ada |

Sumber lain yang diperiksa dan tidak memuat gambar Prototyping: Herdiansah dkk. (2025), skripsi Faris Ihsan Alifian, PPT Anna Sakila. Berkas `Referensi/Skripsi Kating/Proposal Skripsi.pdf` berukuran 0 byte alias kosong.

Keseragaman ini bukan kebetulan: gelung tertutup memang inti modelnya, dan aturan berhentinya memang berada pada prosa Pressman (2010, hlm. 43-44). **Menggambar sendiri cabang keluar lalu memberinya keterangan "Sumber: Pressman" justru cacat yang lebih berat** daripada keberatan yang hendak dijawab, karena menyajikan model yang berbeda dari model pada sumbernya.

### Yang dikerjakan

`Proposal/Gambar/Gambar 2.1 - Siklus paradigma Prototyping (Pressman 2010 hlm 43).png` - diekstraksi sebagai **vektor** dari berkas PDF Pressman pada 600 dpi, berukuran 1784 x 1667 piksel, jadi tajam pada ukuran cetak berapa pun. Bukan tangkapan layar, bukan pindaian.

Cara ekstraksinya, kalau perlu diulang: halaman tercetak 43 = halaman PDF 72 = indeks 71; bidang potong `fitz.Rect(211, 436, 425, 636)`; `page.get_pixmap(dpi=600, clip=...)`.

Label gambarnya masih **berbahasa Inggris** (Communication, Quick plan, Modeling Quick design, Construction of prototype, Deployment Delivery & Feedback) sesuai aslinya. **Belum diputuskan** apakah dibiarkan berbahasa Inggris atau dicarikan gambar berbahasa Indonesia.

Gambar lama buatan matplotlib, `Gambar 2.1 - Siklus paradigma Prototyping.png`, **jangan dipakai lagi**. Masih ada di folder dan sudah ditandai di `INDEKS.md`.

### Penempatan syarat berakhirnya iterasi

Karena gambar teorinya tertutup, syarat berhenti ditempatkan pada tiga tempat:

1. Keterangan di bawah Gambar 2.1, berbunyi `Sumber: Pressman (2010, hlm. 43)` disertai satu kalimat syarat berhenti.
2. Alinea sesudah gambar pada 2.2.5; rumusannya sudah ada di bagian 8.2 `Proposal/Analisis Pemilihan Metode Pengembangan.md`.
3. **Gerbang keputusan pada Gambar 3.1** - dan inilah tempat yang sebenarnya. Gambar 3.1 adalah diagram alir tahapan penelitian, yaitu konstruksi peneliti sendiri yang memang tidak dapat diambil dari sumber mana pun karena menggambarkan prosedur penelitian ini. Menggambar sendiri di sini sah sepenuhnya.

Pemisahan ini menjawab keberatan penguji pada tempat yang tepat: yang beliau persoalkan adalah kapan iterasi **pada penelitian ini** selesai, dan itu pertanyaan metodologi, bukan pertanyaan tentang model Pressman.

### Preseden yang menguatkan

Proposal Nabil Athaya (sudah lolos sempro, pembimbing sama) memakai gambar siklus tertutup dengan keterangan "Sumber: diadaptasi dari Pressman dan Maxim (2020)", lalu menyatakan syarat berhentinya pada alinea sesudahnya: perputaran diulang hingga prototipe memenuhi kebutuhan pengguna, sehingga jumlah iterasi ditentukan oleh tercapainya kesesuaian tersebut dan bukan ditetapkan sejak awal. Ada di halaman 21 naskahnya (halaman 26 pada PDF). Cara itu sudah diterima pembimbing yang sama.

### Belum dikerjakan

- Gambar 2.1 belum disisipkan ke naskah - menunggu keputusan bahasa label.
- Gerbang keputusan pada Gambar 3.1 belum dibuat.

## Penelusuran McLeod dan Schell 25 September 2026

Penguji menegaskan keberatannya tertuju pada **gambar rujukannya**: selama rujukannya memakai gambar siklus Pressman, iterasinya tidak akan pernah berhenti. Jadi menaruh syarat henti di teks saja **tidak cukup**, dan rencana pada bagian 7.2 dokumen analisis sudah direvisi mengikuti ini.

### Temuan yang sudah mantap: lima sumber, semuanya tertutup

| Sumber | Cabang keluar |
|---|---|
| Pressman (2010) Figure 2.6, hlm. 43 | tidak ada |
| Pressman dan Maxim (2020), lewat proposal Nabil | tidak ada |
| Aprilisa dan Aulia (2024) Gambar 1, Jutin 7(1), hlm. 335 | tidak ada |
| Jurnal Sistem Informasi Galuh 3(2) Juli 2025, Gambar 1, hlm. 81 | tidak ada |
| Repositori Universitas Binaniaga, Gambar 3.2, bersumber Pressman (2012, hlm. 51) | tidak ada |

Gelung tertutup memang bentuk baku model ini. Keberatan penguji tepat, dan **tidak dapat diselesaikan dengan mencari gambar Pressman versi lain**.

### Sasaran penggantinya: McLeod dan Schell

- Edisi Inggris: McLeod, R. Jr. dan Schell, G.P., *Management Information Systems*, Pearson/Prentice Hall.
- Terjemahan: *Sistem Informasi Manajemen*, Jakarta: Salemba Empat. Edisi 8, 9, dan 10 beredar. Edisi 10 terbit 2011, 511 halaman, ISBN 978-979-691-453-1.
- **Prototipe evolusioner, empat langkah**: mengidentifikasi kebutuhan pengguna; membuat satu prototipe; menentukan apakah prototipe dapat diterima (bila belum, kembali ke langkah kedua); menggunakan prototipe. Gambarnya bernomor **Figur 7.5**, definisinya di sekitar **halaman 201** pada terjemahan 2008.
- **Prototipe persyaratan, tujuh langkah**, berakhir pada "menggunakan sistem operasional".
- Kedua gambar memuat belah ketupat keputusan dengan jalur ya dan tidak serta kotak akhir. Persis bentuk yang diminta penguji.

**BELUM DIBACA LANGSUNG.** Keterangan di atas seluruhnya dari sumber sekunder (skripsi dan artikel yang menyitasi buku itu, isinya konsisten satu sama lain). Sesuai aturan yang dipegang sejak awal, **jangan disitasi sebelum bukunya dibaca sendiri**.

**Ketersediaan**: Perpustakaan Universitas Muhammadiyah Malang memegang edisi 8 (nomor panggil 658.403.88 McL s) dan edisi 9. Penelusuran OneSearch dengan saringan Perpustakaan Universitas Brawijaya tidak memberi hasil, tetapi bisa jadi artefak kueri. OPAC UB ada di `digilib.ub.ac.id/opac` dan **tidak bisa dibaca lewat curl** karena berupa aplikasi JavaScript, jadi harus dibuka manual di peramban.

### Mengapa perpindahan ini masuk akal, bukan sekadar menuruti penguji

1. McLeod dan Schell buku Sistem Informasi; Pressman buku rekayasa perangkat lunak. Penelitian ini di Prodi Sistem Informasi, bidang PSI.
2. Titik henti jadi bagian gambar, bukan tambahan peneliti.
3. **Langkah terakhir McLeod, "menggunakan prototipe" atau "menggunakan sistem operasional", sudah benar-benar terjadi pada objek penelitian** - sistem dipakai tiga perusahaan, commit terakhir 9 Agustus 2026. Titik hentinya kenyataan yang dapat ditunjuk, bukan andaian. Pada lima tahap Pressman langkah ini tidak punya padanan, dan justru itu yang dipersoalkan penguji.

### Pemetaan antarmodel (biaya perubahannya menulis ulang, bukan meneliti ulang)

| Pressman (sekarang) | McLeod dan Schell (usulan) |
|---|---|
| Communication | Mengidentifikasi kebutuhan pengguna |
| Quick plan + Modeling quick design + Construction of prototype | Membuat satu prototipe |
| Deployment, delivery and feedback | Menentukan apakah prototipe dapat diterima |
| *(tidak ada padanannya)* | Menggunakan prototipe / sistem operasional |

Yang harus ditulis ulang: 2.2.4, Gambar 2.1, 3.7-3.10, dan rencana Bab 4-7. **Tidak berubah**: judul, rumusan masalah, tujuan, lingkup, seluruh rancangan pengujian, matriks penelusuran, pengendalian rangkap peran, jadwal.

### Berkas baru

`Proposal/Bahan Bimbingan - Usulan Ganti Rujukan Gambar Metode.md` - bahan satu berkas untuk dibawa ke bimbingan. Memuat catatan penguji, tabel lima sumber, usulan McLeod beserta alasannya, tabel biaya perubahan, pernyataan terbuka bahwa gambarnya belum dilihat langsung, dan empat hal yang dimohonkan dari pembimbing termasuk dua alternatif bila usulan ditolak.

### Langkah berikutnya

1. Dapatkan bukunya (UMM, atau cek OPAC UB manual), baca Figur 7.5, potret atau pindai gambarnya.
2. Bawa bahan bimbingan ke pembimbing, minta persetujuan.
3. Baru setelah disetujui, kerjakan penggantian di naskah.

Gambar 2.1 versi Pressman 600 dpi tetap disimpan di `Proposal/Gambar/` sebagai cadangan kalau usulan ditolak.

## Naskah v11 - 25 September 2026 (unggahan revisi)

Tenggat unggah revisi malam itu juga, perpustakaan baru bisa didatangi pekan depan. Keputusan: **McLeod TIDAK dipakai dulu** - menyitasi yang belum dibaca lebih berbahaya daripada menunda. Semua revisi yang sumbernya sudah di tangan dikerjakan, sisanya dinyatakan terbuka sebagai dalam proses.

### Sumber RAD AKHIRNYA DAPAT dan sudah dibaca

`Referensi/Daftar Pustaka/Proposal/Beynon-Davies dkk (1999) - Rapid Application Development RAD An Empirical Review (EJIS).pdf` - 14 halaman, salinan penulis lewat ResearchGate, diunduh dari damiantgordon.com/Methodologies/Papers/. Peer-reviewed, European Journal of Information Systems 8(3), hlm. 211-223.

Isi yang dipakai, seluruhnya dari **hlm. 212** bagian Components:
- **JAD**: "RAD seems to be characterised by small development teams of typically four to eight persons. Such teams are made up of both developers and users who are empowered to make design decisions." Lokakarya JAD dengan facilitator dan scribe, kebutuhan didokumentasikan dalam 3-5 hari.
- **Rapidity**: proyek lazimnya 2-6 bulan, tidak lebih dari enam man-year.
- **Time boxing**: "If projects start to slip, the emphasis in RAD projects is on reducing the requirements to fit the timebox, not in increasing the deadline."
- **Clean rooms**, dan proyek yang highly interactive serta low complexity.
- Sembilan prinsip DSDM ada di hlm. 213-214.

Ini yang membuka jalan penolakan RAD berbasis bukti tanpa mengarang.

### Yang masuk v11

Turunan v10. **Tanpa penomoran ulang Bab 2** (pilihan sadar untuk menekan risiko).

1. **Subbab baru 3.2.1 Dasar Pemilihan Model Proses** disisipkan setelah 3.2, memuat empat alinea (kriteria kesesuaian bukti + Hindle 2010; penilaian tiga lapis + Clarke dan O'Connor 2012; ciri situasional kasus ini; pengantar tabel) dan satu alinea penutup khusus RAD.
2. **Tabel 3.1 baru** "Perbandingan model proses perangkat lunak dan dasar pemilihannya" - enam baris (Waterfall, Incremental, RAD, Spiral, XP dan Scrum, Prototyping), empat kolom (model, prasyarat, keadaan PodoRukun Track, putusan).
3. **Seluruh tabel Bab 3 dinomori ulang** 3.1-3.10 menjadi 3.2-3.11, termasuk rujukan silang di dalam teks dan Daftar Tabel. 45 penggantian.
4. **2.2.4** ditambah alinea syarat berakhirnya iterasi (Pressman 2010 hlm. 43-44 dan hlm. 44), plus nuansa model mandiri lawan teknik di dalam model lain (hlm. 43).
5. **3.6.1** ditambah **aturan penutupan iterasi** yang operasional: jeda lebih dari tujuh hari memisahkan iterasi, iterasi terakhir ditutup pada batas lingkup Agustus 2026, kepekaan terhadap ambang dilaporkan, tahap tanpa jejak dinyatakan tidak ditemukan.
6. **Tiga referensi ditambahkan** pada urutan abjad yang benar: Beynon-Davies dkk. (1999), Clarke dan O'Connor (2012), Hindle (2010).

Sudah dibuka dengan python-docx tanpa galat. Pemeriksa bahasa: profilnya sama dengan v10 ditambah delapan kalimat panjang dari alinea baru; tidak ada temuan yang menghalangi.

**WAJIB sebelum ekspor PDF**: buka di Word, Ctrl+A lalu F9. Daftar Isi belum memuat 3.2.1. Nomor halaman pada Daftar Tabel juga masih perkiraan (Tabel 3.1 diisi 20) dan perlu diperiksa setelah tata letak final.

### Berkas baru

`Proposal/Lembar Revisi Seminar Proposal.md` - tabel catatan penguji, tindakan, letak di naskah, beserta bagian B yang menyatakan terbuka bahwa perpindahan gambar ke McLeod masih dalam proses dan menunggu pembimbing.

### Yang masih menggantung

- Gambar 2.1 masih siklus tertutup Pressman. Berkas 600 dpi dari sumber sudah siap di `Proposal/Gambar/` tetapi **belum disisipkan ke naskah**.
- Usulan pindah ke McLeod dan Schell menunggu bukunya dibaca langsung dan menunggu persetujuan pembimbing. Katalog perpustakaan sudah mengonfirmasi bukunya ada: Ed. 10, New Jersey: Pearson, 2007, xxix + 447 hlm., ISBN 0132050293.
- Bahan bimbingannya sudah siap di `Proposal/Bahan Bimbingan - Usulan Ganti Rujukan Gambar Metode.md`.

## JEBAKAN TEKNIS - jangan sunting .docx dengan ElementTree tanpa mendaftarkan namespace

Ditemukan 25 September 2026 setelah Word menolak membuka v11 dengan pesan "The file appears to be corrupted". **v10 juga terkena.** Keduanya sudah diperbaiki.

**Sebabnya.** `xml.etree.ElementTree` menulis ulang seluruh awalan namespace jadi `ns0`, `ns1`, `ns2`, ... Padahal atribut `mc:Ignorable="w14 w15 w16se ..."` pada tag akar `<w:document>` menyebut awalan `w14`, `w15`, dan seterusnya. Setelah ditulis ulang, awalan itu tidak pernah dideklarasikan, sehingga berkasnya tidak sah. python-docx tetap bisa membukanya, jadi **uji dengan python-docx saja TIDAK cukup** - itu yang membuat kerusakan ini lolos sampai ke tangan user.

**Cara memeriksa cepat:**

```
python -c "import zipfile;raw=zipfile.ZipFile(r'<berkas>.docx').read('word/document.xml').decode();print(raw[:300])"
```

Kalau tag akarnya berbunyi `xmlns:ns1=`, `xmlns:ns2=`, berkas itu rusak. Yang benar berbunyi `xmlns:wpc=`, `xmlns:cx=`, `xmlns:mc=`, `xmlns:w14=`.

**Cara benar menyunting:** sebelum `ET.fromstring`, daftarkan seluruh awalan dari tag akar asli.

```python
head = raw[:re.search(r"<w:document[^>]*>", raw, re.S).end()]
for pre, uri in re.findall(r'xmlns:([A-Za-z0-9_.-]+)\s*=\s*"([^"]+)"', head):
    ET.register_namespace(pre, uri)
```

Lalu saat menulis, pasang kembali tag akar aslinya apa adanya, dan tambahkan `assert "ns0:" not in hasil`.

**Cara memperbaiki yang telanjur rusak:** ambil tag akar dari berkas Word yang masih asli (v9), petakan URI ke awalan yang benar, ganti awalan di seluruh badan dokumen, lalu pasang tag akar itu. **Awas**: namespace yang ada di berkas rusak tetapi tidak ada di tag akar asli (pada kasus ini `drawingml/2006/main` dan `drawingml/2006/picture`) harus dipertahankan, kalau tidak muncul galat "Namespace prefix ns5 ... is not defined". Skripnya ada di scratchpad sesi ini sebagai `repair_ns.py`.

**Uji wajib sebelum menyerahkan .docx hasil suntingan**: buka dengan Word lewat COM, bukan cuma python-docx.

```python
import win32com.client as win32
w = win32.DispatchEx("Word.Application"); w.Visible = False
d = w.Documents.Open(path, ReadOnly=True); d.Repaginate()
print(d.ComputeStatistics(2))  # jumlah halaman
d.Close(False); w.Quit()
```

pywin32 dan Microsoft Word tersedia di mesin ini (`C:\Program Files\Microsoft Office
oot\Office16\WINWORD.EXE`).

## Daftar Isi naskah ini BUKAN bidang (field)

Catatan lama di berkas ini menyebut "field Daftar Isi dipasang, tekan Ctrl+A lalu F9". **Itu sudah tidak berlaku sejak v9.** Pemeriksaan v11 menemukan nol `instrText`, nol `fldChar`, nol `fldSimple`. Daftar Isi, Daftar Tabel, Daftar Gambar, dan Daftar Lampiran seluruhnya berupa **paragraf teks statis** bergaya TOC1/TOC2/TOC3 dengan susunan run: teks, tab, nomor halaman.

Akibatnya:
- **F9 tidak melakukan apa pun.** Jangan menyuruh user menekannya.
- Setiap subbab baru harus **disisipkan manual** ke Daftar Isi.
- Setiap penambahan isi membuat seluruh nomor halaman basi dan harus dihitung ulang.

**Cara menghitung ulang nomor halaman** (dipakai 25 September 2026, hasilnya akurat karena Word sendiri yang memaginasi): buka salinan lewat Word COM, `Repaginate()`, lalu untuk tiap paragraf berjudul atau berketerangan ambil `p.Range.Information(1)` yaitu wdActiveEndAdjustedPageNumber, dan `Information(2)` untuk nomor seksi. Seksi yang `Footers(1).PageNumbers.NumberStyle` bernilai 1 atau 2 memakai angka Romawi, jadi hasilnya dikonversi. Skripnya ada di scratchpad sesi ini sebagai `pagenums.py` dan `fix_pages.py`.

Saat mencocokkan entri daftar dengan judul, **jangan** menggabungkan seluruh `w:t` dalam paragraf - run terakhir adalah nomor halamannya, sehingga menghasilkan "DAFTAR TABELiv". Gabungkan seluruh run kecuali yang terakhir.

## Google Books McLeod dan Schell - diperiksa 5 Oktober 2026

Tautan dari user: `https://books.google.co.id/books?id=2aXEg7DtCS0C`. Terkonfirmasi **Sistem Informasi Manajemen (ed.10), Penerbit Salemba, ISBN 9796914530 / 978-979-691-453-1** - persis edisi terjemahan yang dicari. Tampilannya pratinjau terbatas.

- Pencarian di dalam buku menaruh "prototipe evolusioner" dan "Figur 7.5" di **hlm. 200-202**, "dapat diterima" di **hlm. 201-203**, "sistem operasional" di **hlm. 203-205**. Konsisten dengan sumber sekunder (definisi di hlm. 201).
- **Halaman 200-202 TIDAK termasuk pratinjau** ("halaman yang tidak dapat ditampilkan"). Gambarnya belum terlihat, jadi **masih belum boleh disitasi**.
- Setelah beberapa permintaan, Google memasang reCAPTCHA. Tidak diterobos.
- Halaman pratinjau Google Books bisa berbeda antarpengguna dan antarsesi; layak dicoba dari peramban user sendiri.

## McLeod dan Schell SUDAH DIBACA LANGSUNG - 5 Oktober 2026

User memotret eksemplar Perpustakaan Pusat UB (nomor induk 011205178). Foto hlm. 200-209 plus sampul, halaman judul, dan halaman hak cipta ada di `Referensi/Daftar Pustaka/Proposal/McLeod & Schell (2008) - Sistem Informasi Manajemen ed10 - foto/`, sudah dinamai per halaman. **Larangan sitasi sebelum dibaca kini gugur.** Yang tersisa hanya persetujuan pembimbing.

**Bibliografi (halaman hak cipta):** McLeod, R. Jr. dan Schell, G.P., *Sistem Informasi Manajemen*, Edisi 10, penerjemah Ali Akbar Yulianto dan Afia R. Fitriati, Jakarta: Salemba Empat, ISBN 978-979-691-453-1. Hak cipta terjemahan 2008, edisi asli 2007 Pearson. KDT eksemplar ini menulis "Jakarta: Salemba Empat, 2012", 572 hlm. **Tahun yang dipakai: 2008** (tahun hak cipta terjemahan; diputuskan user 5 Oktober 2026). Bentuk daftar referensi: `McLeod, R. Jr. dan Schell, G.P., 2008. Sistem informasi manajemen. Edisi 10. Diterjemahkan oleh A.A. Yulianto dan A.R. Fitriati. Jakarta: Salemba Empat.` Catatan lama "2011, 511 halaman" tidak cocok dengan eksemplar ini.

**Isi yang terverifikasi:**
- hlm. 200: SDLC tradisional lima tahap (perencanaan, analisis, desain, implementasi, penggunaan), disebut juga pendekatan air terjun; Figur 7.4 pola melingkar.
- hlm. 201: definisi prototipe; dua jenis, evolusioner (terus disempurnakan sampai memiliki seluruh fungsionalitas, lalu menjadi sistem produksi) dan persyaratan (untuk mendefinisikan persyaratan fungsional, lalu dibangun ulang).
- hlm. 201-202: **prototipe evolusioner empat langkah, Figur 7.5 hlm. 202**. Langkah 3 "menentukan apakah prototipe dapat diterima": ya ke langkah 4, tidak **mengulang langkah 1, 2, dan 3** (KOREKSI: sumber sekunder menyebut kembali ke langkah 2 saja; panah di gambar memang kembali ke kotak 1). Langkah 4 "menggunakan prototipe", prototipe menjadi sistem produksi.
- hlm. 202: syarat pendekatan evolusioner - hanya mungkin bila alat *prototyping* memungkinkan prototipe memiliki seluruh unsur penting sistem baru. Terpenuhi karena PodoRukun Track dibangun dengan tumpukan produksi.
- hlm. 202-204: prototipe persyaratan tujuh langkah, Figur 7.6 hlm. 204, berakhir "menggunakan sistem operasional"; bila tidak diterima, langkah 4-5 diulang.
- hlm. 203: daya tarik (lima butir) dan potensi kesulitan (empat butir) *prototyping*.
- hlm. 203-206: RAD menurut James Martin; Figur 7.7 hlm. 205 (perencanaan persyaratan, desain pengguna, konstruksi, serah terima); empat unsur penting: manajemen, orang (tim SWAT), metodologi, alat.
- hlm. 206-209: pengembangan berfase, Figur 7.8 hlm. 207 dan Figur 7.9 hlm. 209.
- **hlm. 208: "Jika prototyping paling sesuai digunakan untuk sistem kecil, metodologi RAD paling sesuai untuk sistem besar."** Penguat penolakan RAD dari sumber yang sama dengan gambar metodenya, berpasangan dengan Beynon-Davies dkk. (1999).

`Proposal/Bahan Bimbingan - Usulan Ganti Rujukan Gambar Metode.md` sudah diperbarui: bagian 3 memuat langkah terverifikasi beserta halaman, bagian 5 tidak lagi menyatakan gambar belum dilihat.

## Naskah v12 - 5 Oktober 2026: McLeod dan Schell masuk sebagai jangkar metode

`Proposal/Proposal Skripsi - PodoRukunTrack v12.docx`, turunan v11. User memutuskan **ganti penuh** dan **berkas baru** (v11 tetap utuh sebagai cadangan). **BELUM disetujui pembimbing** - dinyatakan terbuka di bagian B `Lembar Revisi Seminar Proposal.md`.

Perubahan:
1. **1.1** alinea metode: empat langkah prototipe evolusioner (McLeod dan Schell, 2008); kalimat kecocokan situasi tetap bersitasi Pressman (2010).
2. **2.2.4** ditulis ulang: Pressman hlm. 43 tetap sebagai dasar kapan Prototyping tepat; jenis prototipe evolusioner vs persyaratan (hlm. 201); empat langkah bernomor (lima butir Pressman dihapus, daftar bernomor yang sama dipakai ulang); alinea Gambar 2.1 + perbandingan dengan siklus tertutup Pressman + syarat evolusioner hlm. 202; alinea risiko gabungan McLeod hlm. 203 dan Pressman; alinea model mandiri (Pressman hlm. 43) + rujukan ke 3.3 dan 3.6.1.
3. **Gambar 2.1** = gambar ulang Figur 7.5 (matplotlib, 300 dpi), keterangan "Langkah pembuatan prototipe evolusioner", sumber "McLeod dan Schell (2008, hlm. 202)". Lebar 9,5 cm.
4. **3.2** kerangka: "Prototyping dengan jenis prototipe evolusioner (McLeod dan Schell, 2008)".
5. **Tabel 3.1**: Waterfall + McLeod hlm. 200; RAD + McLeod hlm. 203-208, prasyarat ditambah "sistem berukuran besar"; baris Prototyping bersumber McLeod hlm. 201-202 dan Pressman hlm. 43-44, prasyarat ditambah syarat evolusioner, keadaan menyebut langkah akhir sudah terjadi di tiga perusahaan.
6. **Alinea RAD 3.2.1** ditambah McLeod hlm. 208 (prototyping sistem kecil, RAD sistem besar).
7. **3.3** kalimat iterasi + **alinea baru pemetaan**: langkah 1 = 3.8 (masukan 3.7), langkah 2 = 3.9-3.10, langkah 3 = revisi pada riwayat sebagai tanggapan masukan pengguna + belah ketupat Gambar 3.1, langkah 4 = pemakaian operasional tiga perusahaan.
8. **Gambar 3.1** dibuat ulang dengan belah ketupat "Prototipe dapat diterima?" (T ke rekayasa persyaratan, Y ke pengujian).
9. **3.6.1** butir pemetaan iterasi diganti ke empat langkah McLeod + kalimat penutupan iterasi terakhir = langkah 4.
10. **Daftar referensi**: `McLeod, R. Jr. & Schell, G.P., 2008. Sistem informasi manajemen. Edisi 10. Diterjemahkan dari bahasa Inggris oleh A.A. Yulianto & A.R. Fitriati. Jakarta: Salemba Empat.` Panduan Filkom tidak mengatur format buku terjemahan; bentuk ini pilihan sendiri.
11. Daftar Gambar diperbarui; **46 nomor halaman** di Daftar Isi/Tabel/Gambar/Lampiran dihitung ulang lewat Word COM (Repaginate). Naskah kini 62 halaman. Word membukanya tanpa galat.

Pemeriksa bahasa: tambahan temuan hanya kalimat panjang dari alinea baru, profil sama dengan v11.

Skrip pembuat gambar dan penyunting v12 ada di scratchpad sesi 5 Oktober (`figs.py`, `v12.py`, `pages.py`) - tidak disimpan di repo.

### BPMN as-is dan to-be - 5 Oktober 2026

Pembimbing mewajibkan BPMN dibuat sebelum bahan bimbingan berikutnya. Berkas di `Proposal/BPMN/` (lihat `README.md` di sana): `.bpmn` (XML BPMN 2.0, sunting di demo.bpmn.io atau Camunda Modeler), `.png` dan `.svg` hasil render bpmn-js. Keputusan user: tool bpmn.io/Camunda; pada to-be **Tim Teknis mengisi progres langsung** di panel admin; **Marketing tidak terlibat lagi**; pada as-is Tim Teknis memeriksa lapangan sendiri (tanpa pool subkontraktor). Anotasi M1-M5 ditempel di kedua model. Belum dicocokkan dengan kode (repo `D:\Podorukuntrack` tidak ada di mesin ini) - lima butir konfirmasi ada di README. Belum disisipkan ke naskah.

### Jawaban "kenapa tidak cukup BPI saja?" - 5 Oktober 2026 (masuk v12, disunting di tempat)

Prinsip: uji terbuka per masalah, akui yang selesai tanpa aplikasi. Dugaan awal: **M4 tuntas, M2 tuntas (bergantung kepatuhan), M1/M3/M5 sebagian.** Yang tersisa dan menuntut perangkat lunak: (a) lembar kerja memuat identitas + kontak seluruh pelanggan, jadi tidak bisa dibagikan ke pelanggan - akses per pemilik butuh autentikasi; (b) penyampaian per kejadian ke penerima berbeda tiap unit + catatan keberhasilan; (c) otomasi lembar kerja via skrip = membangun perangkat lunak juga. **Jangan pakai argumen volume** - audit hanya 100 pengiriman notifikasi.

Yang dikerjakan:
1. **BPMN ketiga** `Proposal/BPMN/BPMN kondisi usulan tanpa perangkat lunak.bpmn` (+png/svg).
2. **v12**: 2.2.5 menyebut model pembanding; 3.7 ditambah alinea model ketiga, alinea pengantar, **Tabel 3.2 baru "Rancangan uji alternatif tanpa perangkat lunak"** (Kode, Permasalahan, Perbaikan tanpa perangkat lunak, Dugaan awal, Yang tersisa), dan alinea sisa masalah. **Tabel 3.2-3.11 lama dinomori ulang jadi 3.3-3.12** (keterangan, lanjutan, Daftar Tabel, rujukan teks). Nomor halaman dihitung ulang; naskah 64 halaman; seluruh keterangan "(lanjutan)" masih di baris pertama halaman.
3. **Lampiran A.3** (di naskah dan berkas `Proposal/Lampiran/Lampiran A ...docx`) ditambah kolom "Pernah diatasi tanpa sistem? Cara dan hasilnya", kalimat pengantarnya jadi "tiga hal". Tabel A.3 di naskah kini terbelah hlm. 60-61.

### Bahan bimbingan Oktober - 5 Oktober 2026

`Proposal/Bahan Bimbingan - Oktober 2026 (BPMN, McLeod, dan arah penelitian).md`: ringkasan 60 detik + kartu fakta, tabel perubahan sejak sempro, enam permohonan keputusan (K1 tinjauan BPMN, K2 persetujuan McLeod, K3 usulan satu iterasi nyata perbaikan notifikasi, K4 kata "Penerapan" di judul, K5 bukti umpan balik pengguna dari WhatsApp, K6 hal kecil), sepuluh antisipasi pertanyaan, lima kelemahan yang disampaikan sendiri, daftar bawaan, persiapan, posisi jadwal, dan tabel catatan hasil bimbingan (bagian 9, isi setelah bimbingan).

Saat menyusunnya ditemukan dan diperbaiki dua inkonsistensi v12: 2.2.5 masih "Kedua model" (jadi "Ketiga"), dan 3.6.3 belum menyebut kolom baru Lampiran A.3.

Belum dikerjakan: v12 belum diekspor ke PDF; Bahan Bimbingan masih berbentuk usulan dan sebaiknya ditambah catatan bahwa v12 sudah menerapkannya.

## Keputusan final (sudah dikonfirmasi user)

**Judul FINAL (per 2026-09-03)**: "Penerapan Metode Prototype untuk Pengembangan Fitur Admin Pelacakan Progres Konstruksi pada Sistem Informasi PT PodoRukun".
- **15 kata**, sesuai anjuran Panduan Filkom (10-15 kata). PT PodoRukun ada di judul utama, tanpa sub judul dan tanpa frasa "Studi Kasus" — sesuai permintaan user.
- Frasa "Pembangunan Properti" dibuang untuk menjaga jumlah kata. Kalau frasa itu dipertahankan, judul jadi 17 kata dan melampaui anjuran.
- Bentuknya kini sejajar dengan judul Nabil yang juga berbunyi "...pada Sistem Informasi PT PodoRukun..." dan juga tepat 15 kata.
- Kalau dosen menanyakan hilangnya frasa "pembangunan properti" yang beliau ucapkan: domain properti sudah tersirat dari "Pelacakan Progres Konstruksi" dan dari nama perusahaan, dan bentuk ini menyamakan judul dengan rekan satu tim yang sudah lolos sempro.

**Nama sistem diseragamkan jadi "PodoRukun Track" (dua kata)**, mengikuti penulisan Nabil. Seluruh naskah v4 sudah diganti. Nama berkas dan folder tidak ikut diganti supaya riwayat git tidak berantakan.

**Judul lama (v3, 2026-08-30)**: "Penerapan Metode Prototype untuk Pengembangan Fitur Admin Pelacakan Progres Konstruksi pada Sistem Informasi Pembangunan Properti (Studi Kasus: PodoRukunTrack)" — dipersempit ke satu modul setelah audit data. Judul lama (memuat "dan Layanan Pelanggan") sudah tidak dipakai.

**Tipe penelitian**: Implementatif-Pengembangan, bidang PSI (Pengembangan Sistem Informasi), Prodi Sistem Informasi.

**Metode SDLC**: Prototyping (Pressman, 2010, Ch. 2, hlm. 43-45), direkonstruksi dari riwayat commit backend & frontend PodoRukunTrack (Mei-Agustus 2026).

**Lingkup (DIPERSEMPIT 2026-08-30)**: satu modul saja, yaitu pelacakan progres konstruksi pada panel admin. Modul keluhan masa retensi DILEPAS — datanya cuma 24 catatan dan 10 yang tuntas menunjukkan durasi identik (lima bernilai 0 hari, lima bernilai 21,19 hari), pola penyuntingan borongan, tidak layak dianalisis. Syarat B.1.1.1 Kompleksitas Sistem poin 1 tetap terpenuhi karena modul progres punya 3 kebutuhan fungsional utama.

**Metode evaluasi (DIROMBAK TOTAL 2026-08-30 — retrospective pretest-posttest DIBATALKAN)**:
- Rencana lama (retrospective pretest-posttest ala Sibthorp dkk. 2007 + wawancara 6 responden sampling jenuh) **sudah tidak dipakai sama sekali**. Sibthorp dkk. 2007 dikeluarkan dari daftar referensi.
- Alasan pembatalan: (a) seluruh catatan basis data baru terbentuk Juli 2026, data sebelumnya hasil pengisian mundur saat migrasi; (b) sistem hanya simpan status terkini, tabel `audit_logs` cuma mencakup payment/assignment/user — modul progres NOL; (c) berkas kerja lama tidak punya kolom capaian pekerjaan maupun waktu pencatatan, sel ditimpa tanpa penanda perubahan; (d) akun panel admin 1 per perusahaan dipakai bersama tanpa pencatatan identitas, jadi populasi responden tidak bisa dienumerasi; (e) beririsan dengan skripsi Dama Saputra Ganatha (bidang TKMSI) yang meneliti perusahaan sama dengan judul analisis perbandingan efisiensi sebelum-sesudah.
- Dasar normatif melepas evaluasi dampak: analisis perbandingan BUKAN syarat kecukupan tipe Pengembangan. Syarat itu cuma melekat pada Pengembangan Lanjut, B.1.1.4 Penerapan Metode poin 9. Tipe Pengembangan dipilih (bukan Pengembangan Lanjut) karena proses lama bertumpu pada lembar kerja bersama + aplikasi pesan instan, yang bukan sistem informasi berbasis perangkat lunak (B.1.1.4 mensyaratkan sudah pakai SI berbasis perangkat lunak).

**Metode pengujian sekarang — dua sumbu, kerangka ISO/IEC 25010:2023 product quality** (edisi 2023 DIWAJIBKAN dosen pada bimbingan 1 September; model 2023 memuat 9 karakteristik, quality in use pindah ke ISO/IEC 25019:2023):
- Sumbu **verifikasi kualitas produk** (dilaksanakan peneliti/perkakas), 3 dari 8 karakteristik:
  1. Kesesuaian fungsional — black box dengan *equivalence partitioning* + *boundary value analysis* (Pressman 2010, hlm. 497-498). Dipilih karena disyaratkan panduan B.1.1.1 Penerapan Metode poin 6.
  2. Keterpeliharaan — white box *basis path testing* (Pressman 2010, hlm. 485-491) + uji unit terotomatisasi. Dipilih karena satu-satunya teknik white box yang menghasilkan angka terhitung (kompleksitas siklomatik), sekaligus ukuran maintainability ISO.
  3. Keandalan — analisis catatan pengiriman notifikasi. Audit menemukan 45 dari 100 pengiriman gagal, meningkat pada Agustus 2026.
  - Enam karakteristik lain tidak diuji dengan alasan eksplisit. Tabel 3.1 draf v3 masih versi 2011 (8 baris) dan HARUS ditulis ulang jadi 9 baris.
- Sumbu **validasi kebutuhan** (dilaksanakan pengguna): matriks penelusuran (masalah - kebutuhan - rancangan - kasus uji - skenario uji terima, memenuhi B.1.1.1 poin 7 & 8) + uji terima berbasis skenario tanpa skala penilaian dan tanpa indeks kepuasan.
- Landasan pemisahan verifikasi vs validasi: Pressman (2010) hlm. 450-451, mengutip Boehm. Definisi validasi Pressman menyebut *traceable to customer requirements* — itu yang mengesahkan matriks penelusuran sebagai alat validasi.

**Sampel/responden**: TIDAK ADA responden yang diukur. Pengguna dilibatkan pada dua sesi saja — sesi konfirmasi proses bisnis di awal (keluaran: lembar konfirmasi bertanda tangan) dan uji terima berbasis skenario di akhir. Tanpa kuesioner, tanpa populasi/sampel, tanpa uji hipotesis. Analisis kuantitatif deskriptif.

## Hasil bimbingan 1 September 2026

1. **Dasar pemilihan karakteristik ISO perlu diperkuat**. Yang dimaksud dosen adalah domain kualitas ISO yang dipilih (kesesuaian fungsional, keterpeliharaan, keandalan), bukan domain properti. Pemilihan ketiganya harus punya landasan kuat. Dosen juga **mewajibkan pakai ISO/IEC 25010:2023**, bukan 2011.
   - Rencana landasan: (a) landasan prosedural — pemilihan sebagian karakteristik adalah langkah yang diperintahkan proses evaluasi seri SQuaRE (ISO/IEC 25040), bukan penyederhanaan; (b) tiga saringan — S1 ada dasar pemilihan (wajib panduan / masalah nyata terbukti / prasyarat tujuan penelitian), S2 ada bukti terukur, S3 pengukuran tidak bergantung penilaian peneliti; (c) turunkan sampai subkarakteristik beserta indikator dan sumber angkanya.
   - Landasan S1 ketiganya berbeda jenis: functional suitability **diwajibkan** panduan B.1.1.1 poin 6; reliability **dituntut temuan audit** (45 dari 100 notifikasi gagal); maintainability **prasyarat tujuan penelitian** (dokumentasi sebagai dasar pengembangan lanjutan).
2. **Black box & white box DISETUJUI**. Tapi dosen mengkhawatirkan **rangkap peran**: pengembang, penguji, dan peneliti adalah orang yang sama. Kekhawatirannya tertuju pada saat diuji dosen penguji nanti. Beliau minta ada **pihak ketiga** yang menyatakan kasus uji yang disusun sudah benar dan tidak subyektif peneliti — bisa lewat *expert judgment*, **tapi tidak diwajibkan** oleh pembimbing.
   - Catatan analisis: kekhawatiran ini memetakan tepat ke SATU sel di Tabel 3.2 draf v3 — baris kesesuaian fungsional, kolom "Penghasil angka" masih berisi "Peneliti". Dua baris lain sudah berisi "Perkakas" dan "Catatan sistem".
3. Butir lain pada daftar permintaan keputusan (lingkup, judul, sifat rekonstruktif, UML vs DFD, pembagian lingkup dengan Dama, penamaan Bab 4-7) **belum tercatat hasilnya** — perlu dikonfirmasi ulang ke dosen pada bimbingan berikutnya.

## Keputusan 3 September 2026 (dikonfirmasi user, sudah masuk v4)

1. **Surat izin**: izin sudah diberikan LISAN, surat menyusul. Panduan Filkom TIDAK mewajibkan surat izin sebagai lampiran proposal (sudah diperiksa), jadi boleh setelah seminar. Tenggat: sebelum sesi konfirmasi. Bab 3.15 dan 3.6.4 sudah ditulis sesuai urutan sebenarnya (lisan dulu, tertulis menyusul).
2. **Pemodelan**: UML, berorientasi objek. Sitasi memakai Pressman (2010) Appendix 1 hlm. 841-862 — sumber sudah ada di `Referensi/`.
3. **Nama Bab 4-7**: kebebasan penuh dari dosen. Nama yang ada dipertahankan.
4. **Expert judgement TIDAK dipakai.** PR-1 diganti penelaahan instrumen uji oleh dosen pembimbing (dicatat di lembar bimbingan), PR-4 dihapus.
5. **Nama perusahaan disamarkan** jadi Perusahaan A, B, C.
6. **Ambang kegagalan notifikasi dilepas** (tidak bisa diminta ke perusahaan). Dilaporkan deskriptif tanpa vonis. Keandalan tetap punya lulus/gagal lewat uji injeksi kegagalan UK-01..UK-06.
7. **Uji terima berbasis skenario DIHAPUS.** Diverifikasi ke Panduan: B.1.1.1 (Pengembangan, hlm. 132) Penerapan Metode poin 8 berbunyi "Hasil pengujian sistem harus sesuai dengan kebutuhan sistem yang terkait dengan proses bisnis" — TIDAK menyebut uji terima. Yang menyebut "pengujian sistem dan uji terima" adalah B.1.1.4 (Pengembangan Lanjut, hlm. 135), bukan bidang ini. Jadi aman.
   - Gantinya: **kolom pernyataan penanganan pada lembar konfirmasi** (kode KP-...). Untuk tiap masalah M-n, perwakilan perusahaan menyatakan sudah tertangani atau belum, plus kolom catatan cara kerja alternatif. Satu sesi, satu tanda tangan, dua keluaran.
   - 2.2.10 diubah dari "Uji terima berbasis skenario" jadi "Verifikasi, validasi, dan matriks penelusuran" (Pressman hlm. 450-451, mengutip Boehm).

**PERINGATAN**: setelah tujuh keputusan di atas, satu-satunya pihak luar yang menyentuh penelitian ini adalah perusahaan, pada SATU sesi konfirmasi. Sesi itu tidak boleh gagal — kalau lembar konfirmasi tidak jadi ditandatangani, tidak ada apa pun yang tersisa di luar peneliti sendiri dan keberatan dosen soal rangkap peran kembali utuh. Dua penyangga gratis yang harus dimaksimalkan: otomasi black box (PR-2) dan penelaahan instrumen uji oleh pembimbing (PR-1).

## Dikerjakan 3 September 2026 (paket kelengkapan)

- **Sampul**: nama & NIM diisi.
- **Gambar 2.1** (siklus Prototyping) dan **Gambar 3.1** (diagram alir 8 tahap + umpan balik iterasi) dibuat dan disisipkan. Berkas PNG di `Proposal/Gambar/`, skrip pembuatnya matplotlib.
- **Daftar Tabel (11), Daftar Gambar (2), Daftar Lampiran (2)** ditambahkan setelah Daftar Isi. Nomor halaman belum diisi (menunggu tata letak akhir).
- **Lampiran A**: lembar konfirmasi proses bisnis & kebutuhan, lengkap dengan kolom "sudah ditangani sistem saat ini" dan kolom catatan cara kerja alternatif (pengganti uji terima).
- **Lampiran B**: lembar penelaahan instrumen uji untuk PR-1.
- **Tabel 3.9** ditambah kolom **mekanisme penanganan** (7 kolom).
- **Sumber baru yang sudah diverifikasi langsung**:
  - `Watson, A.H. dan McCabe, T.J. (1996)` NIST SP 500-235, bagian 2.5 hlm. 15 — ambang kompleksitas siklomatik 10. **PDF sudah disimpan** di `Referensi/Daftar Pustaka/Proposal/`. Kutipan aslinya: batas 10 usulan McCabe "has significant supporting evidence"; batas sampai 15 hanya untuk proyek dengan keunggulan operasional tertentu.
  - `Object Management Group (2013)` BPMN v2.0.2, nomor dokumen formal/2013-12-09, juga terbit sebagai ISO/IEC 19510.
  - UML: `Pressman (2010)` Appendix 1 hlm. 841-862 (sumber sudah ada di folder).
- **ISO/IEC 25010:2023 diperiksa silang** ke beberapa ringkasan publik: 9 karakteristik, Usability jadi Interaction Capability, Portability lebur ke Flexibility, Safety baru, quality in use pindah ke ISO/IEC 25019:2023. Susunan di Tabel 3.1 TERBUKTI BENAR. Tapi sumbernya bukan ilmiah, jadi catatan draf tetap ada sampai dokumen standar atau jurnal 2024+ didapat.
- Kandidat penelitian terdahulu tambahan dicatat di catatan draf Bab 2.1: Rofiah & Lutfi (2024) di JAMASTIKA, dan artikel monitoring pembangunan di Jutisi. Belum diverifikasi isinya.

**Spesifikasi terkumpul 3 September 2026 (diambil langsung dari mesin)**:
- Perangkat keras: Lenovo LOQ 15APH8 (tipe 82XT), AMD Ryzen 5 7640HS 6 inti/12 utas 4,30 GHz, RAM 16 GB, Windows 11 Home Single Language 64-bit versi 10.0.26200.
- Perkakas: Node.js 25.5.0, npm 11.16.0, PostgreSQL 18.4, Git 2.52.0, Python 3.14.4. Flutter/Dart TIDAK terpasang di mesin ini (versi diambil dari `pubspec.yaml`: Dart SDK ^3.7.2).
- **Repositori sistem ada di `D:\Podorukuntrack`** — `backend` (proptrack-api) dan `frontend` (proptrack-frontend), keduanya repo git dengan commit terakhir 2026-08-09. Aplikasi Flutter di `Podorukun-Track` (remote nabil142/Podorukun-Track). Ada juga folder lama `Backend-Fastify` yang bukan repo git — jangan dipakai.
- Versi terpasang (dari package-lock): Fastify 5.8.5, Drizzle ORM 0.45.2, postgres 3.4.9, Zod 4.4.3, BullMQ 5.79.0, sharp 0.35.1, drizzle-kit 0.31.10, React 19.2.6, Vite 8.0.16, Tailwind 3.4.19, TanStack Query 5.101.0, Axios 1.16.0, **Vitest 3.2.6 (sudah ada di backend & frontend)**, ESLint 10.3.0 (frontend saja).
- **Temuan penting**: BullMQ sudah dipakai untuk pekerjaan latar termasuk pengiriman notifikasi. Artinya UK-01 dan UK-05 (antrean & pengulangan pengiriman) menguji mekanisme yang memang ada, bukan fitur yang tidak pernah dirancang.
- **ESLint SUDAH dipasang di backend (3 September 2026)**: `eslint@10.9.1`, `@eslint/js`, `globals`, plus berkas `eslint.config.js` (flat config, ESM) dengan aturan `complexity: ["warn", 10]`. Berkas itu BELUM di-commit di repo backend.
  - Laporan fungsi yang melampaui ambang: `npx eslint src`
  - Nilai V(G) tiap fungsi: `npx eslint src --rule '{"complexity":["warn",1]}'`

**Pengukuran pendahuluan kompleksitas siklomatik (3 September 2026, bukan hasil penelitian)**

Seluruh `src` backend: **33 fungsi melampaui ambang 10.** Yang tertinggi: `shared/utils/scopes.js` V(G)=25, `modules/users/user.service.js` V(G)=24, `modules/whatsapp/whatsapp.service.js` V(G)=17, `shared/utils/errorHandler.js` V(G)=17, `shared/utils/audit.js` V(G)=16.

Modul yang diteliti (progres konstruksi dan pendukungnya):
- `modules/progress` — 25 fungsi, V(G) 2 sampai 12. Melampaui ambang: `progress.repository.js:24` V(G)=12. Tepat di ambang: `progress.service.js:51` V(G)=10.
- `modules/timelines` — 11 fungsi, V(G) 2 sampai 6. Tidak ada yang melampaui ambang.
- `modules/documentation` — 12 fungsi, V(G) 2 sampai 8. Tidak ada yang melampaui ambang.
- `modules/whatsapp` — 3 fungsi. **`whatsapp.service.js:26` V(G)=17**, jauh di atas ambang. Ini fungsi pengiriman notifikasi, yaitu tempat kegagalan 45 dari 100 pengiriman berasal. Kompleksitas tinggi pada fungsi yang sama dengan sumber masalah keandalan adalah temuan yang kuat untuk Bab 6 dan Bab 7.

Catatan: angka di atas adalah pengukuran pendahuluan untuk memastikan perkakasnya berjalan. Pengukuran resmi dilakukan pada tahap pengujian sesuai jadwal, dan berkas keluaran mentahnya dilampirkan.

**Statistik naskah**: 322 paragraf, 20 tabel, 2 gambar, 23 catatan draf.

## Pembandingan dengan proposal Nabil Athaya (3 September 2026)

Berkas: `Referensi/Skripsi pt podorukun/Proposal Skripsi - Nabil Athaya.pdf`. **Sudah lolos sempro**, pembimbing 1 sama. Judulnya: "Pengembangan Modul Layanan Pelanggan Berbasis Aplikasi Mobile pada Sistem Informasi PT PodoRukun Menggunakan Metode Prototype".

**Temuan paling berguna**: batasan masalah Nabil nomor 3 sudah menyatakan bahwa "pengembangan backend, basis data, dan dashboard admin menjadi cakupan penelitian tugas akhir rekan satu tim". Pembagian lingkup kalian SUDAH tercatat di proposal yang lolos sempro. Batasan nomor 1 dan 4 pada naskah v4 kini mencerminkannya.

**Cacat yang ditemukan pada naskah sendiri dan sudah diperbaiki**: seluruh daftar referensi memakai gaya Cite Them Right Harvard (tahun dalam kurung, judul Title Case, "edn"), padahal Panduan Filkom v3.0 hlm. 54 dan 59 mensyaratkan pola `Nama, Inisial., Tahun. Judul huruf kecil. Kota: Penerbit.` Nabil formatnya sudah benar. Sudah diformat ulang seluruhnya. Sitasi "Fedianto et al." juga salah — Panduan mewajibkan tiga penulis ditulis lengkap, "et al." hanya untuk empat penulis atau lebih.

**Perujukan sekunder DIIZINKAN Panduan** (bagian 27, hlm. sekitar 4833 pada teks ekstraksi). Bentuk bakunya `(Hardiman, 1999 disitasi dalam Alfian, 2004, p.25)` — istilahnya **"disitasi dalam"**, bukan "dikutip dalam". Daftar referensi hanya memuat yang dibaca. Preseden: Nabil menyitasi ISO/IEC 25010 (delapan karakteristik, edisi 2011) lewat jurnal Ratnaduhita, Sudianto & Kusumawati (2023) dan lolos. Jadi jalur sitasi ISO lewat jurnal sudah diterima pembimbing yang sama.

**Perbedaan yang perlu disiapkan jawabannya:**
1. Nabil punya UAT kuesioner Skala Likert, minimal 30 responden pelanggan, purposive sampling, mengukur functional suitability + usability. Kita tidak punya UAT. Alasan: responden Nabil pihak luar dan berjumlah puluhan; pengguna panel admin sedikit, akun bersama tanpa identitas, dan mengenal peneliti sebagai pengembang.
2. Nabil menganalisis perubahan proses bisnis dengan BPI, Value-Added Analysis, dan teknik ESIA, membandingkan lima indikator termasuk persentase perubahan jumlah aktivitas — dan menyebutnya proyeksi, bukan pengukuran empiris. **Proses yang dimodelkan sama dengan yang kita modelkan.** Pembeda kita sudah dinyatakan di batasan nomor 4.
3. Nabil memakai Pressman & Maxim (2020) edisi 9; kita edisi 7 (2010). Pertahankan edisi 7 karena seluruh nomor halaman sudah diverifikasi ke PDF yang ada. Siapkan alasannya.
4. Penulisan nama sistem SUDAH diseragamkan jadi "PodoRukun Track" mengikuti Nabil (3 September 2026).

**Sumber Nabil yang layak dipakai (verifikasi dulu)**: Nidhra & Dondeti (2012) tinjauan black box dan white box; Chinosi & Trombetta (2012) BPMN; Laudon & Laudon (2020) edisi 16 untuk 2.2.1.

**Profil PT PodoRukun** kini ada di subbab 2.2.2 naskah v4. Data dari proposal Nabil (berdiri 29 Januari 2015, PT, Kota Malang, Jalan Akordion Perumahan Permata Tunggulwulung Kavling 08, Lowokwaru) **sengaja TIDAK disalin** — harus diverifikasi langsung ke perusahaan.

## Penyiapan naskah untuk diunggah (3 September 2026)

- **24 catatan draf DICABUT dari naskah**, dipindah ke `Proposal/Ceklis Catatan Draf.md` berbentuk tabel bercentang dan dikelompokkan menurut jenis penyelesaiannya. Naskah beranotasi tetap ada di riwayat git.
- **Field Daftar Isi dipasang.** Seluruh 61 judul bab dan subbab diberi outline level (0 untuk BAB/DAFTAR/LAMPIRAN, 1 untuk x.y, 2 untuk x.y.z) tanpa mengubah tampilannya, lalu paragraf penampung diganti field TOC. **Buka di Word lalu tekan Ctrl+A kemudian F9** untuk memunculkan isinya.
- **`Proposal/Gambar/`** memuat dua PNG sumber 300 dpi bernama deskriptif beserta `INDEKS.md`.
- **`Proposal/Lampiran/`** memuat Lampiran A dan B sebagai berkas .docx terpisah supaya mudah dicetak dan dibawa ke sesi, beserta `INDEKS.md`. Kalau isinya diubah, ubah juga bagian lampiran di naskah.

**Sisa pemblokir sebelum naskah benar-benar diunggah:**
1. **Lambang Universitas Brawijaya** belum disisipkan di sampul (masih placeholder). Butuh berkas gambarnya.
2. **Daftar Isi** harus dibangkitkan di Word (Ctrl+A lalu F9).
3. **Nomor halaman** pada Daftar Tabel, Daftar Gambar, dan Daftar Lampiran masih kosong; isi setelah tata letak final.
4. **Sitasi ISO/IEC 25010 belum ada sama sekali**, padahal menjadi kerangka seluruh bab pengujian. Ini yang paling menentukan.
5. **Belum di-ACC pembimbing.** Perubahan besar sejak bimbingan 1 September (uji terima dihapus, ISO 2023, judul berubah, pengendalian rangkap peran, profil PT PodoRukun) belum pernah beliau baca.

## Belum diisi / pending

**Dari bimbingan 1 September (prioritas):**
- **Dapatkan dokumen ISO/IEC 25010:2023** (+ 25019:2023). Prioritas: bagian Terms and definitions di ISO Online Browsing Platform (gratis). Kalau buntu: sitasi tidak langsung dari jurnal terbitan 2024+ yang membahas edisi 2023, ditulis terbuka dengan bentuk "dikutip dalam", daftar pustaka hanya memuat jurnalnya. Konsultasikan dulu ke pembimbing dan catat persetujuannya.
- **Buru NIST Special Publication 500-235** (Watson & McCabe, terbuka) untuk ambang kompleksitas siklomatik. ISO tidak memuat ambang apa pun, jadi ini penggantinya.
- **Ambang tingkat kegagalan notifikasi** harus diminta ke perusahaan pada sesi konfirmasi. Belum ada satu pun dokumen ISO di `Referensi/`. Jalur: perpustakaan universitas, adopsi SNI lewat BSN, ISO Online Browsing Platform (bagian scope & terms sebagian standar gratis), atau beli. JANGAN sitasi sebelum dibaca langsung.
- (SUDAH DIPERBAIKI di v4) Kesalahan lama: draf mengecualikan *Usability* dengan alasan "termasuk ranah kualitas penggunaan". KELIRU — pada 25010:2011 Usability adalah karakteristik product quality; yang ada di quality in use adalah *satisfaction*. Muncul di tiga tempat: Tabel 3.1, Bahan Bimbingan Bagian 5.1, Bab 1.5 batasan nomor 3. Alasan yang benar: pengukurannya menuntut penilaian pengguna, gugur di saringan objektivitas. Sekalian hapus frasa "manfaat bersih" (*net benefits*) di batasan nomor 3 — itu kosakata DeLone & McLean, bukan ISO.
- Beri satu kalimat di Bab 2.1 bahwa Ayu dkk. (2024) memakai edisi lama, tetapi ketiga karakteristik yang dibandingkan tidak berubah antaredisi.
- Premis KPR di Bab 1.1 masih `[CATATAN DRAF]` tanpa sumber (kandidat: Bank Indonesia, Survei Harga Properti Residensial, untuk komposisi pembiayaan).
- **Pengendalian rangkap peran SUDAH ditulis di v4** (subbab 3.11.9 + Tabel 3.8, empat pengendalian PR-1..PR-4). Yang masih harus dikerjakan di luar naskah: (a) hubungi 2-3 ahli untuk validasi instrumen uji (PR-1) dan siapkan lembar validasinya sebagai lampiran; (b) otomasi pelaksanaan kasus uji black box (PR-2) — kalau batal, kembalikan sel "Penghasil angka" pada baris kesesuaian fungsional di Tabel 3.7 jadi "Peneliti"; (c) konfirmasi ke pembimbing bentuk keterlibatan expert judgement yang beliau kehendaki. Opsi: validasi instrumen uji oleh 2-3 ahli sebelum pengujian, otomasi kasus uji black box supaya status lulus/gagal dihasilkan pelari uji, rekaman pelaksanaan, pelaksana uji pihak ketiga.
- Konfirmasi ulang butir keputusan yang belum tercatat hasilnya: lingkup, judul, sifat rekonstruktif, **UML vs DFD** (memblokir 2.2.6, 3.8, seluruh Bab 5), pembagian lingkup dengan Dama, penamaan Bab 4-7.

**Sudah dikerjakan di v4 (2026-09-03):**
- Tabel 3.1 diganti jadi 9 karakteristik edisi 2023 (empat kolom, plus kolom saringan).
- Alasan pengecualian *Usability* dikoreksi jadi *Interaction capability* dengan alasan objektivitas; frasa "manfaat bersih" dihapus dari Bab 1.5 batasan nomor 3.
- Bab 2.2.9 ditulis ulang ke edisi 2023 + pernyataan bahwa ISO tidak menetapkan ambang.
- 3.11.3 lama (analisis catatan) jadi **3.11.6 Pengujian keandalan** dua lapis: uji injeksi kegagalan (Tabel 3.5, UK-01..UK-06) + analisis catatan dengan klasifikasi sebab (Tabel 3.6, K1..K4).
- Kata "meningkat" pada tren kegagalan dibuang (amatan Agustus cuma 23).
- Subbab baru: **3.11.1** dasar pemilihan karakteristik (tiga saringan S1/S2/S3 + Tabel 3.2 subkarakteristik/indikator/sumber angka), **3.11.2** dasar pemilihan teknik pengujian (Tabel 3.3, teknik dipakai vs ditolak), **3.11.3** kriteria penilaian hasil (Tabel 3.4, empat mode kriteria).
- Frasa kembar "berdasarkan catatan berdasarkan catatan sistem" di Bab 1.1 diperbaiki.
- **3.11.9 Pengendalian rangkap peran peneliti** + Tabel 3.8: pernyataan terbuka kedudukan rangkap, pemetaan bahwa hanya black box yang terpengaruh (dua bentuk pengujian lain angkanya dari perkakas dan catatan sistem), empat pengendalian PR-1 (validasi instrumen oleh ahli sebelum pengujian), PR-2 (otomasi pelaksanaan black box), PR-3 (rekaman pelaksanaan), PR-4 (pelaksana pihak ketiga, opsional), syarat ahli, dan pernyataan batas yang tersisa. Tabel 3.7 baris kesesuaian fungsional: penghasil angka jadi "Pelari uji terotomatisasi". Ancaman validitas nomor 1 diperkuat.

**Naskah:**
- Subbab **dasar pemilihan teknik pengujian** belum ada di Bab 3. Naskah menyebut EP/BVA dan basis path tapi tidak pernah menjelaskan kenapa teknik itu dan bukan alternatifnya (graph-based, orthogonal array, model-based; condition, data flow, loop testing).
- **Tabel 3.9 (matriks penelusuran) perlu kolom "mekanisme penanganan"** — supaya terlihat bagaimana tiap kebutuhan meniadakan sebab masalahnya, bukan sekadar menyediakan menu.
- Kalimat kembar di Bab 1.1: "analisis keandalan berdasarkan catatan berdasarkan catatan sistem".
- Edisi ISO/IEC 25010 perlu dinyatakan eksplisit. Naskah pakai 2011; edisi 2023 punya 9 karakteristik (Safety ditambahkan, Usability jadi Interaction capability, Portability lebur ke Flexibility, quality in use pindah ke ISO/IEC 25019:2023). Tiga karakteristik yang diuji identik di kedua edisi. **Dokumen standar ISO belum ada di `Referensi/`** — jangan disitasi sebelum dibaca langsung.
- Nama Mahasiswa & NIM masih placeholder di sampul draf Proposal dan di Bahan Bimbingan.
- Sitasi belum terverifikasi (ditandai `[CATATAN DRAF: ...]` merah): teori Sistem Informasi (2.2.1), BPMN, UML, uji terima berbasis skenario, teknologi.
- Gambar 2.1 (siklus Prototyping) dan Gambar 3.1 (diagram alir tahapan penelitian) belum dibuat.
- Penambahan 2-4 penelitian terdahulu di Bab 2.1.
- Spesifikasi perangkat keras + versi tiap perangkat lunak/perkakas (3.16) belum diisi.

**Sudah tidak berlaku:** panduan wawancara semi-terstruktur — gugur bersama pembatalan retrospective pretest-posttest.

**Akses & izin:**
- **Surat izin penelitian** dari pengelola PodoRukunTrack, harus mencakup izin akses salinan basis data (prasyarat 3.6.4 dan 3.15). Belum ada.
- Nama 3 perusahaan pengguna sistem, atau pernyataan bahwa nama disamarkan.
- Jumlah orang yang memakai tiap akun bersama (perlu dipastikan saat sesi konfirmasi).

**Kebersihan repo:**
- `Data project/SQL/database-backups_podorukuntrack_backup_20260829_045224.sql` (2,5 MB) memuat data pelanggan nyata dan **belum di-commit**. Jangan di-commit ke GitHub — perlu masuk `.gitignore`.
- Enam berkas masih untracked, termasuk seluruh dokumen v3.

## Identitas mahasiswa (sudah terisi di draf praproposal v3 per 2026-08-12)
- Nama: Muhammad Faidz Agustiawan — NIM: 235150400111013.

## Lokasi file
- **Draf Praproposal PALING BARU**: `Pra-proposal/Praproposal Skripsi - PodoRukunTrack (v3, judul & metode revisi dosen).docx` — judul final, metode retrospective pretest-posttest + blackbox di bab implementasi, rumusan masalah & daftar pustaka terupdate, Nama/NIM sudah terisi. Draf praproposal lama sudah dihapus dari folder kerja (lihat bagian Pembersihan file redundan).
- **Draf Proposal (per 2026-08-24)**: `Proposal/Proposal Skripsi - PodoRukunTrack (draf Bab 1-3).docx` (+ versi PDF). Struktur: Bab 1 Pendahuluan (1.1-1.6), Bab 2 Landasan Kepustakaan (2.1 Penelitian terdahulu + Tabel 2.1 perbandingan, 2.2 Landasan teori 2.2.1-2.2.12), Bab 3 Metodologi (3.1-3.14 termasuk 3.14 Jadwal Penelitian + Tabel 3.1), Daftar Referensi. Format sudah sesuai panduan Filkom (Calibri 12, spasi 1, margin 4/3/3/3, penomoran halaman romawi+arab, sitasi Harvard-Anglia). Item yang perlu dilengkapi ditandai `[CATATAN DRAF: ...]` merah.
- **Draf Proposal PALING BARU (per 2026-09-03)**: `Proposal/Proposal Skripsi - PodoRukunTrack (v4, ISO 25010-2023 & keandalan diperkuat).docx` — turunan v3 dengan lima perbaikan hasil bimbingan 1 September (lihat di bawah). Bab 3.11 kini bernomor 3.11.1-3.11.9, tabel Bab 3 jadi 3.1-3.10 (matriks penelusuran = Tabel 3.9, jadwal = Tabel 3.10).
- Draf sebelumnya: `Proposal/Proposal Skripsi - PodoRukunTrack (v3, tiga karakteristik).docx` — lingkup satu modul, pengujian dua sumbu, tiga karakteristik ISO/IEC 25010. Bab 3 sudah memuat 3.11 (pengujian), 3.12 (matriks penelusuran), 3.14 (ancaman validitas), 3.15 (etika & perlindungan data). Draf `(draf Bab 1-3)` dan `(rev metode gabungan)` sudah BASI — masih memuat retrospective pretest-posttest.
- **Bahan bimbingan yang dipakai 1 September**: `Proposal/Bahan Bimbingan - PodoRukunTrack (rev, tiga karakteristik).docx` — ringkasan usulan, tabel perubahan, temuan audit, pemetaan ke B.1.1.1, rancangan pengujian, 12 antisipasi pertanyaan, 8 permintaan keputusan. Bagian 10 (Catatan Hasil Bimbingan) masih kosong.
- **Hasil audit data**: `Proposal/Catatan Audit Data PodoRukunTrack - bahan berbagi.docx` — rekapitulasi per tabel, cakupan `audit_logs`, struktur berkas kerja lama, ketersediaan data per indikator. Sudah dianonimkan, aman dibagikan.
- **Catatan untuk Dama**: `Proposal/Catatan Celah Praproposal - Dama Saputra Ganatha.docx` — 12 celah (C1-C12) pada praproposalnya + usulan pembagian lingkup.
- **Agenda bimbingan berikutnya**: `Proposal/Catatan Draf Proposal - agenda bimbingan.md` — 5 hal yang perlu ditanyakan ke dosen + daftar item yang perlu dilengkapi sendiri.
- **Skill penyunting bahasa**: `.claude/skills/bahasa-indonesia-skripsi/` — pemeriksa Bahasa Indonesia akademik (EYD/KBBI, konsistensi istilah, klaim tanpa bukti). Pindai naskah dengan `python ".claude/skills/bahasa-indonesia-skripsi/scripts/periksa.py" "<file .docx/.md>"`. Daftar kata & istilahnya disunting di `scripts/konfigurasi.json`.
- Referensi lengkap (PDF) ada di `Referensi/Daftar Pustaka/Pra proposal/`.
- Panduan resmi Filkom ada di `Panduan/`.

## Pembersihan file redundan (2026-08-12)
Draf-draf lama praproposal (`PodoRukunTrack.docx` di root & di `Pra-proposal/`, `revisi sitasi diperbaiki`, `final sumber terverifikasi` .docx+.pdf, `final v2 sampel UAT`) **sudah dihapus dari folder kerja** atas persetujuan user. Empat di antaranya masih memakai judul lama pra-revisi dosen. Semuanya masih tersimpan di riwayat git commit `56bacd5` — kalau suatu saat perlu, pulihkan dengan `git show 56bacd5:"<path file>" > "<nama file>"`, jangan dianggap hilang.

Juga dihapus: `Referensi/Daftar Pustaka/Pra proposal/admin,+11+455-461+Herdiansah.pdf` — file ini **byte-identical** (md5 sama) dengan `SISTEM_INFORMASI_PROYEK_MONITORING_PEMBANGUNAN_UNI.pdf`; keduanya artikel yang sama (JIKA Vol 9 No 4, Okt 2025, pp. 455-461 = sitasi Herdiansah dkk. 2025). Yang dipertahankan adalah versi bernama deskriptif. Jadi sumber Herdiansah **tetap ada**, cuma tidak lagi dobel.

## Memori Claude terkait (kalau butuh detail lebih dalam dari yang ada di file ini)
Ada memori project tersimpan di sistem memori Claude (bukan di folder ini) dengan detail lebih lengkap: `skripsi_topik_podorukuntrack.md`, `skripsi_referensi_daftar_pustaka.md`, `skripsi_struktur_dokumen.md`, dll. Memori itu terikat ke akun/space Claude, bukan ke folder ini — kalau device lain pakai akun Claude yang sama, seharusnya bisa diakses juga, tapi belum diverifikasi 100%. File CONTEXT.md ini dibuat justru supaya konteks penting tidak hilang meski ada keraguan soal sinkronisasi memori tsb.
