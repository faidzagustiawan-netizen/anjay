# Audit sitasi proposal skripsi v2

**Status:** temuan audit telah ditindaklanjuti atas permintaan penulis. Lihat [laporan penerapan dan pemeriksaan revisi](<Revisi/Laporan Penerapan Audit.md>). Isi di bawah merupakan catatan versi sebelum revisi, bukan daftar masalah tersisa pada versi terbaru.

Tanggal pemeriksaan: 13 Oktober 2026. Dokumen: **Proposal Skripsi v2 - sitasi Mendeley.docx**, beserta PDF 34 halaman. Versi terakhir yang diperiksa tersimpan pukul **15.41.15** (DOCX) dan **15.41.19** (PDF), waktu lokal. Hash dan hasil pemeriksaan otomatis disimpan dalam `audit-manifest-final.json`.

## Kesimpulan

**Tidak ditemukan referensi fiktif dalam 31 entri yang diperiksa. Namun, belum semua pernyataan dalam proposal merepresentasikan sumber secara tepat.** Masalah utama adalah kesimpulan yang melampaui laporan sumber, ringkasan penelitian terdahulu yang melewatkan fitur, dan parafrasa yang menghilangkan pembatas penting.

Sumber keberadaan dan isi berhasil ditelusuri melalui 30 PDF referensi serta foto buku McLeod–Schell yang pembacaannya telah diizinkan. Halaman penerbit atau organisasi diperiksa sebagai pembanding metadata bila dapat diakses. Keberadaan sumber tidak berarti seluruh klaim dalam artikel sumber telah dibuktikan secara independen.

Proposal layak menjadi bahan diskusi pembimbing, tetapi **sebaiknya koreksi substansi di bawah dilakukan sebelum mencetak versi final**. Audit ini tidak mengubah naskah, metadata Mendeley, maupun PDF proposal.

## Pemeriksaan integritas

| Pemeriksaan | Hasil |
|---|---|
| Kontrol sitasi Mendeley dalam DOCX | 83 |
| Kemunculan item sumber dalam kontrol sitasi | 85; satu kontrol mengandung tiga sumber |
| Item sumber unik | 31 |
| Entri daftar referensi | 31 |
| Kontrol sitasi kosong | 0 |
| Judul item sitasi yang tidak ditemukan dalam daftar referensi | 0 |
| Tampilan sitasi DOCX yang tidak ditemukan dalam teks PDF | 0 |
| Perubahan terlacak berupa sisipan/penghapusan dalam XML | 0 / 0 |

Hasil tersebut berlaku untuk kontrol sitasi yang tertanam dalam dokumen. **Panduan Skripsi Filkom disebut di luar kontrol tersebut dan belum dimasukkan ke daftar referensi.** Pemeriksaan ini tidak mengakses pustaka akun Mendeley atau membuktikan status sinkronisasinya.

Nomor halaman sumber di bawah adalah nomor halaman tercetak, bukan urutan halaman penampil PDF. Penanda `P220`, misalnya, menunjuk paragraf XML pada `proposal-paragraf-terverifikasi.txt`, bukan halaman proposal.

## Koreksi substansi sebelum cetak final

### 1. Klaim tidak membahas penghapusan data bertentangan dengan Herdiansah

**Lokasi:** Tabel 2.1 baris Herdiansah dan pembahasan kelompok A, P163/P220; pembahasan pada halaman 7 proposal.

Naskah menyatakan seluruh penelitian kelompok A tidak membahas jejak audit maupun penghapusan data. Padahal **Herdiansah dkk. (2025), hlm. 458**, menjelaskan admin menghapus data penjadwalan dan sistem menampilkan pesan konfirmasi. Hlm. 459 juga memasukkan penghapusan dalam cakupan pengujian.

**Perbaikan:** isi kolom tabel dengan “Penghapusan data penjadwalan disertai konfirmasi; pemulihan data terhapus tidak dijelaskan (hlm. 458–459).” Ubah simpulan kelompok A menjadi pernyataan tentang **belum dibahasnya pemulihan data terhapus**, bukan ketiadaan pembahasan penghapusan secara keseluruhan.

### 2. Waterfall keliru disebut tidak menyediakan iterasi

**Lokasi:** Tabel 3.1, P278: “iterasi yang diminta Panduan (S6) tidak tersedia”.

**Pressman (2010), hlm. 40**, justru menyatakan model linear dapat mengakomodasi iterasi, walaupun secara tidak langsung. Panduan B.1.1.4 menghendaki proses sesuai SDLC dengan jumlah iterasi disesuaikan kasus; ketentuan itu tidak dengan sendirinya melarang waterfall.

**Usulan:** “Waterfall kurang sesuai dengan rencana penyerahan dan evaluasi produk secara bertahap pada penelitian ini; iterasi dapat diakomodasi secara tidak langsung (Pressman, 2010, hlm. 40).” Alasan pemilihan incremental dapat dipertahankan berdasarkan kebutuhan kasus, tanpa menyatakan waterfall tidak mampu beriterasi.

### 3. Beberapa kesimpulan fitur melampaui bukti artikel

**Lokasi:** P92, P205, P220–221.

- **Wantah dkk. (2026), hlm. 304:** tabel pengujian menunjukkan admin berhasil menghapus data barang. Ini tidak membuktikan penghapusan permanen, tidak adanya konfirmasi, atau tidak adanya mekanisme pemulihan. Ganti “menghapus data langsung” dengan “menyediakan penghapusan data barang; mekanisme pemulihan tidak dijelaskan”.
- **Dewi dan Asmunin (2026):** uraian log aktivitas mendukung kolom tabel. Akan tetapi, “belum disertai penghapusan yang dapat dipulihkan” sebaiknya menjadi “tidak menjelaskan mekanisme pemulihan data terhapus”.
- **Majid dkk. (2026):** ketiadaan pembahasan jejak audit atau pemulihan tidak cukup untuk memastikan fitur sama sekali tidak ada pada implementasi. Gunakan “artikel tidak menjelaskan ...”.
- Simpulan “belum ada penelitian ... yang memeriksa progres sebelum sampai ke pembeli” sebaiknya dibatasi menjadi “Dalam penelitian yang ditelaah pada Tabel 2.1, belum ditemukan uraian pemeriksaan progres sebelum ditampilkan kepada pembeli.”

Pembedaan ini menjaga dasar kesenjangan penelitian: yang dapat dipastikan dari penelusuran artikel adalah **apa yang dilaporkan**, bukan seluruh kemampuan kode aplikasinya.

### 4. Perbedaan peran belum membuktikan pemisahan tugas statis

**Lokasi:** P221 dan penerapan definisi pada P229.

Definisi yang dikutip dari **Kim dkk. (2020), hlm. 167**, membedakan pembatasan penetapan peran yang bertentangan dari pembatasan penggunaan hak. Majid dan Wantah memperlihatkan peran pengaju dan pemeriksa yang berbeda, tetapi artikel yang diperiksa tidak menjelaskan larangan satu pengguna memegang kedua peran. Karena itu, frasa **“hanya berbentuk statis” belum ditopang bukti yang cukup**.

**Usulan:** “Kedua penelitian membedakan peran pengaju dan penyetuju, tetapi tidak menjelaskan pembatasan kombinasi peran maupun penolakan persetujuan atas ajuan sendiri.”

Untuk rancangan penelitian sendiri, matriks hak akses F1 baru dapat disebut menegakkan pemisahan tugas statis apabila ada aturan kombinasi peran yang dilarang dan penegakannya. Matriks hak akses saja belum cukup. Ini persoalan penerapan konsep yang dikutip, bukan ketidakabsahan sumber Kim.

### 5. Ringkasan Suharso melewatkan autentikasi dan UAT

**Lokasi:** Tabel 2.1, P179/P182.

**Suharso dan Rahman (2026), hlm. 64**, membahas autentikasi JWT untuk staf penjualan, teknisi, dan administrator. Hlm. 65–66 membahas black box/equivalence partitioning serta **UAT 88,75%**. Kolom akses hanya berisi tanda “-” dan kolom pengujian hanya menyebut black box/EP.

**Perbaikan:** tulis “Autentikasi JWT; pembatasan rinci per peran tidak dijelaskan” dan tambahkan “UAT 88,75%”. JWT tidak otomatis membuktikan adanya RBAC; jangan mengubahnya menjadi klaim RBAC tanpa bukti. Ringkasan pengujian juga didukung [halaman artikel penerbit](https://e-journal.upr.ac.id/index.php/JTI/article/view/25283).

### 6. Parafrasa Pasal 44 menghilangkan syarat

**Lokasi:** subbab jejak audit/penghapusan, P237; halaman 9 proposal.

Naskah menyatakan data dimusnahkan bila masa retensinya habis. **UU 27/2022 Pasal 44 ayat (1) huruf a** menyebut berakhirnya retensi **dan** keterangan dimusnahkan berdasarkan jadwal retensi arsip. Pasal tersebut juga memuat kondisi lain. Menghapus syarat itu menjadikan ringkasan terlalu mutlak.

**Usulan:** “Pasal 43 dan 44 mengatur kewajiban penghapusan dan pemusnahan data pribadi dalam kondisi yang ditentukan, termasuk berakhirnya masa retensi disertai keterangan dimusnahkan berdasarkan jadwal retensi arsip.”

Pisahkan kalimat tersebut dari pilihan desain hapus sementara F4: undang-undang ini tidak secara langsung memerintahkan penggunaan soft delete. Pasal 31 tentang perekaman kegiatan pemrosesan telah dirujuk sesuai teks sumber. Identitas dan status peraturan ditelusuri melalui [JDIH BPK](https://peraturan.bpk.go.id/Details/229798/uu-no-27-tahun-2022); pemeriksaan makna pasal memakai PDF peraturan lokal.

## Ketepatan cakupan dan metadata

### 7. Tahun Putri perlu diselaraskan karena penerbit tidak konsisten

Naskah dan PDF artikel memakai 2025. Akan tetapi, [halaman resmi TeIKa](https://jurnal.unai.edu/teika/article/view/4426) menampilkan tanggal terbit **20 Januari 2026** dan format sitasi **2026**, sementara nomor terbitannya tetap **15(2), 2025**. DOI `10.36342/ztavmp10` sudah ada pada versi terbaru proposal.

Ini **konflik metadata penerbit, bukan bukti sumber fiktif**. Pilihan yang dapat dipertanggungjawabkan adalah mengikuti format sitasi penerbit saat ini (2026) secara konsisten pada metadata, sitasi, dan daftar referensi, sambil mempertahankan identitas volume/nomor. Bila tetap memakai tahun terbitan 2025, simpan dasar pemilihannya; jangan menilai 2025 sebagai tahun karangan. Isi tentang penggunaan kuesioner UAT sesuai sumber.

### 8. Cakupan “seluruhnya” dan “satu-satunya” perlu dibatasi

- P220 mengatakan seluruh penelitian kelompok A “membangun sistem baru”, sedangkan baris **Ginting** sendiri menyatakan hasil berupa rancangan. Lebih tepat “merancang atau membangun sistem baru”. Sumber Ginting menggunakan beberapa ungkapan implementasi yang tidak konsisten, sehingga jangan menyimpulkan status implementasinya lebih pasti daripada laporan artikel.
- P221 menyebut **Mary** satu-satunya penelitian yang mengubah sistem berjalan. Jika yang dimaksud sembilan penelitian Tabel 2.1, nyatakan batas itu. **Yuricha dan Phan (2023), hlm. 342**, yang juga dikutip dalam proposal, membahas penerapan RBAC pada sistem SCM Laravel yang sudah ada.
- “Lingkupnya terbatas pada kendali akses” terlalu menyederhanakan Mary karena artikel juga membahas rate limiting. Lebih tepat “berfokus pada penguatan keamanan melalui RBAC dan rate limiting”.

### 9. Temuan historis jangan dijadikan keadaan umum tanpa batas waktu

- **Rehman dkk. (2022):** tinjauan itu mendukung keterbatasan teknik pemantauan otomatis dan kebutuhan keterlibatan manusia dalam literatur yang ditelaah. Gunakan “Dalam tinjauan Rehman dkk. (2022), ...” agar tidak seolah membuktikan keadaan semua teknologi pada 2026.
- **Osborne dan Chikofsky (1990), melalui Pressman hlm. 763:** uraian tentang banyak perangkat lunak yang mengalami perubahan tidak menyediakan pengukuran proporsi perangkat lunak saat ini. Ganti “Sebagian besar perangkat lunak yang berjalan pernah ...” dengan “Osborne dan Chikofsky ... menggambarkan perubahan perangkat lunak, antara lain pemindahan platform, adaptasi teknologi, dan penambahan kemampuan.” Bentuk sitasi sekundernya sudah ada.
- **Kuhrmann dkk. (2019):** generalisasi tentang pendekatan hibrida sebaiknya tetap dikaitkan dengan praktik dalam sampel studi, bukan seluruh organisasi di dunia.

### 10. Tambahkan identitas Panduan dan rapikan atribusi sekunder

Panduan Skripsi Filkom UB versi 3.0 menjadi dasar pemilihan pendekatan, pengujian, dan SDLC, tetapi belum memiliki entri daftar referensi. Tambahkan sumber institusional dengan identitas/tahun yang benar-benar tercantum pada pedoman, tanpa menebak tahun.

Untuk atribusi yang lebih teliti, pertimbangkan:

- Definisi statis/dinamis pada Kim hlm. 167 merujuk Botha dan Eloff. Jika mengatribusi gagasan kepada penggagas awal, gunakan sitasi sekunder atau baca sumber asli. Frasa “Kim mencatat ...” masih menggambarkan isi sumber yang memang dibaca.
- Uraian pengujian berbasis keadaan pada Pressman hlm. 497 mengacu Beizer. Terapkan prinsip yang sama jika mengklaim asal metode.
- Peringkat broken access control yang dikutip melalui Anas berasal dari OWASP Top 10 2021. Sumber langsung tersedia pada [OWASP A01:2021](https://top10.owasp.org/2021/A01_2021-Broken_Access_Control/). Top 10 dan ASVS adalah dokumen berbeda; jangan menukar entri sumbernya. Jika menambahkan Top 10, periksa kebutuhan pembeda tahun 2021a/2021b.

Ini penyempurnaan atribusi; ketiganya bukan bukti bahwa sumber yang dikutip tidak memuat pernyataan tersebut.

## Matriks seluruh 31 referensi

“Cocok” berarti isi yang dipakai dapat ditemukan dan sesuai dalam lingkup pemeriksaan; bukan penilaian kualitas keseluruhan penelitian sumber.

| No. | Sumber | Bukti isi yang diperiksa | Hasil |
|---|---|---|---|
| 1 | Kim dkk., 2020 | Hlm. 166–167: kelemahan pengendalian internal, SoD, definisi statis/dinamis | Konsep ada; penerapan label statis dalam proposal perlu koreksi, lihat 4 |
| 2 | Joint Task Force/NIST, 2020 | Hlm. 22, 36, 67, 132: akun bersama, AC-5/AC-6, AU-3, IA-2 | Cocok |
| 3 | Moh dkk., 2024 | Hlm. 219 dan 229: berbagi kata sandi, asumsi akun individual, kompromi keamanan/kemudahan | Cocok; bukan studi khusus perusahaan objek skripsi |
| 4 | UU 27/2022 | Pasal 31, 43, 44 | Ada dan relevan; parafrasa Pasal 44 perlu syarat lengkap |
| 5 | UU 8/1999 | Pasal 4 huruf c dan Pasal 7 huruf b | Cocok dengan hak/kewajiban informasi |
| 6 | Shabrina dan Aminah, 2022 | Hlm. 907: hak konsumen pada kasus keterlambatan penyerahan rumah | Cocok dalam lingkup kasus penelitian |
| 7 | Wanita dkk., 2023 | Hlm. 17, 20, 22: pelaporan pesan, empat aktor, 16 responden, penerimaan 82% | Cocok |
| 8 | Herdiansah dkk., 2025 | Hlm. 455, 457–459: RAD, informasi konsumen, admin, penghapusan, black box | Tabel dan simpulan mengabaikan penghapusan; lihat 1 |
| 9 | Suharso dan Rahman, 2026 | Hlm. 64–66: JWT, EP, UAT 88,75% | Ringkasan belum lengkap; lihat 5 |
| 10 | Majid dkk., 2026 | Hlm. 1148–1151: verifikasi staf, tampilan pimpinan, riwayat, UAT 80%, pakar | Isi positif cocok; klaim ketiadaan dan label statis perlu dibatasi |
| 11 | Pressman, 2010 | Hlm. 39–45, 76, 83; 450–451, 462, 468, 497–498; 762–763; bagian UML | Mayoritas cocok; koreksi waterfall, cakupan historis, atribusi Beizer |
| 12 | Ginting dkk., 2024 | Hlm. 157, 159, 161: akses pelanggan, progres, rancangan | Cocok sebagai kajian rancangan; hindari kepastian “membangun” |
| 13 | Mary dan Febriyani, 2025 | Hlm. 473, 479: sistem Laravel, keamanan, ketiadaan pencatatan aksi admin | Cocok; batasi “satu-satunya” dan sebut rate limiting |
| 14 | Asrofi dkk., 2026 | PDF gambar dibaca visual: hlm. 84, 88–91, empat peran, pengujian, keterbatasan peran statis | Cocok |
| 15 | Wantah dkk., 2026 | Hlm. 299, 301, 304–305: peran, riwayat persetujuan, 12 skenario, saran log | Cocok pada fakta eksplisit; “hapus langsung”/SoD perlu batas |
| 16 | Dewi dan Asmunin, 2026 | Hlm. 350, 352, 357, 359: peran, log, 20 skenario, UAT 89,06% | Isi utama cocok; pemulihan tidak dijelaskan; rentang halaman penerbit bermasalah |
| 17 | Rehman dkk., 2022 | Abstrak dan tinjauan: teknik eksperimental, keterlibatan manusia | Cocok sebagai temuan tinjauan 2022 |
| 18 | Yuricha dan Phan, 2023 | Hlm. 342–343: sistem SCM yang sudah ada, RBAC, izin berbeda | Cocok; relevan membatasi klaim hanya Mary |
| 19 | Anas dkk., 2024 | Hlm. 773: posisi broken access control dalam OWASP 2021 | Cocok sebagai kutipan tidak langsung |
| 20 | OWASP ASVS 4.0.3, 2021 | 4.1.1, 4.1.3, 4.1.5, 4.2.1; 7.1.3, 7.1.4, 7.3.3 | Nomor kontrol dan makna cocok |
| 21 | Regueiro dkk., 2021 | Abstrak/pendahuluan: kerentanan mekanisme audit dan integritas/ketersediaan | Cocok; bukan bukti implementasi audit proposal telah aman |
| 22 | Kuhrmann dkk., 2019 | Naskah penulis: abstrak dan metode, 69 praktisi Eropa | Cocok dengan batas sampel; tanggal naskah awal berbeda dari publikasi |
| 23 | Dumas dkk., 2018 | Hlm. 17, 21, 165, 168, 172, 229, 297: as-is/to-be, pengumpulan data, issue register, redesign | Cocok |
| 24 | Sulaiman dkk., 2025 | Hlm. 774 dan isi studi: analisis as-is/to-be dan simulasi BPMN | Cocok |
| 25 | OMG BPMN 2.0.2, 2013 | Hlm. 25–26: kategori elemen, pool/lane | Cocok |
| 26 | OMG UML 2.5.1, 2017 | Hlm. 305 dan 639–640: state machine, use case/actor | Cocok |
| 27 | Fedianto dkk., 2024 | Abstrak dan hlm. 220: pengujian, kelas masukan, kolom kosong diterima | Cocok |
| 28 | Ayu dkk., 2024 | Identitas Kurnia Gusti Ayu dan pengujian otomatis Katalon dalam artikel | Cocok; nama Ayu bukan referensi fiktif |
| 29 | Putri dkk., 2025/2026 | Kuesioner UAT, 31 responden, 22 pertanyaan | Isi cocok; konflik tahun penerbit, lihat 7 |
| 30 | McLeod–Schell, asli 2007/terjemahan 2008 | Foto hlm. 203–208; khususnya empat unsur RAD hlm. 205, alat hlm. 206, sistem besar hlm. 208 | Cocok; foto dibaca sesuai izin terbatas pengguna |
| 31 | Aprilisa dan Aulia, 2024 | Hlm. 334 dan 339: prototipe dievaluasi/dimodifikasi dan evaluasi pengguna | Cocok untuk alasan evaluasi prototipe; tidak membuktikan jumlah iterasi tertentu |

## Metadata yang tidak boleh langsung dianggap salah

- **Dewi:** kepala artikel menyebut 350–358, tetapi PDF berlanjut sampai halaman tercetak 359. Catat konflik ini; jangan menyebut sumber palsu atau mengganti rentang tanpa dasar metadata penerbit yang jelas.
- **Yuricha:** PDF memuat penanda tahun yang tidak konsisten, tetapi halaman penerbit menempatkannya pada terbitan 2023. Tahun 2023 dalam proposal memiliki dasar.
- **McLeod–Schell:** tahun asli 2007 dan tahun terjemahan 2008 merupakan dua informasi berbeda. Format daftar referensi proposal menyebut keduanya; tidak perlu otomatis mengganti seluruh sitasi menjadi 2008. Keterangan cetak ulang pada foto juga tidak dengan sendirinya mengubah tahun karya asli.
- **Ayu:** nama penulis terkonfirmasi pada [halaman penerbit CESS](https://jurnal.unimed.ac.id/2012/index.php/cess/en/article/view/61621). Jangan menganggap “Ayu” sebagai pengarang yang tidak ada.
- **Kuhrmann:** naskah penulis yang lebih awal tidak membatalkan tahun publikasi IEEE 2019.
- DOI atau halaman web yang gagal dimuat dalam satu percobaan tidak cukup untuk menyatakan suatu referensi fiktif.

## Batas audit dan berkas bukti

Audit mencocokkan isi proposal dengan bahan sumber yang tersedia, identitas publikasi, dan metadata penerbit yang dapat diakses. Audit tidak memeriksa keaslian data eksperimen setiap artikel, tidak menjalankan kode aplikasi penelitian terdahulu, dan tidak mengakses akun Mendeley. Klaim lapangan perusahaan ABC/PT Podorukun memerlukan bukti observasi, wawancara, atau dokumen perusahaan; artikel akademik bukan bukti hubungan korporasi tersebut.

Berkas pendamping dalam folder ini:

- `audit-manifest-final.json`: hash versi sumber dan hasil pemeriksaan struktur.
- `citations-final.json`: seluruh kontrol sitasi, teks tampilan, paragraf induk, dan metadata tertanam.
- `items-final.json`: 31 item referensi unik pada versi yang diaudit.
- `proposal-paragraf-terverifikasi.txt`: lokasi paragraf untuk menemukan kalimat yang perlu diperbaiki.
- `proposal-pdf-terverifikasi.txt`: teks PDF versi yang diaudit.
- Ekstraksi teks referensi dan render halaman Asrofi untuk pelacakan bukti.

Jika naskah disimpan ulang setelah versi 15.41 tersebut, cocokkan ulang lokasi dan status temuan. Kesesuaian jumlah sitasi dan daftar referensi tidak menghapus kebutuhan memperbaiki makna parafrasanya.
