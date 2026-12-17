# Instrumen Uji Penerimaan PodoRukun Track

**Penelitian:** Pengembangan lanjut PodoRukun Track (skripsi, Universitas Brawijaya)
**Peneliti:** Muhammad Faidz Agustiawan (235150400111013)
**Tanggal:** ........................ **Tempat / cara:** ........................ **Mulai–selesai:** ........................

Uji penerimaan dilaksanakan sesudah evaluasi inkremen 2 (Bahan Demo Inkremen 2). Pada evaluasi, peneliti memperagakan sistem. Pada uji penerimaan, staf menjalankan sendiri skenario sesuai tugasnya, lalu menilai apakah perilaku sistem sesuai dengan kebutuhan. Seluruh skenario dijalankan di lingkungan uji yang memakai salinan data 12 Oktober 2026 dengan nama, surel, dan nomor telepon yang sudah disamarkan. Sistem yang sedang dipakai perusahaan tidak berubah.

## 1. Peserta dan urutan pelaksanaan

Peserta adalah sedikitnya satu staf tim teknis dan satu staf CS dari setiap perusahaan serta pengawas. Setiap peserta memakai akun perorangannya sendiri dan mengisi lembar perannya sendiri.

| Urutan | Kegiatan | Pelaksana | Lembar |
|---|---|---|---|
| 1 | Konfirmasi kriteria dan cakupan skenario | Pengawas | Bagian 2 |
| 2 | Pengelolaan akun dan hak (PG-01 sampai PG-05) | Pengawas | Bagian 5 |
| 3 | Varian A: CS-01 dan CS-06 (CS menambah tahap jadwal yang dipakai tim teknis pada TT-02). Varian B: pengawas menyesuaikan hak jadwal pada menu Hak Akses (Bagian 2) | CS setiap perusahaan atau pengawas | Bagian 2 dan 4 |
| 4 | Skenario tim teknis | Tim teknis setiap perusahaan | Bagian 3 |
| 5 | Skenario CS lainnya | CS setiap perusahaan | Bagian 4 |
| 6 | Penelusuran *log*, pemulihan, dan pemusnahan (PG-06 sampai PG-16) | Pengawas, dengan bantuan CS pada PG-13 dan PG-14 | Bagian 5 |
| 7 | Penilaian faktor penyebab | Pengawas | Bagian 6 |
| 8 | Rekapitulasi dan tanda tangan | Peneliti dan pengawas | Bagian 7 |

**Daftar peserta**

| No. | Peran | Perusahaan | Inisial | Akun yang dipakai | Hadir / diwakili pengawas |
|---|---|---|---|---|---|
| 1 | Pengawas | A, B, C | | | |
| 2 | Tim teknis | A | | | |
| 3 | CS | A | | | |
| 4 | Tim teknis | B | | | |
| 5 | CS | B | | | |
| 6 | Tim teknis | C | | | |
| 7 | CS | C | | | |

Bila staf suatu peran tidak dapat hadir, pengawas menjalankan skenario peran tersebut dengan akun peran itu. Hasilnya diberi tanda **(P)** pada kolom status dan dilaporkan terpisah.

**Cara mengisi.** Kolom **Hasil aktual** diisi dengan apa yang tampil di layar. Kolom **Status** diisi L (lulus) bila hasil aktual sama dengan hasil yang diharapkan, atau G (gagal) bila berbeda. Kolom **Catatan** diisi tanggapan atau keberatan peserta, termasuk bila hasilnya sesuai tetapi dirasa menyulitkan.

## 2. Konfirmasi kriteria penerimaan

Hasil pengembangan dinyatakan **diterima** bila seluruh skenario setiap peran berstatus lulus. Skenario yang gagal dicatat beserta alasannya dan diperbaiki sebelum analisis perbandingan. Tingkat penerimaan setiap peran dihitung sebagai berikut.

> Tingkat penerimaan = jumlah skenario lulus / jumlah skenario peran tersebut × 100%

| Butir konfirmasi | Setuju | Catatan |
|---|---|---|
| Skenario pada Bagian 3–5 sudah mewakili pekerjaan tim teknis, CS, dan pengawas sehari-hari | ☐ | |
| Aksi yang harus ditolak pada setiap skenario memang tidak boleh dilakukan peran tersebut | ☐ | |
| Kriteria penerimaan di atas dapat dipakai | ☐ | |

**Konfirmasi pengisi tahap jadwal.** Di sistem, tahap progres hanya dapat dibuat dari tahap jadwal (tab Timelines) yang belum memiliki progres. Menurut jawaban A7.6, jadwal pembangunan diisi CS, sehingga tim teknis baru dapat menambah tahap progres sesudah CS membuat tahap jadwalnya. Ketergantungan ini belum pernah dikonfirmasi.

| Pertanyaan | Jawaban | Varian yang dipakai |
|---|---|---|
| Siapa yang menambah dan mengubah tahap jadwal pembangunan dalam pekerjaan sehari-hari? | ☐ CS saja | Varian A (pengaturan awal Tabel 5.1) |
| | ☐ Tim teknis saja | Varian B, hak jadwal CS dimatikan |
| | ☐ Tim teknis dan CS | Varian B, hak jadwal CS tetap |

Bila pengawas memilih varian B, pengawas menyalakan hak Tambah dan Ubah jadwal pembangunan bagi tim teknis pada menu Hak Akses sebelum skenario staf dijalankan. Untuk pilihan "tim teknis saja", pengawas juga mematikan hak Tambah, Ubah, dan Hapus jadwal pembangunan bagi CS. Penyesuaian ini memakai menu Hak Akses (KF-03) dan tidak mengubah kode. Langkah ini tidak dinilai sebagai skenario, tetapi hasilnya diperiksa pada TT-02, TT-06, dan CS-06 varian B.

Paraf pengawas: ................

## 3. Lembar tim teknis

Isi satu lembar untuk setiap peserta tim teknis.

**Perusahaan:** ........ **Inisial peserta:** ........ **Akun:** ........................
**Unit uji (diisi peneliti):** Proyek ........ Blok ........ Unit ........ **Tahap lama berfoto:** ........................
**Unit keluhan retensi (diisi peneliti):** Proyek ........ Blok ........ Unit ........

Prasyarat umum: peserta masuk dengan akun perorangan berperan tim teknis pada perusahaannya. Hak tim teknis masih sesuai pengaturan awal (Tabel 5.1). Seluruh langkah pada unit uji dilakukan melalui menu Proyek, lalu klaster dan unit. Halaman unit memiliki lima tab, yaitu Penugasan (Assignment), Timelines, Progress & Docs, Serah Terima, dan Garansi / Retensi.

| Kode | Kebutuhan | Prasyarat | Langkah | Hasil yang diharapkan | Hasil aktual | Status | Catatan |
|---|---|---|---|---|---|---|---|
| TT-01 | KF-01, KF-04 | Akun dibuat pengawas | Masuk dengan surel dan kata sandi sendiri, lalu perhatikan menu di sisi kiri | Berhasil masuk; nama peserta tampil; menu hanya Dashboard dan Proyek | | | |
| TT-02 | KF-04, KF-05 (UC03) | CS-06 selesai sehingga tahap jadwal `Tahap UAT` tersedia | Pada tab Progress & Docs, tekan Tambah Tahap Pembangunan. Pilih `Tahap UAT`, isi persentase 10% dan catatan, lalu tekan Simpan Progress tanpa mengunggah foto | Progres tersimpan dan tampil di kolom Fisik (Pembangunan); persentase unit menyesuaikan | | | |
| TT-03 | KF-05 (UC04) | Progres TT-02 ada | Tekan Edit pada progres TT-02, ubah persentase menjadi 20% dan catatannya, lalu tekan Perbarui Progress. Tuliskan nilai sebelum dan sesudah pada kolom Catatan | Perubahan tersimpan; persentase unit menyesuaikan | | | |
| TT-04 | KF-04, KF-08 (UC07) | Tahap lama berfoto yang dibuat orang lain | Tekan Hapus pada tahap lama yang memiliki foto, lalu konfirmasi | Penghapusan diizinkan walaupun progres dibuat orang lain; tahap dan fotonya hilang dari halaman unit; persentase unit menyesuaikan | | | |
| TT-05 | KF-04 | Unit uji memiliki pembayaran | Perhatikan kolom Dana (Pembayaran) pada tab Progress & Docs | Daftar pembayaran dapat dilihat; tidak ada tombol Catat Transaksi, Edit Pembayaran, atau Hapus Pembayaran | | | |
| TT-06 | KF-04 | – | Buka tab Penugasan (Assignment), Timelines, dan Serah Terima | Ketiganya hanya dapat dilihat, tanpa tombol tambah, ubah, atau hapus | | | |
| TT-07 | KF-04 | Unit keluhan retensi memiliki keluhan | Pada tab Garansi / Retensi unit keluhan, tekan ikon pensil pada satu keluhan | Formulir menyebutkan bahwa tim teknis hanya dapat mengunggah atau menghapus foto sesudah perbaikan; deskripsi dan status keluhan tidak dapat diubah | | | |
| TT-08 | KF-04 | – | Cari proyek atau unit milik perusahaan lain melalui menu Proyek | Proyek dan unit perusahaan lain tidak tampil | | | |
| TT-09 | KF-03, KF-07 | – | Ketik langsung alamat `/log-aktivitas`, `/data-terhapus`, `/hak-akses`, dan `/users` pada peramban | Keempat alamat menampilkan halaman Akses Ditolak | | | |

**Varian B (jadwal diisi tim teknis).** Bila Bagian 2 menetapkan varian B, baris berikut menggantikan TT-02 dan TT-06 di atas. Jumlah skenario tetap 9.

| Kode | Kebutuhan | Prasyarat | Langkah | Hasil yang diharapkan | Hasil aktual | Status | Catatan |
|---|---|---|---|---|---|---|---|
| TT-02B | KF-03, KF-04, KF-05 (UC03) | Pengawas sudah menyalakan hak Tambah dan Ubah jadwal pembangunan bagi tim teknis; persentase unit uji belum 100% | Pada tab Timelines, tekan Tambah Timeline, isi nama tugas `Tahap UAT` dan periode pengerjaan, lalu tekan Simpan. Pada tab Progress & Docs, tekan Tambah Tahap Pembangunan, pilih `Tahap UAT`, isi persentase 10% dan catatan, lalu tekan Simpan Progress | Tahap jadwal dan progres tersimpan atas nama peserta; persentase unit menyesuaikan | | | |
| TT-06B | KF-04 | – | Buka tab Penugasan (Assignment), Timelines, dan Serah Terima | Penugasan dan Serah Terima hanya dapat dilihat; Timelines menampilkan tombol Tambah Timeline dan tombol ubah | | | |

Tingkat penerimaan tim teknis: ...... / 9 (8 bila TT-07 tidak berlaku) = ...... %

## 4. Lembar CS

Isi satu lembar untuk setiap peserta CS.

**Perusahaan:** ........ **Inisial peserta:** ........ **Akun:** ........................
**Unit uji (diisi peneliti):** Proyek ........ Blok ........ Unit ........ **Klaster uji:** ........................

Prasyarat umum: peserta masuk dengan akun perorangan berperan CS pada perusahaannya. Hak CS masih sesuai pengaturan awal (Tabel 5.1). Bukti pembayaran tidak perlu diunggah. Pada varian A, CS-06 dijalankan lebih dulu, sesudah CS-01, karena tahap jadwal yang ditambahkan dipakai tim teknis pada TT-02. Pada varian B, CS-06 dijalankan dalam urutan biasa.

| Kode | Kebutuhan | Prasyarat | Langkah | Hasil yang diharapkan | Hasil aktual | Status | Catatan |
|---|---|---|---|---|---|---|---|
| CS-01 | KF-01, KF-04 | Akun dibuat pengawas | Masuk dengan surel dan kata sandi sendiri, lalu perhatikan menu di sisi kiri | Berhasil masuk; menu hanya Dashboard, Proyek, dan Pengguna | | | |
| CS-02 | KF-04, KF-05 (UC05) | Unit uji memiliki kepemilikan | Pada kolom Dana (Pembayaran) di tab Progress & Docs, tekan Catat Transaksi, pilih Pembayaran Masuk, isi nominal Rp100.000 dan keterangan, lalu tekan Simpan Transaksi. Tuliskan nilai Sudah Dibayar sebelum dan sesudahnya pada kolom Catatan | Pembayaran tersimpan atas nama peserta; Sudah Dibayar bertambah Rp100.000 | | | |
| CS-03 | KF-05 (UC06) | Pembayaran CS-02 ada | Tekan Edit Pembayaran pada pembayaran CS-02, ubah nominal menjadi Rp150.000, lalu simpan | Perubahan tersimpan; Sudah Dibayar bertambah Rp50.000 | | | |
| CS-04 | KF-04, KF-08 (UC07) | Pembayaran CS-02 ada | Tekan Hapus Pembayaran pada pembayaran CS-02, lalu konfirmasi | Pembayaran hilang dari daftar; Sudah Dibayar kembali seperti sebelum CS-02 | | | |
| CS-05 | KF-04 | – | Perhatikan kolom Fisik (Pembangunan) pada tab Progress & Docs | Progres dan foto dapat dilihat; tidak ada tombol Tambah Tahap Pembangunan, Edit, atau Hapus | | | |
| CS-06 | KF-04 | Persentase unit uji belum 100% | Pada tab Timelines, tekan Tambah Timeline, isi nama tugas `Tahap UAT` dan periode pengerjaan, lalu tekan Simpan | Tahap `Tahap UAT` tersimpan dan tampil pada daftar jadwal | | | |
| CS-07 | KF-04 | Klaster uji tersedia | Pada daftar unit klaster uji, tekan Tambah Unit dan buat unit bernomor `UAT-01`, lalu hapus unit tersebut | Unit tersimpan, lalu hilang dari daftar | | | |
| CS-08 | KF-01, KF-04 | – | Pada menu Pengguna, tekan Tambah Pengguna dan perhatikan pilihan peran | Hanya tersedia peran *Customer*; akun tim teknis, CS, dan pengawas tidak dapat dibuat | | | |
| CS-09 | KF-04 | – | Cari proyek atau unit milik perusahaan lain melalui menu Proyek | Proyek dan unit perusahaan lain tidak tampil | | | |
| CS-10 | KF-03, KF-07 | – | Ketik langsung alamat `/log-aktivitas`, `/data-terhapus`, dan `/hak-akses` pada peramban | Ketiga alamat menampilkan halaman Akses Ditolak | | | |

**Varian B (jadwal diisi tim teknis).** Bila Bagian 2 menetapkan "tim teknis saja", baris berikut menggantikan CS-06 di atas. Bila Bagian 2 menetapkan "tim teknis dan CS", CS-06 di atas tetap dipakai tanpa harus dijalankan lebih dulu. Jumlah skenario tetap 10.

| Kode | Kebutuhan | Prasyarat | Langkah | Hasil yang diharapkan | Hasil aktual | Status | Catatan |
|---|---|---|---|---|---|---|---|
| CS-06B | KF-03, KF-04 | Pengawas sudah mematikan hak jadwal pembangunan bagi CS | Buka tab Timelines unit uji | Jadwal dapat dilihat; tidak ada tombol Tambah Timeline, ubah, atau hapus | | | |

Tingkat penerimaan CS: ...... / 10 = ...... %

## 5. Lembar pengawas

Prasyarat umum: pengawas masuk dengan akun perorangan berperan pengawas.

### 5.1 Sebelum skenario staf

| Kode | Kebutuhan | Prasyarat | Langkah | Hasil yang diharapkan | Hasil aktual | Status | Catatan |
|---|---|---|---|---|---|---|---|
| PG-01 | KF-01 (UC01) | Peserta belum memiliki akun di lingkungan uji | Buat akun tim teknis dan CS untuk peserta yang belum memiliki akun, dengan perusahaan masing-masing | Akun tersimpan; peserta dapat masuk dengan akun tersebut (TT-01, CS-01) | | | |
| PG-02 | KF-01 (UC01) | – | Buat akun tim teknis tanpa memilih perusahaan | Sistem menolak dan meminta perusahaan diisi | | | |
| PG-03 | KF-02 (UC01) | Akun tim teknis ada | Ubah peran satu akun tim teknis menjadi pengawas | Sistem menolak; peran akun tidak berubah | | | |
| PG-04 | KF-03 (UC02) | – | Buka menu Hak Akses dan periksa daftar fitur yang dapat diatur | Hak membaca *log* aktivitas, memulihkan data, mengelola akun staf, dan membuat proyek tidak tersedia untuk tim teknis maupun CS | | | |
| PG-05 | KF-04 | – | Buka salah satu unit, lalu periksa tab progres dan pembayaran | Data dapat dilihat; tidak ada tombol tambah, ubah, atau hapus progres dan pembayaran | | | |

### 5.2 Sesudah skenario staf

Pengawas memakai catatan peserta pada TT-02 sampai TT-04 dan CS-02 sampai CS-04 sebagai pembanding.

| Kode | Kebutuhan | Prasyarat | Langkah | Hasil yang diharapkan | Hasil aktual | Status | Catatan |
|---|---|---|---|---|---|---|---|
| PG-06 | KF-05, KF-07 (UC09) | TT-02 dan TT-03 selesai | Buka menu Log Aktivitas, pilih unit uji pada saringan Unit, lalu klik baris Ubah progres untuk membuka rinciannya | Tampil catatan Buat dan Ubah progres atas nama akun peserta tim teknis; rincian memuat nilai lama dan nilai baru yang sama dengan catatan peserta pada TT-03 | | | |
| PG-07 | KF-05, KF-07 (UC09) | CS-02 sampai CS-04 selesai | Kosongkan saringan Unit, pilih akun peserta CS pada saringan Pelaku, lalu klik baris Ubah pembayaran | Hanya catatan peserta CS yang tampil, termasuk Buat, Ubah, dan Hapus pembayaran; rincian Ubah memuat `jumlah_bayar` 100000 menjadi 150000 | | | |
| PG-08 | KF-06 | – | Buka salah satu catatan pada Log Aktivitas | Catatan hanya dapat dibaca; tidak ada tombol ubah atau hapus | | | |
| PG-09 | KF-08 (UC08) | TT-04 dan CS-04 selesai | Buka menu Data Terhapus | Tampil progres dari TT-04 beserta fotonya dan pembayaran dari CS-04, lengkap dengan penghapus, waktu hapus, dan sisa masa simpan | | | |
| PG-10 | KF-09 (UC08) | PG-09 | Pulihkan progres dari TT-04 | Tahap progres kembali tampil bersama fotonya; persentase unit kembali; tercatat sebagai Pulihkan pada Log Aktivitas | | | |
| PG-11 | KF-09 (UC08) | PG-09 | Pulihkan pembayaran dari CS-04 | Pembayaran kembali tampil dengan nominal Rp150.000; jumlah sudah dibayar bertambah kembali | | | |
| PG-12 | KF-08 (UC08) | – | Ubah masa simpan data terhapus menjadi 45 hari, lalu kembalikan ke 30 hari | Sisa masa simpan pada daftar ikut berubah; kedua perubahan tercatat pada Log Aktivitas | | | |
| PG-13 | KF-10 (UC08) | CS menghapus kembali pembayaran dari PG-11 | Musnahkan pembayaran tersebut dari menu Data Terhapus, lalu buka catatannya pada Log Aktivitas | Pembayaran hilang dari Data Terhapus dan tidak dapat dipulihkan; isi data pada catatannya dikosongkan, sedangkan pelaku, waktu, dan aksi tetap tampil | | | |
| PG-14 | KF-03, KF-04, KF-05 (UC02) | Peserta CS masih masuk | Matikan hak hapus pembayaran bagi CS pada menu Hak Akses. Minta peserta CS memuat ulang halaman pembayaran. Kembalikan hak tersebut | Tombol hapus pembayaran hilang dari layar CS dan muncul kembali sesudah hak dikembalikan; kedua perubahan tercatat sebagai Ubah hak peran | | | |
| PG-15 | KNF-06 | Akun uji tim teknis tersedia | Ganti kata sandi akun uji tim teknis dari menu Pengguna, lalu buka catatannya pada Log Aktivitas | Kata sandi hanya ditandai "(diubah)" tanpa isinya | | | |
| PG-16 | KF-01 (UC01) | Akun uji tim teknis tersedia | Nonaktifkan akun uji tim teknis, lalu coba masuk dengan akun tersebut | Tidak tersedia tombol hapus akun staf; akun ditolak saat masuk; catatan *log* aktivitas lama atas nama akun tersebut tetap tampil | | | |

Tingkat penerimaan pengawas: ...... / 16 = ...... %

## 6. Penilaian faktor penyebab oleh pengawas

Bagian ini diisi sesudah seluruh skenario dijalankan. Daftar kondisi dan faktor penyebab sama dengan hasil analisis tematik (Tabel 4.2). Pilihan penilaian adalah **T** (teratasi), **S** (sebagian teratasi), **B** (belum teratasi), atau **L** (di luar jangkauan modul).

| Kode | Kondisi atau faktor penyebab | Bukti pada uji penerimaan | Pertanyaan | Penilaian | Alasan |
|---|---|---|---|---|---|
| T1 | Tindakan tidak dapat dikaitkan dengan orang | TT-01, CS-01, PG-06, PG-07 | Apakah setiap perubahan dan penghapusan kini dapat diketahui pelakunya? | | |
| T2 | Pembagian tugas antarbidang tidak ditegakkan sistem | TT-05 sampai TT-07, CS-05, CS-08, PG-14 | Apakah sistem kini menegakkan pembagian tugas tim teknis dan CS? | | |
| T3 | Riwayat perubahan dan penghapusan data hilang | PG-06, PG-07, PG-09 | Apakah nilai sebelum perubahan dan isi data yang dihapus kini dapat ditelusuri? | | |
| T4 | Kesalahan baru disadari belakangan, sedangkan data terhapus tidak dapat dikembalikan | PG-10, PG-11, PG-12 | Apakah masa simpan 30 hari dan pemulihan oleh pengawas cukup untuk menangani kesalahan yang baru disadari belakangan? | | |
| F1 | Atasan tidak mewajibkan akun per orang | PG-01, PG-16 | Sistem kini menyediakan akun perorangan dan penonaktifan akun bersama. Apakah perusahaan akan mewajibkan setiap staf memakai akunnya sendiri? | | |
| F2 | Rancangan hak akses hanya mengenal satu peran operasional | PG-04, PG-14, TT-09, CS-10 | Apakah peran tim teknis, CS, dan pengawas beserta menu Hak Akses sudah menggantikan peran admin bersama? | | |
| F3 | *Log* aktivitas belum lengkap dan penghapusan bersifat permanen | PG-06 sampai PG-13 | Apakah isi *log* aktivitas dan penghapusan sementara sudah memenuhi kebutuhan penelusuran? | | |
| F4 | Progres diperbarui dengan mengubah catatan yang sama | TT-03, PG-06 | Staf tetap memperbarui progres pada catatan yang sama, tetapi nilai sebelumnya kini tersimpan pada *log*. Apakah hal ini sudah cukup? | | |
| F5 | Perusahaan mengutamakan fleksibilitas kerja | TT-04, PG-14 | Apakah pembatasan per bidang dan pencatatan masih menjaga keleluasaan kerja staf? | | |

**Kebutuhan lain yang belum tercakup:**

...........................................................................................................

...........................................................................................................

## 7. Rekapitulasi dan kesimpulan

| Peran | Perusahaan | Dijalankan oleh (staf / pengawas) | Jumlah skenario | Lulus | Gagal | Tingkat penerimaan |
|---|---|---|---|---|---|---|
| Tim teknis | A | | 9 | | | |
| Tim teknis | B | | 9 | | | |
| Tim teknis | C | | 9 | | | |
| CS | A | | 10 | | | |
| CS | B | | 10 | | | |
| CS | C | | 10 | | | |
| Pengawas | A, B, C | Pengawas | 16 | | | |

**Skenario gagal dan tindak lanjut:**

| Kode | Peserta | Hasil aktual | Penyebab | Tindak lanjut |
|---|---|---|---|---|
| | | | | |
| | | | | |

| Kesimpulan | Centang |
|---|---|
| Hasil pengembangan diterima (seluruh skenario lulus) | ☐ |
| Diterima setelah perbaikan skenario yang gagal | ☐ |
| Belum diterima (tuliskan alasannya) | ☐ |

| Pengawas | Peneliti |
|---|---|
| <br><br><br>(........................) | <br><br><br>Muhammad Faidz Agustiawan |

---

## Lampiran peneliti (tidak dicetak untuk peserta)

### A. Persiapan

1. Kirim Bagian 2 kepada pengawas sebelum kunjungan agar kriteria dan cakupan dapat dikonfirmasi lebih dulu. Lembar juga ditelaah pembimbing sebelum dipakai.
2. Jalankan `.\lokal.ps1 reset`, lalu `.\demo.ps1 -Uji` di folder `Sistem`. Pastikan seluruh kasus uji lulus sebelum uji penerimaan. Reset wajib karena gladi 17 Desember 2026 menemukan dua sisa keadaan pada basis data kerja. Pertama, hak tambah, ubah, dan hapus akun pembeli bagi CS sudah dimatikan sehingga tombol Tambah Pengguna tidak muncul pada CS-08. Kedua, menu Data Terhapus masih memuat data sisa uji otomatis dengan penghapus "Sistem". Sesudah reset, periksa menu Hak Akses sama dengan Tabel 5.1.
3. Tetapkan satu unit uji untuk setiap perusahaan. Unit uji harus memiliki persentase pembangunan di bawah 100% karena tombol Tambah Tahap Pembangunan tidak muncul pada unit yang sudah 100%. Unit uji juga harus memiliki tahap progres berfoto yang dibuat akun lain, kepemilikan dengan pembayaran, dan jadwal pembangunan. Calon unit hasil gladi adalah Proyek A02 Blok A Unit A-10, Proyek B02 Blok C Unit C-02, dan Proyek C01 BLOK G Unit G-4.
4. TT-07 memakai unit lain yang memiliki keluhan retensi, karena keluhan hanya ada pada unit yang sudah selesai dibangun. Calon unitnya adalah Proyek A02 Blok A Unit A-11 dan Proyek C01 BLOK G Unit G-7. Perusahaan B tidak memiliki keluhan retensi pada salinan data. Sebelum TT-07 untuk Perusahaan B, minta peserta CS Perusahaan B membuat satu keluhan retensi, atau tandai TT-07 Perusahaan B sebagai tidak berlaku dan kurangi pembaginya menjadi 8.
5. Akun uji yang tersedia hanya untuk Perusahaan A. Akun peserta Perusahaan B dan C dibuat pengawas pada PG-01. Siapkan kata sandi sementara untuk setiap peserta.
6. Unggah berkas ke R2 tidak aktif di lingkungan uji. Karena itu, skenario tidak meminta unggah foto atau bukti pembayaran baru. Bila peserta mencoba mengunggah dan gagal, catat sebagai keterbatasan lingkungan uji, bukan kegagalan skenario.
7. Siapkan satu perangkat atau satu profil peramban untuk setiap peserta agar peserta tidak saling memakai sesi masuk.
8. Rekam layar seluruh pelaksanaan sesuai subbab 3.7. Mintalah izin perekaman lebih dulu.
9. Sesudah selesai, jalankan `.\lokal.ps1 reset` agar data kembali ke salinan 12 Oktober.

### Catatan gladi 17 Desember 2026

Peneliti menjalankan skenario TT-01 sampai TT-09, CS-01 sampai CS-10 (CS-07 sebatas memastikan tombol Tambah Unit tersedia), dan PG-04 sampai PG-11 dengan akun uji Perusahaan A untuk memeriksa instrumen. Hasil gladi bukan hasil uji penerimaan dan tidak diisikan ke lembar peserta. Temuan yang sudah dimasukkan ke instrumen adalah sebagai berikut.

1. Tahap progres baru hanya dapat dipilih dari tahap jadwal (Timelines) yang belum memiliki progres, sedangkan jadwal diisi CS menurut A7.6. Karena itu, CS-06 diubah menjadi penambahan tahap jadwal dan dijalankan sebelum TT-02. Ketergantungan ini dikonfirmasi kepada pengawas pada Bagian 2, dan varian B disiapkan bila jadwal ternyata diisi tim teknis.
2. Penambahan tahap jadwal ikut mengubah persentase pembangunan unit karena persentase dihitung dari seluruh tahap jadwal. Peserta perlu diberi tahu agar perubahan ini tidak dianggap kesalahan.
3. Daftar pembayaran berada pada kolom Dana (Pembayaran) di tab Progress & Docs, bukan pada tab tersendiri.
4. Setiap perubahan progres oleh tim teknis juga menghasilkan catatan Ubah Jadwal pembangunan atas nama tim teknis, karena status tahap jadwal diperbarui otomatis. Pengawas perlu diberi tahu sebelum PG-06.
5. Saringan Unit pada Log Aktivitas hanya memuat unit yang sudah memiliki catatan. Rincian nilai lama dan nilai baru muncul setelah baris diklik, dengan nama kolom basis data seperti `jumlah_bayar`.

### B. Pemetaan kebutuhan ke skenario dan kasus uji otomatis

| Kebutuhan | Skenario uji penerimaan | Use case |
|---|---|---|
| KF-01 | TT-01, CS-01, CS-08, PG-01, PG-02, PG-16 | UC01 |
| KF-02 | PG-03 | UC01 |
| KF-03 | TT-09, CS-10, PG-04, PG-14; varian B: TT-02B, CS-06B | UC02 |
| KF-04 | TT-01 sampai TT-09, CS-01 sampai CS-10, PG-05, PG-14 | UC03–UC07 |
| KF-05 | TT-02, TT-03, CS-02, CS-03, PG-06, PG-07, PG-14 | UC03–UC06, UC09 |
| KF-06 | PG-08 | UC09 |
| KF-07 | TT-09, CS-10, PG-06, PG-07 | UC09 |
| KF-08 | TT-04, CS-04, PG-09, PG-12 | UC07, UC08 |
| KF-09 | PG-10, PG-11 | UC08 |
| KF-10 | PG-13 | UC08 |
| KNF-06 | PG-15 | – |

Kebutuhan yang tidak dijalankan pada uji penerimaan karena membutuhkan waktu berlalu, kegagalan buatan, atau aplikasi lain dibuktikan oleh kasus uji otomatis, yaitu masa simpan *log* 30 hari (KF-06), pemusnahan otomatis data terhapus (KF-08, KU-59, KU-60), satu transaksi saat galat (KNF-02, KU-64), kompatibilitas aplikasi pembeli (KNF-04), kompatibilitas data lama (KNF-05), dan regresi fungsi lama (KNF-03).

### C. Sesudah pelaksanaan

- Bila pengawas memilih varian B, catat jawabannya sebagai temuan uji penerimaan dengan kode tersendiri, karena jawaban tersebut mengubah pembagian A7.6. Sesuaikan pengaturan awal jadwal pembangunan pada Tabel 4.7 dan Tabel 5.1, catat perubahannya pada subbab perubahan rancangan, dan pastikan pengaturan hak pada sistem yang akan diserahkan mengikuti jawaban tersebut. `.\lokal.ps1 reset` mengembalikan hak ke pengaturan awal migrasi 0005, sehingga penyesuaian hak perlu diulang atau migrasi pengaturan awal ikut diubah.

- Salin hasil setiap lembar ke `Pengujian/Hasil Uji Penerimaan.md` sebagai bahan Bab 6. Hasil yang dijalankan pengawas atas nama peran lain dilaporkan terpisah.
- Jawaban Bagian 6 menjadi bukti kualitatif pada penelusuran efektivitas (subbab 3.9). Jawaban ini tidak menggantikan status setiap skenario.
- Skenario yang gagal diperbaiki sebelum analisis perbandingan, lalu dijalankan ulang dan dicatat sebagai pengujian ulang.
