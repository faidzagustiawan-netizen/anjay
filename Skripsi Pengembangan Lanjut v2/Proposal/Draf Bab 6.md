# BAB 6 PENGUJIAN DAN ANALISIS PERBANDINGAN

<!--
Draf 1, 5 Desember 2026. Sumber: Pengujian/Hasil Pengujian Inkremen 1.md dan Log Vitest Inkremen 1.txt
(Vitest 1 Desember 2026, 509 kasus lulus). Rincian F2-F6 di Lampiran C (Proposal/Lampiran C Rincian
Pengujian White Box Inkremen 1.md).
Belum dapat ditulis: 6.2 (inkremen 2), 6.3 uji penerimaan, 6.4 analisis perbandingan, 6.5 pembahasan efektivitas.
Pertanyaan terbuka ke dosen (bahan bimbingan inkremen 1 no. 5): gladi demo dilaporkan sebagai pengujian
internal atau cukup persiapan. Saat ini dilaporkan singkat di 6.1.4 sebagai temuan sebelum pengujian akhir.
Penanda: [MENUNGGU ...].
Kode sumber fungsi yang diuji tidak diulang di bab ini: F1 = Algoritme 4 (subbab 5.1.3.3), F6 = Algoritme 6,
F2, F4, F5 = Algoritme C.1-C.3 di Lampiran C. Kolom Baris pada tabel simpul merujuk nomor baris algoritme tersebut.
Kode Vitest tidak ditampilkan.
-->

Bab ini menyajikan hasil evaluasi modul pengelolaan aktivitas pengguna untuk menjawab rumusan masalah ketiga. Evaluasi terdiri atas pengujian setiap inkremen, uji penerimaan, dan analisis perbandingan sesuai subbab 3.6.4, 3.7, dan 3.8. Pengujian setiap inkremen merupakan evaluasi formatif, sedangkan uji penerimaan dan analisis perbandingan merupakan evaluasi sumatif.

## 6.1 Pengujian Inkremen 1

### 6.1.1 Lingkungan dan Ringkasan Hasil

Pengujian inkremen pertama dijalankan pada lingkungan uji yang dijelaskan pada Tabel 3.2, dengan basis data salinan per 12 Oktober 2026 yang data pribadinya sudah disamarkan dan sudah menjalankan migrasi inkremen pertama. Pengujian *white box* memakai basis data tiruan sehingga hasilnya hanya bergantung pada kode. Pengujian *black box* memanggil antarmuka pemrograman aplikasi dengan token setiap peran, termasuk akun uji tim teknis dan CS. Berkas uji dijalankan berurutan karena sebagian kasus mengubah hak peran sementara, dan hak peran dikembalikan ke pengaturan awal sesudah setiap kasus. Ringkasan hasil pengujian ditunjukkan pada Tabel 6.1.

**Tabel 6.1 Ringkasan hasil pengujian inkremen 1**

| Pengujian | Cakupan | Kasus uji | Lulus | Gagal |
|---|---|---|---|---|
| *White box* | Jalur dasar enam fungsi pemeriksaan hak akses | 43 | 43 | 0 |
| *Black box* | Kasus uji per kebutuhan fungsional | 33 | 33 | 0 |
| *Black box* | Sakelar hak peran operasional, peran berhak tetap, pembatasan per perusahaan, regresi, unggah berkas, dan aturan ketergantungan | 433 | 433 | 0 |
| **Jumlah** | | **509** | **509** | **0** |

Seluruh 509 kasus uji lulus pada pengujian akhir tanggal 1 Desember 2026. Dengan demikian, inkremen pertama memenuhi syarat lulus pengujian pada subbab 3.6.4.

### 6.1.2 Pengujian *White Box*

Fungsi pemeriksaan hak akses pada Tabel 3.3 diwujudkan oleh enam fungsi pada implementasi. Keenam fungsi tersebut diuji dengan teknik jalur dasar pada subbab 2.2.14. Graf alir digambar dari kode, kompleksitas siklomatis dihitung dengan Persamaan 2.1 dan diperiksa dengan Persamaan 2.2, lalu satu kasus uji disusun untuk setiap jalur independen. Kondisi majemuk di dalam satu percabangan dipecah menjadi simpul predikat tersendiri, sedangkan operator yang hanya memilih nilai bawaan tidak dihitung sebagai predikat karena tidak mengubah alur. Hasil perhitungan ditunjukkan pada Tabel 6.2.

**Tabel 6.2 Kompleksitas siklomatis fungsi yang diuji**

| Kode | Fungsi | Keputusan yang diuji | N | E | P | V(G) = E − N + 2 | V(G) = P + 1 | Kasus uji | Lulus |
|---|---|---|---|---|---|---|---|---|---|
| F1 | `authorizeFeature` | Peran ada, peran berhak tetap, dan peran operasional berhak atas fitur dan aksi | 8 | 10 | 3 | 4 | 4 | 4 | 4 |
| F2 | `hasPermission` | Fitur dan aksi dikenal, peran lama, dan peran operasional | 9 | 12 | 4 | 5 | 5 | 5 | 5 |
| F3 | `getTenantScope` | Data berada pada perusahaan staf, data milik pembeli, dan pengecualian perusahaan penguji | 32 | 48 | 17 | 18 | 18 | 18 | 18 |
| F4 | `normalizeFeature` | Aturan ketergantungan 1 sampai 3 dan data dasar navigasi | 6 | 7 | 2 | 3 | 3 | 3 | 3 |
| F5 | `applyParentRule` | Aturan ketergantungan 4 dan 5 | 10 | 13 | 4 | 5 | 5 | 5 | 5 |
| F6 | `uploadPermissionPairs` | Hak unggah menurut jenis unggahan | 15 | 21 | 7 | 8 | 8 | 8 | 8 |
| | **Jumlah** | | | | | | | **43** | **43** |

Keterangan: N jumlah simpul, E jumlah sisi, P jumlah simpul predikat.

Kedua persamaan menghasilkan nilai yang sama pada setiap fungsi, sehingga jumlah jalur independen sudah benar. Fungsi F3 berasal dari sistem lama, tetapi ikut diuji karena keputusan pembatasan per perusahaan di dalamnya menentukan data yang dapat diakses staf sesudah hak aksinya diperiksa. Sebagai contoh, uraian F1 disajikan berikut ini, sedangkan graf alir dan kasus uji F2 sampai F6 disajikan pada Lampiran C.

Fungsi `authorizeFeature` dipasang pada setiap rute operasional dan menentukan apakah permintaan diteruskan atau ditolak. Kode fungsi ini ditunjukkan pada Algoritme 4 di subbab 5.1.3.3, dan graf alirnya memodelkan fungsi *preHandler* pada baris 202–208 yang dijalankan pada setiap permintaan. Simpul graf alirnya beserta nomor baris pada Algoritme 4 ditunjukkan pada Tabel 6.3, sedangkan graf alirnya ditunjukkan pada Gambar 6.1.

**Tabel 6.3 Simpul graf alir `authorizeFeature`**

| Simpul | Baris | Pernyataan |
|---|---|---|
| 1 | 203–204 | Mengambil peran dari token; peran kosong? (predikat) |
| 2 | 204 | Menolak dengan kode 403 "Insufficient privileges" |
| 3 | 205 | Peran termasuk peran berhak tetap? (predikat) |
| 4 | 205 | Meneruskan permintaan |
| 5 | 206 | Peran memiliki hak atas fitur dan aksi? (predikat) |
| 6 | 206 | Meneruskan permintaan |
| 7 | 207 | Menolak dengan kode 403 dan pesan fitur serta aksi yang ditolak |
| 8 | 208 | Akhir |

**Gambar 6.1 Graf alir `authorizeFeature`**

![Graf alir authorizeFeature](Gambar/Graf/Gambar 6.1 Graf alir authorizeFeature.png){lebar=4.4cm}

Graf alir pada Gambar 6.1 memiliki empat jalur independen. Kasus uji untuk setiap jalur ditunjukkan pada Tabel 6.4.

**Tabel 6.4 Kasus uji jalur dasar `authorizeFeature`**

| Kode | Jalur | Masukan | Hasil yang diharapkan | Hasil |
|---|---|---|---|---|
| WB-F1-J1 | 1-2-8 | Permintaan tanpa pengguna | Ditolak 403 "Insufficient privileges" | Lulus |
| WB-F1-J2 | 1-3-4-8 | Pengawas melihat progres, pengawas termasuk peran berhak tetap | Diteruskan | Lulus |
| WB-F1-J3 | 1-3-5-6-8 | Tim teknis menghapus progres | Diteruskan | Lulus |
| WB-F1-J4 | 1-3-5-7-8 | CS menghapus progres | Ditolak 403 "Peran Anda tidak memiliki hak menghapus progres pembangunan." | Lulus |

Jalur J1 dan J4 merupakan cabang penolakan yang jarang terpicu pada pemakaian biasa. Kedua jalur tersebut menunjukkan bahwa permintaan tanpa peran maupun permintaan di luar hak tidak diteruskan ke basis data. Seluruh 43 kasus uji jalur dasar pada keenam fungsi lulus.

### 6.1.3 Pengujian *Black Box*

Pengujian *black box* pada subbab 2.2.15 terdiri atas lima kelompok kasus uji, yaitu kasus uji per kebutuhan fungsional, *equivalence partitioning* atas sakelar hak peran operasional, kelas peran berhak tetap, pembatasan per perusahaan dan regresi fitur lama, serta unggah berkas dan aturan ketergantungan.

#### 6.1.3.1 Kasus Uji per Kebutuhan Fungsional

Setiap kebutuhan fungsional inkremen pertama diuji dengan sedikitnya dua kasus uji, yaitu aksi yang harus diizinkan dan aksi yang harus ditolak. Hasilnya ditunjukkan pada Tabel 6.5.

**Tabel 6.5 Hasil kasus uji per kebutuhan fungsional**

| Kebutuhan | Kode | Kasus uji | Hasil |
|---|---|---|---|
| KF-01 | KU-23 | Pengawas membuat akun tim teknis dan CS perorangan | Lulus |
| KF-01 | KU-24 | Akun tim teknis dan CS wajib terikat ke perusahaan | Lulus |
| KF-01 | KU-25 | Peran admin bersama tidak dapat diberikan lagi | Lulus |
| KF-01 | KU-26 | Hanya pengawas yang membuat akun staf | Lulus |
| KF-01 | KU-29 | Peran tim teknis dan CS dapat ditukar oleh pengawas | Lulus |
| KF-01 | KU-30 | Akun staf operasional tidak dihapus, tetapi dinonaktifkan | Lulus |
| KF-01 | KU-31 | Akun yang dinonaktifkan tidak dapat masuk | Lulus |
| KF-02 | KU-27 | Akun tim teknis tidak dapat dijadikan pengawas | Lulus |
| KF-02 | KU-28 | Akun pengawas tidak dapat dijadikan peran operasional | Lulus |
| KF-03 | KU-16 | Hak efektif dikirim ke tampilan sesuai peran dalam empat aksi | Lulus |
| KF-03 | KU-17 | Pengawas membaca matriks dua peran operasional, 13 fitur, dan empat aksi | Lulus |
| KF-03 | KU-18 | Peran operasional tidak dapat membuka pengaturan hak akses | Lulus |
| KF-03 | KU-19 | Hak membaca *log* aktivitas dan memulihkan data tidak dapat diberikan kepada peran operasional | Lulus |
| KF-03 | KU-20 | Hak hanya dapat diatur untuk peran operasional | Lulus |
| KF-03 | KU-21 | Perubahan hak langsung ditegakkan tanpa mengubah kode | Lulus |
| KF-03 | KU-22 | Hak tambah tanpa hak lihat dinormalkan menjadi lihat dan tambah | Lulus |
| KF-04 | KU-01 | Tim teknis boleh menghapus progres | Lulus |
| KF-04 | KU-02 | CS tidak boleh menghapus progres | Lulus |
| KF-04 | KU-03 | CS boleh melihat progres | Lulus |
| KF-04 | KU-04 | CS boleh menghapus pembayaran | Lulus |
| KF-04 | KU-05 | Tim teknis tidak boleh menghapus pembayaran | Lulus |
| KF-04 | KU-06 | Tim teknis boleh melihat kepemilikan unit | Lulus |
| KF-04 | KU-07 | Tim teknis tidak boleh menghapus klaster, unit, dan jadwal | Lulus |
| KF-04 | KU-08 | CS boleh menghapus unit dan jadwal | Lulus |
| KF-04 | KU-09 | Tim teknis tidak boleh menghapus serah terima dan retensi | Lulus |
| KF-04 | KU-10 | Hanya pengawas yang membuat dan menghapus proyek | Lulus |
| KF-04 | KU-11 | Pengawas, direksi, dan *owner* hanya melihat data operasional | Lulus |
| KF-04 | KU-12 | *Log* aktivitas hanya dibaca pengawas | Lulus |
| KF-04 | KU-13 | Akun pembeli dikelola CS, tetapi tidak oleh tim teknis | Lulus |
| KF-04 | KU-32 | Tim teknis hanya boleh mengubah foto sesudah perbaikan pada keluhan | Lulus |
| KF-04 | KU-33 | CS boleh mengubah seluruh isian keluhan | Lulus |
| KNF-03 | KU-14 | Akun admin lama tetap memegang hak penuh selama masa peralihan | Lulus |
| KNF-03 | KU-15 | Pembeli tetap melihat progres unitnya dan tidak dapat menghapusnya | Lulus |

#### 6.1.3.2 *Equivalence Partitioning* Sakelar Hak

Setiap sakelar hak tim teknis dan CS membentuk dua kelas ekuivalen. Kelas pertama adalah sakelar menyala, sehingga permintaan tidak boleh ditolak dengan kode 403. Kelas kedua adalah sakelar mati, sehingga permintaan harus ditolak dengan kode 403. Setiap kasus dimulai dari pengaturan awal, lalu pengawas menyalakan atau mematikan satu sakelar melalui antarmuka pengaturan hak akses, dan peran yang bersangkutan memanggil titik akhir yang mewakili fitur dan aksi tersebut. Aksi tambah, ubah, dan hapus memakai pengenal data acak sehingga permintaan yang diizinkan berakhir dengan kode 400 atau 404 tanpa mengubah data.

Setiap peran operasional memiliki 45 sakelar. Dengan dua peran dan dua kelas untuk setiap sakelar, terdapat 180 kasus uji. Hasilnya ditunjukkan pada Tabel 6.6.

**Tabel 6.6 Hasil *equivalence partitioning* sakelar hak (KU-34)**

| Kelompok | Fitur | Tim teknis L / T / U / H | CS L / T / U / H |
|---|---|---|---|
| Pembangunan | Progres pembangunan | ✓ / ✓ / ✓ / ✓ | ✓ / ✓ / ✓ / ✓ |
| Pembangunan | Foto dokumentasi progres | ✓ / ✓ / ✓ / ✓ | ✓ / ✓ / ✓ / ✓ |
| Pembangunan | Jadwal pembangunan | ✓ / ✓ / ✓ / ✓ | ✓ / ✓ / ✓ / ✓ |
| Penjualan | Kepemilikan unit | ✓ / ✓ / ✓ / ✓ | ✓ / ✓ / ✓ / ✓ |
| Penjualan | Pembayaran | ✓ / ✓ / ✓ / ✓ | ✓ / ✓ / ✓ / ✓ |
| Data proyek | Data proyek | – / – / ✓ / – | – / – / ✓ / – |
| Data proyek | Klaster | – / ✓ / ✓ / ✓ | – / ✓ / ✓ / ✓ |
| Data proyek | Unit | – / ✓ / ✓ / ✓ | – / ✓ / ✓ / ✓ |
| Purnajual | Serah terima | ✓ / ✓ / ✓ / ✓ | ✓ / ✓ / ✓ / ✓ |
| Purnajual | Retensi | ✓ / ✓ / ✓ / ✓ | ✓ / ✓ / ✓ / ✓ |
| Purnajual | Keluhan retensi | ✓ / ✓ / ✓ / ✓ | ✓ / ✓ / ✓ / ✓ |
| Purnajual | Foto sesudah perbaikan | – / ✓ / – / ✓ | – / ✓ / – / ✓ |
| Akun | Akun pembeli | ✓ / ✓ / ✓ / ✓ | ✓ / ✓ / ✓ / ✓ |

Keterangan: ✓ kelas menyala diizinkan dan kelas mati ditolak 403 (keduanya lulus); – aksi tidak dapat diatur.

Seluruh 180 kasus lulus. Hasil ini menunjukkan bahwa setiap sakelar pada menu Hak Akses benar-benar ditegakkan di peladen, baik ketika hak diberikan maupun ketika hak dicabut.

#### 6.1.3.3 Kelas Peran Berhak Tetap

Pengawas, *owner*, direksi, pembeli, dan peran lama `admin` tidak diatur melalui menu Hak Akses. Hak setiap peran ini diuji terhadap 45 pasangan fitur dan aksi yang sama dengan KU-34 sehingga terdapat 225 kelas. Nilai yang diharapkan diturunkan dari rancangan pada subbab 5.1.2.1, bukan dari kode. Hasilnya ditunjukkan pada Tabel 6.7.

**Tabel 6.7 Hasil pengujian kelas peran berhak tetap (KU-35)**

| Fitur | Pengawas | *Owner* dan direksi | Pembeli | Admin (lama) |
|---|---|---|---|---|
| Progres, foto progres, jadwal, kepemilikan, pembayaran, serah terima, dan retensi | L ✓; T, U, H ✗ | L ✓; T, U, H ✗ | L ✓; T, U, H ✗ | L, T, U, H ✓ |
| Data proyek, klaster, dan unit | T, U, H ✗ | T, U, H ✗ | T, U, H ✗ | T, U, H ✓ |
| Keluhan retensi | L ✓; T, U, H ✗ | L ✓; T, U, H ✗ | L, T, U ✓; H ✗ | L, T, U, H ✓ |
| Foto sesudah perbaikan | T, H ✗ | T, H ✗ | T, H ✓ | T, H ✓ |
| Akun pembeli | L, T, U, H ✓ | L, T, U, H ✗ | L, T, U, H ✗ | L, T, U, H ✓ |

Keterangan: ✓ diizinkan sesuai harapan; ✗ ditolak 403 sesuai harapan. Seluruh 225 kelas lulus.

Pembeli dapat menambah dan mengubah keluhan karena pembeli mengajukan keluhan atas unitnya sendiri melalui aplikasi pembeli. Pada sistem lama, atribut foto sesudah perbaikan berada pada titik akhir pengubahan keluhan yang sama, dan hak peran pembeli atas titik akhir tersebut dipertahankan tanpa perubahan sesuai batasan pada subbab 1.5 serta KNF-03. Teknik *boundary value analysis* direncanakan untuk batas masa simpan data terhapus. Masukan tersebut baru ada pada inkremen kedua sehingga teknik ini belum dipakai pada inkremen pertama.

#### 6.1.3.4 Pembatasan per Perusahaan dan Regresi

Pembatasan per perusahaan berasal dari sistem lama dan harus tetap berlaku sesudah pemeriksaan hak aksi ditambahkan. Fungsi lama, termasuk antarmuka yang dibaca aplikasi pembeli, juga diuji ulang untuk memenuhi KNF-03. Hasilnya ditunjukkan pada Tabel 6.8.

**Tabel 6.8 Hasil pengujian pembatasan per perusahaan dan regresi**

| Kode | Kasus uji | Hasil |
|---|---|---|
| KU-36 | Tim teknis dan CS tidak dapat membaca unit perusahaan lain | Lulus |
| KU-37 | Tim teknis tidak dapat mengubah progres perusahaan lain | Lulus |
| KU-38 | Daftar progres tim teknis hanya memuat data perusahaannya | Lulus |
| KU-39 | Aplikasi pembeli tetap membaca data unitnya | Lulus |
| KU-40 | Pembeli tetap dapat mengajukan keluhan dan menanggapi serah terima | Lulus |
| KU-41 | Dasbor tetap terbuka bagi pengawas, *owner*, direksi, dan staf | Lulus |
| KU-42 | Daftar perusahaan tetap dapat dibaca staf | Lulus |
| KU-43 | Permintaan tanpa sesi tetap ditolak 401 | Lulus |

#### 6.1.3.5 Unggah Berkas dan Aturan Ketergantungan

Kelompok terakhir menguji hak unggah menurut jenis unggahan dan aturan ketergantungan antar fitur. Hasilnya ditunjukkan pada Tabel 6.9.

**Tabel 6.9 Hasil pengujian unggah berkas dan aturan ketergantungan**

| Kode | Kasus uji | Hasil |
|---|---|---|
| KU-44 | Unggah berkas diperiksa menurut jenis unggahan. Bukti pembayaran, foto dan dokumen serah terima, foto unit, dan logo proyek diizinkan bagi CS dan ditolak bagi tim teknis. Foto progres diizinkan bagi tim teknis dan ditolak bagi CS. Foto keluhan diizinkan bagi keduanya (14 kasus) | Lulus |
| KU-45 | Mematikan hak lihat kepemilikan unit mematikan seluruh hak pembayaran | Lulus |
| KU-46 | Tanpa hak lihat kepemilikan unit, daftar unit tetap tampil dengan status terjual | Lulus |
| KU-47 | Data dasar navigasi (proyek, klaster, dan unit) selalu dapat dilihat staf | Lulus |
| KU-48 | Pemegang hak tambah kepemilikan unit dapat memilih pembeli tanpa hak lihat akun pembeli | Lulus |

Pada KU-44, berkas yang dikirim berekstensi gambar, tetapi isinya bukan gambar. Bila peran berhak, unggahan ditolak oleh pemeriksaan isi berkas dengan kode 400 sebelum dikirim ke penyimpanan. Bila peran tidak berhak, unggahan ditolak dengan kode 403. Dengan cara ini, pengujian tidak mengunggah berkas apa pun.

Selain pengujian otomatis, akibat aturan ketergantungan pada tampilan diperiksa melalui peramban. Pengawas mematikan hak lihat kepemilikan unit untuk CS, lalu sakelar pembayaran CS ikut mati dan tidak dapat dinyalakan sebelum hak lihat kepemilikan unit dinyalakan kembali. Sesudah disimpan, daftar unit pada Proyek A02 Blok A yang dibuka CS tetap memuat 21 unit dengan 16 unit berstatus terjual, sedangkan tab penugasan pada detail unit tidak tampil. Pemeriksaan ini tidak menemukan permintaan yang ditolak di luar bagian yang memang disembunyikan.

### 6.1.4 Temuan dan Perbaikan

Pengujian inkremen pertama menemukan dua cacat pada sistem. Keduanya diperbaiki sebelum pengujian akhir.

1. Daftar unit tampil kosong bila hak lihat pembayaran dimatikan. Daftar unit memuat data unit dan data kepemilikan dalam satu permintaan gabungan sehingga penolakan data kepemilikan menggagalkan seluruh muatan. Cacat ini menjadi dasar perincian matriks hak pada subbab 5.1.2.1. Perbaikannya berupa status terjual yang diambil dari data unit dan pemuatan setiap bagian layar secara terpisah, yang dicakup oleh KU-46.
2. Unggah berkas selalu ditolak. Rute unggah memiliki skema isian, padahal isian unggahan berkas tidak dibaca sebagai isian permintaan, sehingga setiap unggahan ditolak. Selain itu, hak unggah selalu memeriksa hak tulis progres sehingga CS tidak dapat mengunggah bukti pembayaran. Skema isian dihapus dan hak unggah diperiksa menurut jenis unggahan, yang dicakup oleh KU-44 dan kasus uji F6.

Sebelum pengujian akhir, penulis juga melakukan gladi demo dengan memerankan pengguna perusahaan. Gladi ini menemukan tiga kekurangan, yaitu tim teknis masih dapat mengubah deskripsi dan status keluhan retensi, halaman masuk menampilkan pesan umum bagi akun nonaktif, dan dialog perubahan peran tetap terbuka setelah perubahan ditolak. Ketiganya diperbaiki dan dicakup oleh KU-31 sampai KU-33 serta skenario demo. Gladi demo hanya menjadi persiapan evaluasi inkremen dan tidak dipakai sebagai data evaluasi.

Beberapa kasus uji sempat gagal karena kesalahan penulisan kasus uji, bukan karena cacat sistem. Contohnya, contoh isian tanggal tidak memakai format tanggal dan jam yang diminta skema, sehingga kelas sakelar mati menghasilkan kode 400, bukan 403. Kasus uji tersebut diperbaiki dan dijalankan ulang.

### 6.1.5 Kesimpulan Pengujian Inkremen 1

Pengujian inkremen pertama menghasilkan tiga temuan. Pertama, seluruh jalur independen pada enam fungsi pemeriksaan hak akses berjalan sesuai harapan, termasuk cabang penolakan yang jarang terpicu. Kedua, setiap kebutuhan fungsional KF-01 sampai KF-04 terpenuhi, dan setiap sakelar hak ditegakkan di peladen ketika menyala maupun mati. Ketiga, pembatasan per perusahaan dan fungsi lama, termasuk antarmuka yang dibaca aplikasi pembeli, tetap berjalan sehingga KNF-03 terpenuhi pada inkremen ini.

Pengujian ini membuktikan bahwa fungsi inkremen pertama berjalan benar terhadap rancangannya. Kesesuaian rancangan tersebut dengan kebutuhan perusahaan dinilai pada tahap evaluasi inkremen (subbab 5.1.5), sedangkan pengaruhnya terhadap keterlacakan tindakan dan penolakan aksi di luar hak dinilai pada analisis perbandingan (subbab 6.4).

## 6.2 Pengujian Inkremen 2

<!-- Susunan sama dengan 6.1. Tambahan: white box pembentukan catatan log dan pemulihan (Tabel 3.3);
black box per pasangan Tabel 4.9 (kelengkapan catatan log), BVA batas masa simpan 30 hari (29, 30, 31
hari), KNF-02 (operasi dan log gagal bersama), KNF-04, KNF-06; regresi seluruh kasus inkremen 1. -->

[MENUNGGU INKREMEN 2]

<!-- Kode sumber inkremen 2: kode fungsi pembentukan catatan log dan pemulihan dimuat di 5.2.3 (Algoritme 7 dan
seterusnya); bab ini cukup merujuknya, dan tabel simpul memakai kolom Baris. -->

## 6.3 Uji Penerimaan

<!-- Instrumen dari Tabel 3.4; hasil per peran (tim teknis, CS, pengawas) per perusahaan; tingkat
penerimaan = skenario lulus / skenario per peran; catatan staf; penanda skenario yang dijalankan pengawas
mewakili peran yang tidak hadir; wawancara singkat pengawas per faktor penyebab issue register. -->

[MENUNGGU UJI PENERIMAAN]

## 6.4 Analisis Perbandingan

<!-- Empat skenario kesalahan (subbab 3.8) pada salinan sistem lama (tag baseline-existing) dan baru.
Tabel per ukuran: K_T, P_A, C_A, P_H untuk sistem lama dan baru; pengamatan pendukung sampai tidaknya
kesalahan ke pembeli; perbandingan BPMN as-is dan to-be. P_A dan K_T sudah dapat dijalankan sesudah
inkremen 1, tetapi dilaporkan sekali sesudah inkremen 2 agar skenario utuh. -->

[MENUNGGU INKREMEN 2 DAN UJI PENERIMAAN]

## 6.5 Pembahasan Efektivitas

<!-- Perluasan matriks penelusuran 4.8: faktor penyebab -> kebutuhan -> kasus uji -> skenario uji penerimaan ->
ukuran perbandingan -> penilaian pengawas. Batasi klaim menurut jenis faktor (Daftar Perubahan Berikutnya
butir 7): F2, F3, F4 dengan bukti pengujian; F1 dan F5 dengan rekomendasi kebijakan. -->

[MENUNGGU 6.2–6.4]
