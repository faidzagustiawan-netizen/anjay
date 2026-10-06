# Bekal Presentasi Sempro — per Slide

Disusun 14 September 2026 untuk slide `ppt sempro fix.pdf` (16 slide) dan naskah v8 (isinya sama dengan v7, hanya format penomoran dan huruf kapital judul yang berubah).
Pelengkap: `Bekal Seminar Proposal.md` (30 pertanyaan umum) dan `Bekal Sidang - Pertahanan Lampiran.md`.

---

## A. Perbaiki sebelum tampil (urut prioritas)

Kalau waktu tidak cukup untuk mengubah slide, **ucapkan koreksinya secara lisan** saat slide itu tampil. Kalimat lisannya sudah disiapkan di kolom kanan.

| # | Slide | Masalah | Perbaikan cepat / kalimat lisan |
|---|---|---|---|
| 1 | 7, butir 02 | Tertulis "penyesuaian pada sisi server berada di luar lingkup". Padahal white box, basis path, dan uji keandalan (fungsi notifikasi) dilakukan **di backend**. Penguji bisa bilang: "server di luar lingkup, tapi yang diuji server?" Naskah hanya mengecualikan penyesuaian peladen **yang diperlukan modul layanan pelanggan**. | Ubah jadi: "Fitur aplikasi pelanggan beserta penyesuaian sisi server khusus untuk aplikasi tersebut berada di luar lingkup." Lisan: "Yang di luar lingkup hanya penyesuaian server untuk aplikasi pelanggan. Sisi server modul progres tetap termasuk, karena itulah yang diuji white box dan keandalan." |
| 2 | 4 | Rumusan masalah 1 dan 2 **berbeda redaksi** dengan naskah. RM1 di slide berbunyi "dapat dianalisis menggunakan metode Prototyping" — memancing kritik "Prototyping itu model proses pengembangan, bukan metode analisis". | Samakan dengan naskah: RM1 "Bagaimanakah **hasil analisis** proses bisnis dan kebutuhan ... dengan menggunakan metode Prototyping?"; RM2 "Bagaimanakah hasil perancangan dan implementasi ... pada setiap iterasi prototipe yang teridentifikasi?" |
| 3 | 8 | "Fedianto et al." — penulisnya tiga orang. Panduan Filkom: "et al." hanya untuk empat penulis atau lebih. | Ubah jadi "Fedianto, Aditiawan dan Al Haromainy (2024)". Tambahkan tahun pada keempat nama (Herdiansah et al. 2025, Aprilisa dan Aulia 2024, Ayu et al. 2024). |
| 4 | 13 | Gambar siklus diambil dari Pressman tanpa keterangan sumber. | Tambah teks kecil di bawah gambar: "Sumber: Pressman (2010)". |
| 5 | 12 | Tidak ada panah balik. Naskah menyatakan tahap persyaratan sampai implementasi **berulang per iterasi**. Tanpa panah, alur terlihat seperti waterfall. | Lisan saat slide 12: "Tahap 04 sampai 06 berulang untuk setiap iterasi yang teridentifikasi, sesuai Gambar 3.1 pada naskah." |
| 6 | 11, baris "Analisis Data" | Isinya "Mengevaluasi kualitas produk pada karakteristik terpilih" — itu tujuan pengujian, bukan analisis data. | Ubah jadi: "Kuantitatif deskriptif: jumlah, proporsi, persentase. Tanpa uji hipotesis dan tanpa kuesioner." |
| 7 | — | **Tidak ada slide pengendalian rangkap peran**, padahal itu kekhawatiran pembimbing sendiri. | Tidak perlu slide baru. Ucapkan di slide 14 (kalimatnya ada di bagian B). |
| 8 | 14 | Angka 45 dari 100 kegagalan notifikasi tidak muncul. Tanpa angka ini, pemilihan reliability terlihat tanpa dasar. | Lisan di slide 14 (lihat bagian B). |

---

## B. Naskah bicara per slide

Target total **12–13 menit**. Jangan membaca slide; slide hanya penanda. Kalimat di bawah adalah inti, bukan untuk dihafal kata per kata.

**Slide 1 — Judul (20 detik)**
"Assalamualaikum. Saya Muhammad Faidz Agustiawan, akan mempresentasikan proposal berjudul [baca judul], di bawah bimbingan Pak Mahrus Ali dan Bu Faizatul Amalia."

**Slide 2 — Latar belakang: kebutuhan, masalah, kondisi (1 menit)**
"Di perusahaan pengembang properti, pelanggan membeli rumah dengan pembayaran bertahap, sehingga sudah terikat pada unit sebelum rumahnya berdiri. Selama pembangunan, satu-satunya pegangan pelanggan adalah informasi progres dari pengembang.
Modul pelacakan progres pada PodoRukun Track sudah dibangun dan dipakai tiga perusahaan. Yang belum ada adalah dokumentasi pengembangannya sebagai satu rangkaian yang dapat ditelusuri, dari proses bisnis sampai pengujian. Itulah fokus penelitian ini."

**Slide 3 — Alur lama dan permasalahannya (2 menit) — slide terpenting**
Tunjuk kolom kiri, lalu kanan, berpasangan.
"Sebelum sistem, satu baris lembar kerja mewakili satu unit. Tim Teknis menimpa isi sel, Marketing membuka lembar itu berkala untuk mencari perubahan, lalu mengirim pesan ke pelanggan satu per satu.
Dari struktur berkasnya terlihat empat persoalan. Pertama, tidak ada kolom capaian pekerjaan maupun waktu pencatatan. Kedua, status selesai ditulis di kolom tanggal, jadi satu kolom berisi dua jenis data. Ketiga, karena sel ditimpa, riwayat tidak dapat ditelusuri, dan Marketing hanya bisa mengandalkan ingatan untuk tahu baris mana yang berubah. Keempat, data yang sama ditangani dua kali.
Jadi masalahnya bukan medianya, tetapi cara informasi dicatat, ditelusuri, dan disampaikan."

**Slide 4–5 — Rumusan masalah dan tujuan (1 menit)**
"Ada tiga rumusan masalah yang sejajar dengan tiga tujuan: pertama analisis proses bisnis dan kebutuhan, kedua dokumentasi perancangan dan implementasi per iterasi, ketiga pengujian kualitas pada karakteristik ISO/IEC 25010 terpilih serta validasi kebutuhan bersama pengguna."
Tampilkan slide 5 sebentar saja; jangan membaca ulang.

**Slide 6 — Manfaat (30 detik)**
Sebut judul keempat kotak saja. Jangan dibaca.

**Slide 7 — Batasan (1 menit)**
Tekankan tiga butir: 01 satu modul, 03 rekonstruksi dari riwayat Mei–Agustus 2026, 05 tidak membandingkan sebelum–sesudah karena tidak ada pengukuran awal. Ucapkan koreksi butir 02 (bagian A nomor 1).

**Slide 8 — Penelitian terdahulu (1 menit)**
"Herdiansah satu domain dengan kami, tetapi memakai RAD dan hanya black box. Aprilisa dan Aulia sama-sama Prototyping, tetapi domain inventaris dan dikembangkan selama penelitian. Fedianto menggabungkan black box dan white box, tetapi tanpa analisis keandalan. Ayu memakai ISO/IEC 25010 tanpa kuesioner, tetapi hanya tahap pengujian."

**Slide 9 — Research gap (1 menit)**
Baca kalimat terakhir di atas kotak: "Kebaruannya bukan pada Prototyping atau ISO/IEC 25010 itu sendiri, melainkan pada konteks objek, sumber data pengembangan, dan pendekatan evaluasinya." Lalu baca kalimat pertanyaan di kotak.

**Slide 10 — Landasan teori (30 detik)**
"Tujuh landasan teori, dan setiap teori dipakai pada satu tahap tertentu, seperti terlihat di kolom kanan." Jangan membaca per baris.

**Slide 11 — Tipe penelitian (1 menit)**
"Penelitian implementatif tipe pengembangan, bukan pengembangan lanjut, karena proses lama belum memakai sistem informasi berbasis perangkat lunak, hanya lembar kerja dan pesan instan.
Pemodelan proses bisnis sampai implementasi bersifat rekonstruktif, **sedangkan seluruh pengujian benar-benar dilaksanakan selama penelitian**. Analisis datanya kuantitatif deskriptif, tanpa kuesioner dan tanpa uji hipotesis."

**Slide 12 — Tahapan (45 detik)**
Sebut delapan tahap sekali lewat, lalu ucapkan kalimat iterasi (bagian A nomor 5).

**Slide 13 — Prototyping (45 detik)**
"Prototyping menurut Pressman (2010) punya lima tahap berulang. Model ini tepat ketika tujuan umum sistem sudah jelas tetapi rincian fiturnya belum, dan itu kondisi awal PodoRukun Track. Iterasinya direkonstruksi dari riwayat commit: perubahan yang berkaitan dan berdekatan waktunya dikelompokkan jadi satu iterasi, dengan aturan pengelompokan yang dinyatakan eksplisit."

**Slide 14 — Rancangan pengujian (2 menit) — slide kedua terpenting**
"Dari sembilan karakteristik ISO/IEC 25010:2023, dipilih tiga lewat tiga saringan: ada dasar pemilihan, ada bukti terukur, dan pengukurannya tidak bergantung penilaian peneliti.
Dasar ketiganya berbeda. Functional suitability **diwajibkan Panduan Filkom**. Reliability **dituntut temuan lapangan: dari 100 catatan pengiriman notifikasi, 45 gagal**. Maintainability **prasyarat tujuan penelitian**, karena dokumentasi ini dimaksudkan menjadi dasar pengembangan lanjutan.
Karena saya pengembang sekaligus penguji, ada tiga pengendalian. Angka white box dihasilkan perkakas dan angka keandalan dari catatan sistem, jadi keduanya tidak bergantung pada saya. Untuk black box, kasus uji ditelaah dosen pembimbing sebelum dijalankan, pelaksanaannya diotomatisasi sehingga status lulus-gagal keluar dari pelari uji, dan pelaksanaannya direkam."

**Slide 15 — Traceability matrix (1 menit)**
"Verifikasi menjawab apakah sistem dibangun dengan benar; validasi menjawab apakah yang dibangun memang yang dibutuhkan. Validasi dilakukan lewat matriks penelusuran dari permasalahan sampai kasus uji, dan dikonfirmasi perwakilan perusahaan pada satu sesi dengan lembar bertanda tangan, sehingga pemenuhan kebutuhan tidak hanya dinyatakan oleh peneliti."

**Slide 16 — Penutup (20 detik)**
"Sebagai catatan terbuka: izin penelitian sudah diberikan lisan dan surat tertulisnya sedang diurus sebelum sesi konfirmasi. Demikian presentasi saya, mohon masukan dari Bapak dan Ibu penguji."

---

## C. Pertanyaan yang dipancing langsung oleh slide ini

Pertanyaan umum (kenapa 3 karakteristik, kenapa tidak UAT, rangkap peran, dan seterusnya) sudah ada di `Bekal Seminar Proposal.md`. Bagian ini khusus pertanyaan yang **muncul karena kalimat pada slide**.

**S1. (Judul) "Judulnya 'pengembangan', tapi slide 7 bilang tidak mengembangkan ulang. Jadi Anda mengembangkan atau tidak?"**
Pengembangannya memang terjadi, pada Mei sampai Agustus 2026, dan mengikuti pola Prototyping. Penelitian ini tidak membangun ulang sistem dari awal, tetapi mendokumentasikan pengembangan tersebut secara sistematis sesuai kaidah rekayasa perangkat lunak. Tahap pemodelan sampai implementasi bersifat rekonstruktif, sedangkan pengujian dilaksanakan nyata selama penelitian (naskah Subbab 3.1).

**S2. (Slide 3) "Dari mana Anda tahu alur lama seperti itu? Buktinya apa?"**
Dari struktur berkas lembar kerja yang diberikan perusahaan dan keterangan pelaku. Yang dianalisis struktur kolom dan jenis isiannya, bukan isi datanya, karena isi berkas milik perusahaan (Subbab 3.6.2, batasan nomor 5). Model yang dihasilkan lalu dikonfirmasikan kembali kepada perusahaan (Subbab 3.6.3, Lampiran A).

**S3. (Slide 2) "Masalahnya sudah diselesaikan sistem. Lalu masalah penelitiannya apa?"**
Masalah penelitiannya bukan masalah lembar kerja, tetapi ketiadaan dokumentasi dan bukti terukur bahwa sistem yang dibangun benar-benar menjawab masalah itu dan berkualitas. Tanpa itu, sistem tidak dapat dipertanggungjawabkan secara teknis dan sulit dikembangkan lanjut.

**S4. (Slide 4, RM1) "Prototyping itu model proses, bukan metode analisis."**
Betul. Analisis dilakukan di dalam siklus Prototyping, yaitu pada tahap communication dan quick plan. Alat analisisnya BPMN untuk proses bisnis, rekayasa persyaratan, dan use case UML. Rumusan masalah pada naskah berbunyi "hasil analisis ... dengan menggunakan metode Prototyping", yaitu analisis sebagai bagian dari siklus tersebut.

**S5. (Slide 13) "Tahap communication dan feedback tidak tercatat di git. Bagaimana merekonstruksinya?"**
Tidak semua tahap meninggalkan jejak di repositori, dan itu diakui. Construction terlihat pada commit kode, quick design pada perubahan antarmuka dan skema basis data. Communication dan feedback direkonstruksi dari perubahan kebutuhan yang tercermin pada commit berikutnya, lalu hasil rekonstruksinya dikonfirmasi kepada perwakilan perusahaan. Sisa keterbatasannya dinyatakan pada Subbab 3.14 Ancaman validitas.
*Jangan mengklaim ada catatan rapat atau tiket bila memang tidak ada.*

**S6. (Slide 13) "Bagaimana menentukan batas satu iterasi?"**
Perubahan yang saling berkaitan dan berdekatan waktunya dikelompokkan menjadi satu iterasi, dengan aturan pengelompokan yang ditetapkan dan dinyatakan eksplisit sebelum dipakai, sehingga pengelompokannya dapat ditelusuri ulang orang lain (Subbab 3.6.1).

**S7. (Slide 9) "Anda bilang 'belum ditemukan penelitian'. Cari di mana?"**
*Isi sendiri sesuai yang benar-benar dilakukan*: sebut basis data (misalnya Google Scholar, SINTA, Garuda) dan kata kunci yang dipakai. Bila tidak terdokumentasi, jawab jujur: "Pencarian saya lakukan pada [sumber], dan saya menyadari klaim ini terbatas pada cakupan pencarian tersebut. Karena itu redaksinya 'belum ditemukan', bukan 'tidak ada'."

**S8. (Slide 11) "Output-nya artefak perangkat lunak, padahal artefaknya sudah ada sebelum penelitian."**
Keluaran penelitian adalah artefak **beserta** dokumentasi rekayasanya dan hasil pengujiannya: model proses bisnis terkonfirmasi, spesifikasi kebutuhan tertelusur, rancangan UML, dan hasil uji pada tiga karakteristik. Ketiganya belum ada sebelum penelitian.

**S9. (Slide 11) "Studi kasus tunggal, bagaimana generalisasinya?"**
Penelitian ini tidak menarik kesimpulan inferensial terhadap populasi yang lebih luas (Subbab 3.2). Yang dapat dipakai ulang peneliti lain adalah prosedurnya, yaitu cara merekonstruksi iterasi dari repositori dan menilai kualitas tanpa kuesioner, bukan angka hasilnya.

**S10. (Slide 14) "Fault injection itu apa? Contohnya?"**
Sengaja memberikan kondisi gagal lalu memeriksa perilaku sistem. Contoh UK-01: layanan pengiriman pesan dimatikan saat notifikasi dipicu; yang diharapkan kegagalan tercatat dan pesan diantrekan ulang, tidak hilang tanpa keterangan. UK-03: koneksi basis data diputus di tengah pencatatan progres; yang diharapkan transaksi dibatalkan utuh. Semuanya dijalankan di salinan lokal, bukan produksi (Tabel 3.5).

**S11. (Slide 14) "45 dari 100 gagal. Kenapa tidak langsung diperbaiki saja?"**
Tugas pengujian di sini melaporkan kondisi apa adanya. Kegagalan diklasifikasikan dulu menjadi K1 data penerima tidak sah, K2 layanan pihak ketiga, K3 sistem tidak menangani kegagalan, K4 tidak dapat ditentukan (Tabel 3.6), karena tanpa klasifikasi angka 45 itu belum tentu kesalahan perangkat lunak. Hasilnya menjadi dasar saran perbaikan.

**S12. (Slide 14) "Unit test coverage targetnya berapa persen?"**
Tidak ditetapkan ambang, dilaporkan deskriptif (Tabel 3.4), karena tidak ada dasar ambang cakupan yang dapat dipertanggungjawabkan untuk konteks ini. Ambang yang dipakai hanya untuk kompleksitas siklomatik, yaitu 10 menurut NIST SP 500-235.

**S13. (Slide 15) "Matriks penelusuran disusun Anda sendiri. Apa bedanya dengan klaim peneliti?"**
Isi matriks dikunci pada dua titik di luar peneliti: daftar permasalahan dan kebutuhan dikonfirmasi serta ditandatangani perwakilan perusahaan, dan kasus uji ditelaah dosen pembimbing sebelum dijalankan. Status tiap kasus uji keluar dari pelari uji otomatis.

**S14. (Slide 2) "Judulnya PT PodoRukun, tapi sistem dipakai tiga perusahaan. Hubungannya apa?"**
*Harus Anda pastikan sendiri sebelum tampil — butir ini masih terbuka pada Ceklis Catatan Draf nomor 5.* Naskah 2.2.2 menyatakan PT PodoRukun mengembangkan sistem dan sistem dipakai tiga perusahaan pengembang yang disamarkan sebagai Perusahaan A, B, C. Siapkan jawaban pasti: apakah PT PodoRukun salah satu dari ketiganya, atau penyedia sistem bagi ketiganya.

**S15. (Slide 7, butir 04) "Karakteristik yang 'memiliki data pengukuran yang tersedia' — berarti Anda memilih yang gampang?"**
Bukan. Saringannya tiga, dan data tersedia hanya salah satunya. Kesesuaian fungsional dipilih karena diwajibkan panduan; keandalan justru dipilih karena ada masalah nyata yang kemungkinan besar menghasilkan temuan tidak lulus. Naskah juga sudah memperkirakan sebagian uji injeksi kegagalan berstatus tidak sesuai (Subbab 3.11.6).

**S16. "Data pelanggan di basis data, bagaimana etikanya?"**
Diambil dari salinan dengan kueri baca-saja, dipulihkan di lingkungan lokal terpisah dari produksi, dianonimkan menjadi kode sebelum diolah, dan nama perusahaan disamarkan (Subbab 3.6.4 dan 3.15).

---

## D. Pegangan terakhir 5 menit sebelum masuk

Hanya lima hal:

1. **45 dari 100** notifikasi gagal. **V(G) ambang 10**, fungsi notifikasi **17**.
2. Tipe **Pengembangan**, bukan Pengembangan Lanjut, karena proses lama bukan SI berbasis perangkat lunak.
3. Dasar tiga karakteristik: **diwajibkan panduan / temuan lapangan / prasyarat tujuan**.
4. Rangkap peran: **dua dari tiga pengujian angkanya dari perkakas dan catatan sistem**; black box ditelaah pembimbing, diotomatisasi, direkam.
5. Pemodelan sampai implementasi **rekonstruktif**; pengujian **nyata**.

Kalau tidak tahu: "Terima kasih, Pak/Bu. Hal itu belum saya kaji, akan saya pelajari dan masukkan sebagai perbaikan." Lalu **catat**.
