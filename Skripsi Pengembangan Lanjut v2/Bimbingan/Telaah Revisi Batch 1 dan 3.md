# Telaah Revisi Batch 1 (Bagian Awal, Bab 1) dan Batch 3 (Bab 3)

Status 20 Desember 2026: **sudah diterapkan ke naskah Markdown; Word dan PDF belum dirakit.** Telaah Bab 2 ada di Telaah Revisi Batch 2.md.

Tanggal kunjungan pertama sudah dipastikan, yaitu 21 Oktober 2026. B3-12 (durasi dan rekaman wawancara) dilewati atas keputusan Anda. FM-01 menyusul.

Urutan anonimisasi pada B3-10 perlu dipastikan. Menurut Anda, data dianonimkan sebelum ditelaah, tetapi riwayat Git mencatat temuan basis data pada 12 Oktober 2026 dan skrip anonimisasi pada 22 Oktober 2026. Naskah hanya menulis bahwa data dianonimkan sebelum dipakai untuk pengembangan dan pengujian.

Dasar penilaian: draf Bab 1-7, Lampiran A-E, kode dan konfigurasi sistem, Panduan Skripsi Filkom v3.0, NIST SP 800-53 Rev. 5, UU Nomor 27 Tahun 2022, dan catatan revisi dosen. Auditor hanya membaca bab per bab, sehingga sebagian temuannya sudah terjawab di bab yang belum dibacanya.

Keputusan: **Terima** = diterapkan; **Ubah** = masalahnya benar, perbaikannya lain; **Tolak** = tidak diterapkan; **Anda** = perlu keputusan atau data Anda.

## 1. Yang paling penting

| ID | Keputusan | Alasan dan bukti | Rencana perubahan |
|---|---|---|---|
| B1-07 | Terima | Kontradiksinya nyata. Jawaban A3.1 sendiri berbunyi pelaku tidak bisa diketahui, tetapi "tidak pernah terjadi" penghapusan disengaja. | 1.1: "Perusahaan belum pernah menerima keluhan pembeli. Menurut pengawas, tidak pernah terjadi penghapusan yang disengaja, tetapi keterangan ini tidak dapat dipastikan dari sistem karena pelakunya tidak tercatat." Kalimat serupa di 4.2 disesuaikan. |
| B3-01 | Terima | Daftar peran ganda di 3.4 memang belum menyebut pengawas sebagai penilai inkremen, peserta uji penerimaan, dan penilai faktor penyebab. | 3.4 ditambah peran penilai. Pengendalinya sudah ada: kasus uji otomatis, pencocokan dengan *log* dan rekaman, serta perbandingan yang tidak bergantung pada penilaian pengawas. Keterbatasan ditambahkan di 6.3.3. |
| B3-03, B1-11 | Ubah | Ukuran memang membuktikan kendali bekerja, bukan masalah operasional berkurang. 3.8, 6.4.4, dan batasan 7 sudah mengakuinya, tetapi abstrak belum. Kata "efektivitas" tetap karena dipakai RM 3 dan tujuan 3, dan definisinya ada di 3.9. | Abstrak dan 7.1 butir 3 ditambah batas: nilai rendah sistem lama berasal dari strukturnya, dan hasil belum mengukur penurunan kesalahan operasional. RM tidak diubah. |
| B3-04 | Terima | 2.2.4 menyebut AU-3 memuat hasil dan sumber serta ASVS 7.1.3 meminta kegagalan akses dicatat. Modul tidak mencatat keduanya. Alasannya ada (B2.6 "tidak perlu", Tabel 5.6), tetapi tidak disebut di 3.8. | 3.8 menyatakan unsur yang dipakai (jenis kejadian, waktu, data yang dituju, pelaku) dan yang tidak dipakai. Hasil tidak dicatat karena hanya aksi berhasil yang dicatat. Penolakan tidak dicatat atas keputusan pengawas (B2.6). Dicantumkan juga sebagai saran di 7.2. |
| B3-05 | Ubah | Pembatasan per perusahaan diuji, tetapi tidak ada di Tabel 1.1. Fungsi ini berasal dari sistem lama (6.1.3), jadi bukan fitur baru. | Tabel 1.1 tidak ditambah. 3.6.4 menjelaskan bahwa pembatasan per perusahaan adalah fungsi lama yang harus tetap berlaku (KNF-03). |
| B3-06 | Terima | Pada Tabel 3.7 dua pemeriksaan sama-sama memakai sistem baru, sehingga "berbeda versi sistem" keliru. | Kalimat diperbaiki. Ditambah satu kalimat bahwa tiga ukuran lain juga diperiksa beberapa kegiatan dengan tujuan berbeda. Tabel baru tidak diperlukan. |
| B3-14 | Terima | Gambar 3.1 masih berlabel "Uji Terima", padahal naskah memakai "Uji Penerimaan". Panah "Tidak" masuk ke Analisis Kebutuhan, sedangkan teks menyebut "tahap yang terdampak". | Label gambar diganti. Teks 3.1 diberi penjelasan bahwa panah digambar ke awal siklus, sedangkan tahap yang tidak terdampak dilewati. |
| B3-15 | Terima | Nilai lama memang dikembalikan, tetapi **secara manual** dengan mengisi ulang nilai dari *log*; tombol Pulihkan hanya untuk data terhapus. Naskah belum membedakannya. Kalimat "skrip yang sama" dan "langkah boleh berbeda" juga tampak bertentangan. | 3.8 skenario 1: "... lalu nilai sebelumnya ditelusuri pada *log* aktivitas dan diisikan kembali oleh staf." Pelaku pengisian dicek ke skrip perbandingan sebelum ditulis. Penjelasan skrip disatukan. |

## 2. Bagian awal

| ID | Keputusan | Alasan dan bukti | Rencana perubahan |
|---|---|---|---|
| FM-01 | Anda | Lima penanda memang belum terisi. | Menunggu nama Ketua Departemen, dua tanggal, surel, dan pihak lain di prakata. |
| FM-02 | Tolak | Nomor sama persis dengan Form Persetujuan Dospem. | Tidak ada. Tanyakan kepada dosen hanya bila ragu. |
| FM-03 | Tolak | Panduan 3.3.3: untuk pendaftaran semhas dan ujian dipakai halaman persetujuan bertanda tangan pembimbing. Pengesahan Ketua Departemen menyusul sesudah lulus. | Tidak ada. |
| FM-04 | Tolak | Abstrak Inggris lazim memakai bentuk lampau, sedangkan bahasa Indonesia tidak mengenal kala. | Cukup hapus kata "masih". |
| FM-05 | Terima | Angkanya 598 kasus uji, dan Bab 6 memang mencatat cacat yang diperbaiki. | "Seluruh 598 kasus uji lulus sesudah cacat yang ditemukan diperbaiki." Abstrak bahasa Inggris disamakan. |
| FM-06 | Terima | Tabel 4.2 memakai jenis prosedur, sistem, dan organisasi. F1 (kewajiban akun) berjenis prosedur, bukan "kebijakan". | Abstrak: "Faktor prosedur yang bergantung pada keputusan atasan dan faktor organisasi ...". 7.1 butir 3 disamakan. |
| FM-07 | Ubah | Auditor sudah mencabut soal "tipe dan strategi". FURPS memang belum disebut di 1.6. | Tambah "atribut kualitas FURPS" di butir Bab 2. Dicek agar halaman 6 tidak muncul lagi dengan sisa beberapa baris. |
| FM-08 | Tolak | Hanya saran auditor, sedangkan memindahkannya menggeser nomor subbab dan rujukan di seluruh naskah. Dilakukan hanya bila dosen meminta. | Tidak ada. |
| FM-09 | Tolak | **Dikoreksi 20 Desember:** Panduan memang mencantumkan Daftar Istilah, Simbol, dan Singkatan pada bagian awal, tetapi "jika diperlukan". Singkatan di naskah dijelaskan saat pertama muncul sehingga daftar ini tidak wajib. | Tidak ada. |

## 3. Bab 1

| ID | Keputusan | Alasan dan bukti | Rencana perubahan |
|---|---|---|---|
| B1-01 | Terima sebagian | "Mensyaratkan" terlalu kuat; catatan draf 8 pun sudah meminta kata itu dibuang. Kode kontrol sudah ada di 2.2.3. Yang belum ada adalah asal kebutuhan nilai lama/baru. | "mensyaratkan" menjadi "menetapkan bahwa". Kode kontrol tidak dimasukkan ke latar belakang. Kebutuhan nilai lama/baru dan pemulihan dinyatakan berasal dari kondisi perusahaan pada paragraf masalah kedua. |
| B1-02 | Tolak | Penyamaan nama sudah dinyatakan di paragraf 2. RM dan tujuan memakai nama pada judul agar sejalan dengan judul yang disetujui dosen. | Opsional: "selanjutnya disebut PodoRukun Track". |
| B1-03 | Ubah | 3.4 sudah menjelaskan triangulasi dan status fakta/indikasi. Bab 7 belum menyebut informan tunggal. | Digabung dengan B3-01, ditambah saran di 7.2 agar staf juga diwawancarai. |
| B1-04 | Ubah | Basis data membuktikan tiga akun operasional, satu per perusahaan, tetapi tidak membuktikan jumlah orangnya. | Tambah "Basis data menunjukkan satu akun operasional per perusahaan, sedangkan jumlah pemakainya berasal dari keterangan pengawas (Lampiran B)." |
| B1-05 | Terima | Dugaan auditor benar: selisih waktu pembuatan dan perubahan terakhir, dengan ambang lebih dari 60 detik pada skrip. | Tambah klausa metode dan rujukan Lampiran B. Ambang 60 detik ditulis di Lampiran B. |
| B1-06 | Terima | Waktu pembuatan diambil dari catatan *log* pembuatan. *Log* pada salinan baru dimulai 4 Agustus 2026, sehingga 37 lainnya tidak memiliki catatan pembuatan. | "Dari 74 penghapusan, 37 memiliki catatan pembuatan pada *log* aktivitas, dan 31 di antaranya (83,8%) ..." |
| B1-08 | Terima | Pasal 31 sudah dicek pada naskah UU dan benar. Pasal 4 memasukkan data keuangan pribadi. Penjelasannya menyebut data simpanan bank, jadi pembayaran rumah jangan diklaim pasti masuk kategori spesifik. | Tambah "Pasal 31". Alasan: catatan pembayaran terhubung dengan identitas pembeli sehingga termasuk data pribadi. |
| B1-09 | Ubah | Definisi operasional sudah ada di 1.1. Pemulihan termasuk karena memakai catatan aktivitas dan diminta pengawas (A3.3). | Tambah alasan tersebut pada kalimat "Ketiga, ...". Letak definisi tetap. |
| B1-10 | Tolak sebagian | Tabel 2.1 sudah memuat literatur kendali akses dan *log* aktivitas. Klaimnya pun dibatasi "berdasarkan penelitian yang ditelaah". | Tambah frasa bahwa kontribusi terletak pada penerapan ketiganya pada sistem yang sudah berjalan. Istilah "audit trail" tidak dipakai (revisi dosen). |
| B1-12 | Terima | Batasan 9 memang menyatakan ada bagian yang tidak selesai oleh modul. | "diselesaikan" menjadi "ditangani". |
| B1-13 | Terima | Pembaca Bab 1 belum tahu cakupannya. | Sebut "seperti progres, foto, pembayaran, kepemilikan unit, dan akun staf" di paragraf 7. |
| B1-14 | Terima | Kalimatnya memang kabur. | "Hak staf dibatasi menurut fitur, bukan menurut proyek, karena satu staf dapat memegang banyak proyek." |
| B1-15 | Tolak | Pengujian *black box* sudah memanggil layanan langsung, dan uji penerimaan memuat akses lewat alamat langsung. Tabel 4.10 tidak memuat kebutuhan kinerja. Saran uji penetrasi ada di 7.2. | Tidak ada. |
| B1-16 | Tolak | Sudah terjawab: data terhapus keluar dari tabel asalnya (5.2.2.1) dan aplikasi pembeli diuji (KNF-04). | Tidak ada. |
| B1-17 | Ubah | Paragraf masalah kedua memang padat. | Dipecah dua: fakta data, lalu kedudukan hukum dan risiko. Kepadatan halaman dicek saat dirakit. |

Revisi kalimat Bab 1:

| Usulan | Keputusan | Alasan |
|---|---|---|
| "bersamaan" menjadi "bersama" | Terima | Jawaban A1.4 berbunyi "dipakai bersama dalam satu waktu", tetapi inti masalahnya adalah akun yang dibagi. |
| "Bahkan" menjadi "Selain itu" | Terima | Lebih netral. |
| "padahal" menjadi "karena" | Ubah | "Karena" membalik sebab-akibat. Lebih tepat: "..., sedangkan menurut pengawas progres diperbarui dengan mengubah catatan yang sama." |
| "tertelusur" menjadi "dapat ditelusuri" | Terima | Harus diganti serentak di Bab 1, 4, 7, dan Lampiran B. |
| "antar bidang" menjadi "antarbidang" | **Sudah diterapkan** | Keputusan Anda 20 Desember: digabung mengikuti EYD V. |
| "aplikasi bergerak" menjadi "aplikasi seluler" | Tolak | "Bergerak" sudah konsisten di seluruh naskah. |
| *website* menjadi "situs web" | Tolak | Sudah konsisten dan dimiringkan. |
| Kalimat pengantar 1.2 | Terima | Subbab 1.3 sampai 1.5 memakai kalimat pengantar. |
| Tanggal kunjungan pertama | Terima, perlu dipastikan | Bab 5 menulis 21-23 Oktober 2026, tetapi kolom tanggal di Lampiran A kosong. |

## 4. Bab 3

| ID | Keputusan | Alasan dan bukti | Rencana perubahan |
|---|---|---|---|
| B3-02 | Tolak | Sudah terjawab di 4.2: tiga kode baru di luar kerangka (kebijakan akun, kebutuhan pemulihan, fleksibilitas kerja) menghasilkan T4, F1, dan F5. | Tidak ada. |
| B3-07 | Ubah | Bab 6 sudah melaporkan dua cacat pada inkremen 1 dan empat pada inkremen 2. Angka eksekusi pertama **tidak saya temukan** dalam catatan hasil pengujian, jadi tidak boleh dikarang. Cakupan kode tidak diperlukan karena jalur dasar sudah memakai kompleksitas siklomatis. | 3.6.4 menyatakan cacat yang ditemukan dilaporkan di Bab 6. Abstrak lihat FM-05. |
| B3-08 | Ubah | Evaluasi inkremen memang berupa peragaan. Pemakaian langsung sudah ada pada uji penerimaan. | Satu kalimat di 3.6.5: peragaan bersifat formatif, sedangkan pemakaian langsung dinilai pada uji penerimaan. |
| B3-09 | Terima | 4.3 hanya memberi alasan dimensi kualitas. Contoh "panel pakar" berasal dari teori, sedangkan pelaksanaannya oleh satu pengawas. | 4.3: dua heuristik dipilih karena sesuai dengan M1 dan M2, dan penilaian dilakukan satu pengawas, bukan panel. Tidak diklaim bahwa 27 heuristik lain ditelaah satu per satu. |
| B3-10 | Terima sebagian | Cara anonimisasi ada di skrip tetapi tidak dijelaskan. Izin ada di A6.4. | 3.4 menyebut data yang diganti (nama, surel, nomor telepon, kata sandi, token, identitas perusahaan) dan yang dibiarkan (angka, tanggal, status, foto bangunan), serta pasal tentang keakuratan dan pertanggungjawaban pemrosesan. **Anda:** apakah penelaahan awal memakai data asli atau yang sudah dianonimkan? |
| B3-11 | Terima sebagian | Redis memang dipakai dan belum ada di Tabel 3.2. Kekhawatiran Vitest tidak terbukti: panel memakai Vite 8.0.16, sedangkan Vitest memakai Vite 7 bawaannya. | Tambah Redis; versinya dicek dulu. Klaim "perangkat lunak yang sama" dibatasi pada teknologi aplikasi karena sistem operasi produksi belum dipastikan. |
| B3-12 | Anda | Durasi dan ada tidaknya rekaman wawancara tidak tercatat. | Tanggal dan persetujuan (A6) dapat ditulis. Durasi ditulis hanya bila Anda mengetahuinya. |
| B3-13 | Terima | Pembagiannya ada di Bab 4 dan 5, tetapi belum dijelaskan di Bab 3. | Satu kalimat di 3.6.1: Bab 4 memuat kebutuhan secara menyeluruh, 5.1.1 dan 5.2.1 memuat perincian dan perubahannya per inkremen. |
| B3-16 | Terima sebagian | Penyebut sudah tampil di Tabel 6.35. Klaim "pengulangan tidak diperlukan" belum didukung bukti pengulangan. | Alasannya diganti: masukan, data awal, dan kode ditetapkan sama untuk setiap versi. Penyebut kecil diakui di 6.4.4. |
| B3-17 | Tolak | Hasil pengimbang sudah dilaporkan di 6.4.3: 55 dari 55 aksi sah diterima. | Tidak ada. |
| B3-18 | Ubah | Cara memperoleh angka sudah ada di Lampiran B. Dokumen internal milik perusahaan tidak perlu dilampirkan. | Cukup tambahan ambang pada B1-05. |
| B3-19 | Tolak sebagian | **Dikoreksi 20 Desember:** telaah semula keliru. Panduan B.1.1.4 memang meminta "setidaknya 2 masalah utama", jadi syarat di naskah sudah benar. | Hanya ditambah keterangan bahwa syarat tersebut berasal dari Panduan Skripsi Filkom. |
| B3-20 | Tolak sebagian | Graf alir baru dipindah dari lampiran ke Bab 6 atas permintaan Anda pada 17 Desember. | Bab 6 tetap. Paragraf pertama 3.1 dipecah dua. |
| B3-21 | Terima | Keterangan tabel memang berhenti di A.5. | "A.1 sampai A.6". Isi A.6 tetap karena mengikuti lembar asli. |

Revisi kalimat Bab 3:

| Usulan | Keputusan | Alasan |
|---|---|---|
| "didemokan" menjadi "didemonstrasikan" | Terima | Lebih baku. |
| "lebih dahulu" diperjelas | Terima | Memakai usulan auditor. |
| "pelari uji" menjadi "penjalan uji" | Terima | Diganti juga di Bab 2. |
| "menahan" menjadi "menangani" kesalahan | Terima | Tiga dari empat skenario memang menangani, bukan mencegah. |
| Definisi "kepemilikan" | Terima | Ditulis "kepemilikan unit" saat pertama muncul. |
| "antar tabel" menjadi "antartabel" | **Sudah diterapkan** | Sama dengan "antarbidang". |

## 5. Temuan tambahan yang tidak disebut auditor

1. Kode awal di 3.4 hanya tiga kendali, sedangkan 4.2 menulis empat. "Hak minimum" belum disebut di 3.4.
2. Penulisan "antar" bercampur: "antar bidang" dan "antar tabel" terpisah, tetapi "antarperusahaan", "antartabel", dan "antardata" digabung. **Selesai 20 Desember:** seluruhnya digabung.

## 6. Yang perlu dari Anda

1. Batch 4 dan seterusnya, bila ada.
2. Penulisan "antar": selesai, digabung mengikuti EYD V.
3. Tanggal kunjungan pertama: terjawab, 21 Oktober 2026.
4. Penelaahan awal basis data memakai data asli atau data yang sudah dianonimkan?
5. Durasi wawancara dan ada tidaknya rekaman: dilewati.
6. Isian lima penanda di bagian awal.
