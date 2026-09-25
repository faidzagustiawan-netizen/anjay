# Analisis Pemilihan Metode Pengembangan — PodoRukun Track

Disusun 25 September 2026 untuk menjawab revisi mayor seminar proposal 14 September 2026. Dokumen kerja, bukan bagian naskah. Bagian 8 memuat rumusan kalimat yang siap dipindahkan ke naskah.

---

## 1. Keberatan yang harus dijawab

Penguji menyampaikan dua hal yang saling terkait.

**Keberatan A — alasan pemilihan tidak membedakan.** Naskah v9 memilih Prototyping dengan dua alasan: iterasinya cepat, dan klien belum punya gambaran rinci tentang kebutuhannya. Penguji menunjuk bahwa RAD juga memenuhi kedua alasan itu. Alasan yang dipenuhi kandidat lain bukan alasan pemilihan, melainkan sekadar keterangan.

**Keberatan B — iterasi tidak punya titik henti.** Gambar 2.1 pada naskah v9 adalah lingkaran tertutup salinan Figure 2.6 Pressman. Lingkaran tanpa cabang keluar membuat pembaca tidak dapat mengetahui kapan iterasi dinyatakan selesai, sehingga klaim "delapan tahap penelitian" jadi menggantung.

Permintaannya: pelajari model SDLC yang ada, sertakan perbandingan atau alasan pemilihan yang memang kuat.

---

## 2. Mengapa kerangka argumen v9 memang lemah

Kelemahannya bukan pada pilihan Prototyping-nya, melainkan pada **bentuk argumennya**.

Naskah v9 berargumen dengan pola *"metode X cocok untuk kondisi Y, dan kondisi kami adalah Y"*. Pola ini punya tiga cacat sekaligus:

1. **Tidak eksklusif.** Kondisi "kebutuhan belum rinci" dipenuhi Prototyping, RAD, Scrum, XP, dan Spiral. Argumen yang meloloskan lima kandidat tidak memilih satu pun.
2. **Tidak ada kriteria yang dinyatakan lebih dahulu.** Kandidat lain tidak pernah disebut, apalagi dinilai. Pembaca tidak bisa memeriksa apakah penilaiannya adil, karena tidak ada alat ukurnya.
3. **Salah menempatkan waktu.** Pola *"cocok untuk"* mengandaikan metode dipilih **sebelum** pengembangan, untuk memandu pekerjaan. Pada penelitian ini modul sudah selesai dibangun sebelum penelitian dimulai. Metode tidak memandu apa pun. Argumen v9 karenanya menggambarkan situasi yang tidak pernah terjadi, dan itu titik lemah yang paling mudah dibongkar penguji pada sidang.

Titik ketiga ini justru jalan keluarnya. Kalau posisi rekonstruktifnya dinyatakan terbuka, kriteria pemilihan berubah jenis: **bukan kecocokan dengan rencana, melainkan kesetiaan pada bukti.** Kriteria seperti ini tidak bisa dijawab dengan selera, dan bisa diperiksa ulang orang lain dari repositori.

---

## 3. Kerangka penilaian yang dipakai

Pemilihan dinilai berlapis. Sebuah model hanya terpilih apabila lolos ketiganya.

### Lapis 1 — Prasyarat penerapan model

Tiap model proses punya prasyarat yang dinyatakan sumbernya sendiri. Model yang prasyaratnya tidak terpenuhi gugur, tanpa perlu diperdebatkan lagi. Sumber: Pressman (2010), ditambah sumber khusus untuk model yang tidak dibahas Pressman.

### Lapis 2 — Faktor situasional

Clarke dan O'Connor (2012) menyusun kerangka acuan **8 klasifikasi, 44 faktor, dan 170 subfaktor** yang memengaruhi proses pengembangan perangkat lunak, dikonsolidasikan dari 22 sumber dengan teknik pengodean Grounded Theory, lalu ditelaah dua praktisi berpengalaman lebih dari 15 tahun.

Delapan klasifikasinya: **Personnel, Requirements, Application, Technology, Organisation, Operation, Management, Business**.

Manfaat kerangka ini bagi penelitian ini ada tiga:

- **Kriterianya terbitan, bukan karangan sendiri.** Ini yang mengubah pemilihan metode dari selera jadi penerapan kerangka yang sudah ditelaah sejawat.
- **Faktornya sudah lengkap.** Penguji tidak bisa menuduh kriteria dipilih belakangan agar cocok dengan jawaban yang diinginkan, karena daftarnya bukan milik peneliti.
- **Satu faktornya mengesahkan posisi rekonstruktif.** Pada klasifikasi *Application* terdapat faktor **Development Phase**. Fase pengembangan aplikasi memang terdaftar sebagai faktor situasional penentu proses. Artinya kenyataan bahwa sistem sudah jadi dan beroperasi bukan kelemahan yang perlu disembunyikan, melainkan faktor sah yang ikut menentukan pemilihan.

### Lapis 3 — Ketersediaan bukti untuk rekonstruksi

Lapis ini khas penelitian ini dan merupakan penentu sebenarnya.

Karena tahapan disusun kembali dari bukti, sebuah model hanya dapat dipakai apabila **jejak pelaksanaannya benar-benar ada** pada artefak yang tersedia. Model yang menuntut artefak yang tidak pernah dibuat tidak dapat direkonstruksi, hanya dapat dikarang.

Landasan metodologisnya: Hindle (2010) memperkenalkan *software process recovery*, yaitu pemulihan proses pengembangan melalui analisis artefak setelah kejadian (*after-the-fact analysis*), dengan sumber berupa sistem kendali versi, pelacak galat, dan arsip surel. Sinyal proses yang diperoleh kemudian **dipetakan kembali ke model proses perangkat lunak** seperti Unified Process. Hindle menyatakan bahwa mengambil proses dari proyek yang sudah berjalan lewat pemeriksaan manual artefak dan wawancara pengembang berbiaya mahal, sedangkan pengamatan langsung bersifat invasif dan menuntut proyek yang masih berjalan.

Penelitian ini melakukan hal yang sebangun: memetakan riwayat commit ke tahapan Prototyping. Bedanya, Hindle memakai teknik terotomatisasi pada banyak proyek sumber terbuka, sedangkan penelitian ini menelaah satu modul secara manual dengan aturan pengelompokan yang dinyatakan terbuka.

---

## 4. Karakterisasi situasi nyata, dengan bukti

Seluruh angka di bawah ini diambil langsung dari repositori sistem di `D:\Podorukuntrack` pada 25 September 2026, dan dapat diperiksa ulang dengan perintah `git` yang dicantumkan.

### 4.1 Ukuran dan rentang pengembangan

| Hal | Backend (`proptrack-api`) | Frontend (`proptrack-frontend`) |
|---|---|---|
| Commit seluruhnya | 213 | 218 |
| Commit pertama | 17 Mei 2026 | 10 Mei 2026 |
| Commit terakhir | 9 Agustus 2026 | 9 Agustus 2026 |
| Commit menyentuh modul progres | 38 | 59 |

### 4.2 Susunan pengembang — penentu bagi RAD

Penulis commit **pada modul progres saja**:

| Repositori | Penulis | Jumlah commit |
|---|---|---|
| Backend, modul progres/lini masa/dokumentasi | faidz | 37 |
| Backend, modul progres/lini masa/dokumentasi | nabil142 | 1 |
| Frontend, halaman progres/lini masa/dokumentasi | faidz | 54 |
| Frontend, halaman progres/lini masa/dokumentasi | fikrihidayah | 5 |

Modul yang diteliti dikerjakan **satu orang**, dengan sumbangan kecil dari dua orang lain. Tidak ada tim paralel. Ini bukan tafsiran, melainkan hitungan.

### 4.3 Artefak proses yang tersedia dan yang tidak ada

| Artefak | Ada? | Keterangan |
|---|---|---|
| Riwayat commit dengan penanda waktu | Ada | 431 commit pada dua repositori |
| Pesan commit yang menerangkan perubahan | Ada | sebagian rinci, sebagian sangat ringkas |
| Riwayat perubahan skema basis data | Ada | berkas migrasi `drizzle` |
| Dokumen sprint backlog | **Tidak ada** | penelusuran tidak menemukan apa pun |
| Dokumen analisis risiko | **Tidak ada** | penelusuran tidak menemukan apa pun |
| Catatan *anchor point milestone* | **Tidak ada** | penelusuran tidak menemukan apa pun |
| Catatan retrospektif atau ritual | **Tidak ada** | penelusuran tidak menemukan apa pun |
| Dokumen kebutuhan awal yang lengkap | **Tidak ada** | penelusuran tidak menemukan apa pun |
| Catatan lokakarya perancangan bersama | **Tidak ada** | penelusuran tidak menemukan apa pun |

### 4.4 Bukti bahwa kebutuhan berubah selama pengembangan

Sejumlah commit memperlihatkan perubahan dan pembatalan keputusan yang sudah diterapkan, bukan sekadar penambahan fitur baru:

- `rubah progress service` dan `rubah progress serviceee` (20 Mei 2026) — layanan inti modul yang diteliti diubah dua kali dalam satu hari.
- `rubah desain` (19 Mei 2026) — perancangan tampilan diubah setelah diterapkan.
- `fix: revert unit status to belum_mulai when progress is zero` (17 Juli 2026) — aturan bisnis yang sudah berjalan dikembalikan.
- `fix: validasi edit auto-inject hanya blokir jika catatan/tanggal benar-benar berubah + migrasi catatan lama sudah dijalankan (65 records)` (31 Juli 2026) — aturan diperbaiki setelah dipakai, sampai perlu memigrasikan 65 catatan yang sudah telanjur ada.

Pola ini menandakan kebutuhan yang **muncul dan berubah selama pengembangan berlangsung**, bukan kebutuhan yang ditetapkan lengkap di muka.

### 4.5 Pemetaan ke faktor situasional Clarke dan O'Connor (2012)

| Klasifikasi | Faktor | Keadaan pada PodoRukun Track | Bukti |
|---|---|---|---|
| Requirements | Changeability | tinggi | commit pembatalan dan perubahan aturan pada 4.4 |
| Requirements | Emergent | tinggi | kebutuhan baru muncul sepanjang Mei–Agustus |
| Personnel | Team Size | sangat kecil (satu orang pada modul ini) | hitungan penulis commit pada 4.2 |
| Personnel | Experience | pengembang juga peneliti, mengenal domain secara langsung | rangkap peran, sudah dibahas 3.11.8 |
| Application | **Development Phase** | **sudah beroperasi, bukan sedang dibangun** | commit terakhir 9 Agustus 2026, sistem dipakai tiga perusahaan |
| Application | Complexity | satu modul dengan tiga kebutuhan fungsional utama | lingkup penelitian |
| Operation | End-users | sedikit, akun bersama tanpa pencatatan identitas | audit basis data |
| Organisation | Maturity | tanpa proses pengembangan yang dibakukan | ketiadaan artefak proses pada 4.3 |
| Business | Time to Market | mendesak, sistem dipakai sambil dikembangkan | rentang tiga bulan pada 4.1 |

---

## 5. Penilaian model kandidat

Tiap model dinilai pada tiga lapis. Kegagalan pada satu lapis sudah cukup untuk menggugurkan.

### 5.1 Waterfall (Pressman, 2010, hlm. 39–40)

| Lapis | Penilaian |
|---|---|
| Prasyarat | Menuntut kebutuhan yang lengkap dan mantap sejak awal, lalu dikerjakan berurutan. |
| Faktor situasional | Gugur pada *Requirements-Changeability* dan *Requirements-Emergent* yang keduanya tinggi. |
| Bukti | Gugur. Tidak ada dokumen kebutuhan awal, dan riwayat commit justru memperlihatkan aturan bisnis yang dibatalkan setelah diterapkan. |

**Putusan: ditolak.** Merekonstruksi Waterfall menuntut pemunculan dokumen kebutuhan lengkap di awal yang tidak pernah ada.

### 5.2 Incremental (Pressman, 2010, hlm. 41–42)

| Lapis | Penilaian |
|---|---|
| Prasyarat | Kebutuhan inti sudah dipahami, lalu tiap inkremen menyerahkan produk operasional berupa irisan fungsi yang direncanakan. Pressman menyebut model ini terutama berguna ketika tenaga tidak mencukupi untuk penerapan lengkap pada tenggat yang ditetapkan. |
| Faktor situasional | Sebagian cocok — *Team Size* memang sangat kecil. Tetapi gugur pada kebutuhan inti yang justru belum dipahami di awal. |
| Bukti | Gugur. Klaster pengembangan tidak berbentuk penyerahan irisan fungsi yang direncanakan; sebagian besar isinya perbaikan dan perubahan pada fungsi yang sudah ada. |

**Putusan: ditolak.** Kandidat terkuat kedua, dan kekalahannya tipis. Perlu dinyatakan terbuka di naskah, karena inilah yang paling mungkin ditanyakan penguji setelah RAD.

### 5.3 RAD

Dibahas tersendiri pada bagian 6.

**Putusan: ditolak.**

### 5.4 Spiral (Pressman, 2010, hlm. 45–46)

| Lapis | Penilaian |
|---|---|
| Prasyarat | Model yang digerakkan risiko. Risiko dipertimbangkan pada setiap putaran, dan tiap lintasan evolusi ditandai *anchor point milestone* berupa gabungan produk kerja dan kondisi yang dicapai. |
| Faktor situasional | Gugur pada *Business-Degree of Risk* dan *Organisation-Maturity*. Tidak ada pengelolaan risiko yang dibakukan. |
| Bukti | Gugur telak. Tidak ada satu pun dokumen analisis risiko maupun catatan milestone. |

**Putusan: ditolak.** Tanpa dokumen risiko, seluruh perangkat pembeda Spiral harus dikarang.

### 5.5 Agile — Scrum dan Extreme Programming (Pressman, 2010, hlm. 72–78 dan 80–84)

| Lapis | Penilaian |
|---|---|
| Prasyarat | Menuntut artefak dan ritual yang dijalankan: sprint dengan backlog, peran yang ditetapkan, pertemuan berkala, dan pada XP tambahan berupa pemrograman berpasangan serta pengujian lebih dahulu. |
| Faktor situasional | Sebagian cocok — *Requirements-Changeability* tinggi memang wilayah agile. |
| Bukti | Gugur. Tidak ada sprint backlog, tidak ada catatan retrospektif, tidak ada peran yang ditetapkan. Pengembang tunggal membuat pemrograman berpasangan mustahil. |

**Putusan: ditolak.** Faktor situasionalnya mendukung, tetapi buktinya kosong. Inilah contoh paling jelas bahwa lapis ketiga memang menentukan: agile bukan pilihan yang buruk untuk kondisi ini, melainkan pilihan yang **tidak dapat dibuktikan pernah dijalankan**.

### 5.6 Prototyping (Pressman, 2010, hlm. 43–44)

| Lapis | Penilaian |
|---|---|
| Prasyarat | Pressman (hlm. 43): dipakai ketika pelanggan menetapkan sekumpulan tujuan umum bagi perangkat lunak tetapi tidak mengidentifikasi kebutuhan rinci bagi fungsi dan fiturnya, atau ketika pengembang belum yakin pada bentuk interaksi manusia dan mesin yang paling sesuai. **Terpenuhi.** |
| Faktor situasional | Cocok pada *Requirements-Changeability* dan *Requirements-Emergent* yang tinggi, *Personnel-Team Size* yang sangat kecil, dan *Organisation-Maturity* yang rendah. |
| Bukti | **Terpenuhi.** Kelima tahap Prototyping meninggalkan jejak yang dapat ditunjuk: perubahan kode sebagai konstruksi prototipe, klaster commit sebagai batas iterasi, dan commit pembatalan aturan sebagai bukti umpan balik yang diserap. |

**Putusan: dipakai.**

Satu nuansa yang perlu dinyatakan supaya tidak dianggap salah kamar: Pressman (hlm. 43) menyatakan Prototyping dapat dipakai sebagai model proses mandiri, tetapi lebih lazim dipakai sebagai teknik di dalam model proses lain. Penelitian ini memakainya sebagai model mandiri, dan menyebutkan kemungkinan kedua itu secara terbuka agar tidak terkesan menyembunyikan keterbatasannya.

### 5.7 Ringkasan

| Model | Prasyarat | Faktor situasional | Bukti tersedia | Putusan |
|---|---|---|---|---|
| Waterfall | tidak | tidak | tidak | ditolak |
| Incremental | sebagian | sebagian | tidak | ditolak |
| RAD | tidak | tidak | tidak | ditolak |
| Spiral | tidak | tidak | tidak | ditolak |
| Scrum / XP | tidak | ya | tidak | ditolak |
| **Prototyping** | **ya** | **ya** | **ya** | **dipakai** |

Perhatikan kolom terakhir. Kalau penilaian berhenti pada dua kolom pertama, Prototyping dan Scrum sama-sama lolos dan pemilihan kembali jadi selera. **Kolom ketiga yang memutuskan**, dan kolom ketiga itu hanya ada karena penelitiannya rekonstruktif.

---

## 6. Mengapa RAD gugur

Penguji menyebut RAD secara khusus, jadi bagian ini harus berdiri sendiri di naskah.

### 6.1 Catatan penting tentang sumbernya

**Pressman (2010) edisi 7 tidak memuat RAD sama sekali.** Penelusuran teks pada seluruh 930 halaman berkas PDF yang dipegang tidak menemukan pembahasan Rapid Application Development; satu-satunya kecocokan adalah potongan kata pada "TRADITIONAL". RAD memang dibahas pada edisi-edisi sebelumnya dan dihilangkan pada edisi ini.

Akibatnya, **RAD tidak boleh disitasi lewat Pressman**. Sumber tersendiri yang dibaca langsung wajib didapat lebih dahulu. Lihat bagian 9.

Fakta ini sekaligus perlu disikapi hati-hati. Menyatakan "Pressman tidak membahasnya" bukan alasan menolak RAD — itu argumen dari ketiadaan, dan penguji berhak menolaknya. Alasan penolakan harus datang dari prasyarat RAD sendiri.

### 6.2 Prasyarat RAD yang tidak terpenuhi

RAD berdiri di atas empat prasyarat. Ketiganya gugur pada kasus ini.

**a. Tim paralel atas modul yang dipecah.** RAD menuntut sistem dipecah menjadi modul yang dapat diserahkan kepada tim terpisah yang bekerja bersamaan, lalu disatukan. Bukti pada 4.2: modul yang diteliti dikerjakan **satu orang** (37 dari 38 commit backend, 54 dari 59 commit frontend). Tidak ada tim paralel yang dapat direkonstruksi.

**b. Kotak waktu yang ketat.** RAD menetapkan tenggat penyerahan yang tegas bagi tiap modul. Bukti pada bagian 7: jarak antarklaster pengembangan berkisar 11 sampai 17 hari, tidak beraturan, dan tidak ada satu pun penanda tenggat pada repositori. Yang ada adalah irama kerja yang mengikuti ketersediaan waktu pengembang dan datangnya masukan pengguna.

**c. Peran pengguna yang dibakukan.** Inilah pembeda RAD yang paling menentukan. RAD membagi pengguna ke dalam peran yang ditetapkan agar keputusan rancangan punya pemilik ketika pengguna berselisih. Pada PodoRukun Track, **akun panel admin berjumlah satu untuk setiap perusahaan dan dipakai bersama tanpa pencatatan identitas pemakai**. Peran pengguna yang dibakukan bukan hanya tidak pernah dibentuk — dengan susunan akun seperti itu, pembentukannya tidak mungkin. Temuan ini sudah tercatat sebagai batasan penelitian, dan di sini ia bekerja sebagai bukti.

**d. Lokakarya perancangan bersama.** RAD menempatkan sesi perancangan bersama pengguna sebagai kegiatan yang terjadwal dan terdokumentasi. Tidak ada catatan lokakarya apa pun pada artefak yang tersedia (4.3). Masukan pengguna pada PodoRukun Track datang tidak terjadwal, lewat percakapan sehari-hari, dan hanya meninggalkan jejak berupa perubahan kode.

### 6.3 Bentuk jawaban singkat untuk sidang

> RAD dan Prototyping memang sama-sama iteratif dan sama-sama melibatkan pengguna. Yang membedakan bukan sifat iterasinya, melainkan perangkat yang dituntut RAD: tim paralel, kotak waktu yang tegas, dan peran pengguna yang dibakukan. Ketiganya tidak ada pada riwayat pengembangan PodoRukun Track. Modul ini dikerjakan satu orang, jarak antarklaster pengembangannya tidak beraturan antara 11 sampai 17 hari, dan akun panel admin dipakai bersama tanpa identitas sehingga peran pengguna yang dibakukan tidak mungkin dibentuk. Karena penelitian ini menyusun kembali tahapan dari bukti, memilih RAD berarti mengarang proses yang tidak pernah dijalankan.

Kekuatan jawaban ini: ia tidak mengatakan RAD lebih buruk. Ia mengatakan RAD tidak terjadi. Klaim kedua jauh lebih sukar dibantah.

---

## 7. Kapan iterasi berhenti

Keberatan B dijawab pada tiga lapis. Ketiganya harus masuk naskah, karena masing-masing menutup celah yang berbeda.

### 7.1 Titik henti sudah ada di dalam metodenya

Pressman (2010, hlm. 43–44) menyatakan iterasi berlangsung selagi prototipe disetel untuk memenuhi kebutuhan para pemangku kepentingan — artinya iterasi berhenti ketika kebutuhan itu terpenuhi. Pressman (hlm. 44) juga menegaskan bahwa kunci penerapan Prototyping adalah **menetapkan aturan permainannya sejak awal**.

Jadi titik henti adalah bagian dari metode, bukan yang hilang darinya. Yang kurang pada naskah v9 adalah gambar dan rumusannya, bukan metodenya. Ini perlu dinyatakan lugas, karena mengubah keberatan penguji dari cacat metode jadi kekurangan penyajian.

### 7.2 Gambar 2.1 diambil dari sumber, bukan digambar sendiri

*Direvisi 25 September 2026.* Rencana semula adalah menggambar ulang Gambar 2.1 dengan cabang keluar. Rencana itu **dibatalkan**, dengan dua alasan.

**Alasan pertama, tidak ada gambar terbitan yang memuat cabang keluar.** Penelusuran atas sumber yang tersedia memberi hasil yang seragam:

| Sumber | Bentuk gambar | Cabang keluar |
|---|---|---|
| Pressman (2010), Figure 2.6, hlm. 43 | siklus tertutup lima tahap | tidak ada |
| Aprilisa dan Aulia (2024), Gambar 1 | gambar ulang berbahasa Indonesia dari yang sama | tidak ada |
| Pressman dan Maxim (2020), lewat proposal rekan satu tim | siklus tertutup | tidak ada |

Keseragaman ini bukan kebetulan. **Gelung tertutup memang inti modelnya**, dan aturan berhentinya memang berada pada prosa Pressman (2010, hlm. 43–44), bukan pada gambarnya. Menggambar sendiri cabang keluar berarti menyajikan model yang tidak sama dengan model pada sumbernya, lalu memberinya keterangan "Sumber: Pressman" — dan itu cacat yang lebih berat daripada keberatan yang hendak dijawab.

**Alasan kedua, gambar buatan sendiri memang tidak dikehendaki.** Gambar 2.1 pada naskah v9 dibuat dengan matplotlib. Penggantinya diambil langsung dari berkas PDF Pressman yang dipegang, diekstraksi sebagai vektor pada 600 dpi, dan disimpan sebagai `Proposal/Gambar/Gambar 2.1 - Siklus paradigma Prototyping (Pressman 2010 hlm 43).png`.

**Maka syarat berakhirnya iterasi ditempatkan pada tiga tempat, bukan pada gambar teori:**

1. **Keterangan di bawah Gambar 2.1** — `Sumber: Pressman (2010, hlm. 43)` disertai satu kalimat bahwa siklus tersebut berakhir ketika prototipe memenuhi kebutuhan pemangku kepentingan.
2. **Alinea sesudah gambar** pada 2.2.5 — rumusannya ada pada bagian 8.2 dokumen ini.
3. **Gerbang keputusan pada Gambar 3.1** — dan inilah tempatnya yang sebenarnya. Gambar 3.1 adalah diagram alir tahapan penelitian, yaitu konstruksi peneliti sendiri yang memang tidak dapat diambil dari sumber mana pun karena ia menggambarkan prosedur penelitian ini. Di situ gerbang keputusan dengan dua jalur berlabel **"kebutuhan pemangku kepentingan terpenuhi"** menuju keluar dan **"belum terpenuhi"** kembali ke komunikasi sah sepenuhnya.

Pemisahan ini sekaligus menjawab keberatan penguji pada tempat yang tepat. Yang beliau persoalkan adalah kapan iterasi **pada penelitian ini** dinyatakan selesai. Itu pertanyaan metodologi, bukan pertanyaan tentang model Pressman.

**Preseden.** Proposal rekan satu tim yang telah lolos seminar proposal dengan pembimbing yang sama memakai gambar siklus tertutup dengan keterangan "Sumber: diadaptasi dari Pressman dan Maxim (2020)", lalu menyatakan syarat berhentinya pada alinea sesudahnya: perputaran diulang hingga prototipe memenuhi kebutuhan pengguna, sehingga jumlah iterasi ditentukan oleh tercapainya kesesuaian tersebut dan bukan ditetapkan sejak awal. Cara itu sudah diterima pembimbing yang sama.

### 7.3 Aturan penutupan iterasi yang operasional

Pada penelitian rekonstruktif, batas iterasi bukan keputusan peneliti melainkan temuan. Karena itu aturannya harus dinyatakan lebih dahulu dan dapat dijalankan ulang orang lain sampai memberi hasil yang sama.

**Aturan yang diusulkan:**

1. Commit yang menyentuh modul progres konstruksi dan berkas pendukungnya diurutkan menurut waktu.
2. Dua hari aktif yang berjarak **lebih dari tujuh hari** dinyatakan memisahkan dua iterasi. Ambang tujuh hari dipilih karena setara satu pekan kerja dan harus dinyatakan terbuka sebagai ketetapan peneliti.
3. Iterasi ditutup pada commit terakhir sebelum jeda tersebut.
4. Iterasi terakhir ditutup pada batas lingkup penelitian, yaitu commit terakhir pada 9 Agustus 2026.
5. Tiap iterasi dipetakan ke lima tahap Prototyping, dan tahap yang tidak meninggalkan jejak dinyatakan tidak ditemukan, bukan diandaikan ada.

**Hasil penerapan aturan pada berkas backend modul progres, lini masa, dan dokumentasi:**

| Iterasi | Rentang | Hari aktif | Commit |
|---|---|---|---|
| I-1 | 17 – 22 Mei 2026 | 4 | 12 |
| I-2 | 8 Juni 2026 | 1 | 1 |
| I-3 | 19 – 26 Juni 2026 | 3 | 4 |
| I-4 | 13 – 21 Juli 2026 | 5 | 17 |
| I-5 | 2 – 9 Agustus 2026 | 4 | 4 |

Jeda yang memisahkannya: 17 hari (22 Mei → 8 Juni), 11 hari (8 Juni → 19 Juni), 17 hari (26 Juni → 13 Juli), dan 12 hari (21 Juli → 2 Agustus). Jeda-jeda ini jauh lebih besar daripada ambang, sehingga pengelompokannya tidak sensitif terhadap pemilihan ambang — ambang lima maupun sepuluh hari memberi kelima klaster yang sama. Sifat ini perlu dilaporkan, karena menjawab tuduhan bahwa ambangnya dipilih supaya hasilnya rapi.

**Peringatan.** Kelima iterasi di atas dihitung dari **backend saja**. Rekonstruksi yang sebenarnya harus menggabungkan backend dan frontend, dan hasilnya bisa berbeda. Angka di atas adalah pembuktian bahwa aturannya berjalan dan memberi hasil yang tegas, bukan hasil akhir penelitian. Jangan dimasukkan ke naskah proposal sebagai temuan.

---

## 8. Rumusan untuk naskah

### 8.1 Usulan susunan subbab

**Bab 2** — sisipkan sebelum subbab Metode Prototyping yang sekarang:

> **2.2.4 Model Proses Perangkat Lunak**
> Uraian ringkas Waterfall, Incremental, RAD, Spiral, dan Agile beserta prasyarat penerapan masing-masing. Satu alinea per model. Belum menilai, hanya memaparkan.
>
> **2.2.5 Metode Prototyping** *(subbab 2.2.4 yang sekarang, dinomori ulang)*
> Tambahkan: nuansa model mandiri lawan teknik di dalam model lain (Pressman, hlm. 43), dan syarat keluar iterasi (hlm. 43–44).

Subbab 2.2.5 sampai 2.2.13 yang sekarang bergeser satu nomor. Seluruh rujukan silang di dalam naskah harus ikut diperiksa.

**Bab 3** — sisipkan sesudah 3.2 Strategi Penelitian:

> **3.2.1 Dasar Pemilihan Model Proses**
> Kerangka tiga lapis, tabel perbandingan, dan putusannya.

**Bab 3.6.1** — tambahkan aturan penutupan iterasi dari 7.3.

### 8.2 Alinea kunci, siap dipindahkan

**Untuk 3.2.1, alinea pembuka:**

> Pemilihan model proses pada penelitian ini tidak didasarkan pada kecocokan model dengan rencana pengembangan, melainkan pada kesesuaiannya dengan bukti pengembangan yang telah terjadi. Perbedaan ini bersumber dari sifat penelitian yang rekonstruktif: modul yang diteliti telah selesai dibangun dan digunakan secara operasional sebelum penelitian dimulai, sehingga model proses tidak berfungsi memandu pekerjaan, melainkan menjadi kerangka untuk menyusun kembali pekerjaan yang sudah berlangsung. Pendekatan menyusun kembali proses pengembangan melalui analisis artefak setelah kejadian, dengan riwayat sistem kendali versi sebagai sumber utamanya, telah dikembangkan Hindle (2010) dengan sebutan pemulihan proses perangkat lunak, dan hasilnya dipetakan kembali ke model proses perangkat lunak yang baku.

**Untuk 3.2.1, alinea kriteria:**

> Penilaian terhadap model kandidat dilakukan pada tiga lapis. Lapis pertama memeriksa apakah prasyarat penerapan model terpenuhi menurut sumber yang mendefinisikannya. Lapis kedua memeriksa kesesuaian model dengan faktor situasional pengembangan, dengan mengacu pada kerangka acuan faktor situasional yang disusun Clarke dan O'Connor (2012), yang memuat delapan klasifikasi dan empat puluh empat faktor yang memengaruhi proses pengembangan perangkat lunak. Lapis ketiga memeriksa ketersediaan bukti, yaitu apakah jejak pelaksanaan model tersebut benar-benar terdapat pada artefak pengembangan yang tersedia. Lapis ketiga bersifat menentukan pada penelitian ini, karena model yang menuntut artefak yang tidak pernah dibuat tidak dapat disusun kembali, melainkan hanya dapat diandaikan.

**Untuk 3.2.1, alinea faktor situasional:**

> Berdasarkan kerangka Clarke dan O'Connor (2012), pengembangan modul pelacakan progres konstruksi pada PodoRukun Track memiliki ciri situasional sebagai berikut. Pada klasifikasi Requirements, faktor changeability dan emergent keduanya tinggi, ditunjukkan oleh sejumlah perubahan aturan bisnis yang diterapkan lalu dibatalkan pada riwayat pengembangan. Pada klasifikasi Personnel, faktor team size sangat kecil, karena modul yang diteliti dikerjakan satu orang. Pada klasifikasi Application, faktor development phase menunjukkan bahwa sistem telah berada pada tahap operasional, bukan tahap pembangunan. Pada klasifikasi Organisation, faktor maturity rendah, karena pengembangan berlangsung tanpa proses yang dibakukan dan tanpa artefak proses yang terdokumentasi.

**Untuk 3.2.1, alinea RAD:**

> Rapid Application Development tidak dipilih meskipun sama-sama bersifat iteratif dan sama-sama melibatkan pengguna. Yang membedakan keduanya bukan sifat iterasinya, melainkan perangkat yang dituntut Rapid Application Development, yaitu pemecahan sistem menjadi modul yang dikerjakan beberapa tim secara bersamaan, penetapan kotak waktu penyerahan yang tegas, serta pembakuan peran pengguna di dalam pengambilan keputusan rancangan [SUMBER RAD]. Ketiganya tidak terdapat pada riwayat pengembangan modul yang diteliti. Modul tersebut dikerjakan satu orang, jarak antarkelompok kegiatan pengembangannya tidak beraturan, dan akun panel admin digunakan bersama tanpa pencatatan identitas pemakai sehingga pembakuan peran pengguna tidak dapat dilakukan. Karena penelitian ini menyusun kembali tahapan berdasarkan bukti, pemilihan Rapid Application Development akan menuntut pengandaian atas proses yang tidak pernah dijalankan.

**Untuk 2.2.5, alinea syarat keluar iterasi:**

> Iterasi pada metode Prototyping tidak berlangsung tanpa batas. Pressman (2010, hlm. 43–44) menyatakan bahwa iterasi berlangsung selagi prototipe disetel untuk memenuhi kebutuhan para pemangku kepentingan, sehingga iterasi berakhir ketika kebutuhan tersebut telah terpenuhi. Pressman (2010, hlm. 44) juga menegaskan bahwa aturan penerapan metode ini harus ditetapkan sejak awal, termasuk kesepakatan mengenai kedudukan prototipe yang dibangun. Syarat berakhirnya iterasi tersebut ditunjukkan sebagai cabang keluar pada Gambar 2.1.

### 8.3 Tabel perbandingan untuk naskah

Usulan **Tabel 2.6 Perbandingan model proses perangkat lunak dan dasar pemilihannya** — enam baris, empat kolom:

| Model proses | Prasyarat penerapan | Keadaan pengembangan PodoRukun Track | Putusan |
|---|---|---|---|

Isi baris diambil dari bagian 5 dokumen ini. Kolom ketiga wajib menunjuk bukti, bukan menyatakan pendapat.

---

## 9. Yang masih kurang

| Hal | Keadaan | Tindakan |
|---|---|---|
| **Sumber RAD** | **Belum ada.** Pressman edisi 7 tidak memuat RAD. Tanpa ini, alinea RAD pada 8.2 tidak dapat diselesaikan. | Prioritas utama. Urutan kelayakan: (1) Kendall dan Kendall, *Systems analysis and design*, memuat empat fase RAD versi Martin, buku wajib banyak prodi Sistem Informasi sehingga besar kemungkinan ada di perpustakaan; (2) Beynon-Davies dkk. (1999), *European Journal of Information Systems*, 8(3), hlm. 211–223, tujuh studi kasus proyek RAD, tidak terbuka sehingga perlu akses perpustakaan universitas; (3) Martin (1991), sumber aslinya. |
| Clarke dan O'Connor (2012) | **Sudah ada** di `Referensi/Daftar Pustaka/Proposal/` | — |
| Hindle (2010) | **Sudah ada** di `Referensi/Daftar Pustaka/Proposal/` | — |
| Gambar 2.1 | **Berkas penggantinya sudah siap** di `Proposal/Gambar/`, diambil langsung dari Pressman (2010, hlm. 43) pada 600 dpi | Sisipkan ke naskah menggantikan gambar buatan sendiri, dengan keterangan `Sumber: Pressman (2010, hlm. 43)`. Label gambar masih berbahasa Inggris sesuai aslinya — perlu diputuskan apakah dibiarkan |
| Gambar 3.1 | Belum ada gerbang keputusan iterasi | Tambahkan gerbang keputusan dua jalur. Gambar ini konstruksi peneliti sendiri, jadi boleh digambar sendiri |
| Penomoran ulang 2.2.x | Belum | Ikut dikerjakan saat subbab baru disisipkan |
| Rekonstruksi iterasi gabungan | Belum | Dikerjakan pada tahap penelitian, bukan di proposal |

**Risiko yang tersisa.** Seluruh bangunan argumen ini bertumpu pada satu hal: **posisi rekonstruktif harus dinyatakan terbuka dan konsisten di seluruh naskah**. Kalau di satu tempat naskah masih berbunyi seolah-olah metode dipilih untuk memandu pengembangan, lapis ketiga runtuh dan pemilihan kembali jadi selera. Sebelum naskah diserahkan, seluruh kalimat yang menyangkut pemilihan metode harus diperiksa terhadap hal ini.
