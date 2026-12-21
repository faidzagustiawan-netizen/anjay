# BAB 2 LANDASAN KEPUSTAKAAN

<!--
Draf 20 Desember 2026: telaah revisi batch 2 (Bimbingan/Telaah Revisi Batch 2.md); Tabel 2.2 baru, nomor tabel sesudahnya bergeser satu.
Draf 6 Desember 2026: keadaan kasus 7 dan Tabel 2.2 baris incremental disesuaikan dengan analisis kebutuhan per inkremen.
Draf 13, 9 November 2026: subbab baru 2.2.5 Design Science Research dan Strategi Evaluasi (dasar 3.1); subbab SDLC sampai UAT bergeser menjadi 2.2.6-2.2.14.
Draf 12, 9 November 2026: 2.2.13 dipadatkan agar akhir bab tidak menyisakan halaman setengah kosong (R18).
Draf 11, 8 November 2026: 2.1 diganti seluruhnya (disusun per keputusan rancangan, sumber internasional; lihat komentar 2.1).
Mary, Asrofi, Wantah, Dewi dikeluarkan dari 2.1 dan Daftar Referensi.
Draf 10, 8 November 2026: penugasan staf per proyek dikeluarkan (Tabel 2.1 baris Majid dan penelitian ini, 2.1, 2.2.3, 2.2.10).
Draf 9, 8 November 2026: 2.2.7 ditambah analisis tematik (Braun dan Clarke, 2006, hlm. 79, 82, 83-84, 87)
sebagai teknik analisis data wawancara untuk RM 1 (kondisi dan faktor penyebab).
Draf 8, 8 November 2026: judul baru (modul pengelolaan aktivitas pengguna); penutup 2.1 dan pengantar 2.2 menyebut nama modul.
Draf 7, 4 November 2026: alasan pendekatan berorientasi objek (2.2.10, Pressman 7.1); V(G) sebagai batas atas dan simpul predikat dua sisi keluar atau lebih (2.2.11).
Draf 6, 4 November 2026: Kim, et al. (2020) dipindah dari pembuka Bab 1 ke 2.2.3; notasi yang tidak dipakai gambar mana pun dibuang
(intermediate event, parallel gateway, data object, data store; include, extend, generalisasi use case); admin ditegaskan sebagai peran akun.
Draf 4, 29 Oktober 2026. Struktur 2.1 Penelitian Terdahulu dan 2.2 Landasan Teori (2.2.1-2.2.12); judul subbab
menyebut nama teori. Subbab Penilaian Kemampuan Pengendalian (NIST SP 800-53A) dilebur ke 2.2.3 dan 2.2.4.
Kolom pemulihan pada Tabel 2.1 dihapus; penghapusan sementara dibahas di dalam 2.2.4. Tambah 2.2.1 profil objek
(Panduan Tabel 3.1: Bab 2 memuat konteks masalah) dan 2.2.10.2 Use Case Scenario.
30 Oktober 2026: tambah 2.2.9 Heuristic Process Redesign sebagai metode perumusan solusi (setara BPI pada proposal
Nabil); UML dan pengujian bergeser ke 2.2.10-2.2.13; black box ditegaskan satu pengujian dengan dua teknik.
Draf 3: revisi teori Bu Faiz no. 2-6, 10, 11; sitasi tanpa nomor halaman (revisi penulisan no. 10).
Halaman sumber (untuk pengecekan, tidak ditulis di naskah): Pressman (2010) 39-45 model proses, 41-42 incremental,
76 dan 83 XP dan Scrum, 450-451 V&V, 468 uji penerimaan, 498 EP dan BVA, 762-763 evolusi;
McLeod dan Schell (2007; terjemahan 2008) 203-208 RAD; Dumas, et al. (2018) 17, 21, 165-172, 229, 297; OMG (2013) 25-26;
OMG (2017) 639-640; NIST (2020) 22, 36, 67, 132; NIST (2022) 11-12, 31; ISTQB (2019) 8, 15-16, 20; Pressman (2010) 220-221 FURPS.
30 Oktober 2026: tabel notasi BPMN (OMG 2013 Tabel 7.1 hlm. 26-27), use case (OMG 2017 hlm. 681-686),
class (hlm. 144, 237, 242-244, 81), sequence (hlm. 614, 619, 625, 637), tujuan UML (hlm. 43), hukum Lehman
(Pressman pdf hlm. 791) sudah dicek ke PDF.
Dicek ke PDF 4 November 2026 (nomor = halaman PDF): (b) lima aktivitas kerangka proses, Pressman pdf 90;
(c) domain expert pdf 185, daur dan persetujuan pdf 186, arah maju dan mundur serta bagian terstruktur dan bebas
pdf 193-194 (tercetak 169-170), Dumas bab 5; (d) tiga kelompok pertanyaan bebas konteks, Pressman pdf 156-157;
(e) white box pdf 514; (j) V(G) = E - N + 2 dan V(G) = P + 1, simpul predikat "two or more edges", jalur independen,
V(G) sebagai batas atas, Pressman pdf 516-517; (f) Fedianto hlm. 2 dan 5 (basic path, flowgraph, cyclomatic complexity);
(h) AC-5 dua langkah, NIST (2020) pdf 63; terstruktur vs berorientasi objek, Pressman pdf 215 (tercetak 186).
Sudah dicek 30 Oktober 2026: (i) Dumas bab 8.2.3 hlm. 315-316 dan Lampiran A hlm. 501-507; (g) templat Cockburn (Pressman pdf 165).
MASIH PERLU DICEK: (a) definisi SDLC di McLeod dan Schell (foto halaman di arsip v1).
Catatan AC-5 (pdf 63): diskusi kontrol menganjurkan pengelola kendali akses tidak sekaligus mengelola fungsi *log* aktivitas;
pada penelitian ini pengawas memegang keduanya (Tabel 4.7). Siapkan sebagai keterbatasan.
Fakta 2.2.1 berasal dari kode sistem (schema.js, folder modules) dan Bab 1, bukan dari pustaka.
-->

Bab ini memuat penelitian terdahulu dan landasan teori yang dipakai pada analisis, perancangan, dan pengujian.

## 2.1 Penelitian Terdahulu

<!--
Usulan pengganti 2.1, 8 November 2026 (revisi 3: sumber utama 2021 ke atas). Belum dipasang ke Draf Bab 2.
Prinsip: setiap keputusan rancangan didukung penelitian bereputasi. Sumber utama terbit 2021 ke atas
(Parameter Penilaian Ujian v2, Kriteria 1: literatur 5 tahun terakhir); sumber lama hanya pendamping
karena datanya belum tergantikan. Komposisi: 9 dari 12 sumber terbit 2021 ke atas.
Penelitian berobjek perumahan (Majid, Herdiansah) hanya disebut di paragraf celah sebagai konteks objek.

DASAR SETIAP KLAIM (semua sudah dicek ke PDF di Referensi/PDF; nomor = halaman tercetak):
- Song, et al. (2019), Proc. ACM HCI 3(CSCW) art. 83. [pendamping] Survei N = 98 (83:5) dan N = 288 (83:14).
  83:9-83:10: semua aksi melekat pada satu akun sehingga sulit membedakan siapa melakukan apa; contoh P8:
  informasi keliru dimasukkan ke akun keuangan dan pelakunya tidak dapat dipastikan. 83:11: kesalahan kecil,
  termasuk menghapus berkas orang lain tanpa sengaja, sulit dideteksi dan dibatalkan.
- Moh, et al. (2024), SOUPS, hlm. 219-220 (sudah dicek sesi sebelumnya).
- Groll, Fuchs dan Pernul (2025), ACM Computing Surveys 57(7) art. 180. 180:1: pemisahan tugas mencegah kecurangan;
  180:2: pemisahan tugas juga mencegah pengguna membuat kesalahan proses dan melanggar kebijakan.
- Kim, et al. (2025), International Journal of Accounting Information Systems 56: 100725. hlm. 1: pengendalian
  membantu mencegah, mendeteksi, dan menanggapi kesalahan atau kecurangan; pemisahan tugas menurut AICPA.
  hlm. 3: peran adalah sekumpulan hak (privilege). JANGAN pakai hlm. 2 (peluang naik seiring besar organisasi),
  karena PodoRukun kecil.
- Renaud, et al. (2024), Information & Management 61: 103877. hlm. 1: orang dalam menyebabkan pelanggaran
  secara tidak sengaja maupun sengaja. hlm. 4: survei 154 eksekutif (C-suite). hlm. 10 (C2 fallible): manusia
  pasti berbuat salah (slip, misalnya menekan tombol yang salah; lapse), dan pelatihan tidak akan pernah
  mencegahnya. hlm. 11: hak akses minimum sebagai pertahanan terbaik; tindakan teknis pengendalian akses
  penting; strategi untuk mencegah (sebelum) atau meredam dan memulihkan (sesudah).
- Padayachee (2016), DSS 92: 47-56. [pendamping] Delphi, 23 pakar (hlm. 50). Tabel 1 hlm. 51: least privilege
  91%, pemisahan tugas 73%, kendali akses lebih rinci 73%, RBAC 64%. CATATAN: pemantauan 36% dan audit trail
  tamperproof 9% pada kategori "increase the risk" (hlm. 52); jangan klaim log sebagai penangkal.
- Ullah, et al. (2024), Heliyon 10: e34407. hlm. 1: tanpa jejak audit akses muncul celah akuntabilitas, perubahan
  data tanpa izin terjadi tanpa terdeteksi; sistem rentan penyalahgunaan yang disengaja maupun tidak; pengguna
  dapat mengubah atau menghapus data tanpa dapat ditelusuri ke pengubahnya (hlm. 1-2). hlm. 2: perlu dicatat
  siapa, peran, kapan, aksi apa, termasuk penambahan, pengeditan, koreksi, dan penghapusan. HANYA bagian masalah
  yang dipakai; solusi blockchain dan studi kasus fiktif (hlm. 2) tidak disitir.
- Adler-Milstein, et al. (2020), J. Biomedical Informatics 101: 103343. [pendamping] hlm. 1: log mencatat siapa,
  aksi apa, kapan. hlm. 2: standar log sempit sehingga isi log berbeda antar sistem.
- Marco-Pérez, et al. (2026), ACM Computing Surveys 58(7) art. 174 (terbitan Jan 2026). 174:1: metafora tempat
  sampah. 174:4-174:5: penghapusan logis menandai data tidak berlaku, tetapi data masih tersimpan dan dapat
  dipulihkan.
- Ayala-Rivera, Portillo-Dominguez dan Pasquale (2024), Journal of Systems and Software 216: 112144. hlm. 1: regulasi pelindungan data
  menuntut organisasi mengembangkan sistem yang ada agar memuat kendali teknis; pelanggaran data pribadi mencakup
  perusakan, kehilangan, atau perubahan yang tidak disengaja. hlm. 2: pendekatan SoCo menyisipkan kendali pada
  diagram sekuens tahap perancangan; dievaluasi pada FenixEdu, 285 alur data. hlm. 7 (Tabel 2): kendali Logging
  untuk perubahan data, operasi sensitif, kegagalan akses; contoh mencatat semua perubahan pengguna pada data
  mahasiswa. hlm. 8 (Tabel 3): RBAC dan kebijakan masa simpan. hlm. 13 (Tabel 4): kurang akuntabilitas diatasi
  database auditing; akses tanpa izin diatasi RBAC.

DIKELUARKAN pada revisi 3 (diganti sumber 2021+): Boxwala 2011 (diganti Renaud, Groll, Kim), King dan Williams
2012 (diganti Ullah), da Cruz 2003 (diganti Ayala-Rivera). Wang 2019 sudah dikeluarkan sejak revisi 2.

KUARTIL: cek manual di scimagojr.com sebelum menyebut "Q1" saat bimbingan. Heliyon perlu dicek khusus
(jurnal akses terbuka multidisiplin). Proc. ACM HCI dan SOUPS: prosiding.

CELAH SUMBER YANG MASIH TERBUKA:
- Nilai lama dan nilai baru pada catatan log belum didukung langsung. Dasar terdekat: Ullah hlm. 2 (perubahan
  data harus dicatat) dan Ayala-Rivera hlm. 7 (mencatat semua perubahan pada data), ditambah NIST AU-3 di 2.2.4.
-->

Penelitian terdahulu ditelaah sebagai dasar setiap keputusan rancangan modul pengelolaan aktivitas pengguna, yaitu akun per staf, pembatasan fitur per peran, *log* aktivitas, pemulihan data terhapus, dan pengembangan pada sistem yang sudah berjalan. Setiap keputusan didukung penelitian yang menunjukkan bahwa masalah serupa terjadi di organisasi lain beserta pengendalian yang dipakai untuk mengatasinya. Ringkasan penelitian dan implikasinya ditunjukkan pada Tabel 2.1.

**Tabel 2.1 Penelitian terdahulu sebagai dasar keputusan rancangan**

| Keputusan rancangan | Penelitian | Objek dan metode | Temuan yang dipakai | Implikasi bagi penelitian ini |
|---|---|---|---|---|
| Akun per staf | Moh, et al. (2024)<br>*Understanding how people share passwords* | 300 responden; survei | Banyak sistem dirancang dengan anggapan satu akun dipakai satu orang, padahal berbagi akun lazim | Akun per staf harus tetap mudah dipakai agar staf tidak kembali berbagi akun |
| | Song, et al. (2019)<br>*Normal and easy: account sharing practices in the workplace* | Pekerja di berbagai tempat kerja; dua survei (98 dan 288 responden) | Semua aksi pada akun bersama melekat pada satu akun sehingga pelaku kesalahan input tidak dapat dipastikan | Akun admin bersama diganti akun per staf |
| Pembatasan fitur per peran | Renaud, et al. (2024)<br>*VISTA: an inclusive insider threat taxonomy, with mitigation strategies* | Tinjauan literatur ancaman orang dalam dan survei 154 eksekutif | Kesalahan manusia, seperti menekan tombol yang salah, tidak dapat dicegah dengan pelatihan; hak akses minimum dan pengendalian akses secara teknis menjadi pertahanan utama | Pembatasan dilakukan di sistem, bukan hanya lewat aturan kerja |
| | Groll, Fuchs dan Pernul (2025)<br>*Separation of duty in information security* | Tinjauan literatur pemisahan tugas pada keamanan informasi | Pemisahan tugas mencegah kecurangan sekaligus kesalahan proses dan pelanggaran kebijakan | Hak setiap peran dibatasi pada fitur bidangnya |
| | Kim, et al. (2025)<br>*Segregation of duties in accounting systems: a framework* | Kerangka pemisahan tugas pada sistem akuntansi | Pengendalian membantu mencegah, mendeteksi, dan menanggapi kesalahan atau kecurangan; peran merupakan sekumpulan hak | Matriks hak akses disusun sebagai kumpulan hak per peran |
| | Padayachee (2016)<br>*An assessment of opportunity-reducing techniques in information security: an insider threat perspective* | 23 pakar keamanan informasi; teknik Delphi | Hak akses minimum dinilai paling efektif (91%), disusul pemisahan tugas (73%) dan kendali akses berbasis peran (64%) | Hak akses minimum, pemisahan tugas, dan kendali akses berbasis peran dipakai bersama |
| *Log* aktivitas | Ullah, et al. (2024)<br>*Blockchain-enabled EHR access auditing: enhancing healthcare data security* | Sistem rekam medis elektronik; perancangan dan evaluasi *log* akses | Tanpa *log* aktivitas, perubahan dan penghapusan data tidak dapat ditelusuri ke pelakunya; catatan perlu memuat pelaku, peran, waktu, dan aksi | Setiap perubahan dan penghapusan data dicatat beserta pelakunya |
| | Adler-Milstein, et al. (2020)<br>*EHR audit logs: a new goldmine for health services research?* | Kajian pemanfaatan *log* rekam medis elektronik | Isi *log* berbeda antarsistem karena standarnya sempit | Isi catatan ditetapkan sejak analisis kebutuhan |
| Pemulihan data terhapus | Marco-Pérez, et al. (2026)<br>*The many faces of data deletion: on the significance and implications of deleting data* | Tinjauan istilah dan teknologi penghapusan data | Penghapusan logis menandai data tidak berlaku tanpa memusnahkannya sehingga data masih dapat dipulihkan | Penghapusan progres, foto, dan pembayaran diubah menjadi penghapusan logis selama masa simpan |
| | Song, et al. (2019)<br>*Normal and easy: account sharing practices in the workplace* | Lihat di atas | Pada akun bersama, kesalahan seperti menghapus berkas orang lain sulit dideteksi dan dibatalkan | Penghapusan perlu dapat ditelusuri dan dibatalkan |
| Pengembangan pada sistem berjalan | Ayala-Rivera, Portillo-Dominguez dan Pasquale (2024)<br>*GDPR compliance via software evolution: weaving security controls in software design* | Aplikasi akademik sumber terbuka (285 alur data); studi kasus | Kendali *logging*, kendali akses berbasis peran, dan kebijakan masa simpan dapat disisipkan ke rancangan sistem yang sudah ada | Modul ditambahkan ke PodoRukun Track yang sudah berjalan, dirancang lewat diagram sekuens |

Keputusan pertama adalah mengganti akun admin bersama dengan akun per staf. Moh, et al. (2024) dan Song, et al. (2019) menunjukkan bahwa berbagi akun lazim terjadi dan membuat pelaku suatu aksi sulit dibedakan. Salah satu responden Song, et al. (2019) melaporkan informasi keliru yang dimasukkan ke akun keuangan tanpa dapat dipastikan siapa pelakunya. Kedua penelitian menunjukkan bahwa masalah akun admin bersama pada PodoRukun Track juga terjadi di organisasi lain, dan bahwa akun per staf perlu tetap mudah dipakai agar staf tidak kembali berbagi akun.

Keputusan kedua adalah membatasi fitur yang dapat dipakai setiap peran. Renaud, et al. (2024) menjelaskan bahwa manusia pasti berbuat salah, misalnya menekan tombol yang salah, dan pelatihan tidak akan pernah sepenuhnya mencegahnya. Karena itu, hak akses minimum dan pengendalian akses secara teknis menjadi pertahanan utama. Groll, Fuchs dan Pernul (2025) dan Kim, et al. (2025) menambahkan bahwa pemisahan tugas dan pembagian hak per peran tidak hanya mencegah kecurangan, tetapi juga kesalahan proses. Penilaian pakar dalam Padayachee (2016) sejalan dengan temuan tersebut. Pada PodoRukun Track, masalah yang dilaporkan berupa kesalahan input dan penghapusan, bukan kecurangan. Karena itu, hak setiap peran dibatasi pada fitur bidangnya melalui sistem, bukan hanya melalui aturan kerja.

Keputusan ketiga adalah mencatat setiap perubahan dan penghapusan data dalam *log* aktivitas. Ullah, et al. (2024) menunjukkan bahwa tanpa *log* aktivitas, pengguna dapat mengubah atau menghapus data tanpa dapat ditelusuri ke pelakunya, baik disengaja maupun tidak. Catatan yang dibutuhkan mencakup pelaku, perannya, waktu, dan aksi yang dilakukan, termasuk penambahan, pengeditan, dan penghapusan. Adler-Milstein, et al. (2020) mencatat bahwa standar isi *log* masih sempit, sehingga isi *log* berbeda antarsistem. Karena itu, isi catatan *log* aktivitas pada penelitian ini ditetapkan sejak analisis kebutuhan.

Keputusan keempat adalah membuat penghapusan data dapat dipulihkan. Song, et al. (2019) menemukan bahwa pada akun bersama, kesalahan seperti menghapus berkas orang lain tanpa sengaja sulit dideteksi dan dibatalkan. Marco-Pérez, et al. (2026) membedakan penghapusan yang dapat dipulihkan dan yang tidak. Penghapusan logis menandai data sebagai tidak berlaku dan tidak dapat diakses, tetapi data masih tersimpan sehingga dapat dipulihkan. Pada PodoRukun Track, penghapusan progres, foto, dan pembayaran selama ini berlangsung permanen. Penelitian ini mengubahnya menjadi penghapusan logis yang dapat dipulihkan selama masa simpan.

Keputusan kelima adalah menambahkan modul pada sistem yang sudah berjalan, bukan membangun sistem baru. Ayala-Rivera, Portillo-Dominguez dan Pasquale (2024) menunjukkan bahwa regulasi pelindungan data menuntut organisasi mengembangkan sistem yang ada agar memuat kendali teknis. Dalam studi kasus pada aplikasi akademik sumber terbuka, kendali *logging*, kendali akses berbasis peran, dan kebijakan masa simpan disisipkan ke rancangan sistem melalui diagram sekuens. Ketiga kendali tersebut sejalan dengan isi modul pada penelitian ini. Temuan ini mendasari penambahan modul pada PodoRukun Track yang sudah berjalan.

Penelitian dengan objek yang sama, yaitu sistem pemantauan pembangunan perumahan, dibandingkan dengan penelitian ini pada Tabel 2.2.

**Tabel 2.2 Perbedaan dengan penelitian sistem pembangunan perumahan**

| Penelitian | Sistem yang dihasilkan | Perbedaan dengan penelitian ini |
|---|---|---|
| Wanita, et al. (2023) | Sistem baru berbasis web untuk laporan, dokumentasi, dan progres pembangunan dengan empat aktor | Membangun sistem baru; pencatatan perubahan data dan pemulihan data terhapus tidak dibahas |
| Herdiansah, et al. (2025) | Sistem baru berbasis web untuk penjadwalan dan laporan pembangunan unit rumah | Membangun sistem baru; akun bersama dan pencatatan perubahan data tidak dibahas |
| Suharso dan Rahman (2026) | Sistem baru berupa dasbor penjualan dan konstruksi perumahan dengan model *incremental* | Model prosesnya sama, tetapi pencatatan perubahan data dan pemulihan data terhapus tidak dibahas |
| Majid, Santoso dan Siswanto (2026) | Sistem baru dengan kendali akses berbasis peran, verifikasi laporan, dan riwayat laporan | Pencatatan nilai lama dan nilai baru serta pemulihan data terhapus tidak dijelaskan |

Tabel 2.2 menunjukkan bahwa keempat penelitian tersebut membangun sistem baru, sedangkan penelitian ini mengembangkan sistem yang sudah berjalan. Majid, Santoso dan Siswanto (2026) paling dekat dengan penelitian ini karena sudah menerapkan kendali akses berbasis peran dan menyediakan riwayat laporan. Sebagian besar penelitian pada Tabel 2.1 membahas satu jenis pengendalian. Ayala-Rivera, Portillo-Dominguez dan Pasquale (2024) memadukan tiga kendali, tetapi studi kasusnya adalah aplikasi akademik, bukan sistem perusahaan pengembang perumahan. Karena itu, penelitian ini menggabungkan akun per staf, pembatasan fitur per peran, *log* aktivitas, dan pemulihan data sebagai satu modul pengelolaan aktivitas pengguna pada sistem yang sudah berjalan di perusahaan pengembang perumahan.

## 2.2 Landasan Teori

Landasan teori memuat konteks objek penelitian, konsep pengendalian yang menjadi dasar modul pengelolaan aktivitas pengguna, yaitu RBAC dan *log* aktivitas, metodologi penelitian dan model proses pengembangan, teknik pengumpulan dan analisis data, notasi pemodelan, atribut kualitas perangkat lunak, dan teknik pengujian.

### 2.2.1 Profil PT PodoRukun

PT PodoRukun adalah perusahaan induk dari tiga anak perusahaan yang bertindak langsung sebagai pengembang perumahan. Dalam naskah ini, ketiga anak perusahaan disamarkan menjadi Perusahaan A, B, dan C. Setiap anak perusahaan memiliki tim teknis yang mengawasi pembangunan di lapangan dan bagian layanan pelanggan (*customer service*, CS) yang melayani pembeli, sedangkan pengawas di perusahaan induk memantau ketiganya.

PodoRukun Track adalah sistem informasi yang dipakai ketiga anak perusahaan untuk menyampaikan perkembangan pembangunan dan pembayaran unit kepada pembeli. Sistem terdiri atas tiga bagian, yaitu layanan *backend* yang dibangun dengan Fastify dan PostgreSQL, panel admin berbasis *website* yang dibangun dengan React untuk staf perusahaan, serta aplikasi bergerak bagi pembeli. Modul yang tersedia antara lain proyek dan klaster, unit, progres pembangunan, dokumentasi foto, pembayaran, serah terima, notifikasi, dan catatan *log* aktivitas. Kode sistem mendefinisikan peran *super admin*, *admin*, *direksi*, *owner*, dan *customer* (pembeli), tetapi seluruh staf operasional memakai peran *admin*. Pemetaan peran tersebut ke peran usulan ditunjukkan pada Tabel 4.6. Penelitian ini melakukan pengembangan lanjut pada layanan *backend* dan panel admin, sedangkan aplikasi pembeli berada di luar lingkup penelitian.

### 2.2.2 Pengembangan Lanjut Sistem Informasi

Perangkat lunak yang dipakai dalam lingkungan nyata harus terus diadaptasi, dan fungsinya harus terus bertambah agar pengguna tetap puas (Lehman, 1997 disitasi dalam Pressman, 2010). Perubahan perangkat lunak dapat mencakup pemindahan ke platform baru, penyesuaian terhadap perubahan teknologi, dan peningkatan untuk memenuhi kebutuhan baru pengguna (Osborne dan Chikofsky, 1990 disitasi dalam Pressman, 2010). Dalam penelitian ini, peningkatan semacam ini disebut pengembangan lanjut.

Lehman dan rekan-rekannya merumuskan hukum evolusi perangkat lunak dari pengamatan terhadap sistem tipe E, yaitu perangkat lunak yang diterapkan dalam konteks komputasi dunia nyata sehingga terus berevolusi (Lehman, 1997 disitasi dalam Pressman, 2010). Empat hukum berikut berkaitan langsung dengan pengembangan lanjut.

1. Hukum perubahan berkelanjutan (*continuing change*), yaitu sistem tipe E harus terus diadaptasi agar tidak makin kurang memuaskan.
2. Hukum pertumbuhan berkelanjutan (*continuing growth*), yaitu isi fungsional sistem harus terus bertambah untuk menjaga kepuasan pengguna selama masa pakainya.
3. Hukum kompleksitas yang meningkat (*increasing complexity*), yaitu kompleksitas sistem bertambah selama berevolusi kecuali ada upaya untuk menjaga atau menguranginya.
4. Hukum kualitas yang menurun (*declining quality*), yaitu kualitas sistem akan tampak menurun kecuali sistem dipelihara dengan cermat dan disesuaikan dengan perubahan lingkungan operasionalnya.

Pressman (2010) menggambarkan bahwa setelah perangkat lunak diserahkan, pengembang segera menerima laporan kesalahan, permintaan penyesuaian dengan kebutuhan lingkungan pengguna, dan permintaan peningkatan dari kelompok pengguna yang baru melihat manfaat sistem. PodoRukun Track termasuk sistem tipe E karena dipakai dalam proses bisnis perusahaan. Kelemahan pengendalian akses dan *log* aktivitas pada sistem ini pun diketahui dari pemakaiannya oleh tim teknis dan CS (Lampiran A, butir A4.1 dan A4.3). Karena itu, penelitian ini termasuk peningkatan fungsi pada sistem yang sedang berjalan.

Berbeda dengan membangun sistem baru, pengembangan lanjut harus menjaga fungsi yang sudah berjalan. Pengujian yang pernah dilakukan atas fungsi lama perlu dijalankan ulang untuk memastikan perubahan tidak menimbulkan efek samping (Pressman, 2010). Hukum kompleksitas yang meningkat juga menuntut agar fitur baru dirancang menyatu dengan struktur yang ada, bukan ditambahkan secara terpisah.

### 2.2.3 *Role-Based Access Control* (RBAC)

National Institute of Standards and Technology (NIST) Special Publication (SP) 800-53 Rev. 5 memuat katalog kontrol keamanan dan privasi bagi sistem informasi (NIST, 2020). Setiap kontrol diberi kode berupa singkatan kelompok kontrol dan nomor urut, misalnya AC (*Access Control*), AU (*Audit and Accountability*), dan IA (*Identification and Authentication*). Tiga kontrol dari katalog tersebut, yaitu identitas unik, pemisahan tugas, dan hak minimum, menjadi dasar pengendalian akses pada penelitian ini. Identitas unik ditegakkan melalui akun perorangan, sedangkan pemisahan tugas dan hak minimum ditegakkan melalui kendali akses berbasis peran yang menjadi pokok subbab ini.

Menurut NIST (2020), kontrol identitas unik (IA-2) menetapkan bahwa setiap pengguna diidentifikasi secara unik. Penyempurnaan kontrol pengelolaan akun, yaitu AC-2(9), membatasi pemakaian akun bersama pada syarat yang ditetapkan organisasi karena akun tersebut mengurangi akuntabilitas. Pengguna akun bersama cenderung mengorbankan keamanan demi kemudahan akses (Moh, et al., 2024). Kontrol pemisahan tugas (AC-5) membagi kewenangan atas suatu proses kepada lebih dari satu orang sehingga tidak ada satu orang pun yang dapat menyelesaikan sendiri proses yang rawan kecurangan. Konsep ini berasal dari sistem akuntansi, tempat pemisahan tugas (*segregation of duties*) mencegah kecurangan dengan mempersempit peluang kolusi, dan masalah pada pemisahan tugas sering menjadi salah satu penyebab lemahnya pengendalian internal (Kim, et al., 2020). Pemisahan ini dilakukan dengan dua langkah, yaitu mengidentifikasi tugas yang harus dipisahkan, lalu menetapkan otorisasi akses yang menegakkan pemisahan tersebut. Kontrol hak minimum (AC-6) pada katalog yang sama membatasi pengguna hanya pada akses yang diperlukan untuk tugasnya (NIST, 2020).

Kendali akses berbasis peran (*role-based access control*, RBAC) menempatkan peran sebagai perantara antara pengguna dan izin sehingga izin tidak diberikan langsung kepada pengguna (Groll, Fuchs dan Pernul, 2025). Peran merupakan sekumpulan hak (Kim, et al., 2025), sedangkan izin adalah hak untuk menjalankan suatu aksi atas data atau fitur tertentu. Pemisahan tugas dan hak minimum ditegakkan dengan menetapkan daftar izin setiap peran. Pengguna dalam bagian yang sama dapat memiliki izin berbeda, misalnya satu pengguna boleh membuat pesanan pembelian tetapi tidak boleh mengubahnya, sedangkan pengguna lain boleh melakukan keduanya (Yuricha dan Phan, 2023). Pada sistem informasi, pembagian izin ini dituangkan dalam matriks hak akses yang membatasi aksi setiap peran sesuai bidang tugasnya.

Survei yang merujuk daftar Top 10 tahun 2021 dari Open Web Application Security Project (OWASP) melaporkan bahwa kendali akses yang rusak (*broken access control*) menempati urutan pertama (Anas, Elgamal dan Youssef, 2024). OWASP Foundation (2021) dalam *Application Security Verification Standard* (ASVS) versi 4.0.3 memuat persyaratan bahwa kendali akses ditegakkan di sisi peladen (*server*), mengikuti hak minimum, dan tetap aman ketika terjadi galat. Standar yang sama juga memuat persyaratan bahwa setiap operasi buat, baca, ubah, dan hapus terlindung dari akses ke data milik pihak lain (persyaratan 4.1.1, 4.1.3, 4.1.5, dan 4.2.1). Nomor persyaratan pada naskah ini mengikuti versi tersebut. Persyaratan ini menjadi sumber kasus uji matriks hak akses dan kasus uji pembatasan data per perusahaan yang sudah ada pada sistem lama.

### 2.2.4 *Log* Aktivitas

*Log* aktivitas adalah catatan kronologis mengenai pelaku, tindakan, waktu, dan hasil setiap kejadian. Kontrol isi catatan kejadian (AU-3) menetapkan bahwa setiap catatan memuat jenis kejadian, waktu, tempat, sumber, hasil, dan identitas pihak yang terlibat (NIST, 2020). Unsur yang dipakai dan tidak dipakai pada penelitian ini dijelaskan pada subbab 3.8. OWASP Foundation (2021) menambahkan bahwa kegagalan kendali akses juga harus dicatat, setiap catatan harus cukup untuk menelusuri urutan kejadian, dan catatan harus terlindung dari akses serta perubahan yang tidak sah (persyaratan 7.1.3, 7.1.4, dan 7.3.3). Catatan *log* aktivitas yang disimpan dengan cara biasa rentan dimanipulasi sehingga integritasnya hilang (Regueiro, et al., 2021). Karena itu, catatan *log* aktivitas perlu dilindungi agar tidak dapat diubah atau dihapus melalui aplikasi. Kontrol AU-3 tidak menyebut nilai lama dan nilai baru. Penelitian ini menambahkan keduanya sebagai keputusan rancangan karena data yang tertimpa pada sistem lama tidak dapat diketahui lagi (Lampiran A, butir A4.3). Dengan nilai lama dan nilai baru, data yang keliru dapat ditelusuri dan dikembalikan.

Nilai lama pada *log* aktivitas dipakai untuk menelusuri dan mengisikan kembali data yang berubah, sedangkan data yang terhapus dipulihkan melalui penghapusan sementara. Penghapusan sementara (*soft delete*) membuat data tidak lagi tampil dan tidak dihitung, tetapi tetap menyimpannya di basis data, baik dengan penanda maupun dengan tabel arsip. Dengan cara ini, data yang terhapus karena kesalahan dapat dipulihkan selama masa simpan. Undang-Undang Nomor 27 Tahun 2022 mewajibkan pengendali data pribadi merekam seluruh kegiatan pemrosesan data pribadi (Pasal 31). Pasal 43 dan 44 mengatur penghapusan dan pemusnahan data pribadi dalam kondisi yang ditentukan, salah satunya adalah berakhirnya masa retensi disertai keterangan dimusnahkan berdasarkan jadwal retensi arsip (Pasal 44 ayat (1) huruf a). Karena itu, masa simpan data terhapus perlu ditetapkan dengan memperhatikan Pasal 43 dan 44 tersebut.

Pemenuhan kontrol pada subbab 2.2.3 dan 2.2.4 dapat dinilai dengan prosedur pada NIST SP 800-53A Rev. 5 (NIST, 2022). Prosedur ini memakai tiga metode, yaitu penelaahan (*examine*), wawancara (*interview*), dan pengujian (*test*). Penelaahan memperoleh bukti dari spesifikasi, mekanisme, atau aktivitas, sedangkan pengujian menjalankan objek pada kondisi tertentu dan membandingkan keadaan aktual dengan perilaku yang diharapkan. Temuan penilaian dibedakan menjadi terpenuhi (*satisfied*) dan belum terpenuhi (*other than satisfied*), dan kategori kedua juga dipakai bila bukti belum cukup untuk mengambil keputusan.

### 2.2.5 *Design Science Research*

<!-- Dicek ke PDF 9 November 2026: Peffers, et al. (2007) hlm. 52-56 (enam aktivitas hlm. 55-56, evaluasi membandingkan
tujuan solusi dengan hasil demonstrasi hlm. 56, urutan nominal berpusat masalah hlm. 56); Venable, Pries-Heje dan
Baskerville (2016) hlm. 78-79 (formatif dan sumatif, formatif berulang selama pengembangan), hlm. 80-81 (artifisial
dan naturalistik, kelebihan masing-masing). -->

*Design science research* (DSR) adalah penelitian yang menghasilkan dan mengevaluasi artefak teknologi informasi untuk memecahkan masalah yang teridentifikasi pada organisasi. Peffers, et al. (2007) menyusun metodologi DSR dalam enam aktivitas, yaitu identifikasi masalah dan motivasi, penetapan tujuan solusi, perancangan dan pengembangan, demonstrasi, evaluasi, serta komunikasi. Evaluasi dilakukan dengan membandingkan tujuan solusi dengan hasil pengamatan atas pemakaian artefak pada aktivitas demonstrasi. Penelitian tidak harus dimulai dari aktivitas pertama, tetapi penelitian yang berangkat dari pengamatan atas masalah mengikuti urutan mulai dari identifikasi masalah (Peffers, et al., 2007).

Venable, Pries-Heje dan Baskerville (2016) membedakan evaluasi pada DSR menurut dua dimensi. Dimensi pertama adalah tujuan evaluasi. Evaluasi formatif dilakukan untuk memperbaiki artefak dan umumnya berulang selama pengembangan berlangsung, sedangkan evaluasi sumatif dilakukan untuk menilai hasil pengembangan yang sudah selesai. Dimensi kedua adalah lingkungan evaluasi. Evaluasi artifisial dilakukan di luar lingkungan nyata, misalnya melalui eksperimen laboratorium, simulasi, atau analisis berbasis kriteria, sedangkan evaluasi naturalistik dilakukan di lingkungan nyata dengan orang, sistem, dan tempat yang sebenarnya. Evaluasi artifisial lebih sederhana dan lebih mudah diulang, sedangkan evaluasi naturalistik lebih mendekati keadaan pemakaian yang sebenarnya (Venable, Pries-Heje dan Baskerville, 2016). Pada penelitian ini, aktivitas DSR menjadi dasar alur penelitian, sedangkan kedua dimensi evaluasi menjadi dasar penempatan pengujian, uji penerimaan, dan analisis perbandingan pada Bab 3.

### 2.2.6 *Software Development Life Cycle* (SDLC)

Siklus hidup pengembangan sistem (*system development life cycle*, SDLC) adalah metodologi yang dipakai untuk mengembangkan, memelihara, dan mengganti sistem informasi (McLeod dan Schell, 2007). Untuk perangkat lunak, siklus tersebut dikenal sebagai *software development life cycle* dengan singkatan yang sama. Pressman (2010) menyusun kerangka proses umum perangkat lunak dari lima aktivitas, yaitu komunikasi, perencanaan, pemodelan, konstruksi, dan penyerahan (*deployment*). Setiap model proses mengatur urutan dan pengulangan kelima aktivitas tersebut secara berbeda. Model yang dipakai perlu dipilih sesuai keadaan proyek. Hal ini sejalan dengan survei terhadap 69 praktisi di Eropa yang menemukan bahwa hampir semua perusahaan memakai perpaduan beberapa pendekatan pengembangan sesuai proyek masing-masing (Kuhrmann, et al., 2019).

Pemilihan model untuk penelitian ini dilakukan dengan membandingkan prasyarat setiap model menurut sumbernya dengan keadaan kasus. Keadaan kasus yang menentukan adalah sebagai berikut.

1. Kebutuhan sebagian besar sudah jelas dari temuan basis data dan wawancara, tetapi masih dapat berubah setelah tinjauan pengawas atau masukan pembimbing.
2. Pengguna hanya dapat ditemui tiga kali, yaitu pada awal, setelah inkremen pertama, dan pada akhir pengembangan, ditambah satu wawancara lanjutan atas rancangan usulan.
3. Pengembangan dikerjakan satu orang dengan tenggat yang tetap.
4. Setiap tambahan harus kompatibel dengan sistem yang sedang berjalan.
5. Fitur memiliki urutan ketergantungan, misalnya *log* aktivitas membutuhkan identitas perorangan dari akun per staf.
6. Panduan Skripsi Filkom mensyaratkan proses sesuai model SDLC dengan jumlah iterasi yang disesuaikan dengan kasus.
7. Masalah dan arah solusi seluruh fitur perlu dianalisis lebih dahulu, sedangkan kebutuhan rinci setiap fitur dapat ditetapkan bertahap setelah fitur sebelumnya dievaluasi.

Prasyarat keenam model yang dibandingkan beserta kesesuaiannya dengan keadaan kasus ditunjukkan pada Tabel 2.3.

**Tabel 2.3 Perbandingan model proses perangkat lunak**

| Model | Prasyarat menurut sumber | Keadaan kasus | Putusan |
|---|---|---|---|
| *Waterfall* | Kebutuhan terdefinisi baik dan cukup stabil; pekerjaan berjalan linear sampai selesai (Pressman, 2010) | Kebutuhan sebagian besar jelas, tetapi masih dapat berubah; kebutuhan rinci fitur kedua baru ditetapkan setelah fitur pertama dievaluasi | Kurang sesuai |
| *Prototyping* | Pelanggan hanya menetapkan tujuan umum tanpa kebutuhan rinci, atau pengembang belum yakin pada bentuk interaksi (Pressman, 2010) | Kebutuhan sudah relatif jelas; pengguna tidak dapat terlibat berulang | Kurang sesuai |
| *Rapid Application Development* (RAD) | Empat unsur, yaitu dukungan manajemen, tim khusus (tim SWAT, *skilled with advanced tools*), metodologi, dan perangkat; paling sesuai untuk sistem besar (McLeod dan Schell, 2007) | Satu pengembang tanpa tim khusus; pengguna terbatas | Kurang sesuai |
| *Spiral* | Analisis risiko yang menggerakkan setiap putaran, untuk banyak pemangku kepentingan (Boehm, 2001 disitasi dalam Pressman, 2010) | Skala dan risiko tidak menuntut analisis risiko formal per putaran | Kurang sesuai |
| *Scrum*/*Extreme Programming* (XP) | *Product backlog*, *sprint* dalam kotak waktu, pertemuan harian, dan pemrograman berpasangan (Pressman, 2010) | Tanpa tim dan pemilik produk | Kurang sesuai |
| ***Incremental*** | Kebutuhan awal cukup jelas, tetapi lingkup tidak memungkinkan proses linear murni; tiap inkremen dipakai atau dievaluasi rinci, lalu menjadi dasar inkremen berikutnya; sangat berguna ketika tenaga tidak cukup untuk menyelesaikan seluruh implementasi sebelum tenggat (Pressman, 2010) | Sesuai dengan satu pengembang bertenggat tetap, integrasi dan pengujian per inkremen, urutan inkremen yang mengikuti ketergantungan fitur, analisis permasalahan di awal dengan kebutuhan rinci yang dianalisis pada setiap inkremen, serta jumlah inkremen yang disesuaikan dengan kasus | **Dipilih** |

Berdasarkan Tabel 2.3, *waterfall* dipandang sebagai pembanding terdekat karena kebutuhan sebagian besar sudah jelas sejak awal. Model tersebut tidak dipilih karena kebutuhan masih dapat berubah dan kebutuhan rinci fitur kedua bergantung pada evaluasi fitur pertama. Syarat Panduan tentang jumlah iterasi bukan alasan penolakannya karena iterasi masih dapat diakomodasi secara tidak langsung. Alasan utama memilih *incremental* adalah pengembangan yang dikerjakan satu orang dengan tenggat tetap, keadaan yang menurut Pressman (2010) membuat model ini sangat berguna. Setiap inkremen diselesaikan, diintegrasikan, dan diuji sebelum inkremen berikutnya dimulai sehingga bila waktu habis, inkremen yang sudah selesai tetap utuh dan teruji. Alasan kedua adalah evaluasi produk inti. Inkremen pertama, yaitu akun per staf dan peran, menjadi dasar inkremen berikutnya sehingga evaluasinya oleh pengguna masih dapat mengubah rencana inkremen sesudahnya (Pressman, 2010). Model *incremental* juga sudah dipakai pada penelitian pemantauan penjualan dan konstruksi perumahan oleh Suharso dan Rahman (2026). Sebaliknya, Aprilisa dan Aulia (2024) memakai model *prototyping* karena kebutuhan pengguna perlu dipahami melalui evaluasi prototipe berulang. Keadaan tersebut berbeda dari kasus ini karena kebutuhan sudah relatif jelas (Tabel 2.3).

### 2.2.7 Model *Incremental*

Model *incremental* dipakai ketika kebutuhan awal cukup jelas, tetapi lingkup pekerjaan tidak memungkinkan proses yang sepenuhnya linear. Model ini memadukan alur proses linear dan paralel, yaitu rangkaian linear dijalankan secara bertingkat seiring berjalannya waktu, dan setiap rangkaian menghasilkan inkremen perangkat lunak yang dapat diserahkan (Pressman, 2010). Susunan inkremen beserta aktivitasnya ditunjukkan pada Gambar 2.1.

**Gambar 2.1 Model *incremental***

![Model incremental asli Pressman](Gambar/Gambar 2.1 Model incremental.png){lebar=10.5cm}

Sumber: Pressman (2010)

Pada Gambar 2.1, setiap inkremen digambarkan sebagai satu rangkaian komunikasi, perencanaan, pemodelan, konstruksi, dan penyerahan. Fungsionalitas perangkat lunak yang diserahkan bertambah dari satu inkremen ke inkremen berikutnya sampai seluruh kebutuhan terpenuhi. Pada gambar tersebut, inkremen berikutnya dapat dimulai sebelum inkremen sebelumnya selesai. Penelitian ini menjalankan inkremen secara berurutan karena inkremen kedua bergantung pada hasil evaluasi inkremen pertama dan seluruh pekerjaan dilakukan oleh satu pengembang.

Inkremen pertama biasanya berupa produk inti, yaitu inkremen yang memenuhi kebutuhan dasar, sedangkan fitur pelengkap belum diserahkan. Produk inti dipakai pelanggan atau dievaluasi secara rinci, dan hasil pemakaian atau evaluasi tersebut menjadi dasar rencana inkremen berikutnya, termasuk perubahan pada produk inti dan tambahan fitur. Proses ini diulang setelah setiap inkremen diserahkan sampai produk lengkap dihasilkan (Pressman, 2010). Dengan sifat tersebut, model *incremental* memberi dua keuntungan bagi pengembangan lanjut, yaitu setiap inkremen yang selesai sudah terintegrasi dan teruji pada sistem yang berjalan, serta masukan pengguna atas produk inti masih dapat mengubah rencana inkremen berikutnya.

Model *incremental* mengatur urutan antarinkremen, sedangkan aktivitas di dalam setiap inkremen tidak harus dijalankan satu kali secara berurutan. Pressman (2010) membedakan alur proses linear, yang menjalankan setiap aktivitas secara berurutan, dari alur proses iteratif, yang mengulang satu atau beberapa aktivitas sebelum beralih ke aktivitas berikutnya. Alur proses di dalam setiap inkremen juga dapat memakai paradigma *prototyping* (Pressman, 2010). Dengan demikian, hasil inkremen yang belum sesuai dapat diperbaiki dengan mengulang aktivitas yang terdampak di dalam inkremen yang sama sebelum inkremen berikutnya dimulai.

### 2.2.8 *Interview-Based Discovery*

Penemuan proses (*process discovery*) menghimpun keterangan mengenai cara suatu proses bisnis dijalankan, lalu menuangkannya ke dalam model proses (Dumas, et al., 2018). Pengetahuan proses umumnya dimiliki pakar domain (*domain expert*), yaitu pihak yang menjalankan proses sehari-hari, sedangkan teknik pemodelan dikuasai analis proses (*process analyst*). Dumas, et al. (2018) membedakan tiga kelas metode penemuan, yaitu metode berbasis bukti (*evidence-based discovery*) yang menelaah dokumen, mengamati proses, atau menggali catatan sistem; metode berbasis wawancara (*interview-based discovery*); dan metode berbasis lokakarya (*workshop-based discovery*). Metode berbasis bukti lebih objektif, sedangkan wawancara memberi keterangan yang lebih kaya dan umpan balik yang segera sehingga beberapa metode dianjurkan untuk dipadukan.

Wawancara penemuan proses berlangsung sebagai daur (Dumas, et al., 2018). Analis mewawancarai pakar domain, menyusun model proses dari hasil wawancara, lalu mengonfirmasi model tersebut kepada narasumber sampai model dinyatakan sesuai. Penelusuran dapat ditempuh dengan arah maju, yaitu dari pemicu proses sampai keluarannya, atau arah mundur, yaitu dari keluaran kembali ke pemicunya. Wawancara dianjurkan memadukan bagian terstruktur berupa daftar pertanyaan dan bagian bebas yang memberi narasumber kesempatan menyampaikan hal lain. Bagian bebas diperlukan karena narasumber cenderung menceritakan proses pada keadaan normal sehingga keadaan pengecualian perlu ditanyakan secara khusus.

Untuk menggali kebutuhan, Gause dan Weinberg menyusun pertanyaan bebas konteks (*context-free questions*) dalam tiga kelompok (Gause dan Weinberg, 1989 disitasi dalam Pressman, 2010). Kelompok pertama menanyakan pemangku kepentingan dan manfaat yang diharapkan. Kelompok kedua menanyakan pemahaman atas persoalan dan bentuk keluaran yang dianggap baik. Kelompok ketiga menanyakan efektivitas komunikasi itu sendiri, misalnya kesesuaian narasumber dan kelengkapan pertanyaan.

### 2.2.9 Analisis Tematik

Keterangan yang diperoleh dari wawancara berupa data kualitatif sehingga perlu dianalisis secara sistematis sebelum dijadikan temuan. Analisis tematik (*thematic analysis*) adalah metode untuk mengenali, menganalisis, dan melaporkan pola makna di dalam data yang disebut tema (Braun dan Clarke, 2006). Tema menangkap hal penting dari data yang berkaitan dengan pertanyaan penelitian. Pengodean dapat dilakukan secara induktif, yaitu kode muncul dari data itu sendiri, atau secara teoretis, yaitu kode diarahkan oleh pertanyaan penelitian dan konsep yang sudah ada. Penelitian ini memakai pengodean teoretis sehingga tema dapat dibedakan menjadi kondisi dan faktor penyebab. Faktor penyebab tersebut merupakan penjelasan menurut keterangan narasumber dan bukti sistem, bukan hubungan sebab akibat yang diuji secara statistik.

Braun dan Clarke (2006) menguraikan enam fase analisis tematik. Peneliti terlebih dahulu mengenali data dengan membacanya berulang kali. Peneliti lalu menyusun kode awal pada potongan data yang relevan dan mengelompokkan kode yang serupa menjadi calon tema. Calon tema ditinjau kembali terhadap data untuk memastikan kecocokannya, kemudian setiap tema didefinisikan dan diberi nama. Fase terakhir adalah menyusun laporan yang disertai kutipan data sebagai bukti setiap tema.

### 2.2.10 *Business Process Model and Notation* (BPMN)

Pengembangan lanjut yang menyentuh proses bisnis dimulai dari pemahaman proses yang sedang berjalan. Penemuan proses menghasilkan model proses saat ini atau *as-is* (Dumas, et al., 2018). Masalah yang ditemukan pada model tersebut dicatat dalam *issue register*, yaitu tabel yang memuat nama, uraian, dan dampak setiap masalah. Rancangan ulang proses kemudian menghasilkan model proses usulan atau *to-be* secara sistematis (Dumas, et al., 2018) dengan metode pada subbab 2.2.11. Sulaiman, et al. (2025) menerapkan pola ini dengan membandingkan model *as-is* dan *to-be* untuk menunjukkan perbaikan alur kerja.

Model proses digambar dengan *Business Process Model and Notation* (BPMN). BPMN mengelompokkan unsur pemodelannya ke dalam lima kategori, yaitu objek alir, data, objek penghubung, *swimlane*, dan artefak (Object Management Group, 2013). Objek alir terdiri atas *event*, *activity*, dan *gateway* yang menyatakan perilaku proses. Objek penghubung menghubungkan objek alir satu sama lain atau dengan informasi, sedangkan *swimlane*, yang berupa *pool* dan *lane*, mengelompokkan aktivitas menurut pelakunya. Notasi dasar yang dipakai pada penelitian ini ditunjukkan pada Tabel 2.4.

**Tabel 2.4 Notasi dasar BPMN**

| Simbol | Nama | Keterangan |
|---|---|---|
| ![](Gambar/Notasi/bpmn_start.png) | *Start event* | Menandai awal proses. *Event* adalah sesuatu yang terjadi selama proses berlangsung dan digambarkan sebagai lingkaran |
| ![](Gambar/Notasi/bpmn_end.png) | *End event* | Menandai akhir proses dan digambarkan dengan garis lingkaran tebal |
| ![](Gambar/Notasi/bpmn_task.png) | *Task* | Aktivitas atomik, yaitu pekerjaan yang dilakukan dalam proses dan tidak dipecah lagi |
| ![](Gambar/Notasi/bpmn_xor.png) | *Exclusive gateway* | Mengendalikan percabangan alur sehingga hanya satu jalur keluar yang dipilih sesuai kondisinya |
| ![](Gambar/Notasi/bpmn_sequence.png) | *Sequence flow* | Menunjukkan urutan pelaksanaan aktivitas dalam proses |
| ![](Gambar/Notasi/bpmn_message.png) | *Message flow* | Menunjukkan aliran pesan antara dua peserta yang digambarkan sebagai dua *pool* berbeda |
| ![](Gambar/Notasi/bpmn_association.png) | *Association* | Menghubungkan informasi atau artefak, misalnya anotasi teks, dengan unsur BPMN |
| ![](Gambar/Notasi/bpmn_pool.png) | *Pool* | Representasi grafis seorang peserta dalam kolaborasi dan wadah aktivitas peserta tersebut |
| ![](Gambar/Notasi/bpmn_lane.png) | *Lane* | Subbagian di dalam *pool* untuk mengelompokkan aktivitas menurut pelaku atau bidang |

Sumber: Object Management Group (2013)

Tabel 2.4 menunjukkan bahwa setiap unsur BPMN memiliki bentuk yang berbeda sehingga peran unsur dapat dikenali dari simbolnya. Pada penelitian ini, pembagian *lane* per bidang memperlihatkan pembagian tugas setiap pelaku sehingga masalah pemisahan tugas, yaitu akun admin yang dipakai bersama oleh tim teknis dan CS, dapat ditunjukkan pada model *as-is*. *Exclusive gateway* dipakai untuk keputusan seperti diterima atau ditolaknya suatu aksi, sedangkan anotasi teks yang dihubungkan dengan *association* menandai letak kedua masalah pada subbab 1.1 di dalam model.

### 2.2.11 *Heuristic Process Redesign*

*Heuristic Process Redesign* adalah metode rancangan ulang proses yang menelaah secara sistematis sekumpulan prinsip rancangan ulang sehingga bersifat analitis, bukan kreatif (Dumas, et al., 2018). Metode ini terdiri atas tiga tahap berikut.

1. *Initiate*, yaitu memahami keadaan proses yang berjalan melalui model dan analisis proses, lalu menetapkan tujuan kinerja rancangan ulang. Tujuan kinerja dinyatakan pada empat dimensi *Devil's Quadrangle*, yaitu waktu, biaya, kualitas, dan fleksibilitas.
2. *Design*, yaitu memilih heuristik rancangan ulang yang dikenal memperbaiki dimensi kinerja yang dituju, lalu menyusun skenario yang menjelaskan heuristik yang diterapkan dan cara penerapannya.
3. *Evaluate*, yaitu menilai skenario rancangan ulang secara kualitatif, misalnya oleh panel pakar, atau secara kuantitatif dengan simulasi.

Heuristik rancangan ulang adalah aturan praktis untuk menurunkan proses baru dari proses yang sudah ada. Dumas, et al. (2018) memuat 29 heuristik yang disusun dari proyek rancangan ulang yang berhasil, beserta dimensi kinerja yang umumnya diperbaiki oleh setiap heuristik. Dua heuristik berikut menargetkan dimensi kualitas dan sesuai dengan masalah pada penelitian ini.

1. *Split responsibilities*, yaitu menghindari tanggung jawab atas suatu tugas yang dipegang bersama oleh orang dari bidang yang berbeda. Tanggung jawab bersama lebih mudah menjadi sumber kelalaian dan konflik sehingga pengurangan tumpang tindih tanggung jawab memperbaiki kualitas pelaksanaan aktivitas (Dumas, et al., 2018).
2. *Control addition*, yaitu menambahkan pemeriksaan pada proses untuk meningkatkan kualitas, misalnya memeriksa kelengkapan dan kebenaran masukan serta memeriksa keluaran sebelum diterima pelanggan (Dumas, et al., 2018).

Heuristik hanya menentukan arah perubahan proses, sedangkan bentuk kendali yang dipasang diambil dari kontrol pada subbab 2.2.3 dan 2.2.4. Dumas, et al. (2018) juga mencatat bahwa aktivitas pemeriksaan dapat dipandang sebagai aktivitas tanpa nilai tambah bila tujuan kinerjanya adalah biaya. Karena itu, penambahan kendali lebih tepat bila tujuan kinerja yang ditetapkan adalah kualitas, dengan konsekuensi bahwa waktu atau biaya proses dapat bertambah.

### 2.2.12 *Unified Modeling Language* (UML)

*Unified Modeling Language* (UML) adalah bahasa pemodelan standar dari Object Management Group yang bertujuan menyediakan alat bagi arsitek sistem, perekayasa perangkat lunak, dan pengembang untuk analisis, perancangan, dan implementasi sistem berbasis perangkat lunak, serta untuk pemodelan proses bisnis (Object Management Group, 2017). Diagram UML dibedakan menjadi diagram struktur, yang menggambarkan bagian statis sistem, dan diagram perilaku, yang menggambarkan perilaku dinamis sistem.

Panduan bidang Pengembangan Lanjut meminta pemilihan pendekatan berorientasi objek atau terstruktur. Pendekatan terstruktur memodelkan data dan proses yang mengubah data sebagai dua hal terpisah serta menitikberatkan aliran data antarproses, sedangkan pendekatan berorientasi objek memodelkan kelas beserta kerja sama antarkelas (Pressman, 2010). Penelitian ini memakai pendekatan berorientasi objek karena kedua fitur berpusat pada objek dan hubungannya, yaitu pengguna, peran, izin, dan catatan *log* aktivitas, yang harus dihubungkan dengan objek yang sudah ada, seperti progres dan pembayaran. Pertanyaan yang dijawab rancangan juga bukan cara data mengalir, melainkan siapa yang boleh menjalankan aksi atas suatu objek dan bagaimana aksi tersebut tercatat. Pendekatan ini dituangkan dengan UML melalui empat model berikut. *Use case diagram* dan *use case scenario* dipakai pada analisis kebutuhan, sedangkan *class diagram* dan *sequence diagram* dipakai pada perancangan.

#### 2.2.12.1 *Use Case Diagram*

*Use case diagram* menyatakan perilaku sistem dari sudut pandang penggunanya. Setiap *use case* merupakan spesifikasi perilaku, yaitu satu unit fungsi bermanfaat yang disediakan subjek kepada penggunanya. Subjek adalah sistem yang sedang dibahas, sedangkan pengguna dan sistem lain yang berinteraksi dengan subjek digambarkan sebagai aktor. Aktor memodelkan peran yang dimainkan oleh suatu entitas, baik pengguna manusia, perangkat keras, maupun sistem lain (Object Management Group, 2017). Simbol pada *use case diagram* ditunjukkan pada Tabel 2.5.

**Tabel 2.5 Simbol pada *use case diagram***

| Simbol | Nama | Keterangan |
|---|---|---|
| ![](Gambar/Notasi/uc_actor.png) | Aktor | Peran yang dimainkan pengguna atau sistem lain ketika berinteraksi dengan subjek |
| ![](Gambar/Notasi/uc_usecase.png) | *Use case* | Satu unit fungsi bermanfaat yang disediakan sistem kepada aktor, digambarkan sebagai elips |
| ![](Gambar/Notasi/uc_association.png) | Asosiasi | Hubungan antara aktor dan *use case* yang menunjukkan aktor terlibat dalam *use case* tersebut |
| ![](Gambar/Notasi/uc_boundary.png) | Batas sistem | Persegi panjang yang menandai subjek; *use case* di dalamnya berlaku bagi subjek tersebut |

Sumber: Object Management Group (2017)

Dari Tabel 2.5 terlihat bahwa *use case diagram* hanya memakai sedikit simbol sehingga mudah dibaca oleh pengguna nonteknis. Pada penelitian ini, aktor adalah peran pada matriks hak akses, seperti tim teknis, CS, dan pengawas, sehingga *use case diagram* sekaligus memperlihatkan fungsi yang boleh dijalankan setiap peran.

#### 2.2.12.2 *Use Case Scenario*

*Use case diagram* belum menjelaskan langkah interaksi di dalam setiap *use case*. Karena itu, setiap *use case* diuraikan dalam bentuk naratif berupa urutan langkah interaksi antara aktor dan sistem, yang disebut *use case scenario* (Pressman, 2010). Cockburn menyarankan templat uraian rinci yang memuat tujuan, aktor, prasyarat, pemicu, skenario, dan pengecualian (Cockburn, 2001 disitasi dalam Pressman, 2010). Unsur templat yang dipakai pada penelitian ini ditunjukkan pada Tabel 2.6.

**Tabel 2.6 Unsur *use case scenario***

| Unsur | Keterangan |
|---|---|
| Nama *use case* | Nama fungsi yang diuraikan, sama dengan nama pada *use case diagram* |
| Aktor utama | Peran yang berinteraksi langsung dengan sistem untuk mencapai tujuan *use case* |
| Tujuan | Hasil yang ingin dicapai aktor melalui *use case* |
| Prasyarat | Keadaan yang harus terpenuhi sebelum *use case* dapat dijalankan |
| Pemicu | Kejadian yang membuat aktor memulai *use case* |
| Skenario utama | Urutan langkah interaksi aktor dan sistem pada keadaan normal |
| Pengecualian | Langkah alternatif ketika terjadi keadaan di luar skenario utama, misalnya aksi ditolak karena di luar hak |

Sumber: Pressman (2010)

Tabel 2.6 menunjukkan bahwa pengecualian menjadi bagian tetap dari setiap *use case scenario*. Bagian tersebut penting bagi penelitian ini karena aksi yang harus ditolak sistem, seperti penghapusan pembayaran oleh tim teknis, dicatat sebagai pengecualian dan kemudian menjadi sumber kasus uji.

#### 2.2.12.3 *Class Diagram*

*Class diagram* termasuk diagram struktur yang menggambarkan kelas beserta atribut, operasi, dan hubungan antarkelas (Pressman, 2010). Kelas digambarkan sebagai persegi panjang dengan bagian nama, atribut, dan operasi (Object Management Group, 2017). Hubungan antarkelas dapat berupa asosiasi yang dilengkapi multiplisitas, agregasi dan komposisi untuk hubungan keseluruhan dan bagian, generalisasi untuk pewarisan, serta dependensi. Simbol pada *class diagram* ditunjukkan pada Tabel 2.7.

**Tabel 2.7 Simbol pada *class diagram***

| Simbol | Nama | Keterangan |
|---|---|---|
| ![](Gambar/Notasi/cl_class.png) | Kelas | Persegi panjang dengan bagian nama, atribut, dan operasi; tanda - berarti privat dan + berarti publik |
| ![](Gambar/Notasi/cl_association.png) | Asosiasi dan multiplisitas | Hubungan struktural antarkelas; angka di ujung garis menyatakan jumlah objek yang terhubung, misalnya 1 dan 0..* |
| ![](Gambar/Notasi/cl_aggregation.png) | Agregasi | Hubungan keseluruhan dan bagian dengan belah ketupat kosong di sisi keseluruhan; bagian dapat berdiri sendiri |
| ![](Gambar/Notasi/cl_composition.png) | Komposisi | Hubungan keseluruhan dan bagian dengan belah ketupat penuh; bagian ikut terhapus bila keseluruhannya dihapus |
| ![](Gambar/Notasi/cl_generalization.png) | Generalisasi | Garis dengan segitiga kosong yang menunjuk ke kelas umum; kelas khusus mewarisi sifat kelas umum |
| ![](Gambar/Notasi/cl_dependency.png) | Dependensi | Panah putus-putus dari elemen yang bergantung ke elemen yang menjadi sandarannya |

Sumber: Object Management Group (2017)

Perbedaan jenis hubungan antarkelas pada Tabel 2.7 dinyatakan melalui bentuk ujung garis. Pada penelitian ini, *class diagram* dipakai untuk menggambarkan kelas baru, seperti peran, izin, dan catatan *log* aktivitas, beserta hubungannya dengan kelas yang sudah ada, misalnya hubungan satu pengguna dengan banyak catatan *log* aktivitas.

#### 2.2.12.4 *Sequence Diagram*

*Sequence diagram* termasuk diagram perilaku yang menggambarkan interaksi dengan menitikberatkan pada urutan pesan yang dipertukarkan antarpeserta (Object Management Group, 2017). Setiap peserta digambarkan sebagai *lifeline*, yaitu persegi panjang sebagai kepala yang diikuti garis vertikal putus-putus yang menyatakan masa hidup peserta. Pesan sinkron digambarkan dengan panah berkepala penuh, sedangkan pesan balasan digambarkan dengan garis putus-putus. Pilihan perilaku digambarkan dengan *combined fragment* bertanda alt, yang hanya menjalankan satu operan yang kondisinya bernilai benar (Object Management Group, 2017). Simbol pada *sequence diagram* ditunjukkan pada Tabel 2.8.

**Tabel 2.8 Simbol pada *sequence diagram***

| Simbol | Nama | Keterangan |
|---|---|---|
| ![](Gambar/Notasi/sq_actor.png) | Aktor | Pengguna yang memulai interaksi beserta garis hidupnya |
| ![](Gambar/Notasi/sq_lifeline.png) | *Lifeline* | Peserta interaksi, misalnya objek atau komponen sistem, beserta garis masa hidupnya |
| ![](Gambar/Notasi/sq_activation.png) | Aktivasi | Persegi panjang sempit pada *lifeline* yang menandai rentang waktu peserta menjalankan suatu perilaku |
| ![](Gambar/Notasi/sq_sync.png) | Pesan sinkron | Panah berkepala penuh; pengirim menunggu sampai penerima selesai memproses pesan |
| ![](Gambar/Notasi/sq_reply.png) | Pesan balasan | Garis putus-putus yang membawa hasil kembali kepada pengirim pesan |
| ![](Gambar/Notasi/sq_alt.png) | *Combined fragment* alt | Pilihan perilaku; hanya operan dengan kondisi bernilai benar yang dijalankan |
| ![](Gambar/Notasi/sq_opt.png) | *Combined fragment* opt | Perilaku pilihan; isi fragmen hanya dijalankan bila kondisinya bernilai benar |

Sumber: Object Management Group (2017)

Tabel 2.8 menunjukkan bahwa *sequence diagram* menggambarkan urutan pesan dari atas ke bawah sesuai waktu. Pada penelitian ini, diagram ini dipakai untuk menunjukkan titik pemeriksaan hak akses dan titik pembentukan catatan *log* aktivitas pada alur utama. *Combined fragment* alt dipakai untuk menggambarkan cabang aksi yang diizinkan dan aksi yang ditolak, sedangkan opt dipakai untuk langkah yang hanya dijalankan pada kondisi tertentu.

### 2.2.13 Atribut Kualitas FURPS

Pressman (2010) menguraikan atribut kualitas perangkat lunak yang dikembangkan Hewlett-Packard dengan akronim FURPS, yaitu *functionality*, *usability*, *reliability*, *performance*, dan *supportability*. *Functionality* dinilai dari fitur dan kemampuan program, keumuman fungsi yang disediakan, serta keamanan sistem secara keseluruhan. *Usability* dinilai dari faktor manusia, estetika, konsistensi, dan dokumentasi. *Reliability* diukur dari frekuensi dan tingkat keparahan kegagalan, ketepatan keluaran, waktu rata-rata sampai terjadi kegagalan, kemampuan pulih dari kegagalan, serta sejauh mana perilaku program dapat diperkirakan. *Performance* diukur dari kecepatan pemrosesan, waktu tanggap, pemakaian sumber daya, *throughput*, dan efisiensi. *Supportability* menggabungkan kemudahan perluasan, adaptasi, dan perbaikan program, yang lazim disebut *maintainability*, dengan kemudahan pengujian, kompatibilitas, dan kemudahan konfigurasi.

Atribut tersebut tidak harus diberi bobot yang sama. Suatu aplikasi dapat menekankan *functionality* dengan perhatian khusus pada keamanan, sedangkan aplikasi lain menekankan *performance* atau *reliability*. Atribut yang ditekankan perlu ditetapkan sejak perancangan dimulai, bukan setelah perancangan selesai (Pressman, 2010).

### 2.2.14 *White Box Testing*

Pressman (2010) membagi kegiatan pengujian menjadi verifikasi dan validasi. Verifikasi memastikan perangkat lunak menjalankan fungsinya dengan benar, sedangkan validasi memastikan perangkat lunak dapat ditelusuri ke kebutuhan pelanggan. Penelitian ini memakai pengujian *white box* dan pengujian *black box* untuk verifikasi, serta uji penerimaan untuk validasi. Ketiganya diuraikan pada subbab ini sampai subbab 2.2.16.

Pengujian *white box* menurunkan kasus uji dari struktur kendali kode program (Pressman, 2010). Kasus uji disusun agar setiap jalur independen dalam suatu modul dijalankan sedikitnya satu kali, setiap keputusan logis diuji pada sisi benar dan salah, dan setiap perulangan diuji pada batasnya. Teknik yang umum dipakai adalah pengujian jalur dasar (*basis path testing*). Pada teknik ini, kode digambarkan sebagai graf alir yang terdiri atas simpul dan sisi, lalu kompleksitas siklomatisnya dihitung dengan Persamaan 2.1 atau Persamaan 2.2 (Pressman, 2010). Fedianto, Aditiawan dan Al Haromainy (2024) memakai pengujian *white box* bersama pengujian *black box* untuk menguji sistem jaringan dokumentasi dan informasi.

$$V(G) = E - N + 2$$

$$V(G) = P + 1$$

Keterangan:

$V(G)$ = kompleksitas siklomatis graf alir $G$

$E$ = jumlah sisi (*edge*), yaitu garis alir yang menghubungkan dua simpul

$N$ = jumlah simpul (*node*), yaitu satu atau beberapa pernyataan program yang dijalankan berurutan

$P$ = jumlah simpul predikat, yaitu simpul yang memuat kondisi dan memiliki dua sisi keluar atau lebih

Menurut Pressman (2010), nilai $V(G)$ menunjukkan batas atas jumlah jalur independen pada himpunan jalur dasar. Jalur independen adalah jalur yang melewati sedikitnya satu sisi yang belum dilewati jalur lain. Setiap jalur independen membutuhkan satu kasus uji, dan kedua persamaan menghasilkan nilai yang sama sehingga salah satunya dapat dipakai untuk memeriksa hasil yang lain.

### 2.2.15 *Black Box Testing*

Pengujian *black box* menurunkan kasus uji dari kebutuhan fungsional tanpa melihat struktur kode program (Pressman, 2010). Pada penelitian ini, kasus uji *black box* atas seluruh kebutuhan fungsional disusun dengan dua teknik yang saling melengkapi berikut.

1. *Equivalence partitioning* membagi masukan ke dalam kelas sah dan tidak sah, misalnya kondisi boolean yang menghasilkan satu kelas sah dan satu kelas tidak sah (Pressman, 2010). Fedianto, Aditiawan dan Al Haromainy (2024) menemukan masukan kosong yang tidak ditangani dengan teknik ini.
2. *Boundary value analysis* memilih nilai di tepi kelas karena kesalahan lebih sering terjadi di batas masukan (Pressman, 2010).

Penambahan modul atau perbaikan kesalahan dapat mengganggu fungsi yang sebelumnya berjalan dengan benar. Pengujian regresi menjalankan ulang sebagian kasus uji yang sudah pernah dijalankan untuk memastikan perubahan tidak menimbulkan perilaku yang tidak diinginkan (Pressman, 2010).

Kasus uji *black box* dapat dijalankan secara otomatis sehingga status lulus atau gagal tidak bergantung pada penilaian penguji, seperti pada Ayu, et al. (2024). Penelitian ini menjalankan seluruh kasus uji melalui penjalan uji (*test runner*) yang dijelaskan pada subbab 3.6.4.

### 2.2.16 *User Acceptance Testing* (UAT)

Uji penerimaan pengguna (*user acceptance testing*, UAT) dilakukan oleh pengguna akhir, bukan oleh pengembang, untuk memvalidasi seluruh kebutuhan (Pressman, 2010). Uji penerimaan dapat memakai kuesioner penilaian pengguna, seperti pada Putri, Afriansyah dan Prayesy (2026), atau skenario yang dinilai lulus atau gagal terhadap hasil yang diharapkan. Penelitian ini memakai skenario per peran karena penolakan aksi di luar hak tidak terbukti dari tingkat persetujuan pengguna, tetapi langsung terlihat pada skenario.

Silabus uji penerimaan International Software Testing Qualifications Board (ISTQB) mencakup tiga bentuk uji penerimaan, yaitu uji penerimaan pengguna (UAT), uji penerimaan kontrak dan regulasi, serta pengujian alfa dan beta (ISTQB, 2019). Uji penerimaan operasional (*operational acceptance testing*, OAT) tidak dibahas pada silabus tersebut karena umumnya dijalankan oleh tim yang akan mengoperasikan sistem. Penelitian ini memakai bentuk UAT, yaitu staf setiap peran menjalankan skenario sesuai tugasnya di lingkungan uji. Bentuk lain tidak dipakai karena penerimaan ditentukan oleh pengguna setiap peran.

Menurut ISTQB (2019), kasus uji penerimaan diturunkan dari kriteria penerimaan, yaitu kondisi yang harus dipenuhi sistem agar suatu kebutuhan diterima, serta dari model proses bisnis untuk memilih jalur yang diuji. Pada penelitian ini, kriteria penerimaan dituliskan sebagai hasil yang diharapkan pada setiap skenario.
