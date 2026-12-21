# Telaah Revisi Batch 2 (Bab 2)

Status 20 Desember 2026: **sudah diterapkan ke naskah Markdown; Word dan PDF belum dirakit.** Tabel baru menjadi Tabel 2.2 sehingga Tabel 2.2 sampai Tabel 2.7 lama bergeser menjadi Tabel 2.3 sampai Tabel 2.8. Nomor tabel pada telaah ini masih memakai nomor lama.

Dasar penilaian: draf Bab 1-7, Lampiran A, Panduan Skripsi Filkom v3.0, catatan revisi dosen, dan PDF sumber di folder Referensi. PDF yang dibuka untuk batch ini: NIST SP 800-53 dan 800-53A, OWASP ASVS 4.0.3, UU Nomor 27 Tahun 2022, ISTQB, Pressman, Majid, Herdiansah, Groll, Kim 2020, Yuricha, Renaud, Padayachee, Kuhrmann, Regueiro, Ullah, dan Ayala-Rivera.

Keputusan: **Terima** = diterapkan; **Ubah** = masalahnya benar, perbaikannya lain; **Tolak** = tidak diterapkan.

## 1. Yang paling penting

| ID | Keputusan | Alasan dan bukti | Rencana perubahan |
|---|---|---|---|
| B2-01 | Terima | Kalimat 2.1 terlalu luas. Majid, et al. memiliki kendali akses per peran dan fitur riwayat laporan menurut proyek, mandor, dan status. Bab 1 sudah menulisnya dengan benar. | 2.1: "Majid, Santoso dan Siswanto (2026) menerapkan kendali akses berbasis peran dan menyediakan riwayat laporan, tetapi tidak menjelaskan pencatatan nilai lama dan nilai baru maupun pemulihan data terhapus." Herdiansah, et al. ditulis terpisah. |
| B2-02 | Terima sebagian | Panduan meminta tinjauan pustaka menunjukkan **perbedaan atau kontribusi** terhadap penelitian terdahulu. Tabel 2.1 memuat implikasi, tetapi tidak memuat perbedaan dengan penelitian perumahan. | Tabel 2.1 tetap. Ditambah satu tabel ringkas berisi Wanita, Herdiansah, Suharso, dan Majid dengan kolom cakupan sistem dan perbedaan dengan penelitian ini. Isi setiap baris dicek ke PDF sebelum ditulis. Aprilisa tidak dimasukkan karena objeknya inventaris. |
| B2-03 | Terima | Penelusuran kata kunci pada ASVS dan lima artikel tentang *log* tidak menemukan bahasan nilai lama dan nilai baru. AU-3 juga tidak menyebutnya. Celah ini sudah tercatat di komentar draf. | Dinyatakan sebagai keputusan rancangan, bukan temuan pustaka: "Penelitian ini menambahkan nilai lama dan nilai baru karena data yang tertimpa pada sistem lama tidak dapat diketahui lagi (Lampiran A, A4.3)." |
| B2-04 | Terima | Auditor benar. Syarat pemakaian akun bersama berada di **AC-2(9)**, dan alasan hilangnya akuntabilitas ada di pembahasannya. IA-2 hanya mengatur identifikasi unik. | "Kontrol IA-2 menetapkan bahwa setiap pengguna diidentifikasi secara unik. Penyempurnaan kontrol AC-2(9) membatasi pemakaian akun bersama pada syarat yang ditetapkan organisasi karena akun tersebut mengurangi akuntabilitas." Jumlah kontrol yang disebut di awal 2.2.3 disesuaikan. |
| B2-05 | Ubah | Definisi RBAC memang hanya bersandar pada satu artikel terapan. Groll, et al. (2025), yang sudah dipakai di 2.1, menjelaskan peran sebagai perantara pengguna dan izin, dan merujuk Sandhu, et al. (1996) untuk definisi formal. | Definisi memakai Groll, et al. (2025). Yuricha dan Phan tetap sebagai contoh penerapan. Istilah peran, izin, dan matriks hak akses didefinisikan singkat. Istilah "sesi" tidak ditambahkan karena tidak dipakai. |

## 2. Butir lain

| ID | Keputusan | Alasan dan bukti | Rencana perubahan |
|---|---|---|---|
| B2-06 | Ubah | 4.2 sudah memisahkan tema kondisi (T) dari faktor penyebab (F), mencocokkannya dengan bukti sistem, dan memberi status fakta atau indikasi. Yang belum ada adalah jembatannya di Bab 2. | Satu kalimat di 2.2.9: pengodean diarahkan oleh pertanyaan penelitian sehingga tema dapat dibedakan menjadi kondisi dan faktor penyebab menurut keterangan narasumber, bukan sebab yang dibuktikan secara statistik. |
| B2-07 | Tolak | Panduan mengizinkan "disitasi dalam". Edisi 7 adalah sumber yang dibaca dan sudah dicek. Mengganti edisi berarti mencocokkan ulang 37 penyebutan. | Tidak ada, kecuali dosen meminta edisi baru. |
| B2-08 | Terima | Tabel 2.2 hanya memuat putusan, jadi tidak menunjukkan peringkat. Alasan menolak *waterfall* memang memakai rencana per inkremen. | Kalimat pembanding terdekat diperbaiki. Alasan *waterfall* diganti dengan keadaan kasus: kebutuhan masih dapat berubah (butir 1) dan kebutuhan rinci fitur kedua baru ditetapkan setelah fitur pertama dievaluasi (butir 7). Penilaian skor tidak dipakai. |
| B2-09 | Tolak | Jumlahnya cocok: kunjungan pertama, wawancara 26 Oktober, kunjungan kedua 15 Desember (evaluasi dan wawancara kebutuhan), dan kunjungan ketiga 19 Desember. Bab 3 menulis hal yang sama. | Tidak ada. |
| B2-10 | Terima | Gambar Pressman bertumpang tindih, sedangkan penelitian ini berurutan. | Satu kalimat di 2.2.7 bahwa inkremen dijalankan berurutan karena inkremen kedua bergantung pada evaluasi inkremen pertama dan dikerjakan satu pengembang. |
| B2-11 | Ubah | Versi 4.0.3 sudah ada di Daftar Referensi, tetapi tidak di teks. Nomor persyaratan seluruh naskah memakai versi ini. | Tulis "ASVS versi 4.0.3" dan catat bahwa penomoran mengikuti versi tersebut. Tidak beralih ke 5.0 karena kasus uji sudah disusun. Top 10 tahun 2021 sudah disebut tahunnya. |
| B2-12 | Terima | Kata tersebut terlalu kuat untuk katalog kontrol dan standar verifikasi. | "menetapkan bahwa" untuk NIST, "memuat persyaratan bahwa" untuk ASVS. "Mensyaratkan" tetap untuk Panduan Skripsi. |
| B2-13 | Tolak | Tabel 3.6 sudah memetakan setiap kontrol ke ukuran. 3.8 menyatakan rumus sebagai operasionalisasi peneliti, bukan angka NIST. | Opsional: satu rujukan ke Tabel 3.6 di akhir 2.2.4. |
| B2-14 | Ubah | Pembatasan per perusahaan adalah fungsi lama yang diuji agar tetap berlaku (6.1.3). | Tambah kata "yang sudah ada pada sistem lama". Digabung dengan B3-05. |
| B2-15 | Ubah | Pemetaan sudah ada di Tabel 4.6: pengawas memegang peran `super_admin`, tim teknis dan CS menggantikan `admin`, dan `customer` adalah pembeli. | Satu rujukan ke Tabel 4.6 di 2.2.1 dan keterangan "*customer* (pembeli)". |
| B2-16 | Tolak | 4.6 sudah menjelaskan masa simpan 30 hari, alasannya, pemusnahan data, dan pengosongan data pribadi pada *log* sesuai Pasal 43 dan 44. Nama dan nomor undang-undang sudah disebut di teks. | Tidak ada. |
| B2-17 | Tolak | Keduanya karya berbeda dan ada di Daftar Referensi: Kim, et al. (2020) di Abacus dan Kim, et al. (2025) di IJAIS. | Tidak ada. |
| B2-18 | Terima | M1 dan M2 baru didefinisikan di Bab 4. | Tulis "letak kedua masalah pada subbab 1.1". |
| B2-19 | Ubah | Letaknya memang kurang tepat, tetapi R15 menetapkan teori pengujian dalam subbab terpisah, dan subbab baru menggeser penomoran. | Paragraf tetap di 2.2.14. Ditambah kalimat bahwa pembagian ini menjadi dasar tiga teknik pada subbab 2.2.14 sampai 2.2.16. |
| B2-20 | Ubah | Sebagian narasi memang mengulang tabel. | Kalimat yang sama persis dengan tabel dipangkas. Kaitan dengan PodoRukun Track dipertahankan. Pemangkasan dilakukan terakhir karena mengubah letak halaman. |
| B2-21 | Tolak | Pendekatannya berorientasi objek, dan perubahan data sudah ada di Tabel 5.2 dan Tabel 5.8. | Tidak ada. Siapkan jawaban lisan bila penguji menanyakan ERD. |
| B2-22 | Tolak | Panduan 3.3.7 menetapkan Daftar Isi memuat level 1 sampai level 3. | Tidak ada. |
| B2-23 | Terima | Judul memakai *Software*, teks memakai *system*. | Kalimat pertama diberi penjelasan bahwa istilah McLeod dan Schell adalah *system development life cycle*, sedangkan untuk perangkat lunak dipakai istilah pada judul. |
| B2-24 | Tolak | Panduan: kata "Sumber" hanya untuk tabel atau gambar dari sumber lain. Tabel 2.1 dan 2.2 disusun penulis dan sudah bersitasi per baris. | Tidak ada. Gambar 2.1 sudah dicek dan merupakan gambar asli Pressman. |
| B2-25 | Terima | Tidak ada urutan prioritas pengendalian pada rancangan. | Implikasi diganti: "Hak minimum, pemisahan tugas, dan kendali akses berbasis peran dipakai bersama." |
| B2-26 | Tolak sebagian | Sumbernya memang tegas: Renaud, et al. menyatakan pelatihan tidak akan pernah mencegah kesalahan, dan Kuhrmann, et al. menyebut hampir semua perusahaan. | Hanya "hanya tepat bila" di 2.2.11 yang dilunakkan menjadi "lebih tepat bila". |
| B2-27 | Tolak | Sudah dicek: silabus ISTQB menyatakan OAT sengaja tidak dibahas, dengan alasan yang sama seperti di naskah. | Tidak ada. |

## 3. Revisi kalimat

| Usulan | Keputusan | Alasan |
|---|---|---|
| "menguji setiap keputusan" menjadi "mendasari" | Terima | Disusun: "ditelaah sebagai dasar setiap keputusan rancangan". |
| Penutup paragraf keputusan kelima | Terima | Bagian diagram sekuens mengulang kalimat sebelumnya. |
| "mengembangkan lanjut" menjadi "melakukan pengembangan lanjut pada" | Terima | Lebih baku. |
| "Peningkatan semacam ini adalah pengembangan lanjut" | Terima | Jelas bahwa definisi ini dipakai dalam penelitian ini. |
| "mensyaratkan" pada IA-2 | Terima | Lihat B2-04 dan B2-12. |
| "pelari uji" menjadi *test runner* | Ubah | Batch 3 mengusulkan "penjalan uji". Dipakai "penjalan uji (*test runner*)" saat pertama muncul agar kedua bab sama. |
| Kalimat *waterfall* | Terima | Lihat B2-08. |
| Argumen panjang pada Tabel 2.2 dipindah ke narasi | Terima | Sel tabel menjadi ringkas. |
| "antar" digabung | **Sudah diterapkan** | Keputusan Anda 20 Desember. |

## 4. Temuan tambahan yang tidak disebut auditor

1. **Kendali akses dan *log* dipegang orang yang sama.** Pembahasan AC-5 menganjurkan pengelola kendali akses tidak sekaligus mengelola fungsi pemeriksaan *log*. Pada rancangan ini pengawas mengelola akun dan hak, serta membaca *log*. Naskah belum mengakuinya. **Sudah ditulis** sebagai keterbatasan di 6.5 dan saran di 7.2, beserta pengurangan risikonya, yaitu perubahan akun dan hak peran oleh pengawas juga tercatat. Ini kemungkinan besar ditanyakan penguji.
2. **Masa simpan *log* hanya 30 hari.** Pasal 31 mewajibkan perekaman kegiatan pemrosesan, tetapi tidak menyebut lama penyimpanannya. Naskah sudah memberi alasan operasional (4.6). Siapkan jawaban bila penguji menanyakan mengapa tidak lebih lama.

## 5. Pengaruh terhadap batch lain

- B1-01: kode kontrol tetap tidak dimasukkan ke Bab 1. Kata "mensyaratkan" diganti serentak di Bab 1 dan 2.
- B1-10: terjawab oleh B2-01 dan B2-02.
- B3-05 dan B2-14 memakai kalimat yang sejalan.
- FM-09 pada telaah batch 1 dikoreksi. Panduan memang menyebut daftar singkatan, tetapi hanya "jika diperlukan".
