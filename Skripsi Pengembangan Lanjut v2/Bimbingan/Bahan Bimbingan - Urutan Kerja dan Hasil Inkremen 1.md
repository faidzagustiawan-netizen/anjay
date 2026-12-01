# Bahan Bimbingan: Urutan Kerja dan Hasil Inkremen 1

**Untuk:** Dosen Pembimbing 1 dan Dosen Pembimbing 2
**Penulis:** Muhammad Faidz Agustiawan (235150400111013)
**Judul:** Pengembangan Lanjut Modul Pengelolaan Aktivitas Pengguna pada Sistem Informasi Progres Konstruksi PT PodoRukun Menggunakan Model Incremental
**Tanggal bimbingan:** ........................

## Ringkasan

1. Urutan kerja sudah diperbaiki sesuai arahan dosen. Inkremen 1 dikerjakan lebih dahulu, sedangkan naskah ditulis sesudah hasil pengerjaan tersedia.
2. Setiap inkremen menjalankan siklus model *incremental* secara utuh, yaitu komunikasi, perencanaan, pemodelan, konstruksi, serta penyerahan dan evaluasi. Analisis kebutuhan berada di dalam siklus setiap inkremen.
3. Konstruksi inkremen 1 (KF-01 sampai KF-04) sudah selesai di lingkungan uji dan lulus pengujian *white box* (43 kasus uji) dan *black box* (466 kasus uji).
4. Inkremen 1 belum dinyatakan selesai karena tahap penyerahan dan evaluasi oleh pengawas perusahaan belum dilaksanakan. Jadwal kunjungan ke perusahaan belum pasti.
5. Inkremen 2 belum dikerjakan. Inkremen 2 dimulai sesudah inkremen 1 dievaluasi dan diawali dengan komunikasi ulang dengan perusahaan.

## 1. Perbaikan urutan kerja

| Aspek | Sebelum arahan dosen | Sesudah arahan dosen |
|---|---|---|
| Urutan kerja | Naskah Bab 1–4 ditulis lebih dahulu, sedangkan kode belum dikerjakan | Inkremen dikerjakan lebih dahulu, kemudian naskah ditulis berdasarkan hasilnya |
| Letak analisis kebutuhan | Kebutuhan kedua inkremen dianalisis sekaligus di awal | Kebutuhan dianalisis pada tahap komunikasi dan pemodelan setiap inkremen |
| Bab 4 | Memuat kebutuhan inkremen 2 (KF-05 sampai KF-10) padahal inkremen 1 belum berjalan | Kebutuhan inkremen 2 diperlakukan sebagai bahan awal dan dikonfirmasi ulang pada komunikasi inkremen 2 |
| Susunan bab | Bab 4 Analisis Kebutuhan, Bab 5 Perancangan dan Implementasi, Bab 6 Pengujian dan Analisis Perbandingan, Bab 7 Penutup | Tetap |

## 2. Status setiap tahap

| Tahap | Inkremen 1 | Inkremen 2 |
|---|---|---|
| Komunikasi | Selesai, berdasarkan kunjungan 21–23 Oktober dan wawancara 26 Oktober 2026 | Belum, dilaksanakan sesudah evaluasi inkremen 1 |
| Perencanaan | Selesai, lingkup KF-01 sampai KF-04 | Belum |
| Pemodelan | Selesai, berupa matriks hak akses (Tabel 4.7) yang diperinci menjadi 13 fitur dengan aksi lihat, tambah, ubah, dan hapus, skenario UC01, dan rancangan tabel hak peran | Belum |
| Konstruksi dan pengujian | Selesai di lingkungan uji; lulus 43 kasus uji *white box* dan 466 kasus uji *black box* | Belum |
| Penyerahan dan evaluasi | Bahan demo siap, menunggu jadwal kunjungan | Belum |

## 3. Hasil konstruksi inkremen 1

Pengembangan dilakukan pada salinan basis data 12 Oktober 2026 yang data pribadinya sudah disamarkan. Sistem yang dipakai perusahaan tidak diubah.

| Kebutuhan | Hasil | Kasus uji |
|---|---|---|
| KF-01 Akun staf perorangan | Pengawas membuat akun tim teknis dan CS, dan setiap akun wajib terikat ke satu perusahaan. Akun staf dinonaktifkan, tidak dihapus, dan akun nonaktif tidak dapat masuk. | KU-23 sampai KU-26, KU-29 sampai KU-31 |
| KF-02 Larangan rangkap peran | Sistem menolak perubahan akun pengawas menjadi tim teknis atau CS, dan sebaliknya. | KU-27, KU-28 |
| KF-03 Pengaturan hak peran | Menu Hak Akses memuat 13 fitur dalam lima kelompok, masing-masing dengan saklar Lihat, Tambah, Ubah, dan Hapus untuk dua peran operasional, dengan Tabel 4.7 sebagai dasar pengaturan awal. Aturan ketergantungan dijalankan otomatis, misalnya mematikan Lihat Kepemilikan unit ikut mematikan seluruh hak Pembayaran. Hak membaca *log* aktivitas, memulihkan data, mengelola akun staf, membuat proyek, dan mengatur hak akses tidak dapat diberikan kepada peran operasional. | KU-17 sampai KU-22, KU-34, KU-45, KU-47 |
| KF-04 Penegakan hak di sisi peladen | Setiap aksi diperiksa di peladen berdasarkan hak yang berlaku. Tampilan menyesuaikan peran, misalnya tombol ubah tidak muncul pada fitur bidang lain, tetapi datanya tetap dapat dibaca. | KU-01 sampai KU-16, KU-32 sampai KU-48 |

Seluruh kasus uji dijalankan otomatis dengan Vitest sesuai subbab 3.6.3. Pengujian *white box* memakai teknik jalur dasar pada enam fungsi pemeriksaan hak akses, yaitu `authorizeFeature` (V(G) = 4), `hasPermission` (V(G) = 5), `getTenantScope` (V(G) = 18), `normalizeFeature` (V(G) = 3), `applyParentRule` (V(G) = 5), dan `uploadPermissionPairs` (V(G) = 8), dengan satu kasus uji untuk setiap jalur independen. Pengujian *black box* mencakup kasus uji per kebutuhan fungsional, *equivalence partitioning* atas 90 saklar hak tim teknis dan CS (masing-masing diuji menyala dan mati, 180 kasus), 225 kelas peran dengan hak tetap, pembatasan per perusahaan, unggah berkas menurut jenisnya, aturan ketergantungan, serta regresi fitur lama termasuk antarmuka yang dibaca aplikasi pembeli. Rinciannya ada pada berkas Hasil Pengujian Inkremen 1. Selain itu, penulis melakukan gladi demo dengan memerankan pengguna perusahaan. Gladi ini menemukan tiga kekurangan yang sudah diperbaiki dan diuji ulang.

1. Tim teknis masih dapat mengubah deskripsi dan status keluhan retensi, padahal Tabel 4.7 hanya memberikan hak unggah foto sesudah perbaikan. Perbaikan dilakukan di peladen dan tampilan, lalu ditambahkan kasus uji KU-32, KU-33, dan skenario demo D16.
2. Halaman masuk menampilkan pesan umum ketika akun nonaktif mencoba masuk. Pesan diganti menjadi keterangan bahwa akun telah dinonaktifkan.
3. Dialog perubahan peran tetap terbuka setelah perubahan ditolak sistem. Dialog kini tertutup dan peran kembali ke nilai semula.

Uji coba menu Hak Akses oleh penulis juga menemukan bahwa mematikan Baca Pembayaran membuat daftar unit tampil kosong, karena daftar unit dan data kepemilikan dimuat dalam satu permintaan. Temuan ini menjadi dasar perincian matriks hak menjadi 13 fitur dan empat aksi. Setiap bagian layar kini dimuat terpisah, dan status terjual diambil dari data unit.

Gladi ini hanya menjadi persiapan dan tidak dipakai sebagai data evaluasi. Data evaluasi inkremen 1 hanya berasal dari pengawas perusahaan.

## 4. Rencana penyerahan dan evaluasi inkremen 1

**Langkah**

1. Pengawas menjalankan 16 skenario demo (D1–D16) di lingkungan uji dan menilai setiap skenario dengan S (sesuai) atau TS (tidak sesuai).
2. Pengawas menjawab sembilan pertanyaan evaluasi (E1–E9) tentang kesesuaian pembagian hak, kemudahan menu Hak Akses, dan jumlah akun yang dibutuhkan.
3. Pengawas memberikan kesimpulan, yaitu diterima, diterima dengan perubahan, atau belum diterima, lalu menandatangani lembar evaluasi.

**Kriteria inkremen 1 selesai**

1. Seluruh skenario demo bernilai S.
2. Seluruh kasus uji lulus.
3. Pengawas menyatakan diterima, atau menyatakan diterima dengan perubahan dan perubahan tersebut sudah dikerjakan serta dikonfirmasi.

**Perlakuan hasil evaluasi**

| Temuan | Tindakan |
|---|---|
| Sistem tidak sesuai dengan kebutuhan yang disepakati | Diperbaiki pada inkremen 1, lalu diuji ulang dan didemokan ulang pada skenario terkait |
| Pengawas meminta perubahan pembagian hak dalam lingkup KF-01 sampai KF-04 | Diubah pada inkremen 1, lalu dikonfirmasi ke pengawas |
| Kebutuhan baru di luar lingkup inkremen 1 | Dicatat sebagai bahan komunikasi inkremen 2 |
| Kebutuhan inkremen 1 ternyata keliru dipahami | Inkremen 1 diulang dari tahap komunikasi |

## 5. Dampak terhadap naskah

| Bab | Rencana |
|---|---|
| Bab 4 | Kebutuhan inkremen 2 (KF-05 sampai KF-10, Tabel 4.9, UC05, dan UC06) tidak lagi disajikan sebagai kebutuhan final. Bagian ini ditetapkan sesudah komunikasi inkremen 2. |
| Bab 5 | Subbab inkremen 1 ditulis sampai tahap konstruksi. Subbab penyerahan dan evaluasi ditulis sesudah evaluasi pengawas. |
| Bab 6 | Hasil pengujian *white box* dan *black box* inkremen 1 dapat ditulis sekarang. Analisis perbandingan menunggu data evaluasi. |

## 6. Rencana kerja selama menunggu jadwal kunjungan

1. Merapikan Bab 4 sesuai butir 5 setelah mendapat arahan dosen.
2. Menulis Bab 5 subbab inkremen 1 sampai tahap konstruksi.
3. Menulis hasil pengujian *white box* dan *black box* inkremen 1 pada Bab 6.
4. Merekam layar seluruh skenario demo sebagai cadangan.
5. Menyiapkan daftar pertanyaan komunikasi inkremen 2 dan instrumen pengukuran efektivitas untuk rumusan masalah ketiga.

Kode inkremen 2 tidak dikerjakan sebelum komunikasi dengan perusahaan.

## 7. Pertanyaan untuk dosen

1. Apakah urutan kerja dan pembagian tahap pada butir 2 sudah sesuai dengan arahan dosen?
2. Bagaimana penyajian kebutuhan inkremen 2 di Bab 4 yang dikehendaki dosen? Usulan penulis adalah Bab 4 memuat analisis kondisi berjalan dan permasalahan sebagai dasar kedua inkremen, sedangkan kebutuhan setiap inkremen disajikan dalam subbab terpisah dan kebutuhan inkremen 2 diisi sesudah komunikasinya.
3. Apabila kunjungan ke perusahaan terus tertunda, apakah evaluasi inkremen 1 boleh dilakukan secara daring melalui rekaman demo dan wawancara jarak jauh?
4. Apakah evaluasi inkremen 1 dan komunikasi inkremen 2 boleh dilaksanakan pada kunjungan yang sama, dengan evaluasi inkremen 1 diselesaikan lebih dahulu?
5. Apakah gladi demo oleh penulis perlu dilaporkan di naskah sebagai bagian dari pengujian internal sebelum penyerahan, atau cukup menjadi persiapan?

## Catatan dosen

...........................................................................................................

...........................................................................................................

...........................................................................................................

...........................................................................................................
