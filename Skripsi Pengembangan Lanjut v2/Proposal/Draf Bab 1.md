# BAB 1 PENDAHULUAN

<!--
Draf 2, 7 Oktober 2026 (8 temuan penilaian diterapkan). Ditulis dari "Kerangka Bab 1-4.md".
Penanda VERIFIKASI KODE sudah ditutup 12 Oktober 2026 (Analisis/Temuan Basis Data.md bagian 4a).
Draf 3, 12 Oktober 2026: paragraf 3-4 diperbarui dengan temuan kode dan basis data (Analisis/Temuan Basis Data.md). Penanda KONFIRMASI diganti kalimat "akan dikonfirmasi pada kunjungan pertama"; butir lembar konfirmasi terkait: A1.1, A1.4, A2.1, A2.4, A3.1, A3.5. Angka indikasi (198 progres berubah, 30 penghapusan cepat) ditulis sebagai indikasi, bukan bukti kesalahan.
Seluruh sitasi sudah dicocokkan ke PDF-nya (halaman tercetak):
- Kim, et al. (2020) hlm. 165-166; Joint Task Force (2020) hlm. 22 (AC-2(9)), 36 (AC-5), 67 (AU-3), 132 (IA-2);
- Moh, et al. (2024) hlm. 219-220; Permen PUPR 11/2019 tidak dipakai lagi (dicabut Pasal 142A PP 12/2021; PP 12/2021 tidak memuat kewajiban informasi kemajuan pembangunan, dicek 12 Okt 2026);
- UU 8/1999 Pasal 4 huruf c dan Pasal 7 huruf b; UU 27/2022 Pasal 31; Shabrina dan Aminah (2022) hlm. 906-907; Majid, Santoso dan Siswanto (2026) hlm. 1142, 1144; Pressman (2010) hlm. 41-42.
Koreksi 13 Oktober 2026 (cek ulang ke PDF): Moh hlm. 219 hanya menyatakan sistem dibangun dengan anggapan satu akun satu pengguna padahal berbagi akun lazim; klaim "di tempat kerja" berasal dari Song, et al. (2019) yang dikutip Moh hlm. 220, dan Moh hlm. 230 menyebut konteks kerja sebagai penelitian lanjutan. Kim hlm. 166 menulis "contributing causes of internal control weaknesses", bukan kegagalan.
-->

## 1.1 Latar Belakang

Sebuah sistem informasi yang datanya diisi oleh beberapa bidang dan sebagian diterbitkan kepada pihak luar membutuhkan pengendalian internal yang tidak bertumpu pada kepercayaan antarpegawai. Pada sistem akuntansi, pemisahan tugas (*segregation of duties*) mencegah kecurangan dengan mempersempit peluang kolusi, dan masalah pada pemisahan tugas sering menjadi salah satu penyebab lemahnya pengendalian internal (Kim, et al., 2020). Kerangka pengendalian keamanan sistem informasi juga mensyaratkan setiap pengguna teridentifikasi secara unik, membatasi akun bersama karena akun semacam itu menghilangkan akuntabilitas, serta mewajibkan catatan audit memuat jenis, waktu, hasil, dan identitas pelaku setiap kejadian (Joint Task Force, 2020).

PodoRukun Track adalah sistem informasi berbasis web dan aplikasi bergerak yang dipakai tiga perusahaan pengembang perumahan. Melalui panel admin, tim teknis mencatat progres pembangunan dan foto dokumentasi, bagian keuangan mencatat pembayaran, dan bagian pemasaran mengelola penjualan unit. Progres yang disimpan langsung tampil pada aplikasi pembeli dan memicu notifikasi aplikasi kepada pembeli unit tersebut, termasuk ketika tahap atau persentasenya diubah.

Penelusuran kode sistem dan salinan basis data per 12 Oktober 2026 menemukan tiga masalah. Pertama, seluruh staf operasional memakai satu peran yang sama, yaitu admin, yang memiliki hak ubah dan hapus pada semua modul operasional tanpa pembatasan per proyek. Seluruh 410 catatan progres, 2.324 foto, dan 1.488 pembayaran diisi melalui empat akun admin, dan 99% catatan audit tercatat atas nama akun admin. Satu akun diperkirakan dipakai lebih dari lima orang dari berbagai bidang; jumlah dan alasannya akan dikonfirmasi pada kunjungan pertama. Akibatnya, sistem tidak menegakkan pembagian tugas antarbidang dan tidak dapat menelusuri tindakan ke pelakunya. Akun per orang saja tidak menyelesaikan masalah ini selama setiap akun memegang hak yang sama. Moh, et al. (2024) mencatat bahwa banyak sistem dibangun dengan anggapan satu akun dipakai satu pengguna, padahal berbagi akun lazim terjadi.

Kedua, sistem belum mewajibkan dan merekam pemeriksaan orang kedua sebelum progres terbit kepada pembeli; ada atau tidaknya pemeriksaan di luar sistem akan dikonfirmasi pada kunjungan pertama. Lebih dari separuh catatan progres (236 dari 410) pernah diubah setelah terbit, tetapi isi, alasan, dan pelaku perubahannya tidak dapat diketahui. Ketiga, pencatatan audit yang mulai berjalan pada Agustus 2026 hanya mencakup pembayaran, penjualan, dan pengguna. Perubahan progres dan foto tidak tercatat, perubahan pembayaran dicatat tanpa nilai lama, dan 74 penghapusan pembayaran berlangsung permanen tanpa mencatat nominal yang dihapus. Dari 37 penghapusan yang waktu inputnya tercatat, 31 terjadi kurang dari sehari setelah pembayaran dicatat; pola ini mengindikasikan koreksi salah input. Menurut keterangan awal, perusahaan belum melaporkan kehilangan data sehingga masalah ketiga ini diperlakukan sebagai risiko pengendalian; penyebab penghapusan tersebut akan dikonfirmasi pada kunjungan pertama. Sistem juga menyimpan data pribadi pembeli. Undang-Undang Nomor 27 Tahun 2022 tentang Pelindungan Data Pribadi mewajibkan pengendali data merekam seluruh kegiatan pemrosesan data pribadi; catatan audit yang belum menyeluruh membuat kewajiban tersebut sulit dibuktikan. Rincian ketiga temuan disajikan pada Bab 4.

Di antara ketiga masalah tersebut, belum adanya pemeriksaan orang kedua sebelum progres terbit paling langsung berkaitan dengan informasi yang diterima pembeli. Undang-Undang Nomor 8 Tahun 1999 menetapkan hak konsumen atas informasi yang benar, jelas, dan jujur mengenai kondisi barang (Pasal 4 huruf c), sekaligus kewajiban pelaku usaha untuk memberikan informasi tersebut (Pasal 7 huruf b). Pada sengketa keterlambatan penyerahan rumah, hak atas informasi tersebut termasuk hak konsumen yang belum terpenuhi (Shabrina dan Aminah, 2022). Progres yang keliru, misalnya persentase yang berlebih atau foto dari unit lain, langsung sampai kepada pembeli bersama notifikasinya dan tidak dapat ditarik kembali.

Penelitian terdahulu tentang sistem pemantauan pembangunan perumahan umumnya membangun sistem baru untuk menggantikan pelaporan manual atau pelaporan melalui aplikasi pesan (Wanita, et al., 2023; Herdiansah, et al., 2025; Suharso dan Rahman, 2026). Penelitian yang paling dekat, Majid, Santoso dan Siswanto (2026), menerapkan kendali akses berbasis peran untuk mandor, staf konstruksi, dan pimpinan, serta verifikasi laporan oleh staf konstruksi sebelum informasi disajikan kepada pimpinan. Verifikasi tersebut ditujukan bagi pengambilan keputusan internal, dan artikel tersebut tidak menjelaskan jejak audit perubahan maupun pemulihan data terhapus. Dalam delapan penelitian yang dibandingkan pada Tabel 2.1, belum ditemukan uraian penerapan pemisahan tugas sebelum progres terbit kepada pembeli sekaligus jejak audit perubahan pada sistem yang sudah berjalan.

Berdasarkan masalah tersebut, penelitian ini melakukan pengembangan lanjut fitur pengendalian akses dan jejak audit pada PodoRukun Track. Pengembangan mencakup akun per staf dengan matriks hak akses, penugasan staf per proyek, alur verifikasi progres yang melarang pengaju menyetujui ajuannya sendiri, penghapusan yang dapat dipulihkan, serta jejak audit untuk entitas dan operasi yang ditetapkan pada analisis kebutuhan. Pengembangan dilakukan dengan model proses *incremental* (Pressman, 2010) dan dievaluasi di lingkungan uji. Tabel 1.1 merangkum keterkaitan masalah, fitur, inkremen, kriteria uji, dan ukuran perbandingan.

**Tabel 1.1 Keterkaitan masalah, fitur, dan ukuran keberhasilan**

| Masalah | Fitur | Inkremen | Kriteria uji | Ukuran perbandingan (Tabel 3.2) |
|---|---|---|---|---|
| Akun admin dipakai bersama; pembagian tugas tidak tercermin | Akun per staf dan matriks hak akses; penugasan staf per proyek | 1 | Setiap peran hanya menjalankan aksi sesuai matriks; staf hanya mengakses proyek yang ditugaskan | Keterlacakan tindakan ke orang; penolakan aksi di luar hak |
| Sistem belum mewajibkan pemeriksaan orang kedua sebelum progres terbit | Alur verifikasi progres untuk ajuan baru dan revisi (diajukan, disetujui atau dikembalikan, terbit) | 2 | Hanya transisi status yang sah yang diterima; pengaju tidak dapat menyetujui ajuannya sendiri; perubahan atas progres terbit diajukan sebagai revisi dan diperiksa ulang, sementara pembeli tetap melihat versi terbit terakhir; notifikasi hanya setelah disetujui | Progres yang terbit tanpa persetujuan tercatat |
| Perubahan dan penghapusan tidak tertelusur dan tidak dapat dipulihkan | Jejak audit untuk entitas dan operasi yang ditetapkan pada analisis kebutuhan; penghapusan yang dapat dipulihkan dengan persetujuan | 3 | Pasangan entitas dan operasi yang ditetapkan pada Bab 4 menghasilkan catatan audit lengkap sesuai jenis operasi sebagaimana didefinisikan pada ukuran cakupan audit (Tabel 3.2), dan catatan audit tidak dapat diubah atau dihapus pengguna; penghapusan hanya terjadi setelah disetujui pihak berwenang; data terhapus dapat dipulihkan selama masa simpan | Cakupan audit; pemulihan penghapusan |

## 1.2 Rumusan Masalah

1. Bagaimana hasil analisis proses bisnis dan kebutuhan pengembangan lanjut fitur pengendalian akses dan jejak audit pada Sistem Informasi PT PodoRukun agar setiap tindakan pengguna terkendali sesuai perannya dan dapat ditelusuri?
2. Bagaimana rancangan dan implementasi pengembangan lanjut yang memenuhi kebutuhan tersebut dan terintegrasi dengan sistem yang berjalan?
3. Bagaimana hasil pengujian *black box* dan uji terima pengembangan lanjut tersebut?
4. Bagaimana perbandingan kemampuan pengendalian sistem sebelum dan sesudah pengembangan lanjut?

## 1.3 Tujuan

1. Menganalisis proses bisnis dan menyusun kebutuhan pengembangan lanjut fitur pengendalian akses dan jejak audit pada Sistem Informasi PT PodoRukun.
2. Merancang dan mengimplementasikan pengembangan lanjut tersebut secara terintegrasi dengan sistem yang berjalan.
3. Menguji hasil pengembangan lanjut dengan pengujian *black box* dan uji terima.
4. Membandingkan kemampuan pengendalian sistem sebelum dan sesudah pengembangan lanjut berdasarkan ukuran pada Tabel 1.1.

## 1.4 Manfaat

1. Bagi perusahaan pengguna, penelitian ini menghasilkan rancangan dan implementasi pengendalian akses dan jejak audit yang sudah teruji di lingkungan uji.
2. Bagi pembeli, apabila diterapkan, hasil pengembangan memungkinkan pembeli menerima progres yang telah disetujui oleh pengguna selain pengaju, dengan persetujuan yang tercatat sebelum penerbitan.
3. Bagi keilmuan sistem informasi, penelitian ini memberi contoh penerapan pemisahan tugas dan jejak audit melalui pengembangan lanjut pada sistem informasi perusahaan pengembang perumahan.

## 1.5 Batasan Masalah

1. Hasil pengembangan diimplementasikan dan dievaluasi di lingkungan uji menggunakan salinan basis data yang dianonimkan; keputusan penerapan pada sistem produksi berada di luar lingkup penelitian.
2. Pengembangan mencakup panel admin berbasis web beserta layanan *backend*-nya. Pengembangan aplikasi bergerak untuk pembeli berada di luar lingkup penelitian. Aplikasi tersebut tidak diubah, tetapi dampak pengembangan terhadapnya, yaitu data progres yang ditampilkan dan waktu pengiriman notifikasi, tetap diperiksa melalui uji regresi (subbab 3.7) dan ukuran progres yang terbit tanpa persetujuan tercatat (Tabel 3.2).
3. Perbandingan mengukur kemampuan pengendalian sistem, bukan efisiensi operasional perusahaan.

## 1.6 Sistematika Pembahasan

Bab 1 Pendahuluan memuat latar belakang, rumusan masalah, tujuan, manfaat, dan batasan masalah. Bab 2 Landasan Kepustakaan memuat kajian penelitian terdahulu dan teori yang digunakan. Bab 3 Metodologi Penelitian menjelaskan tipe penelitian, model proses *incremental*, serta tahapan penelitian. Bab 4 Analisis Kebutuhan menyajikan proses bisnis yang berjalan dan usulannya, analisis masalah, serta kebutuhan dan pemodelannya. Bab 5 Perancangan dan Implementasi menyajikan hasil tiap inkremen. Bab 6 Pengujian dan Analisis Perbandingan menyajikan hasil pengujian *black box*, uji terima, dan perbandingan sebelum dan sesudah pengembangan. Bab 7 Penutup memuat kesimpulan dan saran.
