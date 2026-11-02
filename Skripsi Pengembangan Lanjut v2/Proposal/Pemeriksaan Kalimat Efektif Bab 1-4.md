# Pemeriksaan Kalimat Efektif Bab 1-4

Tanggal: 2 November 2026
Berkas yang diperiksa: `Draf Bab 1.md` sampai `Draf Bab 4.md` (keadaan pada komit `0c4657e`)
Cakupan: semua paragraf isi. Sel tabel, judul, rumus, dan komentar draf tidak diperiksa.
Mode: CHAPTER REVIEW, khusus efektivitas kalimat dan keutuhan paragraf.

**Status (2 November 2026): semua temuan B1, B2, B3, B4, dan L sudah diterapkan ke draf.** Catatan penerapan:
- B2-17: paragraf pertama 2.2.3 tidak digabung, melainkan dikembangkan menjadi tiga kalimat. Kalimat ketiga menautkan kontrol ke RBAC sekaligus menyelesaikan Catatan Substantif 1.
- B2-19: dipilih "Pasal 43 dan 44" agar sejalan dengan Bab 4 subbab 4.6.2.
- L-02 dan L-03: Bab 1 disamakan dengan jawaban A3.5 ("kemungkinan besar", "jejaknya sulit ditelusuri ulang") dan memakai "waktu pembuatannya".
- L-04: Bab 4 memakai "peladen" (dua tempat).
- Pola "Tabel 2.x menunjukkan bahwa": dua dari enam kalimat divariasikan (Tabel 2.4 dan 2.6).
- Catatan Substantif 2-4 belum diterapkan karena memerlukan keputusan penulis atau verifikasi sumber.

Kolom **Baris** menunjuk nomor baris pada berkas `.md`. Kolom **Saran** sudah berisi kalimat
revisi yang siap dipakai. Kalimat lain dalam paragraf yang sama dibiarkan apa adanya.

## Penilaian

| Aspek | Bab 1 | Bab 2 | Bab 3 | Bab 4 |
|---|---|---|---|---|
| Subjek-predikat lengkap | ✓ | ✓ | ✓ | ✓ |
| Hubungan antarklausa (konjungsi) | ⚠️ | ⚠️ | ⚠️ | ⚠️ |
| Kalimat ambigu / rujukan kabur | ⚠️ | ⚠️ | ✓ | ⚠️ |
| Kepaduan paragraf (satu gagasan) | ⚠️ | ⚠️ | ⚠️ | ✓ |
| Pengembangan paragraf (≥3 kalimat) | ✓ | ⚠️ | ✓ | ⚠️ |
| Kehematan (mubazir, pengulangan) | ✓ | ⚠️ | ✓ | ✓ |
| Tanda baca dalam kalimat majemuk | ✓ | ⚠️ | ⚠️ | ⚠️ |

Secara umum, naskah sudah efektif. Hasil pemeriksaan SPOK tanggal 30 Oktober sudah
diterapkan, sehingga tidak ada kalimat tanpa subjek atau predikat. Temuan yang tersisa
berupa lima pola berikut.

1. **Dua klausa yang tidak setara digabung dengan "dan"** sehingga kalimat memuat dua gagasan
   (14 tempat).
2. **Konjungsi yang tidak sesuai dengan logikanya**, seperti *karena*, *padahal*, *Karena itu*,
   dan *berakibat*, padahal hubungan sebab-akibatnya tidak ada atau terbalik (8 tempat).
3. **Anak kalimat "yang …" yang rujukannya ganda** (5 tempat).
4. **Paragraf memuat dua topik** atau ada kalimat yang menyimpang dari topik (9 paragraf).
5. **Paragraf satu kalimat** yang bukan pengantar tabel/gambar (2 paragraf).

---

## Bab 1 Pendahuluan

| No | Baris | Kutipan | Masalah | Saran |
|---|---|---|---|---|
| B1-01 | 15 | "...mencegah kecurangan dengan mempersempit peluang kolusi, dan masalah pada pemisahan tugas sering menjadi salah satu penyebab..." (51 kata) | Dua gagasan (fungsi pemisahan tugas dan akibat bila pemisahan tugas bermasalah) digabung dengan "dan" | "Pada sistem akuntansi, pemisahan tugas (*segregation of duties*) mencegah kecurangan dengan mempersempit peluang kolusi. Sebaliknya, masalah pada pemisahan tugas sering menjadi salah satu penyebab lemahnya pengendalian internal (Kim, et al., 2020)." |
| B1-02 | 17 | "...dipakai tiga anak perusahaan PT PodoRukun yang bertindak langsung sebagai pengembang perumahan." | Rujukan "yang" ganda: bisa dibaca *PT PodoRukun* yang menjadi pengembang | "PodoRukun Track adalah sistem informasi berbasis *website* dan aplikasi bergerak yang dipakai oleh tiga anak perusahaan PT PodoRukun. Ketiga anak perusahaan tersebut bertindak langsung sebagai pengembang perumahan." |
| B1-03 | 17 | "Progres yang disimpan langsung tampil pada aplikasi pembeli..." | Ambigu: "disimpan langsung" atau "langsung tampil" | "Progres yang sudah disimpan langsung tampil pada aplikasi pembeli dan memicu notifikasi kepada pembeli unit yang bersangkutan." |
| B1-04 | 19 | "Data masalah diperoleh dari dua sumber." | Frasa "data masalah" janggal dan tidak memiliki anteseden. Paragraf sebelumnya belum menyebut adanya masalah, sehingga transisinya melompat | "Masalah pada sistem tersebut diidentifikasi dari dua sumber." |
| B1-05 | 19 | "...wawancara dengan pengawas PT PodoRukun yang mewakili ketiga anak perusahaan pada kunjungan pertama dan wawancara lanjutan..." | Keterangan "pada kunjungan pertama" bisa melekat ke "mewakili" | "Sumber kedua adalah wawancara dengan pengawas PT PodoRukun, yang mewakili ketiga anak perusahaan, pada kunjungan pertama dan pada wawancara lanjutan 26 Oktober 2026 (Lampiran A)." |
| B1-06 | 21 | "...bahkan data dapat diisi oleh staf yang bukan bidangnya." | Tidak logis: staf bukan "bidang". Klausa "bahkan" juga hanya ditempel dengan koma | "Pengawas juga menyatakan bahwa orang yang mengisi data secara keliru tidak dapat diketahui. Bahkan, data dapat diisi oleh staf dari bidang lain." |
| B1-07 | 21 | Kalimat terakhir: "Moh, et al. (2024) mencatat bahwa banyak sistem dibangun dengan anggapan satu akun dipakai satu pengguna..." | Kepaduan: kutipan Moh mendukung fakta *akun dipakai bersama* (kalimat ke-4), tetapi diletakkan sesudah gagasan *akun per orang saja tidak cukup* sehingga penutup paragraf melenceng | Pindahkan kalimat Moh ke posisi tepat sesudah kalimat "Menurut pengawas, di setiap anak perusahaan satu akun admin dipakai bersamaan..." Paragraf kemudian ditutup dengan "Akun per orang saja tidak menyelesaikan masalah ini selama setiap akun memegang hak yang sama." |
| B1-08 | 23 | Seluruh paragraf (12 kalimat) | Dua topik: (a) data tidak tertelusur dan tidak dapat dipulihkan, (b) kewajiban UU PDP | Pecah sebelum "Sistem juga menyimpan data pribadi pembeli." Paragraf kedua diawali kalimat itu bersama kalimat UU PDP (lihat B1-11). |
| B1-09 | 23 | "...nilai sebelumnya pada 236 dari 410 catatan progres yang pernah diubah tidak dapat diketahui lagi." | Ambigu: bisa dibaca seolah 410 catatan semuanya pernah diubah | "Karena itu, nilai sebelumnya pada 236 catatan progres yang pernah diubah, dari total 410 catatan, tidak dapat diketahui lagi." |
| B1-10 | 23 | "...tidak menemukan penghapusan yang disengaja sehingga masalah kedua diperlakukan sebagai risiko pengendalian." | "sehingga" menyatakan akibat alamiah, padahal ini keputusan peneliti | "Perusahaan belum pernah menerima keluhan pembeli dan tidak menemukan penghapusan yang disengaja. Karena itu, masalah kedua diperlakukan sebagai risiko pengendalian." |
| B1-11 | 23 | "...merekam seluruh kegiatan pemrosesan data pribadi, dan catatan audit yang belum menyeluruh membuat kewajiban tersebut sulit dibuktikan." | Dua gagasan (isi undang-undang dan keadaan sistem) digabung dengan "dan" | "...mewajibkan pengendali data merekam seluruh kegiatan pemrosesan data pribadi. Catatan audit yang belum menyeluruh membuat kewajiban tersebut sulit dibuktikan." |
| B1-12 | 25 | "Penelitian yang paling dekat, Majid, Santoso dan Siswanto (2026), ..." | "Paling dekat" tanpa pembanding | "Penelitian yang paling dekat dengan penelitian ini, yaitu Majid, Santoso dan Siswanto (2026), ..." |
| B1-13 | 25 | "Penelitian sejenis yang menerapkan akun per staf dengan hak per peran dan proyek sekaligus jejak audit perubahan dan pemulihan data pada sistem yang sudah berjalan belum ditemukan." | Subjek 30 kata baru disusul predikat di akhir kalimat. Tiga "dan" bertumpuk sehingga pengelompokannya kabur | "Belum ditemukan penelitian sejenis yang sekaligus menerapkan akun per staf dengan hak per peran dan proyek, jejak audit perubahan, serta pemulihan data pada sistem yang sudah berjalan." |
| B1-14 | 63 | "...antarmuka pemrograman yang dibacanya tetap diuji agar data ... tetap tampil dengan benar." | "tetap" diulang dalam satu kalimat | "...tetapi antarmuka pemrograman yang dibacanya tetap diuji agar data progres, dokumentasi, dan pembayaran tampil dengan benar." |

Kalimat yang tidak perlu diubah:
- "penyebab pastinya" (baris 23) ditandai pemindai sebagai ragam nonakademik. Di sini artinya "penyebab yang pasti", bukan kata pengisi seperti "tentunya". **Dibiarkan.**
- Paragraf satu kalimat pada 1.3 dan 1.6 adalah pengantar daftar. **Boleh.**

---

## Bab 2 Landasan Kepustakaan

### 2.1 Penelitian Terdahulu

| No | Baris | Kutipan | Masalah | Saran |
|---|---|---|---|---|
| B2-01 | 42 | "Penelitian terdahulu ditelaah untuk tiga keperluan. Keperluan pertama adalah... Keperluan kedua adalah... Keperluan ketiga adalah..." | Tidak hemat: empat kalimat berpola sama untuk satu daftar | "Penelitian terdahulu ditelaah untuk tiga keperluan, yaitu menunjukkan bahwa masalah pada PodoRukun Track juga muncul pada sistem sejenis, menemukan bagian yang belum dikerjakan penelitian sebelumnya, dan mengambil pola rancangan serta pengujian yang dapat dipakai." |
| B2-02 | 42 | "Delapan penelitian dibagi dalam dua kelompok." | Kolokasi: *dibagi menjadi / ke dalam* | "Delapan penelitian dibagi menjadi dua kelompok." |
| B2-03 | 60 | Kalimat 1: "Pada Tabel 2.1, tanda "-" berarti hal tersebut tidak dibahas dalam artikelnya." | Kepaduan: keterangan lambang tabel membuka paragraf analisis | Pindahkan ke baris keterangan tepat di bawah Tabel 2.1 ("Keterangan: tanda - berarti ..."). Paragraf kemudian dibuka dengan "Kelompok A memperlihatkan ..." |
| B2-04 | 60 | "...menghapus seluruh data penjadwalan dan progres, dan pengamanan penghapusan hanya berupa pesan konfirmasi." | "dan" ganda, dua gagasan | "Pada sistem Herdiansah, et al. (2025), admin proyek menambah, mengubah, dan menghapus seluruh data penjadwalan dan progres. Pengamanan penghapusan pada sistem tersebut hanya berupa pesan konfirmasi." |
| B2-05 | 60 | "Pola tersebut sama dengan keadaan PodoRukun Track saat ini, ..., padahal analisis pada penelitian yang sama mencatat lemahnya kontrol terhadap data laporan." | Konjungsi salah sasaran: "padahal" mempertentangkan analisis Herdiansah dengan **rancangannya sendiri**, tetapi diletakkan pada kalimat yang membahas PodoRukun | "Padahal, analisis pada penelitian tersebut mencatat lemahnya kontrol terhadap data laporan. Pola satu peran admin ini sama dengan keadaan PodoRukun Track saat ini, yaitu satu peran admin memegang hak ubah dan hapus pada semua modul." |
| B2-06 | 62 | "Riwayat yang tersedia berupa daftar laporan, bukan catatan perubahan, dan keterbatasan maupun saran penelitian tersebut tidak menyinggung jejak audit." | Dua gagasan dengan "dan" | "Riwayat yang tersedia berupa daftar laporan, bukan catatan perubahan. Bagian keterbatasan dan saran penelitian tersebut juga tidak menyinggung jejak audit." |
| B2-07 | 62 | "Suharso dan Rahman (2026) dipakai sebagai preseden..." | Kepaduan: paragraf tentang Majid berpindah ke Suharso tanpa penanda | "Dari kelompok yang sama, Suharso dan Rahman (2026) dipakai sebagai preseden model *incremental* ..." |
| B2-08 | 64 | Seluruh paragraf (9 kalimat, ±190 kata) | Terlalu padat: empat penelitian dan simpulan penggunaan menumpuk dalam satu paragraf | Pecah sesudah kalimat Asrofi. Paragraf (a) memuat kalimat topik, Mary, dan Asrofi. Paragraf (b) memuat Wantah, Dewi, dan kalimat "Penelitian ini memakai pola ...". |
| B2-09 | 64 | "Mary dan Febriyani (2025) merupakan satu-satunya penelitian yang memperkuat sistem yang sudah berjalan." | Klaim mutlak tanpa batas cakupan | "Di antara delapan penelitian pada Tabel 2.1, Mary dan Febriyani (2025) merupakan satu-satunya penelitian yang memperkuat sistem yang sudah berjalan." |
| B2-10 | 64 | "Pemeriksaan kodenya mencatat bahwa belum ada pencatatan eksplisit dan menyarankan pencatatan untuk menelusuri tindakan admin." | "Pemeriksaan" dijadikan pelaku *menyarankan*. Objek "pencatatan eksplisit" juga kabur (pencatatan apa?) | "Hasil pemeriksaan kode pada penelitian tersebut mencatat belum adanya pencatatan (*logging*) eksplisit, dan penulisnya menyarankan pencatatan untuk menelusuri tindakan admin." |
| B2-11 | 64 | "...dan detail perubahan data, dan *log* tersebut hanya dipantau *owner*." | "dan" ganda | "...dengan *log* aktivitas yang mencatat nama pengguna, waktu, jenis aktivitas, dan detail perubahan data. *Log* tersebut hanya dipantau *owner*." |
| B2-12 | 66 | "Celah pertama ialah bahwa penelitian ... Celah kedua ialah bahwa penelitian ..." | "ialah bahwa" berlebih | "Celah pertama terletak pada penelitian berobjek perumahan yang menerapkan kendali akses pada sistem baru tanpa membahas keadaan ketika satu akun dipakai beberapa orang maupun penelusuran perubahan data. Celah kedua terletak pada penelitian yang sudah mencatat aktivitas, tetapi menerapkannya pada sistem baru, sedangkan satu-satunya penguatan sistem berjalan pada telaah ini justru belum mencatat tindakan admin." |
| B2-13 | 66 | "Kedua celah tersebut berakibat langsung pada PodoRukun Track." | Logika: celah pustaka tidak *berakibat* pada sebuah sistem. Yang dimaksud adalah relevansinya | "Kedua celah tersebut berkaitan langsung dengan keadaan PodoRukun Track." |
| B2-14 | 66 | "Karena itu, penelitian ini mengerjakan ... Karena sistemnya sudah dipakai, kedua fitur juga harus ..." | Dua kalimat berurutan dibuka dengan "Karena" | "Sistem tersebut sudah dipakai sehingga kedua fitur juga harus menyatu dengan data dan fitur lama tanpa mengganggu fungsi yang sedang berjalan." |

### 2.2 Landasan Teori

| No | Baris | Kutipan | Masalah | Saran |
|---|---|---|---|---|
| B2-15 | 76 | "Modul yang tersedia antara lain adalah proyek ..." | "antara lain adalah" mubazir | "Modul yang tersedia antara lain proyek dan klaster, unit, ..." |
| B2-16 | 89 | "PodoRukun Track termasuk sistem tipe E karena dipakai dalam proses bisnis perusahaan, dan kebutuhan pengendalian akses serta jejak audit baru tampak setelah sistem dipakai oleh beberapa bidang." | Klausa kedua bisa dibaca sebagai alasan kedua sistem tipe E. Kata "dipakai" juga muncul dua kali | "PodoRukun Track termasuk sistem tipe E karena dipakai dalam proses bisnis perusahaan. Kebutuhan pengendalian akses dan jejak audit pada sistem ini pun baru tampak setelah beberapa bidang menggunakannya." |
| B2-17 | 95 | Paragraf 2 kalimat (pengantar tiga kontrol NIST) | (a) Paragraf belum berkembang. (b) Paragraf pembuka subbab berjudul RBAC tidak menyebut RBAC sama sekali. (c) Aposisi "yaitu ..." berada jauh dari "Tiga kontrol" | Diterapkan: "Tiga kontrol dari katalog tersebut, yaitu identitas unik, pemisahan tugas, dan hak minimum, menjadi dasar pengendalian akses pada penelitian ini. Identitas unik ditegakkan melalui akun perorangan, sedangkan pemisahan tugas dan hak minimum ditegakkan melalui kendali akses berbasis peran yang menjadi pokok subbab ini." |
| B2-18 | 105 | "Karena itu, jejak audit yang baik mencatat nilai lama dan nilai baru pada setiap perubahan dan tidak dapat diubah atau dihapus melalui aplikasi sehingga data yang keliru dapat ditelusuri dan dikembalikan." | (a) "Karena itu" hanya berlaku untuk bagian *tidak dapat diubah* (akibat dari risiko manipulasi), tidak untuk *nilai lama/baru*. (b) "yang baik" bersifat menilai tanpa ukuran. (c) Kalimat memuat dua gagasan sekaligus | "Karena itu, catatan audit perlu dilindungi agar tidak dapat diubah atau dihapus melalui aplikasi. Selain itu, pencatatan nilai lama dan nilai baru pada setiap perubahan memungkinkan data yang keliru ditelusuri dan dikembalikan." |
| B2-19 | 107 | "...masa simpan data terhapus perlu ditetapkan dengan memperhatikan kedua pasal tersebut." | Rujukan kabur: paragraf menyebut tiga pasal (31, 43, 44) | "...dengan memperhatikan Pasal 31 dan Pasal 44 tersebut." atau "...dengan memperhatikan ketentuan perekaman dan pemusnahan tersebut." (pilih sesuai maksud) |
| B2-20 | 113 | "Model yang dipakai perlu dipilih sesuai keadaan proyek karena hampir semua perusahaan dalam survei ... memakai perpaduan beberapa pendekatan..." | "karena" keliru: temuan survei tidak menjadi *sebab* model perlu dipilih, melainkan bukti pendukung | "Model yang dipakai perlu dipilih sesuai keadaan proyek. Hal ini sejalan dengan survei terhadap 69 praktisi di Eropa yang menemukan bahwa hampir semua perusahaan memakai perpaduan beberapa pendekatan pengembangan sesuai proyek masing-masing (Kuhrmann, et al., 2019)." |
| B2-21 | 138 | "...sedangkan Aprilisa dan Aulia (2024) memakai model *prototyping* agar kebutuhan pengguna lebih dipahami melalui evaluasi prototipe berulang." | Kepaduan: tidak jelas apa yang didukung kalimat ini. Pembaca tidak tahu kenapa Aprilisa disebut | Tambahkan kaitannya: "..., sedangkan Aprilisa dan Aulia (2024) memakai model *prototyping* karena kebutuhan pengguna perlu dipahami melalui evaluasi prototipe berulang, keadaan yang berbeda dari kasus ini karena kebutuhan sudah relatif jelas (Tabel 2.2)." |
| B2-22 | 142 & 150 | "Setiap inkremen menjalankan urutan komunikasi, ... sehingga fungsi bertambah dari satu inkremen ke inkremen berikutnya." (142), diulang pada paragraf 150 | Pengulangan: gagasan yang sama muncul dua kali dalam jarak dua paragraf | Hapus kalimat ketiga pada baris 142. Paragraf baris 150 sudah menjelaskannya ketika membahas Gambar 2.1. |
| B2-23 | 152 | "Alur proses setiap inkremen juga dapat memakai paradigma prototipe." | Kalimat menyimpang: tidak dipakai dan tidak dibahas lagi dalam penelitian ini | Hapus. Bila ingin dipertahankan, tambahkan alasan bahwa penelitian ini tidak memakainya. |
| B2-24 | 156 | "...tiga kelas metode penemuan, yaitu metode berbasis bukti (...) yang menelaah dokumen, mengamati proses, atau menggali catatan sistem, metode berbasis wawancara (...), dan metode berbasis lokakarya (...)." | Koma bersarang: daftar di dalam butir pertama bercampur dengan daftar tiga kelas | Pakai titik koma antarbutir: "...yaitu metode berbasis bukti (*evidence-based discovery*) yang menelaah dokumen, mengamati proses, atau menggali catatan sistem; metode berbasis wawancara (*interview-based discovery*); dan metode berbasis lokakarya (*workshop-based discovery*)." |
| B2-25 | 203 | "...hanya tepat bila tujuan kinerja yang ditetapkan adalah kualitas, dengan konsekuensi waktu atau biaya proses dapat bertambah." | Frasa "dengan konsekuensi" langsung disusul klausa tanpa penghubung, sehingga konstruksinya tidak lengkap | "...hanya tepat bila tujuan kinerja yang ditetapkan adalah kualitas, dengan konsekuensi bahwa waktu atau biaya proses dapat bertambah." |
| B2-26 | 249 | "Bagian ini penting bagi penelitian ini karena..." | "ini" diulang | "Bagian tersebut penting bagi penelitian ini karena ..." |
| B2-27 | 318 | Paragraf satu kalimat: "Kasus uji *black box* dapat dijalankan secara otomatis, seperti yang dilakukan Ayu, et al. (2024) dengan alat pengujian otomatis, sehingga status lulus atau gagal tidak bergantung pada penilaian penguji." | (a) Paragraf hanya satu kalimat. (b) Kata "otomatis" diulang. (c) "sehingga" tampak melekat pada klausa "seperti yang dilakukan" | "Kasus uji *black box* dapat dijalankan secara otomatis sehingga status lulus atau gagal tidak bergantung pada penilaian penguji. Ayu, et al. (2024) menerapkan cara ini dengan alat pengujian otomatis. Penelitian ini menempuh cara yang sama dengan menjalankan seluruh kasus uji melalui pelari uji (subbab 3.8.3)." |
| B2-28 | 322 | "Uji terima dapat dilaksanakan dengan kuesioner yang mengukur penilaian pengguna, seperti yang dilakukan Putri, ... (2026), atau dengan skenario yang dijalankan pengguna ..." | Sisipan sitasi memotong pasangan "dengan ... atau dengan ..." | "Uji terima dapat dilaksanakan dengan dua cara, yaitu kuesioner yang mengukur penilaian pengguna atau skenario yang dijalankan pengguna dan dinilai lulus atau gagal terhadap hasil yang diharapkan. Cara pertama dipakai antara lain oleh Putri, Afriansyah dan Prayesy (2026)." |

Pola gaya pada Bab 2 (tidak salah, tetapi monoton):
- **"Tabel 2.x menunjukkan bahwa ..."** membuka enam paragraf (baris 138, 188, 229, 249, 268, 287). Variasikan sebagian, misalnya "Dari Tabel 2.4 terlihat ...", atau langsung masuk ke isi: "Notasi *use case diagram* hanya memakai sedikit simbol ... (Tabel 2.4)."
- **"Karena itu"** muncul enam kali. Dua di antaranya tidak tepat secara logika (B2-18 dan B2-14).

---

## Bab 3 Metodologi Penelitian

| No | Baris | Kutipan | Masalah | Saran |
|---|---|---|---|---|
| B3-01 | 14 | "Tipe ini dipilih karena memenuhi dua syarat, yaitu sistem ... sudah dipakai ... dan terdapat sedikitnya dua masalah ..." | Subjek keliru: yang memenuhi syarat adalah **kasus penelitian**, bukan tipe penelitian | "Tipe ini dipilih karena kasus penelitian memenuhi dua syarat, yaitu ..." |
| B3-02 | 28 | Seluruh paragraf (9 kalimat) | Dua topik: subjek penelitian dan jadwal tiga kunjungan | Pecah sebelum "Penelitian melibatkan PT PodoRukun dalam tiga kunjungan." |
| B3-03 | 28 | "Kunjungan pertama adalah wawancara konfirmasi ... Kunjungan kedua adalah evaluasi ... Kunjungan ketiga adalah uji terima ..." | Ketidaksesuaian kategori: kunjungan bukan wawancara, melainkan wadah kegiatannya | "Kunjungan pertama berisi wawancara konfirmasi proses bisnis yang berjalan dan kebutuhan. Kunjungan kedua berisi evaluasi inkremen pertama oleh pengawas. Kunjungan ketiga berisi uji terima oleh staf dari setiap peran." |
| B3-04 | 86 | "Rancangan disusun dengan pendekatan berorientasi objek, yaitu *class diagram* dan *sequence diagram* ..." | "yaitu" menyamakan pendekatan dengan diagram | "Rancangan disusun dengan pendekatan berorientasi objek melalui *class diagram* dan *sequence diagram* untuk alur utama (subbab 2.2.10), serta rancangan skema data beserta migrasinya." |
| B3-05 | 109 | "Kasus uji yang gagal diperbaiki lalu dijalankan ulang sampai lulus." | Logika: yang diperbaiki adalah **kode**, bukan kasus ujinya. Kalimat ini bisa dibaca seolah kasus uji diubah agar lulus | "Bila ada kasus uji yang gagal, kode diperbaiki, lalu kasus uji tersebut dijalankan ulang sampai lulus." |
| B3-06 | 130 | "Peneliti merangkap sebagai pengembang dan penguji, sehingga untuk membatasi subjektivitas, pengujian dijalankan otomatis dan pelaksanaan uji terima direkam." | "sehingga untuk" bertumpuk dan kalimatnya kusut | "Peneliti merangkap sebagai pengembang dan penguji. Untuk membatasi subjektivitas, pengujian dijalankan otomatis dan pelaksanaan uji terima direkam." |
| B3-07 | 212 | "Model BPMN *as-is* dan *to-be* juga dibandingkan untuk menunjukkan perubahan pembagian tugas." | Kalimat menyimpang: paragraf membahas batas tafsir hasil skenario, sedangkan kalimat ini membahas pembandingan model | Pindahkan ke akhir paragraf baris 134 (cara penilaian setiap versi) atau ke sesudah daftar lima skenario. |
| B3-08 | 243 | "Penelitian dimulai awal Oktober 2026 dengan satu kunjungan perusahaan pada setiap tahap penting." | Ambigu: terbaca seolah penelitian *dimulai dengan* sebuah kunjungan | "Penelitian dimulai pada awal Oktober 2026 dan menjadwalkan satu kunjungan perusahaan pada setiap tahap penting." |
| B3-09 | 237 | "Camunda Modeler dipakai untuk BPMN, sedangkan PlantUML dipakai untuk diagram UML." | Mengulang isi baris "Pemodelan" pada Tabel 3.6 | Hapus, atau ganti dengan alasan pemilihannya bila ada. |

Paragraf pendek pada Bab 3 (baris 30, 39, 62, 145, 222) berfungsi sebagai penutup subbab atau pengantar rumus/tabel. **Boleh.**
Paragraf baris 30 (lingkungan uji, 2 kalimat) dapat diperkuat dengan rujukan ke Batasan Masalah butir 1,
misalnya: "Keputusan penerapan pada sistem produksi berada di luar lingkup penelitian (subbab 1.5)."

---

## Bab 4 Analisis Kebutuhan

| No | Baris | Kutipan | Masalah | Saran |
|---|---|---|---|---|
| B4-01 | 21 | "Tabel 4.1 merangkum hak setiap peran yang diturunkan dari kode dan telah dinyatakan sesuai oleh pengawas (A5.2)." | Rujukan "yang" ganda: *peran* atau *hak* yang diturunkan dari kode? | "Tabel 4.1 merangkum hak setiap peran. Isi tabel diturunkan dari kode dan telah dinyatakan sesuai oleh pengawas (A5.2)." |
| B4-02 | 40 | "Catatan audit mulai berjalan pada Agustus 2026 dan dipanggil pada modul ..." | Yang "dipanggil" adalah fungsi pencatatannya, bukan catatannya | "Fungsi pencatatan audit mulai berjalan pada Agustus 2026 dan dipanggil pada modul kepemilikan, ..." |
| B4-03 | 81 | "Bukti untuk menelusuri kesalahan juga hilang setiap kali data diubah atau dihapus, sedangkan volumenya terus bertambah: antara 29 Agustus ..." | "volumenya" tidak jelas merujuk ke mana (bukti? kesalahan?). "sedangkan" juga tidak menyatakan pertentangan | "Bukti untuk menelusuri kesalahan juga hilang setiap kali data diubah atau dihapus, dan jumlah kejadiannya terus bertambah. Antara 29 Agustus dan 12 Oktober 2026, penghapusan pembayaran permanen naik dari 43 menjadi 74, sedangkan perubahan pembayaran tanpa nilai lama naik dari 141 menjadi 261." |
| B4-04 | 130 | "Sistem mengembalikan data beserta relasinya dan mencatat pemulihan bila masa simpan belum berakhir." | Syarat diletakkan di akhir sehingga terbaca hanya berlaku untuk "mencatat pemulihan" | "Bila masa simpan belum berakhir, sistem mengembalikan data beserta relasinya dan mencatat pemulihan tersebut." |
| B4-05 | 235 | "Perusahaan juga menimbang masa 90 hari, tetapi memilih 30 hari ... Karena itu, masa simpan dibuat sebagai nilai yang dapat diubah pengawas (KF-10)." | "Karena itu" tidak mengikuti: memilih 30 hari bukan sebab masa simpan dibuat dapat diubah | "Masa simpan dibuat sebagai nilai yang dapat diubah pengawas (KF-10)." Bila memang ada alasan dari wawancara (misalnya perusahaan masih mungkin beralih ke 90 hari), tulis alasan itu secara eksplisit dengan kode jawabannya. |
| B4-06 | 249 | Paragraf satu kalimat sesudah Gambar 4.7 | (a) Paragraf hanya satu kalimat. (b) Gambar 4.7 sendiri tidak dijelaskan, padahal pola Bab 2 selalu menjelaskan gambar/tabel | Tambahkan penjelasan isi gambar sebelum kalimat yang ada: "Gambar 4.7 memuat tiga aktor dan tujuh *use case*. Tim teknis mencatat dan memperbarui progres (UC03), sedangkan CS mencatat dan mengubah pembayaran (UC04); keduanya dapat menghapus data dalam bidangnya (UC05). Pengawas mengelola akun staf dan peran (UC01), mengelola penugasan proyek (UC02), memulihkan data terhapus (UC06), dan melihat jejak audit (UC07)." Isinya sesuai dengan berkas `.puml`. |

Kalimat yang tidak perlu diubah:
- "upaya terbaik (*best effort*)" (baris 40, 73) ditandai pemindai sebagai klaim. Ini istilah teknis, bukan klaim mutu. **Dibiarkan.**
- "catatan audit menjadi satu-satunya sarana" (baris 206) sudah dibatasi oleh syarat di depannya ("Karena staf boleh mengubah ..."). **Dibiarkan.**

---

## Lintas bab

| No | Lokasi | Masalah | Saran |
|---|---|---|---|
| L-01 | B2: 131, 156, 200, 324. B3: 130, 243. B4: 97, 134 | Koma sebelum *sehingga* yang menghubungkan induk dan anak kalimat. EYD V: koma tidak dipakai bila anak kalimat mengikuti induk kalimat | Hapus komanya, misalnya "...umpan balik yang segera sehingga beberapa metode dianjurkan untuk dipadukan." |
| L-02 | B1: 23 dan B4: 77 | Keterangan pengawas tidak seragam: Bab 1 menulis "**kemungkinan** berasal dari uji coba ... penyebab pastinya **tidak dapat** ditelusuri", sedangkan Bab 4 menulis "**kemungkinan besar** ... jejaknya **sulit** ditelusuri ulang" | Samakan dengan jawaban A3.5 pada lembar wawancara. |
| L-03 | B1: 23 dan B4: 77 | "waktu **input**nya tercatat" dan "waktu **pembuatan**nya tercatat" untuk hal yang sama | Pilih satu, disarankan "waktu pembuatannya". |
| L-04 | B2: 101 ("peladen (*server*)") dan B4: 40, KF-03 ("sisi server") | Istilah sudah didefinisikan sebagai *peladen* pada Bab 2, tetapi Bab 4 memakai *server* | Pakai satu bentuk di seluruh naskah. |

---

## Catatan Substantif

Hal berikut bukan masalah bahasa, tetapi dapat dipertanyakan penguji.

1. **Bab 2 baris 99:** "RBAC menegakkan **ketiga** kontrol tersebut". RBAC menegakkan pemisahan tugas (AC-5) dan hak minimum (AC-6). Identitas unik (IA-2) ditegakkan oleh akun perorangan, bukan oleh peran. Pertimbangkan "RBAC menegakkan pemisahan tugas dan hak minimum, sedangkan identitas unik ditegakkan melalui akun perorangan".
2. **Bab 2 baris 105 dan 107:** Pernyataan "jejak audit ... mencatat nilai lama dan nilai baru" tidak bersitasi, dan "nilai lama pada jejak audit menjadi dasar pemulihan" tidak sejalan dengan kalimat berikutnya. Kalimat itu menjelaskan bahwa pemulihan dilakukan melalui *soft delete* (data tidak dibuang), bukan dari nilai di jejak audit. Perlu dipastikan mana yang dimaksud. Bila nilai lama/baru adalah operasionalisasi penelitian ini, tandai demikian. Sumbernya perlu dicari dan diverifikasi.
3. **Bab 4 baris 167:** Disebutkan bahwa "pihak yang membaca log dan memulihkan data tidak dapat mengubah data operasional". Namun, Tabel 4.6 memberi pengawas hak T pada *Proyek baru* dan *Akun pembeli*. Bila keduanya tidak dianggap data operasional, sebutkan batasannya agar tidak terbaca bertentangan.
4. **Pengulangan data Bab 1 di Bab 2 baris 66:** Angka 99%, 236, dan 74 diulang. Ini wajar untuk menautkan celah dengan kasus, tetapi cukup salah satu angka disertai rujukan "(subbab 1.1)" bila ingin lebih ringkas.

## Ringkasan jumlah temuan

| Bab | Temuan kalimat/paragraf | Paling penting |
|---|---|---|
| 1 | 14 | B1-02, B1-04, B1-08, B1-13 |
| 2 | 28 | B2-05, B2-08, B2-13, B2-18, B2-27 |
| 3 | 9 | B3-01, B3-05, B3-06 |
| 4 | 6 | B4-03, B4-05, B4-06 |
| Lintas bab | 4 | L-02 |
