# Lembar Konfirmasi Proses Bisnis dan Kebutuhan

Draf 7 Oktober 2026, ditambah 12 Oktober 2026 (butir A4, B4-B6, C5, dan perluasan F2 dari temuan basis data). Dipakai pada kunjungan 1 (21-23 Oktober 2026), lalu menjadi Lampiran A. Diperbarui 12 Oktober 2026: kunjungan 1 hanya mengonfirmasi kondisi saat ini dan arah perbaikan; rancangan usulan ditinjau kemudian secara daring (F4). Setelah disetujui, saya ubah ke .docx untuk dicetak. 14 Oktober 2026: disamakan dengan Lampiran A proposal; nomor butir menjadi A1.1-A6.4 (lama: A1-F4; F4 lama menjadi A6.1). 18 Oktober 2026: tambah A1.5 (penerimaan bukti pembayaran, dari BPMN pencatatan pembayaran) dan A5.7 (pemegang akun pengelola sistem, dari matriks hak akses bagian C); Lampiran A proposal disamakan bersama revisi Bu Faiz.

**Penelitian:** Pengembangan lanjut PodoRukun Track (skripsi, Universitas Brawijaya)
**Peneliti:** Muhammad Faidz Agustiawan (235150400111013)
**Perusahaan:** ........................ (perusahaan utama, mewakili Perusahaan A, B, dan C)
**Narasumber / jabatan:** ........................ **Tanggal:** ........................
**Kewenangan narasumber mewakili kebutuhan Perusahaan A, B, dan C:** ya / tidak; dasar kewenangan: ........................

Lembar ini dipakai pada kunjungan pertama ke PT PodoRukun. Narasumber adalah pengawas yang mewakili Perusahaan A, B, dan C. Hasil pengembangan dipakai untuk keperluan skripsi dan diuji di lingkungan uji; sistem yang sedang dipakai perusahaan tidak diubah.

## A.1 Pembagian tugas dan pemakaian akun

| Kode | Pertanyaan | Jawaban |
|---|---|---|
| A1.1 | Di setiap perusahaan (A, B, C), berapa orang yang memakai akun admin, dan dari bidang apa saja? | |
| A1.2 | Siapa (bidang/jabatan) yang biasanya mengisi: (a) progres, (b) foto dokumentasi, (c) pembayaran, (d) data penjualan dan unit? | |
| A1.3 | Bila terjadi salah isi, bagaimana mengetahui siapa yang mengisinya? | |
| A1.4 | Bagaimana akun admin dipakai sehari-hari, dan apa alasan akun tersebut dipakai bersama? | |
| A1.5 | Bagaimana bukti pembayaran dari pembeli diterima, siapa yang mencocokkannya, dan bagaimana cara mencocokkannya sebelum dicatat di sistem? | |

## A.2 Pemeriksaan progres sebelum dilihat pembeli

| Kode | Pertanyaan | Jawaban |
|---|---|---|
| A2.1 | Saat ini progres yang disimpan langsung terlihat oleh pembeli. Apakah ada pemeriksaan di luar sistem sebelum progres disimpan (misalnya lewat pesan atau rapat)? | |
| A2.2 | Apakah perusahaan menghendaki progres diperiksa orang kedua sebelum terbit? Siapa yang paling tepat memeriksa? | |
| A2.3 | Apa yang sebaiknya terjadi bila pemeriksa menolak progres (dikembalikan dengan catatan, dibatalkan, atau lainnya)? | |
| A2.4 | Lebih dari separuh catatan progres pernah diubah setelah dibuat, artinya setelah terlihat oleh pembeli. Apa yang biasanya diubah (persentase, tahap, catatan, foto), dan mengapa (pembaruan rutin atau koreksi)? | |
| A2.5 | Pernahkah progres atau foto yang keliru (persentase, tahap, atau foto unit lain) sampai ke pembeli? Pernahkah pembeli mengeluhkannya? Mohon contoh bila ada. | |
| A2.6 | Sebagian progres bertanggal lebih maju dari tanggal input, dan beberapa foto yang sama dipakai untuk lebih dari satu unit, termasuk lintas proyek. Apakah keduanya memang disengaja? | |

## A.3 Perubahan dan penghapusan data

| Kode | Pertanyaan | Jawaban |
|---|---|---|
| A3.1 | Pernahkah data (pembayaran, progres, foto) terhapus atau berubah tanpa diketahui siapa pelakunya? | |
| A3.2 | Siapa yang seharusnya berwenang menghapus data, dan perlukah persetujuan orang lain? | |
| A3.3 | Perlukah data yang terhapus dapat dipulihkan? Berapa lama sebaiknya disimpan sebelum dihapus permanen? | |
| A3.4 | Siapa saja yang perlu dapat melihat catatan audit (riwayat perubahan dan penghapusan)? | |
| A3.5 | Dari 37 penghapusan pembayaran yang waktu inputnya tercatat, 31 terjadi kurang dari sehari setelah dicatat. Apa penyebab penghapusan tersebut—salah nominal, salah pembeli, pembatalan, atau sebab lainnya? | |

## A.4 Pernyataan atas masalah

| Kode | Masalah | Sesuai / Tidak sesuai | Catatan |
|---|---|---|---|
| A4.1 | Semua staf memakai peran admin yang sama, dan tindakan tercatat atas nama akun, bukan orang | | |
| A4.2 | Sistem belum mewajibkan dan merekam pemeriksaan orang kedua sebelum progres diterbitkan | | |
| A4.3 | Perubahan progres dan foto tidak tercatat, perubahan pembayaran tidak menyimpan nilai lama, dan data yang dihapus tidak dapat dipulihkan | | |

## A.5 Konfirmasi kondisi saat ini dan arah perbaikan

Peneliti membawa draf model proses saat ini dan matriks hak akses saat ini. Narasumber menyatakan kesesuaiannya. Bagian ini diisi setelah bagian A.1–A.4 agar jawaban sebelumnya tidak dipengaruhi draf.

| Kode | Yang dikonfirmasi | Sesuai / Perlu diubah | Catatan |
|---|---|---|---|
| A5.1 | Model proses saat ini (BPMN *as-is*): pelaporan progres, pencatatan pembayaran, koreksi dan penghapusan data | | |
| A5.2 | Hak akses saat ini: semua staf memakai peran admin dengan hak ubah dan hapus yang sama pada semua modul operasional | | |
| A5.3 | Bidang yang ada di perusahaan (teknis, keuangan, pemasaran, lainnya) dan tugas masing-masing | | |
| A5.4 | Siapa yang mengelola data proyek, klaster, unit, dan jadwal pembangunan | | |
| A5.5 | Pemeriksa progres: satu untuk ketiga perusahaan atau per perusahaan | | |
| A5.6 | Siapa yang boleh menghapus data, perlu persetujuan siapa, dan siapa yang boleh memulihkan | | |
| A5.7 | Siapa yang memegang akun pengelola sistem, yaitu akun yang membuat dan mengatur akun staf | | |

## A.6 Kesediaan terlibat

| Kode | Permohonan | Bersedia / Tidak | Keterangan |
|---|---|---|---|
| A6.1 | Tinjauan daring (sekitar 26 Oktober 2026): pengawas memeriksa model proses usulan, matriks hak akses, dan sketsa layar yang disusun dari hasil kunjungan ini, sekitar 30 menit | | Media yang paling memungkinkan (pesan, panggilan video, surel): |
| A6.2 | Kunjungan kedua (sekitar 4 November 2026): pengawas melihat dan menilai tahap pertama (akun per staf dan peran), sekitar 30 menit | | Waktu yang paling memungkinkan: |
| A6.3 | Kunjungan ketiga (sekitar 19–20 November 2026): peragaan hasil pengembangan, lalu staf dari tiap peran mencoba sistem (uji terima, sekitar 30–45 menit per orang) | | Peran dan jumlah staf yang dapat hadir: <br>Bila staf suatu peran tidak dapat hadir, apakah pengawas bersedia menjalankan skenario peran tersebut? |
| A6.4 | Salinan basis data teranonimkan dipakai di lingkungan uji dan tidak dibagikan ke pihak lain | | |

## A.7 Persetujuan

| Narasumber | Peneliti |
|---|---|
| | |
| (........................) | Muhammad Faidz Agustiawan |
