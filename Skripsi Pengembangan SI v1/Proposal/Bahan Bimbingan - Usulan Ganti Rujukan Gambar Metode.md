# Bahan Bimbingan — Usulan Mengganti Rujukan Model Prototyping

Muhammad Faidz Agustiawan — 235150400111013
Disusun 25 September 2026, untuk bimbingan setelah seminar proposal 14 September 2026

---

## 1. Catatan penguji yang harus dijawab

Penguji menilai dasar pemilihan metode Prototyping kurang kuat, dengan dua alasan:

1. Alasan yang dipakai naskah (iterasi cepat, kebutuhan klien belum rinci) juga dipenuhi Rapid Application Development (RAD), sehingga tidak membedakan.
2. **Pada gambar metode Prototyping, iterasinya berlangsung terus tanpa titik henti**, sehingga ambigu kapan iterasi dinyatakan selesai.

Butir kedua ditujukan pada **gambar rujukannya**, bukan pada penjelasan di teks. Penguji menyatakan bahwa selama rujukannya memakai gambar itu, iterasinya tidak akan pernah berhenti.

---

## 2. Temuan penelusuran: seluruh gambar siklus Pressman memang tertutup

Lima sumber diperiksa langsung. Hasilnya seragam.

| No. | Sumber | Bentuk gambar | Cabang keluar |
|---|---|---|---|
| 1 | Pressman (2010), *Software engineering: a practitioner's approach*, 7th ed., Figure 2.6, hlm. 43 | siklus tertutup lima tahap | tidak ada |
| 2 | Pressman dan Maxim (2020), 9th ed., lewat proposal rekan satu tim | siklus tertutup | tidak ada |
| 3 | Aprilisa dan Aulia (2024), *Jutin*, 7(1), Gambar 1, hlm. 335 | gambar ulang berbahasa Indonesia dari yang sama | tidak ada |
| 4 | Jurnal Sistem Informasi Galuh, 3(2), Juli 2025, Gambar 1, hlm. 81 | gambar ulang dari yang sama | tidak ada |
| 5 | Repositori Universitas Binaniaga, Gambar 3.2, bersumber Pressman (2012, hlm. 51) | gambar ulang dari yang sama | tidak ada |

**Kesimpulan:** keberatan penguji tepat, dan tidak dapat diselesaikan dengan mencari gambar Pressman versi lain. Gelung tertutup memang bentuk baku model ini. Syarat berhentinya ada pada prosa Pressman (2010, hlm. 43–44), yaitu iterasi berlangsung sampai prototipe memenuhi kebutuhan pemangku kepentingan, tetapi **tidak pernah digambarkan**.

Menggambar sendiri cabang keluar lalu memberinya keterangan "Sumber: Pressman" bukan jalan keluar, karena berarti menyajikan model yang berbeda dari model pada sumbernya.

---

## 3. Usulan: memindahkan jangkar rujukan ke McLeod dan Schell

**McLeod, R. Jr. dan Schell, G.P.** *Management Information Systems*. Terjemahan Indonesia: *Sistem Informasi Manajemen*, Jakarta: Salemba Empat.

Buku ini memuat dua model prototipe yang **keduanya bergambar dengan titik henti yang tegas** (diperiksa langsung pada edisi 10 terjemahan, 5 Oktober 2026):

- **Prototipe evolusioner** (hlm. 201–202, Figur 7.5 hlm. 202), empat langkah: (1) mengidentifikasi kebutuhan pengguna; (2) membuat sebuah prototipe; (3) **menentukan apakah prototipe dapat diterima** — bila ya, lanjut ke langkah 4; bila tidak, prototipe direvisi dengan mengulang langkah 1, 2, dan 3; (4) menggunakan prototipe, yang menjadi sistem produksi.
- **Prototipe persyaratan** (hlm. 202, Figur 7.6 hlm. 204), tujuh langkah: tiga langkah pertama sama, lalu (4) membuat kode sistem baru; (5) menguji sistem baru; (6) menentukan apakah sistem baru dapat diterima — bila tidak, langkah 4 dan 5 diulang; (7) membuat sistem baru menjadi sistem produksi (pada gambar: "menggunakan sistem operasional").

Kedua gambar memuat belah ketupat keputusan beserta jalur "Y" dan "T", dan berujung pada kotak akhir. Persis bentuk yang diminta penguji.

Pendekatan evolusioner menurut McLeod dan Schell (hlm. 202) hanya mungkin dilakukan bila alat *prototyping* memungkinkan prototipe memiliki seluruh unsur penting sistem baru. Syarat ini terpenuhi pada PodoRukun Track karena prototipe dibangun langsung dengan tumpukan teknologi produksi (Fastify, PostgreSQL, React), bukan alat peraga.

### Bonus: sumber yang sama juga mematahkan RAD

- RAD dibahas pada hlm. 203–206 (James Martin, Figur 7.7 hlm. 205): empat unsur penting yaitu manajemen, orang (tim SWAT), metodologi, dan alat.
- **"Jika *prototyping* paling sesuai digunakan untuk sistem kecil, metodologi RAD paling sesuai untuk sistem besar"** (hlm. 208). Modul yang diteliti adalah satu modul yang dikerjakan satu orang, sehingga dari sumber yang sama RAD tergeser tanpa argumen tambahan.
- Buku ini juga memuat SDLC tradisional/waterfall (hlm. 200, Figur 7.4) dan pengembangan berfase (hlm. 206–209), sehingga dapat menjadi sumber kedua untuk Tabel 3.1 perbandingan model proses.

### Mengapa perpindahan ini justru masuk akal untuk penelitian ini

1. **Cocok dengan bidangnya.** McLeod dan Schell adalah buku Sistem Informasi, sedangkan Pressman buku rekayasa perangkat lunak. Penelitian ini berada di Prodi Sistem Informasi, bidang Pengembangan Sistem Informasi.
2. **Menjawab keberatan pada tempatnya.** Titik henti menjadi bagian gambar, bukan tambahan peneliti.
3. **Cocok dengan sifat penelitian.** Penelitian ini bersifat rekonstruktif: modul sudah selesai dibangun dan dipakai tiga perusahaan sebelum penelitian dimulai. Langkah terakhir McLeod, yaitu "menggunakan prototipe" atau "menggunakan sistem operasional", **sudah benar-benar terjadi** pada objek penelitian. Titik hentinya bukan andaian, melainkan kenyataan yang dapat ditunjuk: commit terakhir 9 Agustus 2026.
4. **Lazim pada skripsi Sistem Informasi di Indonesia**, sehingga tidak asing bagi penguji.

---

## 4. Biaya perubahannya, supaya tidak ada kejutan

**Yang harus ditulis ulang bila usulan ini disetujui:**

| Bagian | Keadaan sekarang | Menjadi |
|---|---|---|
| Subbab 2.2.4 Metode Prototyping | lima tahap Pressman | langkah-langkah McLeod dan Schell |
| Gambar 2.1 | siklus tertutup | gambar bertitik henti dari McLeod dan Schell |
| Subbab 3.7–3.10 | dipetakan ke lima tahap Pressman | dipetakan ke langkah McLeod dan Schell |
| Rencana Bab 4–7 | mengikuti lima tahap | mengikuti langkah yang baru |
| Judul skripsi | "Penerapan Metode Prototyping ..." | **tidak berubah** |

**Yang tidak berubah sama sekali:** judul, rumusan masalah, tujuan, lingkup satu modul, seluruh rancangan pengujian (black box, white box, keandalan), matriks penelusuran, pengendalian rangkap peran, dan jadwal penelitian.

Pemetaan antarmodelnya rapi, sehingga pekerjaannya menulis ulang, bukan meneliti ulang:

| Pressman (sekarang) | McLeod dan Schell (usulan) |
|---|---|
| Communication | Mengidentifikasi kebutuhan pengguna |
| Quick plan + Modeling quick design + Construction of prototype | Membuat satu prototipe |
| Deployment, delivery and feedback | Menentukan apakah prototipe dapat diterima |
| *(tidak ada padanannya)* | **Menggunakan prototipe / sistem operasional** |

Baris terakhir itulah yang selama ini hilang, dan itulah yang dipersoalkan penguji.

---

## 5. Keterbukaan yang perlu disampaikan

**Buku aslinya sudah dibaca langsung** pada 5 Oktober 2026, eksemplar Perpustakaan Pusat Universitas Brawijaya (nomor induk 011205178). Halaman 200–209 dipotret dan disimpan sebagai bukti. Satu koreksi atas sumber sekunder: bila prototipe evolusioner belum dapat diterima, yang diulang adalah langkah 1, 2, dan 3, bukan hanya langkah 2.

Usulan ini belum dimasukkan ke naskah dan menunggu persetujuan Bapak/Ibu Pembimbing.

**Keterangan bibliografis (dari halaman hak cipta):**

- McLeod, R. Jr. dan Schell, G.P. *Sistem Informasi Manajemen*, Edisi 10. Diterjemahkan oleh Ali Akbar Yulianto dan Afia R. Fitriati. Jakarta: Salemba Empat. ISBN 978-979-691-453-1.
- Hak cipta terjemahan © 2008 Penerbit Salemba Empat; edisi asli © 2007 Pearson Education. Katalog dalam terbitan pada eksemplar ini tertulis "Jakarta: Salemba Empat, 2012", 572 hlm. Yang dipakai di daftar referensi adalah **2008**, tahun hak cipta terjemahan.

---

## 6. Yang dimohonkan dari Bapak/Ibu Pembimbing

1. **Persetujuan atau penolakan** atas pemindahan jangkar rujukan dari Pressman ke McLeod dan Schell.
2. Bila **disetujui**: apakah lima tahap Pressman tetap disebut di Bab 2 sebagai pembanding, atau dihapus sama sekali.
3. Bila **tidak disetujui**: mohon arahan atas alternatifnya. Dua yang terpikirkan:
   - **Alternatif A** — Gambar 2.1 tetap siklus Pressman apa adanya, ditambah gambar kedua dari sumber lain yang prosesnya memang berakhir, lalu dinyatakan penelitian ini memakai tahapan Pressman dengan syarat berakhir dari model kedua. Risikonya dua model dalam satu bab.
   - **Alternatif B** — Gambar 2.1 tetap, dan titik henti dinyatakan pada Gambar 3.1 (diagram alir tahapan penelitian) yang memang konstruksi peneliti sendiri. Cara ini sudah diterima pada proposal rekan satu tim yang lolos seminar dengan pembimbing yang sama, tetapi belum tentu memuaskan penguji karena keberatannya tertuju pada gambar rujukan.
4. Catatan tambahan: dasar pemilihan metode juga sedang diperkuat dengan kerangka faktor situasional Clarke dan O'Connor (2012) serta landasan pemulihan proses dari artefak repositori oleh Hindle (2010). Keduanya sudah diperoleh dan dibaca. Uraian lengkapnya ada pada dokumen terpisah, `Analisis Pemilihan Metode Pengembangan`.
