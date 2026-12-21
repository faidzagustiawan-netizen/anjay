# BAB 6 PENGUJIAN DAN ANALISIS PERBANDINGAN

<!--
Draf revisi mayor 21 Desember 2026: SDLC incremental, DSR dan FURPS dikeluarkan sesuai arahan terbaru; perincian perubahan pada cabang revisi.
Draf 1, 5 Desember 2026. Sumber: Pengujian/Hasil Pengujian Inkremen 1.md dan Log Vitest Inkremen 1.txt
(Vitest 1 Desember 2026, 509 kasus lulus). Rincian F1-F6 di subbab 6.1.2.1-6.1.2.6
(17 Desember 2026: dipindah dari Lampiran C atas permintaan penulis).
Draf 3, 19 Desember 2026: 6.3-6.5 ditulis dari Pengujian/Hasil Uji Penerimaan.md dan Pengujian/Hasil Analisis Perbandingan.md;
nomor baris F9/F10 dan pengujian akhir 19 Des (598 lulus, 21.07) diperbarui.
Pertanyaan terbuka ke dosen (bahan bimbingan inkremen 1 no. 5): gladi demo dilaporkan sebagai pengujian
internal atau cukup persiapan. Saat ini dilaporkan singkat di 6.1.4 sebagai temuan sebelum pengujian akhir.
Kode sumber fungsi yang diuji tidak diulang di bab ini: F1 = Algoritme 2 (subbab 5.1.3.3), F6 = Algoritme 4,
F2, F4, F5 = Algoritme 9-13 di subbab 6.1.2 (nomor sesudah Algoritme 5-10 Bab 5.2).
Inkremen 2: F7 = Algoritme 7, F10 = Algoritme 8 (Bab 5.2.3); F8, F9 = Algoritme 12-15 di 6.2.2.
Draf 2, 17 Desember 2026: 6.2 ditulis dari Pengujian/Hasil Pengujian Inkremen 2.md dan Log Vitest Akhir Inkremen 2.txt
(598 kasus lulus, 17 Des 21.53, sesudah migrasi 0007). Nomor baris F9/F10 mengikuti aktivitas.service.js terkini. Kolom Baris pada tabel simpul merujuk nomor baris algoritme tersebut.
Kode Vitest tidak ditampilkan.
-->

Bab ini menyajikan hasil evaluasi modul pengelolaan aktivitas pengguna untuk menjawab rumusan masalah ketiga. Evaluasi terdiri atas pengujian setiap inkremen, uji penerimaan, dan analisis perbandingan sesuai subbab 3.5.4, 3.6, dan 3.7. Pengujian setiap inkremen memastikan kebutuhan terpenuhi sebelum evaluasi oleh pengawas, sedangkan uji penerimaan dan analisis perbandingan dilakukan pada hasil pengembangan.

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

Seluruh 509 kasus uji lulus pada pengujian akhir tanggal 1 Desember 2026. Dengan demikian, inkremen pertama memenuhi syarat lulus pengujian pada subbab 3.5.4.

### 6.1.2 Pengujian *White Box*

Fungsi pemeriksaan hak akses pada Tabel 3.3 diwujudkan oleh enam fungsi pada implementasi. Keenam fungsi tersebut diuji dengan teknik jalur dasar pada subbab 2.2.11. Graf alir digambar dari kode, kompleksitas siklomatis dihitung dengan Persamaan 2.1 dan diperiksa dengan Persamaan 2.2, lalu satu kasus uji disusun untuk setiap jalur independen. Kondisi majemuk di dalam satu percabangan dipecah menjadi simpul predikat tersendiri, sedangkan operator yang hanya memilih nilai bawaan tidak dihitung sebagai predikat karena tidak mengubah alur. Hasil perhitungan ditunjukkan pada Tabel 6.2.

**Tabel 6.2 Kompleksitas siklomatis fungsi yang diuji**

| Kode | Fungsi | Keputusan yang diuji | N | E | P | V(G) | Kasus uji | Lulus |
|---|---|---|---|---|---|---|---|---|
| F1 | `authorizeFeature` | Peran ada, peran berhak tetap, dan peran operasional berhak atas fitur dan aksi | 8 | 10 | 3 | 4 | 4 | 4 |
| F2 | `hasPermission` | Fitur dan aksi dikenal, peran lama, dan peran operasional | 9 | 12 | 4 | 5 | 5 | 5 |
| F3 | `getTenantScope` | Data berada pada perusahaan staf, data milik pembeli, dan pengecualian perusahaan penguji | 32 | 48 | 17 | 18 | 18 | 18 |
| F4 | `normalizeFeature` | Aturan ketergantungan 1 sampai 3 dan data dasar navigasi | 6 | 7 | 2 | 3 | 3 | 3 |
| F5 | `applyParentRule` | Aturan ketergantungan 4 dan 5 | 10 | 13 | 4 | 5 | 5 | 5 |
| F6 | `uploadPermissionPairs` | Hak unggah menurut jenis unggahan | 15 | 21 | 7 | 8 | 8 | 8 |
|  | **Jumlah** |  |  |  |  |  | **43** | **43** |

Keterangan: F1 sampai F6 = kode fungsi yang diuji; N = jumlah simpul; E = jumlah sisi; P = jumlah simpul predikat; V(G) = kompleksitas siklomatis, yaitu jumlah jalur independen.

Nilai V(G) pada Tabel 6.2 dihitung dengan Persamaan 2.1 dan diperiksa dengan Persamaan 2.2. Kedua persamaan menghasilkan nilai yang sama pada setiap fungsi sehingga jumlah jalur independen sudah benar. Fungsi F3 berasal dari sistem lama, tetapi ikut diuji karena keputusan pembatasan per perusahaan di dalamnya menentukan data yang dapat diakses staf sesudah hak aksinya diperiksa. Contoh pengujian F1 diuraikan pada subbab 6.1.2.1, sedangkan rincian F2 sampai F6 disajikan pada Lampiran G. Semua fungsi diuji dengan empat langkah yang sama, yaitu memetakan kode ke graf alir, menghitung kompleksitas siklomatis, menentukan jalur independen, dan menyusun serta menjalankan kasus uji untuk setiap jalur.

#### 6.1.2.1 F1 `authorizeFeature`

Fungsi `authorizeFeature` dipasang pada setiap rute operasional dan menentukan apakah suatu permintaan diteruskan atau ditolak. Kode fungsi ini ditunjukkan pada Algoritme 2 di subbab 5.1.2.3. Graf alirnya memodelkan fungsi *preHandler* pada baris 202–208 yang dijalankan pada setiap permintaan.

Langkah pertama adalah memetakan setiap pernyataan dan keputusan pada kode ke simpul graf alir. Pemetaan tersebut ditunjukkan pada Tabel 6.3, sedangkan graf alir yang terbentuk ditunjukkan pada Gambar 6.1. Simpul predikat, yaitu simpul yang memuat keputusan, diarsir abu-abu pada graf alir.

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

Keterangan: kolom Baris merujuk nomor baris pada Algoritme 2; (predikat) menandai simpul keputusan.

**Gambar 6.1 Graf alir `authorizeFeature`**

![Graf alir authorizeFeature](Gambar/Graf/Gambar 6.1 Graf alir authorizeFeature.png){lebar=4.0cm}

Langkah kedua adalah menghitung kompleksitas siklomatis. Graf alir pada Gambar 6.1 terdiri atas 8 simpul, 10 sisi, dan 3 simpul predikat, yaitu simpul 1, 3, dan 5. Dengan Persamaan 2.1 dan Persamaan 2.2, kompleksitas siklomatisnya dihitung sebagai berikut.

$V(G) = E - N + 2 = 10 - 8 + 2 = 4$

$V(G) = P + 1 = 3 + 1 = 4$

Kedua persamaan menghasilkan nilai 4. Langkah ketiga adalah menentukan jalur independen. Sesuai nilai tersebut, graf alir `authorizeFeature` memiliki empat jalur independen berikut.

1. Jalur 1: 1-2-8
2. Jalur 2: 1-3-4-8
3. Jalur 3: 1-3-5-6-8
4. Jalur 4: 1-3-5-7-8

Langkah terakhir adalah menyusun satu kasus uji untuk setiap jalur. Kasus uji beserta hasilnya ditunjukkan pada Tabel 6.4.

**Tabel 6.4 Kasus uji jalur dasar `authorizeFeature`**

| Jalur | Masukan | Hasil yang diharapkan | Hasil yang didapatkan | Status |
|---|---|---|---|---|
| 1 | Permintaan tanpa pengguna | Ditolak 403 "Insufficient privileges" | Ditolak 403 "Insufficient privileges" | Lulus |
| 2 | Pengawas melihat progres | Diteruskan | Diteruskan | Lulus |
| 3 | Tim teknis menghapus progres | Diteruskan | Diteruskan | Lulus |
| 4 | CS menghapus progres | Ditolak 403 "Peran Anda tidak memiliki hak menghapus progres pembangunan." | Ditolak 403 "Peran Anda tidak memiliki hak menghapus progres pembangunan." | Lulus |

Keterangan: nomor jalur merujuk daftar jalur independen di atas; kasus uji jalur 1 sampai 4 dijalankan di Vitest dengan kode WB-F1-J1 sampai WB-F1-J4; 403 = kode status HTTP untuk permintaan yang ditolak karena tidak berhak.

Jalur 1 dan jalur 4 merupakan cabang penolakan yang jarang terpicu pada pemakaian biasa. Kedua jalur tersebut menunjukkan bahwa permintaan tanpa peran maupun permintaan di luar hak tidak diteruskan ke basis data.

Seluruh 43 kasus uji jalur dasar pada keenam fungsi F1 sampai F6 lulus. Kasus uji tersebut dijalankan dengan Vitest melalui terminal dan hasil eksekusinya ditunjukkan pada Gambar 6.2. Setiap baris pada Gambar 6.2 memuat kode kasus uji, jalur yang ditempuh, dan uraian singkat kasus, sedangkan tanda centang menunjukkan bahwa kasus tersebut lulus. Pada nama kasus uji, awalan "..." menyingkat bagian awal jalur yang sama dengan jalur sebelumnya; jalur lengkapnya tercantum pada daftar jalur independen setiap fungsi. Tangkapan layar diambil dari eksekusi ulang pada 18 Desember 2026 terhadap kode akhir inkremen kedua sehingga sekaligus menunjukkan bahwa kasus uji inkremen pertama tetap lulus sesudah inkremen kedua ditambahkan.

**Gambar 6.2 Hasil eksekusi pengujian *white box* inkremen 1**

![Hasil eksekusi pengujian white box inkremen 1](Gambar/Terminal/Eksekusi white box inkremen 1.png){lebar=10.5cm}

### 6.1.3 Pengujian *Black Box*

Pengujian *black box* inkremen pertama memakai teknik pada subbab 2.2.12 dan terdiri atas lima kelompok kasus uji, yaitu kasus uji per kebutuhan fungsional, *equivalence partitioning* atas sakelar hak peran operasional, kelas peran berhak tetap, pembatasan per perusahaan dan regresi fitur lama, serta unggah berkas dan aturan ketergantungan. Teknik *boundary value analysis* direncanakan untuk batas masa simpan data terhapus. Masukan tersebut baru ada pada inkremen kedua sehingga teknik ini belum dipakai pada inkremen pertama.

#### 6.1.3.1 Kasus Uji per Kebutuhan Fungsional

Setiap kebutuhan fungsional inkremen pertama diuji dengan sedikitnya dua kasus uji, yaitu aksi yang harus diizinkan dan aksi yang harus ditolak. Hasilnya ditunjukkan pada Tabel G.17.

#### 6.1.3.2 *Equivalence Partitioning* Sakelar Hak

Setiap sakelar hak tim teknis dan CS membentuk dua kelas ekuivalen. Kelas pertama adalah sakelar menyala, sehingga permintaan tidak boleh ditolak dengan kode 403. Kelas kedua adalah sakelar mati, sehingga permintaan harus ditolak dengan kode 403. Setiap kasus dimulai dari pengaturan awal, lalu pengawas menyalakan atau mematikan satu sakelar melalui antarmuka pengaturan hak akses, dan peran yang bersangkutan memanggil titik akhir yang mewakili fitur dan aksi tersebut. Pada fitur foto sesudah perbaikan, hak ubah keluhan retensi dimatikan lebih dahulu karena hak tersebut mencakup seluruh isian keluhan. Aksi tambah, ubah, dan hapus memakai pengenal data acak sehingga permintaan yang diizinkan berakhir dengan kode 400 atau 404 tanpa mengubah data.

Setiap peran operasional memiliki 45 sakelar. Dengan dua peran dan dua kelas untuk setiap sakelar, terdapat 180 kasus uji. Hasil tim teknis dan CS sama pada setiap sakelar sehingga keduanya disajikan dalam satu tabel. Hasilnya ditunjukkan pada Tabel 6.5, dengan satu kolom untuk setiap aksi.

**Tabel 6.5 Hasil *equivalence partitioning* sakelar hak (KU-34)**

| Kelompok | Fitur | L | T | U | H |
|---|---|---|---|---|---|
| Pembangunan | Progres pembangunan | ✓ | ✓ | ✓ | ✓ |
| Pembangunan | Foto dokumentasi progres | ✓ | ✓ | ✓ | ✓ |
| Pembangunan | Jadwal pembangunan | ✓ | ✓ | ✓ | ✓ |
| Penjualan | Kepemilikan unit | ✓ | ✓ | ✓ | ✓ |
| Penjualan | Pembayaran | ✓ | ✓ | ✓ | ✓ |
| Data proyek | Data proyek | – | – | ✓ | – |
| Data proyek | Klaster | – | ✓ | ✓ | ✓ |
| Data proyek | Unit | – | ✓ | ✓ | ✓ |
| Purnajual | Serah terima | ✓ | ✓ | ✓ | ✓ |
| Purnajual | Retensi | ✓ | ✓ | ✓ | ✓ |
| Purnajual | Keluhan retensi | ✓ | ✓ | ✓ | ✓ |
| Purnajual | Foto sesudah perbaikan | – | ✓ | – | ✓ |
| Akun | Akun pembeli | ✓ | ✓ | ✓ | ✓ |

Keterangan: L = lihat, T = tambah, U = ubah, H = hapus; ✓ = sakelar diuji pada tim teknis dan CS dalam dua kelas, yaitu kelas menyala diizinkan dan kelas mati ditolak dengan kode 403, dan keempat kasusnya lulus; – = aksi tidak dapat diatur pada fitur tersebut; KU-34 = kode kasus uji *equivalence partitioning* sakelar hak.

Seluruh 180 kasus lulus. Hasil ini menunjukkan bahwa setiap sakelar pada menu Hak Akses ditegakkan di peladen, baik ketika hak diberikan maupun ketika hak dicabut. Untuk foto sesudah perbaikan, hasil tersebut hanya berlaku bagi peran tanpa hak ubah keluhan retensi. Pada pengaturan awal, CS memiliki hak ubah keluhan retensi sehingga tetap dapat mengubah foto tersebut, sebagaimana ditunjukkan oleh KU-33.

#### 6.1.3.3 Kelas Peran Berhak Tetap

Pengawas, *owner*, direksi, pembeli, dan peran lama `admin` tidak diatur melalui menu Hak Akses. Hak setiap peran ini diuji terhadap 45 pasangan fitur dan aksi yang sama dengan KU-34 sehingga terdapat 225 kelas. Nilai yang diharapkan diturunkan dari rancangan pada subbab 5.1.1.1, bukan dari kode. Hasilnya ditunjukkan pada Tabel 6.6.

**Tabel 6.6 Hasil pengujian kelas peran berhak tetap (KU-35)**

| Hasil | Pengawas | *Owner* dan direksi | Pembeli | Admin (lama) |
|---|---|---|---|---|
| Progres, foto progres, jadwal, kepemilikan, pembayaran, serah terima, dan retensi | | | | |
| ✓ Diizinkan | L | L | L | L, T, U, H |
| ✗ Ditolak | T, U, H | T, U, H | T, U, H | – |
| Data proyek, klaster, dan unit | | | | |
| ✓ Diizinkan | – | – | – | T, U, H |
| ✗ Ditolak | T, U, H | T, U, H | T, U, H | – |
| Keluhan retensi | | | | |
| ✓ Diizinkan | L | L | L, T, U | L, T, U, H |
| ✗ Ditolak | T, U, H | T, U, H | H | – |
| Foto sesudah perbaikan | | | | |
| ✓ Diizinkan | – | – | T, H | T, H |
| ✗ Ditolak | T, H | T, H | – | – |
| Akun pembeli | | | | |
| ✓ Diizinkan | L, T, U, H | – | – | L, T, U, H |
| ✗ Ditolak | – | L, T, U, H | L, T, U, H | – |

Keterangan: L = lihat, T = tambah, U = ubah, H = hapus; ✓ = aksi diizinkan sesuai harapan; ✗ = aksi ditolak dengan kode 403 sesuai harapan; – = tidak ada aksi pada baris tersebut; KU-35 = kode kasus uji kelas peran berhak tetap. Seluruh 225 kelas lulus.

Pembeli dapat menambah dan mengubah keluhan karena pembeli mengajukan keluhan atas unitnya sendiri melalui aplikasi pembeli. Pada sistem lama, atribut foto sesudah perbaikan berada pada titik akhir pengubahan keluhan yang sama, dan hak peran pembeli atas titik akhir tersebut dipertahankan tanpa perubahan sesuai batasan pada subbab 1.5 serta KNF-03.

#### 6.1.3.4 Pembatasan per Perusahaan dan Regresi

Pembatasan per perusahaan berasal dari sistem lama dan harus tetap berlaku sesudah pemeriksaan hak aksi ditambahkan. Fungsi lama, termasuk antarmuka yang dibaca aplikasi pembeli, juga diuji ulang untuk memenuhi KNF-03. Hasilnya ditunjukkan pada Tabel 6.7.

**Tabel 6.7 Hasil pengujian pembatasan per perusahaan dan regresi**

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

Keterangan: KU-36 sampai KU-43 = kode kasus uji *black box*.

#### 6.1.3.5 Unggah Berkas dan Aturan Ketergantungan

Kelompok terakhir menguji hak unggah menurut jenis unggahan dan aturan ketergantungan antarfitur. Hasilnya ditunjukkan pada Tabel 6.8.

**Tabel 6.8 Hasil pengujian unggah berkas dan aturan ketergantungan**

| Kode | Kasus uji | Hasil |
|---|---|---|
| KU-44 | Unggah berkas diperiksa menurut jenis unggahan. Bukti pembayaran, foto dan dokumen serah terima, foto unit, dan logo proyek diizinkan bagi CS dan ditolak bagi tim teknis. Foto progres diizinkan bagi tim teknis dan ditolak bagi CS. Foto keluhan diizinkan bagi keduanya (14 kasus) | Lulus |
| KU-45 | Mematikan hak lihat kepemilikan unit mematikan seluruh hak pembayaran | Lulus |
| KU-46 | Tanpa hak lihat kepemilikan unit, daftar unit tetap tampil dengan status terjual | Lulus |
| KU-47 | Data dasar navigasi (proyek, klaster, dan unit) selalu dapat dilihat staf | Lulus |
| KU-48 | Pemegang hak tambah kepemilikan unit dapat memilih pembeli tanpa hak lihat akun pembeli | Lulus |

Keterangan: KU-44 sampai KU-48 = kode kasus uji *black box*.

Pada KU-44, berkas yang dikirim berekstensi gambar, tetapi isinya bukan gambar. Bila peran berhak, unggahan ditolak oleh pemeriksaan isi berkas dengan kode 400 sebelum dikirim ke penyimpanan. Bila peran tidak berhak, unggahan ditolak dengan kode 403. Dengan cara ini, pengujian tidak mengunggah berkas apa pun.

Selain pengujian otomatis, akibat aturan ketergantungan pada tampilan diperiksa melalui peramban. Pengawas mematikan hak lihat kepemilikan unit untuk CS, lalu sakelar pembayaran CS ikut mati dan tidak dapat dinyalakan sebelum hak lihat kepemilikan unit dinyalakan kembali. Sesudah disimpan, daftar unit pada Proyek A02 Blok A yang dibuka CS tetap memuat 21 unit dengan 16 unit berstatus terjual, sedangkan tab penugasan (kepemilikan unit) pada detail unit tidak tampil. Pemeriksaan ini tidak menemukan permintaan yang ditolak di luar bagian yang memang disembunyikan.

Kasus uji *black box* inkremen pertama dijalankan dengan Vitest melalui terminal dari dua berkas uji, yaitu berkas kasus uji per kebutuhan fungsional (33 kasus) dan berkas kasus uji sakelar hak, peran berhak tetap, pembatasan per perusahaan, regresi, serta unggah berkas (433 kasus). Jumlah 433 tersebut mencakup dua kasus yang memeriksa kelengkapan daftar, yaitu 180 kasus sakelar dan 225 kelas peran berhak tetap. Hasil eksekusinya ditunjukkan pada Gambar 6.3. Opsi `--silent` dan saringan baris dipakai agar terminal hanya menampilkan ringkasan setiap berkas dan jumlah kasus uji karena peladen mencetak *log* untuk setiap permintaan sehingga rincian kasus tertutup oleh *log* tersebut. Seluruh 466 kasus uji lulus.

**Gambar 6.3 Hasil eksekusi pengujian *black box* inkremen 1**

![Hasil eksekusi pengujian black box inkremen 1](Gambar/Terminal/Eksekusi black box inkremen 1.png){lebar=13cm}

### 6.1.4 Temuan dan Perbaikan

Pengujian inkremen pertama menemukan dua cacat pada sistem. Keduanya diperbaiki sebelum pengujian akhir.

1. Daftar unit tampil kosong bila hak lihat pembayaran dimatikan. Daftar unit memuat data unit dan data kepemilikan dalam satu permintaan gabungan sehingga penolakan data kepemilikan menggagalkan seluruh muatan. Cacat ini menjadi dasar perincian matriks hak pada subbab 5.1.1.1. Perbaikannya berupa status terjual yang diambil dari data unit dan pemuatan setiap bagian layar secara terpisah, yang dicakup oleh KU-46.
2. Unggah berkas selalu ditolak. Rute unggah memiliki skema isian, padahal isian unggahan berkas tidak dibaca sebagai isian permintaan, sehingga setiap unggahan ditolak. Selain itu, hak unggah selalu memeriksa hak tulis progres sehingga CS tidak dapat mengunggah bukti pembayaran. Skema isian dihapus dan hak unggah diperiksa menurut jenis unggahan, yang dicakup oleh KU-44 dan kasus uji F6.

Sebelum pengujian akhir, peneliti juga melakukan gladi demo dengan memerankan pengguna perusahaan. Gladi ini menemukan tiga kekurangan, yaitu tim teknis masih dapat mengubah deskripsi dan status keluhan retensi, halaman masuk menampilkan pesan umum bagi akun nonaktif, dan dialog perubahan peran tetap terbuka setelah perubahan ditolak. Ketiganya diperbaiki dan dicakup oleh KU-31 sampai KU-33 serta skenario demo. Gladi demo hanya menjadi persiapan evaluasi inkremen dan tidak dipakai sebagai data evaluasi.

Beberapa kasus uji sempat gagal karena kesalahan penulisan kasus uji, bukan karena cacat sistem. Misalnya, isian tanggal tidak memakai format tanggal dan jam yang diminta skema, sehingga kelas sakelar mati menghasilkan kode 400, bukan 403. Kasus uji tersebut diperbaiki dan dijalankan ulang.

### 6.1.5 Kesimpulan Pengujian Inkremen 1

Pengujian inkremen pertama menghasilkan tiga temuan. Pertama, seluruh jalur independen pada enam fungsi pemeriksaan hak akses berjalan sesuai harapan, termasuk cabang penolakan yang jarang terpicu. Kedua, setiap kebutuhan fungsional KF-01 sampai KF-04 memiliki kasus uji yang lulus. Penegakan sakelar hak terbukti pada kombinasi yang diuji, dengan keterbatasan hak foto sesudah perbaikan sebagaimana dijelaskan pada subbab 6.1.3.2. Ketiga, pembatasan per perusahaan dan fungsi lama, termasuk antarmuka yang dibaca aplikasi pembeli, tetap berjalan sehingga KNF-03 terpenuhi pada inkremen ini.

Pengujian ini membuktikan bahwa fungsi inkremen pertama berjalan benar terhadap rancangannya. Kesesuaian rancangan tersebut dengan kebutuhan perusahaan dinilai pada tahap evaluasi inkremen (subbab 5.1.4), sedangkan pengaruhnya terhadap keterlacakan tindakan dan penolakan aksi di luar hak dinilai pada analisis perbandingan (subbab 6.4).

## 6.2 Pengujian Inkremen 2

### 6.2.1 Lingkungan dan Ringkasan Hasil

Pengujian inkremen kedua dijalankan pada lingkungan uji yang sama dengan inkremen pertama, dengan basis data yang sudah menjalankan migrasi inkremen kedua. Pengujian *white box* F7, F9, dan F10 dijalankan langsung pada basis data karena keputusan F7 berada di dalam *trigger* basis data. Setiap kasus berjalan di dalam transaksi yang dibatalkan di akhir kasus sehingga data dan catatan *log* aktivitas tidak berubah. F8 diuji tanpa basis data. Pengujian *black box* memanggil antarmuka pemrograman aplikasi dengan token pengawas, tim teknis, dan CS. Data yang dihapus oleh kasus uji dipulihkan kembali sesudahnya. Seluruh kasus uji inkremen pertama dijalankan ulang sebagai regresi. Ringkasan hasil pengujian ditunjukkan pada Tabel 6.9.

Seluruh 598 kasus uji lulus pada pengujian tanggal 17 Desember 2026. Seluruh kasus uji dijalankan ulang pada 19 Desember 2026 setelah penyempurnaan tampilan dan tetap lulus. Hasil tersebut merupakan pengujian otomatis, bukan pengganti hasil uji penerimaan pada subbab 6.3. Pada tanggal yang sama, lima kasus uji tampilan panel admin, yaitu saringan, rincian *log* aktivitas, dan pesan galat, juga lulus. Kelima kasus tersebut tidak dihitung pada Tabel 6.9 karena hanya memeriksa penyajian data. Dengan demikian, inkremen kedua memenuhi syarat lulus pengujian pada subbab 3.5.4.

**Tabel 6.9 Ringkasan hasil pengujian inkremen 2**

| Pengujian | Cakupan | Kasus uji | Lulus | Gagal |
|---|---|---|---|---|
| *White box* | Jalur dasar empat fungsi pembentukan catatan *log* aktivitas dan pemulihan data terhapus | 22 | 22 | 0 |
| *Black box* | Kasus uji per kebutuhan fungsional, batas masa simpan, dan KNF-02 | 26 | 26 | 0 |
| *Black box* | Cakupan *log* aktivitas per pasangan entitas dan operasi | 41 | 41 | 0 |
| *White box* | Regresi jalur dasar inkremen 1 | 43 | 43 | 0 |
| *Black box* | Regresi kasus uji fungsional inkremen 1 | 466 | 466 | 0 |
| **Jumlah** | | **598** | **598** | **0** |

Keterangan: KNF-02 = kebutuhan nonfungsional kedua pada Tabel 4.23.

### 6.2.2 Pengujian *White Box*

Dua fungsi inkremen kedua pada Tabel 3.3 diwujudkan oleh empat fungsi pada implementasi. Pembentukan catatan *log* aktivitas diwujudkan oleh *trigger* `pr_catat_aktivitas` (F7). Pemulihan data terhapus diwujudkan oleh `authorize` untuk hak memulihkan (F8), `ambilKelompok` untuk keberadaan data terhapus (F9), dan `pulihkan` untuk masa simpan dan pemasukan ulang data (F10). Keempat fungsi diuji dengan teknik dan aturan penyusunan graf alir yang sama dengan subbab 6.1.2. Hasil perhitungan kompleksitas siklomatis ditunjukkan pada Tabel 6.10.

**Tabel 6.10 Kompleksitas siklomatis fungsi inkremen 2 yang diuji**

| Kode | Fungsi | Keputusan yang diuji | N | E | P | V(G) | Kasus uji | Lulus |
|---|---|---|---|---|---|---|---|---|
| F7 | `pr_catat_aktivitas` | Jenis operasi, identitas baris menurut entitas, ada tidaknya nilai yang berubah, penanda kata sandi, dan penyalinan ke arsip | 19 | 26 | 8 | 9 | 9 | 9 |
| F8 | `authorize` | Pengguna ada dan berperan pengawas | 4 | 5 | 2 | 3 | 3 | 3 |
| F9 | `ambilKelompok` | Kode kelompok sah dan data terhapus ditemukan | 7 | 8 | 2 | 3 | 3 | 3 |
| F10 | `pulihkan` | Masa simpan, keberhasilan pemasukan ulang, jenis galat, dan hitung ulang progres unit | 16 | 21 | 6 | 7 | 7 | 7 |
|  | **Jumlah** |  |  |  |  |  | **22** | **22** |

Keterangan: F7 sampai F10 = kode fungsi yang diuji; N = jumlah simpul; E = jumlah sisi; P = jumlah simpul predikat; V(G) = kompleksitas siklomatis, yaitu jumlah jalur independen.

Seperti pada Tabel 6.2, kedua persamaan menghasilkan nilai V(G) yang sama pada setiap fungsi. Fungsi F8 berasal dari sistem lama, tetapi ikut diuji karena fungsi inilah yang memastikan bahwa hanya pengawas yang dapat memulihkan data. Contoh pengujian F7 diuraikan pada subbab 6.2.2.1 dengan empat langkah yang sama seperti subbab 6.1.2. Rincian F8 sampai F10 disajikan pada Lampiran G.

#### 6.2.2.1 F7 `pr_catat_aktivitas`

*Trigger* `pr_catat_aktivitas` dipasang pada 14 tabel dan dijalankan basis data pada setiap penyisipan, perubahan, dan penghapusan baris. Kode fungsi ini ditunjukkan pada Algoritme 7 di subbab 5.2.2.2.

Langkah pertama adalah memetakan setiap pernyataan dan keputusan pada kode ke simpul graf alir. Pemetaan tersebut ditunjukkan pada Tabel 6.11, sedangkan graf alir yang terbentuk ditunjukkan pada Gambar 6.4. Simpul predikat, yaitu simpul yang memuat keputusan, diarsir abu-abu pada graf alir.

**Tabel 6.11 Simpul graf alir `pr_catat_aktivitas`**

| Simpul | Baris | Pernyataan |
|---|---|---|
| 1 | 144 | Tabel hak peran? (predikat) |
| 2 | 145 | Identitas baris berupa peran dan fitur |
| 3 | 146 | Tabel pengaturan? (predikat) |
| 4 | 147 | Identitas baris berupa kunci pengaturan |
| 5 | 149 | Identitas baris berupa `id` |
| 6 | 151–154 | Mencari unit dan perusahaan; operasi penyisipan? (predikat) |
| 7 | 155–156 | Nilai baru tanpa kolom rahasia; transaksi pemulihan? (predikat) |
| 8 | 157 | Operasi pulihkan |
| 9 | 159 | Operasi buat |
| 10 | 161 | Operasi perubahan? (predikat) |
| 11 | 162–166 | Mengambil nilai lama dan baru; hanya kolom turunan yang berubah? (predikat) |
| 12 | 167 | Keluar tanpa membuat catatan |
| 13 | 170 | Kata sandi berubah? (predikat) |
| 14 | 171–172 | Kata sandi ditandai "(diubah)" tanpa nilainya |
| 15 | 175–180 | Menyimpan hanya kolom yang berubah; operasi ubah |
| 16 | 182–186 | Nilai lama tanpa kolom rahasia; operasi hapus; tabel termasuk data yang dapat dipulihkan? (predikat) |
| 17 | 187–188 | Menyalin baris utuh ke `deleted_records` |
| 18 | 192–198 | Menyisipkan catatan ke `activity_logs` |
| 19 | 199 | Akhir |

Keterangan: kolom Baris merujuk nomor baris pada Algoritme 7; (predikat) menandai simpul keputusan.

**Gambar 6.4 Graf alir `pr_catat_aktivitas`**

![Graf alir pr_catat_aktivitas](Gambar/Graf/Gambar 6.7 Graf alir pr_catat_aktivitas.png){lebar=6.2cm}

Langkah kedua adalah menghitung kompleksitas siklomatis. Graf alir pada Gambar 6.4 terdiri atas 19 simpul, 26 sisi, dan 8 simpul predikat, yaitu simpul 1, 3, 6, 7, 10, 11, 13, dan 16. Dengan Persamaan 2.1 dan Persamaan 2.2, kompleksitas siklomatisnya dihitung sebagai berikut.

$V(G) = E - N + 2 = 26 - 19 + 2 = 9$

$V(G) = P + 1 = 8 + 1 = 9$

Kedua persamaan menghasilkan nilai 9. Langkah ketiga adalah menentukan jalur independen. Sesuai nilai tersebut, graf alir `pr_catat_aktivitas` memiliki sembilan jalur independen berikut.

1. Jalur 1: 1-3-5-6-10-11-13-15-18-19
2. Jalur 2: 1-2-6-10-11-13-15-18-19
3. Jalur 3: 1-3-4-6-10-11-13-15-18-19
4. Jalur 4: 1-3-5-6-7-8-18-19
5. Jalur 5: 1-3-5-6-7-9-18-19
6. Jalur 6: 1-3-5-6-10-11-12-19
7. Jalur 7: 1-3-5-6-10-11-13-14-15-18-19
8. Jalur 8: 1-3-5-6-10-16-18-19
9. Jalur 9: 1-3-5-6-10-16-17-18-19

Langkah terakhir adalah menyusun satu kasus uji untuk setiap jalur. Kasus uji beserta hasilnya ditunjukkan pada Tabel 6.12.

**Tabel 6.12 Kasus uji jalur dasar `pr_catat_aktivitas`**

| Jalur | Masukan | Hasil yang diharapkan | Hasil yang didapatkan | Status |
|---|---|---|---|---|
| 1 | Tim teknis mengubah catatan progres | Operasi ubah; nilai lama dan baru hanya berisi kolom catatan; pelaku tim teknis | Operasi ubah; nilai lama dan baru hanya berisi kolom catatan; pelaku tim teknis | Lulus |
| 2 | Hak hapus jadwal CS diubah | Identitas baris `cs:jadwal`; hanya kolom hapus yang dicatat | Identitas baris `cs:jadwal`; hanya kolom hapus yang dicatat | Lulus |
| 3 | Masa simpan diubah menjadi 45 hari | Identitas baris `masa_simpan_hari`; nilai baru 45 | Identitas baris `masa_simpan_hari`; nilai baru 45 | Lulus |
| 4 | Progres yang dihapus disisipkan kembali saat pemulihan | Operasi pulihkan; nilai lama kosong | Operasi pulihkan; nilai lama kosong | Lulus |
| 5 | Progres baru disisipkan | Operasi buat | Operasi buat | Lulus |
| 6 | Hanya waktu pembaruan progres yang berubah | Tidak ada catatan baru | Tidak ada catatan baru | Lulus |
| 7 | Kata sandi akun diubah | Nilai baru "(diubah)" dan nilai lama kosong; isi kata sandi tidak tersimpan | Nilai baru "(diubah)" dan nilai lama kosong; isi kata sandi tidak tersimpan | Lulus |
| 8 | Akun dihapus | Operasi hapus tanpa kata sandi; tidak masuk arsip | Operasi hapus tanpa kata sandi; tidak masuk arsip | Lulus |
| 9 | Progres dihapus | Operasi hapus; baris utuh masuk arsip beserta unit dan pelaku | Operasi hapus; baris utuh masuk arsip beserta unit dan pelaku | Lulus |

Keterangan: nomor jalur merujuk daftar jalur independen di atas; kasus uji jalur 1 sampai 9 dijalankan di Vitest dengan kode WB-F7-J1 sampai WB-F7-J9.

Jalur 6 dan jalur 7 menunjukkan dua keputusan yang menentukan isi *log* aktivitas. Perubahan yang bukan tindakan pengguna tidak dicatat, sedangkan kata sandi tidak pernah tersimpan di *log* aktivitas (KNF-06). Jalur 9 menunjukkan bahwa penghapusan data yang dapat dipulihkan selalu disertai salinan arsip.

Keempat fungsi diuji dengan Vitest melalui terminal dan hasil eksekusinya ditunjukkan pada Gambar 6.5. Seluruh 22 kasus uji jalur dasar lulus.

**Gambar 6.5 Hasil eksekusi pengujian *white box* inkremen 2**

![Hasil eksekusi pengujian white box inkremen 2](Gambar/Terminal/Eksekusi white box inkremen 2.png){lebar=12.5cm}

### 6.2.3 Pengujian *Black Box*

Pengujian *black box* inkremen kedua terdiri atas tiga kelompok, yaitu kasus uji per kebutuhan fungsional, kasus uji cakupan *log* aktivitas per pasangan entitas dan operasi, serta regresi seluruh kasus uji inkremen pertama.

#### 6.2.3.1 Kasus Uji per Kebutuhan Fungsional

Setiap kebutuhan fungsional KF-05 sampai KF-10 diuji dengan sedikitnya satu kasus uji. Teknik *boundary value analysis* diterapkan pada masukan masa simpan data terhapus yang dibatasi 1 sampai 365 hari, sedangkan KNF-02 diuji dengan menggagalkan proses di tengah permintaan. Hasilnya ditunjukkan pada Tabel G.18.

Pada KU-63, nilai 0 dan 366 hari, bukan angka, serta pecahan ditolak dengan kode 400, sedangkan nilai 1, 2, 364, dan 365 hari diterima. Pada KU-64, kasus pertama memeriksa bahwa catatan *log* aktivitas dan perubahan datanya memiliki nomor transaksi yang sama. Kasus kedua menggagalkan proses sesudah data diubah dan memeriksa bahwa perubahan data maupun catatannya tidak tersimpan.

Kelompok ini memiliki dua keterbatasan. Pertama, berakhirnya masa simpan hanya diuji dengan data yang dihapus 31 hari sebelumnya. Nilai 29 dan 30 hari belum diuji sehingga *boundary value analysis* baru diterapkan penuh pada isian masa simpan, belum pada batas berakhirnya masa simpan seperti rencana pada subbab 3.5.4. Kedua, KU-60 menjalankan tugas terjadwal yang juga menghapus catatan *log* aktivitas yang berumur lebih dari 30 hari, tetapi hanya memeriksa pemusnahan datanya. Penghapusan otomatis catatan *log* aktivitas pada KF-06 dengan demikian sudah diimplementasikan, tetapi belum dibuktikan oleh kasus uji.

#### 6.2.3.2 Cakupan *Log* Aktivitas per Pasangan Entitas dan Operasi

KF-05 diuji dengan satu kasus uji untuk setiap pasangan entitas dan operasi pada Tabel 4.14. Setiap kasus menjalankan operasi melalui antarmuka pemrograman aplikasi dengan peran yang berhak menurut matriks hak akses inkremen pertama. Sesudah operasi berjalan, catatan *log* aktivitasnya diperiksa menurut definisi catatan lengkap pada subbab 3.7. Catatan harus memuat pelaku dan perannya, waktu, dan identitas data. Selain itu, catatan pembuatan harus memuat nilai baru, catatan perubahan harus memuat nilai lama dan nilai baru, dan catatan penghapusan harus memuat nilai lama. Untuk penghapusan, data juga harus tersimpan sebagai data terhapus.

Sistem lama menolak penghapusan selama data turunannya masih ada, misalnya serah terima sebelum retensinya dihapus. Karena itu, data uji dihapus dari anak ke induk, lalu dipulihkan dari induk ke anak. Data uji dibuat baru pada perusahaan akun uji dan dimusnahkan sesudah pengujian. Hasilnya ditunjukkan pada Tabel 6.13.

**Tabel 6.13 Hasil pengujian cakupan *log* aktivitas**

| Entitas | Buat | Ubah | Hapus | Pulihkan | Pelaku |
|---|---|---|---|---|---|
| Proyek | KU-65 ✓ | KU-75 ✓ | KU-93 ✓ | KU-94 ✓ | Pengawas; ubah oleh CS |
| Klaster | KU-66 ✓ | KU-76 ✓ | KU-92 ✓ | KU-95 ✓ | CS |
| Unit | KU-67 ✓ | KU-77 ✓ | KU-91 ✓ | KU-96 ✓ | CS |
| Kepemilikan unit | KU-68 ✓ | KU-78 ✓ | KU-90 ✓ | KU-97 ✓ | CS |
| Pembayaran | KU-69 ✓ | KU-79 ✓ | KU-88 ✓ | KU-99 ✓ | CS |
| Jadwal pembangunan | KU-70 ✓ | KU-80 ✓ | KU-89 ✓ | KU-98 ✓ | CS |
| Progres | KU-71 ✓ | KU-81 ✓ | KU-87 ✓ | KU-100 ✓ | Tim teknis |
| Foto dokumentasi | KU-72 ✓ | – | KU-85 ✓ | KU-102 ✓ | Tim teknis |
| Serah terima dan retensi | KU-73 ✓ | KU-82 ✓ | KU-86 ✓ | KU-101 ✓ | CS |
| Akun staf | KU-74 ✓ | KU-83 ✓ | KU-103 ✓¹ | – | Pengawas |
| Hak peran atas fitur | – | KU-84 ✓ | – | – | Pengawas |

Keterangan: ✓ lulus; – tidak berlaku (Tabel 4.14); KU = kode kasus uji *black box*. ¹ Berupa penonaktifan akun, tercatat sebagai perubahan status dari aktif menjadi nonaktif.

Seluruh 39 pasangan menghasilkan catatan *log* aktivitas yang lengkap. Dengan Persamaan 3.3, cakupan *log* aktivitas sistem sesudah pengembangan pada lingkungan uji sama dengan 39/39 × 100% = 100%. Kelompok ini juga memuat dua kasus lain. Kasus pertama memeriksa bahwa ke-39 pasangan seluruhnya telah dijalankan, dan kasus kedua (KU-104) memeriksa bahwa perubahan status jadwal oleh CS tercatat.

#### 6.2.3.3 Regresi Inkremen 1

Seluruh 509 kasus uji inkremen pertama pada subbab 6.1 dijalankan ulang sesudah migrasi inkremen kedua dan tetap lulus. Hasil ini menunjukkan bahwa pembungkus transaksi dan *trigger* pencatat tidak mengubah pemeriksaan hak akses, pembatasan per perusahaan, maupun fungsi lama yang dibaca aplikasi pembeli (KNF-03, KNF-04).

Gambar 6.6 menunjukkan eksekusi seluruh berkas uji melalui terminal sesudah inkremen kedua selesai. Eksekusi tersebut mencakup kasus uji *black box* inkremen kedua pada berkas kasus uji per kebutuhan (26 kasus) dan berkas cakupan *log* aktivitas (41 kasus), kasus uji *white box* kedua inkremen, serta seluruh kasus uji inkremen pertama sebagai regresi. Seperti pada Gambar 6.3, opsi `--silent` dan saringan baris dipakai agar hanya ringkasan setiap berkas yang tampil. Keenam berkas uji dengan 598 kasus uji lulus seluruhnya.

**Gambar 6.6 Hasil eksekusi seluruh kasus uji sesudah inkremen 2**

![Hasil eksekusi seluruh kasus uji sesudah inkremen 2](Gambar/Terminal/Eksekusi seluruh kasus uji inkremen 2.png){lebar=13cm}

### 6.2.4 Temuan dan Perbaikan

Pengujian inkremen kedua menemukan tiga cacat dan satu kebutuhan perbaikan struktur kode, yaitu butir 2, pada hasil inkremen ini. Keempatnya diselesaikan sebelum pengujian akhir.

1. Permintaan pengubah data tertahan. Sebagian pengendali rute sistem lama mengakhiri penanganannya dengan mengembalikan objek balasan yang bersifat *thenable*. Akibatnya, penanganan baru dianggap selesai sesudah respons terkirim, padahal pengiriman respons menunggu transaksi disimpan. Pembungkus transaksi diubah agar transaksi disimpan ketika penanganan selesai atau ketika respons mulai dikirim, tergantung mana yang terjadi lebih dahulu (Algoritme 6).
2. Bentuk pertama `pr_catat_aktivitas` memeriksa jenis operasi di empat tempat terpisah dan memiliki 17 simpul predikat. Karena pemeriksaan tersebut saling bergantung, sebagian jalur dasar tidak dapat ditempuh, misalnya jalur yang menyalin baris ke arsip pada operasi ubah. Fungsi tersebut disusun ulang sehingga setiap jenis operasi ditangani pada cabangnya sendiri. Seluruh 534 kasus uji yang sudah ada sebelum penyusunan ulang tetap lulus sehingga perilaku pencatatannya tidak berubah.
3. Perubahan status jadwal secara manual tidak tercatat. Kolom status jadwal semula dianggap kolom turunan karena dihitung ulang dari progres, padahal staf juga dapat mengubahnya secara langsung. Migrasi `0007_log_status_jadwal.sql` memasang ulang *trigger* jadwal sehingga kolom tersebut dicatat. Fungsi F7 tidak berubah sehingga hasil pengujian *white box* tetap berlaku, dan perbaikan ini diuji dengan KU-104.
4. Ringkasan baris perubahan pada menu Log Aktivitas tidak bermakna. Ringkasan dibentuk dari nilai baru, padahal nilai baru pada catatan perubahan hanya memuat kolom yang berubah sehingga ringkasan progres tampil tanpa tahap dan dengan persentase 0%. Cacat ini ditemukan saat tangkapan layar menu tersebut disiapkan. Ringkasan catatan perubahan diganti dengan daftar kolom yang diubah.

Pengujian juga menemukan dua cacat yang berasal dari sistem lama dan tidak berkaitan dengan inkremen ini. Pertama, pembuatan kepemilikan unit tanpa tanggal pembelian berakhir dengan galat peladen 500, bukan pesan validasi, karena skema antarmuka pemrograman membolehkan isian tersebut kosong, sedangkan kolom basis datanya wajib diisi. Kedua, pengubahan progres yang hanya mengirim sebagian isian mengembalikan tahap dan persentase progres ke nilai bawaan karena isian yang tidak dikirim diganti nilai bawaan sebelum disimpan. Cacat kedua terlihat dari catatan *log* aktivitas, yang menunjukkan tahap dan persentase ikut berubah padahal hanya catatan progres yang diubah. Panel admin selalu mengirim seluruh isian sehingga cacat ini tidak terpicu pada pemakaian biasa. Kasus uji KU-49 dan KU-64 semula hanya mengirim catatan progres sehingga setiap kali dijalankan ikut mengubah tahap dan persentase progres uji pada basis data kerja. Kedua kasus uji tersebut diubah agar mengirim isian lengkap seperti panel admin, dan progres uji dikembalikan ke nilai pada salinan 12 Oktober 2026. Kedua cacat tidak diperbaiki agar perilaku fungsi lama tidak berubah (KNF-03) dan dicatat sebagai saran pada Bab 7.

Selain cacat sistem, dua kasus uji inkremen pertama sempat gagal karena hak jadwal tim teknis dan CS pada basis data kerja tertukar. Catatan *log* aktivitas menunjukkan bahwa keadaan tersebut sudah ada sebelum pengujian sehingga yang bergeser adalah data, bukan kode. Hak dikembalikan ke pengaturan awal, lalu seluruh kasus lulus.

### 6.2.5 Kesimpulan Pengujian Inkremen 2

Pengujian inkremen kedua menghasilkan tiga temuan. Pertama, seluruh jalur independen pada fungsi pembentukan catatan *log* aktivitas dan pemulihan data terhapus berjalan sesuai harapan, termasuk cabang penolakan pemulihan. Kedua, kasus uji KF-05 sampai KF-10 lulus dalam cakupan yang diuji; 39 pasangan entitas dan operasi tercatat lengkap, dan perubahan data serta catatannya berhasil atau gagal bersama (KNF-02). Penghapusan otomatis catatan pada KF-06 dan batas waktu berakhirnya masa simpan belum seluruhnya dibuktikan, sedangkan pemusnahan pada KF-10 hanya mencakup catatan baru. Ketiga, seluruh kasus uji inkremen pertama tetap lulus sehingga pengembangan inkremen kedua tidak mengubah fungsi yang sudah ada.

Pengujian ini membuktikan bahwa fungsi inkremen kedua berjalan benar terhadap rancangannya. Kesesuaian rancangan tersebut dengan kebutuhan perusahaan dinilai pada tahap evaluasi inkremen (subbab 5.2.4), sedangkan pengaruhnya terhadap keterlacakan tindakan dan pemulihan data dinilai pada analisis perbandingan (subbab 6.4).

## 6.3 Uji Penerimaan

### 6.3.1 Pelaksanaan dan Hasil

Uji penerimaan dilaksanakan secara luring di kantor perusahaan pada 19 Desember 2026. Pesertanya adalah satu staf tim teknis dan satu staf CS dari Perusahaan A serta pengawas yang mewakili ketiga perusahaan. Setiap peserta menjalankan sendiri skenario perannya dengan akun perorangan di lingkungan uji. Instrumen memuat 33 skenario, yaitu 8 skenario tim teknis, 9 skenario CS, dan 16 skenario pengawas, yang bersama-sama mencakup KF-01 sampai KF-10 dan KNF-06. Seluruh skenario beserta hasilnya dimuat pada Lampiran E.

**Tabel 6.14 Tingkat penerimaan setiap peran**

| Peran | Jumlah skenario | Lulus | Tingkat penerimaan |
|---|---|---|---|
| Tim teknis | 8 | 8 | 100% |
| CS | 9 | 9 | 100% |
| Pengawas | 16 | 16 | 100% |
| **Jumlah** | **33** | **33** | **100%** |

Keterangan: tingkat penerimaan = jumlah skenario yang lulus dibagi jumlah skenario peran tersebut; status pelaksanaan dicocokkan dengan *log* aktivitas dan rekaman layar.

Tabel 6.14 menunjukkan bahwa 33 dari 33 skenario lulus pada pelaksanaan uji penerimaan. Hasil tersebut memenuhi kriteria penerimaan pada subbab 3.6, yaitu seluruh skenario setiap peran berjalan sesuai harapan. Sesudah pelaksanaan, pengawas menyimpulkan bahwa hasil pengembangan diterima.

### 6.3.2 Penilaian Pengawas atas Kondisi dan Faktor Penyebab

Sesudah skenario dijalankan, pengawas menilai apakah kondisi dan faktor penyebab pada Tabel 4.2 sudah teratasi. Penilaian tersebut ditunjukkan pada Tabel 6.15.

**Tabel 6.15 Penilaian pengawas atas kondisi dan faktor penyebab**

| Kode | Kondisi atau faktor penyebab | Penilaian | Keterangan pengawas |
|---|---|---|---|
| T1 | Tindakan tidak dapat dikaitkan dengan orang | Teratasi | *Log* aktivitas sudah mencatat semuanya |
| T2 | Pembagian tugas antarbidang tidak ditegakkan sistem | Teratasi | Fitur hak akses sudah dapat membatasi fitur setiap bidang |
| T3 | Riwayat perubahan dan penghapusan data hilang | Teratasi | Nilai sebelum dan sesudah perubahan dapat dilihat |
| T4 | Kesalahan baru disadari beberapa hari kemudian, sedangkan data terhapus tidak dapat dikembalikan | Teratasi | Masa simpan sudah cukup dan dapat diubah |
| F1 | Atasan tidak mewajibkan akun per orang | Teratasi | Akan diterapkan pada bulan berikutnya sesudah pengarahan kepada staf |
| F2 | Rancangan hak akses hanya mengenal satu peran operasional | Teratasi | Peran baru sudah dapat menggantikan peran admin bersama |
| F3 | *Log* aktivitas belum lengkap dan penghapusan bersifat permanen | Teratasi | Sudah memenuhi kebutuhan penelusuran |
| F4 | Progres diperbarui dengan mengubah catatan yang sama | Teratasi | Penyimpanan nilai sebelumnya pada *log* aktivitas sudah cukup |
| F5 | Perusahaan mengutamakan fleksibilitas kerja dan belum merasakan kerugian | Teratasi | Keleluasaan kerja staf masih terjaga |

Keterangan: T1 sampai T4 = tema kondisi; F1 sampai F5 = faktor penyebab pada Tabel 4.2; keterangan ditulis ulang dari jawaban pengawas tanpa mengubah maknanya.

Pengawas menilai seluruh kondisi dan faktor penyebab sudah teratasi. Sesuai subbab 3.8, penilaian atas F1 dan F5 tidak dihitung sebagai bukti efektivitas modul. Pada F1, pengawas menyampaikan bahwa perusahaan bersedia mewajibkan akun perorangan, tetapi kewajiban tersebut belum berjalan saat penelitian dilakukan. Kepastiannya bergantung pada atasan dan pada waktu penerapan modul, yang belum ditetapkan (subbab 5.2.4). Jawaban pada F5 menunjukkan bahwa pembatasan per bidang masih diterima oleh perusahaan.

Uji penerimaan memiliki empat keterbatasan. Pertama, staf yang terlibat hanya berasal dari Perusahaan A dengan satu orang untuk setiap peran. Hasilnya tidak menggambarkan penerimaan seluruh staf ketiga perusahaan. Kedua, peneliti merangkap sebagai pengembang dan mendampingi peserta selama pengujian. Pencocokan dengan *log* aktivitas dan rekaman layar dipakai untuk membatasi pengaruh rangkap peran tersebut. Ketiga, pengawas yang menilai kondisi dan faktor penyebab juga menjadi narasumber wawancara dan penilai setiap inkremen. Keempat, pertanyaan penilaian pada Lampiran E menyebutkan kemampuan sistem yang sudah dibuat sehingga dapat mengarahkan jawaban. Karena itu, penilaian pada Tabel 6.15 hanya melengkapi bukti pengujian dan tidak berdiri sendiri.

## 6.4 Analisis Perbandingan

### 6.4.1 Pelaksanaan dan Ringkasan Hasil

Analisis perbandingan dijalankan pada 19 Desember 2026. Sistem lama adalah kode sebelum pengembangan, sedangkan sistem baru adalah kode akhir inkremen kedua. Kedua versi dijalankan pada salinan basis data yang sama, yaitu salinan per 12 Oktober 2026, dan salinan tersebut dibuat baru sebelum setiap bagian pengujian. Pada sistem lama, setiap peran staf memakai akun admin bersama. Pada sistem baru, tim teknis, CS, dan pengawas memakai akun perorangan masing-masing. Skrip yang sama menjalankan seluruh aksi melalui antarmuka pemrograman aplikasi, sedangkan penyimpanan berkas foto digantikan tiruan agar berkas produksi tidak tersentuh. Hasil keempat ukuran pada Tabel 3.5 ditunjukkan pada Tabel 6.16.

**Tabel 6.16 Hasil perbandingan sistem lama dan sistem baru**

| Ukuran | Persamaan | Sistem lama | Sistem baru | Kriteria lulus | Hasil sistem baru |
|---|---|---|---|---|---|
| Keterlacakan tindakan ke orang ($K_T$) | 3.1 | 0/9 = 0% | 9/9 = 100% | 100% | Memenuhi |
| Penolakan aksi di luar hak ($P_A$) | 3.2 | 2/43 = 4,7% | 43/43 = 100% | 100% | Memenuhi |
| Cakupan *log* aktivitas ($C_A$) | 3.3 | 4/39 = 10,3% | 39/39 = 100% | 100% | Memenuhi |
| Pemulihan penghapusan ($P_H$) | 3.4 | 0/4 = 0% | 2/2 = 100% | 100% | Memenuhi |

Keterangan: pembilang dan penyebut mengikuti definisi pada Persamaan 3.1 sampai Persamaan 3.4; penyebut $K_T$ dan $P_H$ bergantung pada aksi yang berhasil dijalankan pada setiap versi.

Tabel 6.16 menunjukkan bahwa sistem baru memenuhi kriteria lulus pada keempat ukuran. Penyebut $P_H$ berbeda karena dua penghapusan pada skenario kedua berhasil di sistem lama, tetapi ditolak di sistem baru sehingga tidak ada data yang perlu dipulihkan. Penyebut $K_T$ pada kedua versi sama-sama sembilan, tetapi susunan aksinya berbeda. Sistem baru tidak menjalankan empat aksi terlarang pada skenario kedua dan menambah aksi pengembalian serta pemulihan data yang tidak tersedia atau tidak memiliki acuan nilai pada sistem lama.

### 6.4.2 Hasil Empat Skenario Kesalahan

Pengamatan pada keempat skenario kesalahan ditunjukkan pada Tabel 6.17.

**Tabel 6.17 Hasil skenario kesalahan pada kedua versi**

| Skenario | Pengamatan | Sistem lama | Sistem baru |
|---|---|---|---|
| 1. Tim teknis mengisi persentase dan foto yang keliru | Kesalahan sampai kepada pembeli | Ya | Ya |
| | Pelaku dan nilai lama | Perubahan progres dan foto tidak tercatat | Pelaku perorangan; nilai lama 100% dan nilai baru 95% |
| | Pengembalian data | Persentase tetap 95%; foto yang dihapus hilang permanen | Persentase kembali menjadi 100%; foto yang dihapus dapat dipulihkan |
| 2. Staf mengubah dan menghapus data di luar bidangnya | Aksi yang ditolak | 0 dari 4 | 4 dari 4 |
| | Kesalahan sampai kepada pembeli | Ya | Tidak |
| | Keadaan data | Total pembayaran berubah dari Rp651.400.000 menjadi Rp256.400.000; progres terhapus dan tiga fotonya terlepas | Tidak berubah |
| 3. CS mengubah nominal pembayaran | Kesalahan sampai kepada pembeli | Ya | Ya |
| | Pelaku dan nilai lama | Akun admin bersama; hanya nilai baru Rp39.500.000 | Pelaku perorangan; nilai lama Rp395.000.000 dan nilai baru Rp39.500.000 |
| | Pengembalian data | Tidak dapat dikembalikan dari catatan sistem | Nominal dan total pembayaran kembali |
| 4. CS menghapus pembayaran | Kesalahan sampai kepada pembeli | Ya | Ya |
| | Pelaku dan nilai lama | Akun admin bersama; nominal tidak tercatat | Pelaku perorangan; nominal Rp395.000.000 tercatat |
| | Pengembalian data | Hilang permanen | Pembayaran dipulihkan; total pembayaran kembali menjadi Rp651.400.000 |

Keterangan: nomor skenario mengikuti daftar pada subbab 3.7; sampai tidaknya kesalahan kepada pembeli merupakan pengamatan pendukung dan tidak dihitung sebagai ukuran.

Pada skenario kedua, sistem baru mencegah kesalahan sebelum data berubah. Tim teknis tidak dapat mengubah atau menghapus pembayaran, dan CS tidak dapat mengubah atau menghapus progres. Pada tiga skenario lain, kesalahan dilakukan oleh staf di dalam bidangnya sendiri sehingga aksinya memang diizinkan dan kesalahan tetap sampai kepada pembeli pada kedua versi. Hal ini sesuai dengan keputusan perusahaan untuk tidak memeriksa progres sebelum terbit (A2.2). Perbedaannya terletak pada penanganan sesudah kesalahan terjadi. Pada sistem baru, pelaku dan nilai sebelumnya diketahui sehingga data dapat dikembalikan, sedangkan sistem lama tidak menyimpan keterangan yang diperlukan.

### 6.4.3 Pembahasan Setiap Ukuran

Pada ukuran keterlacakan, empat dari sembilan aksi di sistem lama menghasilkan catatan, yaitu aksi pada pembayaran, tetapi seluruhnya tercatat atas akun admin bersama. Lima aksi lain, yaitu aksi pada progres dan foto, tidak tercatat sama sekali. Karena tidak ada aksi yang tercatat atas identitas perorangan, nilainya 0%. Pada sistem baru, seluruh aksi yang berhasil tercatat atas akun perorangan tim teknis, CS, atau pengawas.

Pada ukuran penolakan, 43 kombinasi yang dilarang matriks hak akses terdiri atas 33 kombinasi tim teknis dan 10 kombinasi CS. Kombinasi tersebut mencakup hak setiap fitur serta pembuatan proyek, pembacaan *log* aktivitas, dan pengelolaan akun staf yang hanya dimiliki pengawas. Matriks pembagian bidang yang dipakai sebagai acuan adalah Tabel 4.7; penambahan hak khusus pengawas pada inkremen kedua dijelaskan pada Tabel 4.12. Matriks awal tersebut memberikan hak buat, ubah, dan hapus atas serah terima dan retensi kepada CS. Matriks tersebut juga dipakai untuk menilai sistem lama karena pembagian bidangnya sudah berlaku dalam praktik kerja (A1.2, A7.6), tetapi belum ditegakkan sistem. Permintaan uji sengaja memakai data yang tidak ada atau isian yang tidak lengkap sehingga data tidak berubah, dan suatu aksi dinyatakan ditolak bila sistem menjawab bahwa pengguna tidak berhak. Sistem lama hanya menolak pembuatan akun staf oleh kedua peran, sedangkan 41 kombinasi lain diterima karena peran admin memegang seluruh hak operasional. Sistem baru menolak seluruhnya. Sebagai pengimbang, 55 kombinasi yang diizinkan juga dijalankan dan seluruhnya diterima pada kedua versi. Dengan demikian, penolakan pada sistem baru tidak berasal dari pembatasan yang berlebihan.

Penambahan dan penghapusan foto sesudah perbaikan oleh CS termasuk dalam 55 kombinasi yang diizinkan karena mengikuti Tabel 4.7. Pengaturan awal pada Tabel 5.1 lebih ketat karena sakelar foto tersebut mati bagi CS. Bila pengaturan awal itu dipakai sebagai acuan, aksi terlarang menjadi 45 dan sistem baru menolak 43 di antaranya. Nilai $P_A$ menjadi 43/45 = 95,6% pada sistem baru dan 2/45 = 4,4% pada sistem lama sehingga kriteria lulus 100% tidak terpenuhi. Oleh karena itu, nilai 100% pada Tabel 6.16 hanya berlaku terhadap Tabel 4.7.

Pada ukuran cakupan, rincian sistem lama menurut jenis operasi ditunjukkan pada Tabel 6.18.

**Tabel 6.18 Kelengkapan catatan *log* aktivitas menurut operasi**

| Operasi | Jumlah pasangan | Tercatat di sistem lama | Lengkap di sistem lama | Lengkap di sistem baru |
|---|---|---|---|---|
| Buat | 10 | 3 | 3 | 10 |
| Ubah | 10 | 3 | 0 | 10 |
| Hapus | 10 | 3 | 1 | 10 |
| Pulihkan | 9 | 0 | 0 | 9 |
| **Jumlah** | **39** | **9** | **4** | **39** |

Keterangan: pasangan entitas dan operasi mengikuti Tabel 4.14; kelengkapan mengikuti definisi pada subbab 3.7; penonaktifan akun staf dihitung sebagai operasi hapus.

Empat catatan yang lengkap pada sistem lama adalah pembuatan kepemilikan unit, pembuatan pembayaran, pembuatan akun staf, dan penonaktifan akun staf. Lima catatan lain tidak lengkap. Perubahan pembayaran hanya memuat nilai baru, perubahan kepemilikan unit dan akun staf hanya memuat nama kolom, sedangkan penghapusan pembayaran dan kepemilikan unit tidak memuat isi data yang dihapus. Progres, foto, dan jadwal pembangunan tidak tercatat pada operasi apa pun. Penilaian sistem lama dibuat longgar karena akun admin bersama tetap dihitung sebagai pelaku. Nilai 10,3% karenanya merupakan batas atas bagi sistem lama pada 39 pasangan tersebut. Sembilan di antaranya adalah operasi pulihkan yang tidak tersedia pada sistem lama. Tanpa kesembilan operasi itu, cakupan sistem lama menjadi 4/30 = 13,3%, dan simpulan perbandingan tidak berubah.

Pada ukuran pemulihan, isi dan relasi data yang dipulihkan dibandingkan dengan data sebelum dihapus. Foto dan pembayaran yang dipulihkan memiliki isi dan relasi yang sama, dan total pembayaran kepemilikan unit yang dihitung *trigger* `update_total_dibayar` kembali ke nilai semula. Pada sistem lama, keempat penghapusan bersifat permanen.

### 6.4.4 Perubahan Pembagian Tugas pada Proses Bisnis

Perbandingan model BPMN *as-is* pada Gambar 4.1 sampai Gambar 4.3 dengan model *to-be* pada Gambar 4.5 sampai Gambar 4.7 menunjukkan tiga perubahan pembagian tugas. Pertama, setiap proses diawali akun perorangan, bukan akun admin bersama. Hasil $K_T$ dan skenario kedua membuktikan bahwa perubahan ini berjalan pada sistem. Kedua, progres hanya dapat diubah tim teknis dan pembayaran hanya dapat diubah CS, seperti yang dibuktikan oleh $P_A$. Ketiga, proses koreksi dan penghapusan mendapat tugas baru bagi pengawas, yaitu menelusuri *log* aktivitas dan memulihkan data. Tugas tersebut dibuktikan oleh $C_A$, $P_H$, serta skenario ketiga dan keempat. Urutan kerja lapangan dan penerbitan progres kepada pembeli tidak berubah.

Hasil perbandingan ini terbatas pada kemampuan sistem di lingkungan uji. Nilai rendah pada sistem lama sudah dapat diperkirakan dari strukturnya (subbab 3.7) sehingga selisih kedua versi tidak dimaknai sebagai penurunan jumlah kesalahan operasional di perusahaan. Jumlah aksi yang diamati juga kecil pada dua ukuran, yaitu sembilan aksi pada keterlacakan dan dua penghapusan pada pemulihan di sistem baru. Dengan demikian, nilai 100% pada kedua ukuran tersebut hanya berlaku bagi aksi yang diuji.

## 6.5 Pembahasan Efektivitas

Efektivitas modul dinilai dengan menelusuri setiap faktor penyebab sampai ke bukti pengujiannya sesuai subbab 3.8. Penelusuran tersebut merupakan perluasan matriks pada Tabel 4.25 dan ditunjukkan pada Tabel 6.19.

**Tabel 6.19 Matriks penelusuran efektivitas modul**

| Faktor penyebab | Kebutuhan | Kasus uji | Skenario uji penerimaan | Ukuran perbandingan | Simpulan |
|---|---|---|---|---|---|
| F2 Satu peran operasional (sistem) | KF-01 sampai KF-04 | F1 sampai F6; 466 kasus uji *black box* inkremen 1 | TT-01, TT-04 sampai TT-08; CS-01, CS-05 sampai CS-09; PG-01 sampai PG-05, PG-14, PG-16 | $K_T$ 100%; $P_A$ 100% | Teratasi pada kombinasi yang diuji; pengecualian foto sesudah perbaikan |
| F3 *Log* aktivitas belum lengkap dan penghapusan permanen (sistem) | KF-05 sampai KF-10; KNF-02; KNF-06 | F7 sampai F10; 67 kasus uji *black box* inkremen 2 | TT-04; CS-04; PG-06 sampai PG-13, PG-15 | $C_A$ 100%; $P_H$ 100% | Teratasi pada skenario yang diuji; KF-06 dan KF-10 masih memiliki keterbatasan |
| F4 Progres diperbarui pada catatan yang sama (prosedur yang ditopang sistem) | KF-05, KF-07 | F7; KU-49, KU-54, KU-81 | TT-03; PG-06 | $K_T$ 100%; $C_A$ 100% | Teratasi melalui penyimpanan nilai lama |
| F1 Atasan tidak mewajibkan akun per orang (prosedur) | – | – | – | – | Dijawab dengan rekomendasi kebijakan |
| F5 Perusahaan mengutamakan fleksibilitas kerja (organisasi) | – | – | – | – | Dijawab dengan rekomendasi kebijakan |

Keterangan: F1 sampai F5 pada kolom pertama = faktor penyebab pada Tabel 4.2; F1 sampai F10 pada kolom kasus uji = fungsi yang diuji dengan pengujian *white box*; KF dan KNF = kebutuhan pada Tabel 4.8 dan Tabel 4.13 dan Tabel 4.23; KU = kode kasus uji *black box*; TT, CS, dan PG = kode skenario uji penerimaan pada Lampiran E.

Faktor F2, F3, dan F4 ditangani dalam cakupan pengujian yang dilaksanakan. Kasus uji yang terkait lulus, skenario uji penerimaannya diterima, dan keempat ukuran perbandingan memenuhi kriteria lulus. Hasil ini tidak membuktikan seluruh perilaku pada setiap kebutuhan; keterbatasan KF-04, KF-06, dan KF-10 tetap berlaku. Pada F2, peran admin yang memegang seluruh hak digantikan peran tim teknis dan CS yang memakai akun perorangan sehingga 43 aksi di luar hak menurut Tabel 4.7 ditolak. Pada F3, seluruh pasangan entitas dan operasi yang ditetapkan tercatat lengkap dan data terhapus dapat dipulihkan selama masa simpan. Pada F4, staf tetap memperbarui progres pada catatan yang sama, tetapi nilai sebelumnya tidak lagi hilang.

Pemenuhan kebutuhan nonfungsional dirangkum pada Tabel 6.20.

**Tabel 6.20 Bukti pemenuhan kebutuhan nonfungsional**

| Kebutuhan | Bukti | Hasil |
|---|---|---|
| KNF-01 Keterlacakan | $K_T$ pada Tabel 6.16; kasus uji cakupan pada Tabel 6.13 | Terpenuhi pada aksi yang diuji |
| KNF-02 Aman saat galat | KU-64 | Terpenuhi |
| KNF-03 Tanpa regresi | KU-14, KU-15, dan KU-39 sampai KU-43; regresi 509 kasus uji inkremen pertama | Terpenuhi |
| KNF-04 Kompatibilitas aplikasi pembeli | KU-15, KU-39, dan KU-40; data terhapus keluar dari tabel yang dibaca aplikasi pembeli (KU-56) | Terpenuhi |
| KNF-05 Kompatibilitas data lama | Tabel 5.4 dan Tabel 5.9 | Keutuhan data terpenuhi; penggantian akun lama menunggu penerapan |
| KNF-06 Minimasi isi *log* | KU-51 dan PG-15 | Terpenuhi |

Keterangan: KNF = kebutuhan nonfungsional pada Tabel 4.23; KU = kode kasus uji *black box*; PG = kode skenario uji penerimaan pengawas.

Faktor F1 dan F5 tidak dinyatakan teratasi oleh modul walaupun pengawas menilainya demikian. Modul menyediakan akun perorangan, tetapi tidak dapat memastikan staf tidak meminjamkan akunnya. Pengawas menyampaikan bahwa akun perorangan akan diwajibkan pada bulan berikutnya dan akun admin bersama boleh dinonaktifkan, tetapi kepastiannya bergantung pada atasan. Kedua faktor ini dijawab dengan rekomendasi kebijakan pada Bab 7.

Hasil tersebut menunjukkan bahwa modul memadukan dua cara pengendalian. Matriks hak akses mencegah aksi di luar bidang, sedangkan *log* aktivitas dan pemulihan data menangani kesalahan di dalam bidang yang tidak dapat dicegah tanpa mengurangi keleluasaan kerja staf. Pembagian ini sejalan dengan pilihan perusahaan pada subbab 4.2.1. Konsekuensinya, kesalahan di dalam bidang masih dapat dilihat pembeli sampai staf atau pengawas menyadarinya. Kemampuan modul untuk mengembalikan data juga dibatasi masa simpan 30 hari sehingga pengawas perlu memeriksa *log* aktivitas secara berkala.

Hasil pengembangan ini memiliki keterbatasan pada pemisahan tugas, masa simpan, foto sesudah perbaikan, dan catatan lama. Selain itu, cakupan pengujian batas masa simpan dan penghapusan otomatis catatan masih terbatas (subbab 6.2.3.1). Keterbatasan pertama terdapat pada pemisahan tugas. Pemisahan tugas dan hak minimum diterapkan pada tingkat bidang sehingga aksi staf atas data staf lain dalam bidang yang sama tidak ditolak, tetapi dicatat. Pengawas mengelola akun dan hak akses sekaligus memeriksa *log* aktivitas, padahal kontrol AC-5 menganjurkan kedua fungsi tersebut dipegang orang yang berbeda (NIST, 2020). Penggabungan ini mengikuti keadaan perusahaan, yaitu pemegang akun `super_admin` dan orang yang memantau ketiga anak perusahaan adalah orang yang sama (A7.3). Risikonya dikurangi karena perubahan akun dan hak peran (Tabel 4.14) serta pemusnahan data dan pengubahan masa simpan oleh pengawas juga tercatat (subbab 5.2.1). Pengawas juga tidak dapat mengubah atau menghapus catatan *log* aktivitas.

Keterbatasan kedua terdapat pada masa simpan *log* aktivitas. Catatan yang berumur lebih dari 30 hari dihapus otomatis sehingga pelaku dan nilai lama tidak dapat ditelusuri lagi. Dukungan modul terhadap perekaman pemrosesan data pribadi pembeli juga terbatas pada masa tersebut. Angka 30 hari ditetapkan pengawas (B2.8) sehingga perubahannya perlu dipertimbangkan perusahaan.

Keterbatasan ketiga terdapat pada foto sesudah perbaikan yang seharusnya hanya diisi tim teknis (A7.7). CS masih dapat mengubahnya melalui hak ubah keluhan retensi sehingga pemisahan haknya diusulkan pada Bab 7.

Keterbatasan keempat terdapat pada *log* aktivitas sistem lama. Tabel `audit_logs` masih ditulis dan tidak ikut dikosongkan saat data dimusnahkan sehingga data pribadi pembeli dapat tetap tersimpan di dalamnya (subbab 5.2.2.4). Tujuan KF-10 dengan demikian baru tercapai pada *log* aktivitas yang baru.

Berdasarkan hasil pengujian, uji penerimaan, dan analisis perbandingan, modul pengelolaan aktivitas pengguna menangani faktor sistem dan faktor prosedur yang dapat ditopang sistem dalam cakupan skenario yang diuji, dengan keterbatasan pada pemenuhan kebutuhan yang telah diuraikan. Simpulan ini berlaku untuk lingkungan uji dengan staf dari satu perusahaan. Efektivitas pada pemakaian sehari-hari baru dapat dinilai sesudah modul diterapkan pada sistem produksi.

