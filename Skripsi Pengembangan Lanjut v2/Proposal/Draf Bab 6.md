# BAB 6 PENGUJIAN DAN ANALISIS PERBANDINGAN

<!--
Draf 1, 5 Desember 2026. Sumber: Pengujian/Hasil Pengujian Inkremen 1.md dan Log Vitest Inkremen 1.txt
(Vitest 1 Desember 2026, 509 kasus lulus). Rincian F1-F6 di subbab 6.1.2.1-6.1.2.6
(17 Desember 2026: dipindah dari Lampiran C atas permintaan penulis).
Belum dapat ditulis: 6.3 uji penerimaan, 6.4 analisis perbandingan, 6.5 pembahasan efektivitas.
Pertanyaan terbuka ke dosen (bahan bimbingan inkremen 1 no. 5): gladi demo dilaporkan sebagai pengujian
internal atau cukup persiapan. Saat ini dilaporkan singkat di 6.1.4 sebagai temuan sebelum pengujian akhir.
Penanda: [MENUNGGU ...].
Kode sumber fungsi yang diuji tidak diulang di bab ini: F1 = Algoritme 4 (subbab 5.1.3.3), F6 = Algoritme 6,
F2, F4, F5 = Algoritme 11-13 di subbab 6.1.2 (nomor sesudah Algoritme 7-10 Bab 5.2).
Inkremen 2: F7 = Algoritme 9, F10 = Algoritme 10 (Bab 5.2.3); F8, F9 = Algoritme 14-15 di 6.2.2.
Draf 2, 17 Desember 2026: 6.2 ditulis dari Pengujian/Hasil Pengujian Inkremen 2.md dan Log Vitest Akhir Inkremen 2.txt
(598 kasus lulus, 17 Des 21.53, sesudah migrasi 0007). Nomor baris F9/F10 mengikuti aktivitas.service.js terkini. Kolom Baris pada tabel simpul merujuk nomor baris algoritme tersebut.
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

Nilai V(G) pada Tabel 6.2 dihitung dengan Persamaan 2.1 dan diperiksa dengan Persamaan 2.2. Kedua persamaan menghasilkan nilai yang sama pada setiap fungsi sehingga jumlah jalur independen sudah benar. Fungsi F3 berasal dari sistem lama, tetapi ikut diuji karena keputusan pembatasan per perusahaan di dalamnya menentukan data yang dapat diakses staf sesudah hak aksinya diperiksa. Pengujian setiap fungsi diuraikan pada subbab 6.1.2.1 sampai 6.1.2.6 dengan empat langkah yang sama, yaitu memetakan kode ke graf alir, menghitung kompleksitas siklomatis, menentukan jalur independen, dan menyusun serta menjalankan kasus uji untuk setiap jalur.

#### 6.1.2.1 F1 `authorizeFeature`

Fungsi `authorizeFeature` dipasang pada setiap rute operasional dan menentukan apakah suatu permintaan diteruskan atau ditolak. Kode fungsi ini ditunjukkan pada Algoritme 4 di subbab 5.1.3.3. Graf alirnya memodelkan fungsi *preHandler* pada baris 202–208 yang dijalankan pada setiap permintaan.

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

Keterangan: kolom Baris merujuk nomor baris pada Algoritme 4; (predikat) menandai simpul keputusan.

**Gambar 6.1 Graf alir `authorizeFeature`**

![Graf alir authorizeFeature](Gambar/Graf/Gambar 6.1 Graf alir authorizeFeature.png){lebar=4.4cm}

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

#### 6.1.2.2 F2 `hasPermission`

Fungsi `hasPermission` menjawab apakah suatu peran memiliki hak atas pasangan fitur dan aksi tertentu menurut tabel hak peran. Kode fungsi ini ditunjukkan pada Algoritme 11.

**Algoritme 11: Fungsi hasPermission**

```js {baris=172}
export const hasPermission = async (role, fitur, aksi) => {
  if (!FEATURE_BY_KEY[fitur] || !ACTIONS.includes(aksi)) return false;
  if (role === LEGACY_ROLE) return true;
  if (!OPERATIONAL_ROLES.includes(role)) return false;
  return (await loadPermissions())[role][fitur][aksi];
};
```

Langkah pertama adalah memetakan setiap pernyataan dan keputusan pada kode ke simpul graf alir. Pemetaan tersebut ditunjukkan pada Tabel 6.5, sedangkan graf alir yang terbentuk ditunjukkan pada Gambar 6.2. Simpul predikat, yaitu simpul yang memuat keputusan, diarsir abu-abu pada graf alir.

**Tabel 6.5 Simpul graf alir `hasPermission`**

| Simpul | Baris | Pernyataan |
|---|---|---|
| 1 | 173 | Fitur tidak dikenal? (predikat) |
| 2 | 173 | Aksi tidak dikenal? (predikat) |
| 3 | 173 | Mengembalikan `false` |
| 4 | 174 | Peran lama `admin`? (predikat) |
| 5 | 174 | Mengembalikan `true` |
| 6 | 175 | Peran bukan peran operasional? (predikat) |
| 7 | 175 | Mengembalikan `false` |
| 8 | 176 | Mengembalikan hak peran dari tabel hak peran |
| 9 | 177 | Akhir |

Keterangan: kolom Baris merujuk nomor baris pada Algoritme 11; (predikat) menandai simpul keputusan.

**Gambar 6.2 Graf alir `hasPermission`**

![Graf alir hasPermission](Gambar/Graf/Gambar 6.2 Graf alir hasPermission.png){lebar=4.4cm}

Langkah kedua adalah menghitung kompleksitas siklomatis. Graf alir pada Gambar 6.2 terdiri atas 9 simpul, 12 sisi, dan 4 simpul predikat, yaitu simpul 1, 2, 4, dan 6. Dengan Persamaan 2.1 dan Persamaan 2.2, kompleksitas siklomatisnya dihitung sebagai berikut.

$V(G) = E - N + 2 = 12 - 9 + 2 = 5$

$V(G) = P + 1 = 4 + 1 = 5$

Kedua persamaan menghasilkan nilai 5. Langkah ketiga adalah menentukan jalur independen. Sesuai nilai tersebut, graf alir `hasPermission` memiliki lima jalur independen berikut.

1. Jalur 1: 1-3-9
2. Jalur 2: 1-2-3-9
3. Jalur 3: 1-2-4-5-9
4. Jalur 4: 1-2-4-6-7-9
5. Jalur 5: 1-2-4-6-8-9

Langkah terakhir adalah menyusun satu kasus uji untuk setiap jalur. Kasus uji beserta hasilnya ditunjukkan pada Tabel 6.6.

**Tabel 6.6 Kasus uji jalur dasar `hasPermission`**

| Jalur | Masukan (peran, fitur, aksi) | Hasil yang diharapkan | Hasil yang didapatkan | Status |
|---|---|---|---|---|
| 1 | Tim teknis, `log_aktivitas`, lihat | `false`, fitur tidak dikenal | `false`, fitur tidak dikenal | Lulus |
| 2 | Tim teknis, `progres`, `pulihkan` | `false`, aksi tidak dikenal | `false`, aksi tidak dikenal | Lulus |
| 3 | `admin`, `pembayaran`, hapus | `true`, peran lama berhak penuh | `true`, peran lama berhak penuh | Lulus |
| 4 | Pengawas, `progres`, ubah | `false`, bukan peran operasional | `false`, bukan peran operasional | Lulus |
| 5 | Tim teknis, `pembayaran`, lihat dan tambah | `true` untuk lihat dan `false` untuk tambah, sesuai tabel hak | `true` untuk lihat dan `false` untuk tambah, sesuai tabel hak | Lulus |

Keterangan: nomor jalur merujuk daftar jalur independen di atas; kasus uji jalur 1 sampai 5 dijalankan di Vitest dengan kode WB-F2-J1 sampai WB-F2-J5.

#### 6.1.2.3 F3 `getTenantScope`

Fungsi `getTenantScope` menentukan saringan data menurut perusahaan dan pemilik data sesudah hak aksi staf diperiksa. Kode fungsi ini tidak dimuat karena merupakan bagian sistem lama milik perusahaan sehingga pernyataan pada setiap simpul diuraikan pada tabel simpul.

Langkah pertama adalah memetakan setiap pernyataan dan keputusan pada kode ke simpul graf alir. Pemetaan tersebut ditunjukkan pada Tabel 6.7, sedangkan graf alir yang terbentuk ditunjukkan pada Gambar 6.3. Simpul predikat, yaitu simpul yang memuat keputusan, diarsir abu-abu pada graf alir.

**Tabel 6.7 Simpul graf alir `getTenantScope`**

| Simpul | Baris | Pernyataan |
|---|---|---|
| 1 | 18 | Pengguna kosong? (predikat) |
| 2 | 18 | Peran pengguna kosong? (predikat) |
| 3 | 19 | Mengembalikan `false` (tidak ada data yang boleh dibaca) |
| 4 | 24 | Peran pengawas? (predikat) |
| 5 | 24 | Peran *owner*? (predikat) |
| 6 | 29–30 | Mencari kolom perusahaan pada tabel; kolom tidak ada? (predikat) |
| 7 | 30 | Tanpa saringan |
| 8 | 32 | Saringan: kecualikan perusahaan penguji |
| 9 | 37 | Peran pembeli? (predikat) |
| 10 | 39–42 | Id pembeli kosong? (predikat) |
| 11 | 40–42 | Id pembeli tidak berformat UUID? (predikat) |
| 12 | 43 | Mengembalikan `false` |
| 13 | 48 | Tabel memiliki kolom `user_id`? (predikat) |
| 14 | 49–52 | Saringan: `user_id` sama dengan id pembeli |
| 15 | 57 | Tabel memiliki kolom `unit_id`? (predikat) |
| 16 | 58–60 | Saringan: unit milik pembeli |
| 17 | 65 | Tabel memiliki kolom `assignment_id`? (predikat) |
| 18 | 66–68 | Saringan: kepemilikan unit milik pembeli |
| 19 | 72 | Tabel proyek? (predikat) |
| 20 | 73–79 | Saringan: proyek tempat unit pembeli |
| 21 | 83 | Tabel klaster? (predikat) |
| 22 | 84–89 | Saringan: klaster tempat unit pembeli |
| 23 | 92–96 | Pembeli tanpa perusahaan? (predikat) |
| 24 | 96 | Tabel tanpa kolom perusahaan? (predikat) |
| 25 | 97 | Tanpa saringan |
| 26 | 101–104 | Saringan: perusahaan pembeli |
| 27 | 108–110 | Tabel tanpa kolom perusahaan? (predikat, staf) |
| 28 | 111 | Tanpa saringan |
| 29 | 114–116 | Staf tanpa perusahaan? (predikat) |
| 30 | 117 | Mengembalikan `false` |
| 31 | 120–123 | Saringan: perusahaan staf |
| 32 | 124 | Akhir |

Keterangan: kolom Baris merujuk nomor baris pada berkas kode `getTenantScope` sistem lama; (predikat) menandai simpul keputusan.

**Gambar 6.3 Graf alir `getTenantScope`**

![Graf alir getTenantScope](Gambar/Graf/Gambar 6.3 Graf alir getTenantScope.png){lebar=10.3cm}

Langkah kedua adalah menghitung kompleksitas siklomatis. Graf alir pada Gambar 6.3 terdiri atas 32 simpul, 48 sisi, dan 17 simpul predikat, yaitu simpul 1, 2, 4, 5, 6, 9, 10, 11, 13, 15, 17, 19, 21, 23, 24, 27, dan 29. Dengan Persamaan 2.1 dan Persamaan 2.2, kompleksitas siklomatisnya dihitung sebagai berikut.

$V(G) = E - N + 2 = 48 - 32 + 2 = 18$

$V(G) = P + 1 = 17 + 1 = 18$

Kedua persamaan menghasilkan nilai 18. Langkah ketiga adalah menentukan jalur independen. Sesuai nilai tersebut, graf alir `getTenantScope` memiliki delapan belas jalur independen berikut.

1. Jalur 1: 1-3-32
2. Jalur 2: 1-2-3-32
3. Jalur 3: 1-2-4-6-7-32
4. Jalur 4: 1-2-4-6-8-32
5. Jalur 5: 1-2-4-5-6-8-32
6. Jalur 6: 1-2-4-5-9-10-12-32
7. Jalur 7: 1-2-4-5-9-10-11-12-32
8. Jalur 8: 1-2-4-5-9-10-11-13-14-32
9. Jalur 9: 1-2-4-5-9-10-11-13-15-16-32
10. Jalur 10: 1-2-4-5-9-10-11-13-15-17-18-32
11. Jalur 11: 1-2-4-5-9-10-11-13-15-17-19-20-32
12. Jalur 12: 1-2-4-5-9-10-11-13-15-17-19-21-22-32
13. Jalur 13: 1-2-4-5-9-10-11-13-15-17-19-21-23-25-32
14. Jalur 14: 1-2-4-5-9-10-11-13-15-17-19-21-23-24-25-32
15. Jalur 15: 1-2-4-5-9-10-11-13-15-17-19-21-23-24-26-32
16. Jalur 16: 1-2-4-5-9-27-28-32
17. Jalur 17: 1-2-4-5-9-27-29-30-32
18. Jalur 18: 1-2-4-5-9-27-29-31-32

Langkah terakhir adalah menyusun satu kasus uji untuk setiap jalur. Kasus uji beserta hasilnya ditunjukkan pada Tabel 6.8.

**Tabel 6.8 Kasus uji jalur dasar `getTenantScope`**

| Jalur | Masukan | Hasil yang diharapkan | Hasil yang didapatkan | Status |
|---|---|---|---|---|
| 1 | Pengguna kosong | `false` | `false` | Lulus |
| 2 | Pengguna tanpa peran | `false` | `false` | Lulus |
| 3 | Pengawas, tabel tanpa `company_id` | Tanpa saringan | Tanpa saringan | Lulus |
| 4 | Pengawas, tabel ber-`company_id` | Perusahaan penguji dikecualikan | Perusahaan penguji dikecualikan | Lulus |
| 5 | *Owner*, tabel ber-`company_id` | Perusahaan penguji dikecualikan | Perusahaan penguji dikecualikan | Lulus |
| 6 | Pembeli tanpa id | `false` | `false` | Lulus |
| 7 | Pembeli dengan id bukan UUID | `false` | `false` | Lulus |
| 8 | Pembeli, tabel ber-`user_id` | `user_id` sama dengan id pembeli | `user_id` sama dengan id pembeli | Lulus |
| 9 | Pembeli, tabel ber-`unit_id` | Unit milik pembeli | Unit milik pembeli | Lulus |
| 10 | Pembeli, tabel ber-`assignment_id` | Kepemilikan unit milik pembeli | Kepemilikan unit milik pembeli | Lulus |
| 11 | Pembeli, tabel proyek | Proyek tempat unit pembeli | Proyek tempat unit pembeli | Lulus |
| 12 | Pembeli, tabel klaster | Klaster tempat unit pembeli | Klaster tempat unit pembeli | Lulus |
| 13 | Pembeli tanpa perusahaan | Tanpa saringan | Tanpa saringan | Lulus |
| 14 | Pembeli berperusahaan, tabel tanpa `company_id` | Tanpa saringan | Tanpa saringan | Lulus |
| 15 | Pembeli berperusahaan, tabel ber-`company_id` | `company_id` sama dengan perusahaan pembeli | `company_id` sama dengan perusahaan pembeli | Lulus |
| 16 | Tim teknis, tabel tanpa `company_id` | Tanpa saringan | Tanpa saringan | Lulus |
| 17 | CS tanpa perusahaan | `false` | `false` | Lulus |
| 18 | CS berperusahaan | `company_id` sama dengan perusahaan staf | `company_id` sama dengan perusahaan staf | Lulus |

Keterangan: nomor jalur merujuk daftar jalur independen di atas; kasus uji jalur 1 sampai 18 dijalankan di Vitest dengan kode WB-F3-J1 sampai WB-F3-J18; UUID = format pengenal unik universal yang dipakai sebagai id pengguna.

Jalur 13, 14, dan 16 menghasilkan "tanpa saringan" karena tabelnya tidak memiliki kolom perusahaan. Pada tabel seperti itu, pembatasan per perusahaan dilakukan oleh repositori melalui gabungan ke tabel proyek. Perilaku ini berasal dari sistem lama dan diuji dari sisi masukan dan keluaran pada KU-36 sampai KU-38.

#### 6.1.2.4 F4 `normalizeFeature`

Fungsi `normalizeFeature` merapikan hak satu fitur sebelum disimpan, yaitu membuang aksi yang tidak berlaku dan menyalakan hak lihat bila ada aksi tulis atau bila fitur termasuk data dasar navigasi. Kode fungsi ini ditunjukkan pada Algoritme 12.

**Algoritme 12: Fungsi normalizeFeature**

```js {baris=101}
export const normalizeFeature = (f, src = {}) => {
  const p = Object.fromEntries(ACTIONS.map((a) => [a, f.aksi.includes(a) && src[a] === true]));
  if (WRITE_ACTIONS.some((a) => p[a])) p.lihat = true;
  if (f.dasar) p.lihat = true;
  return p;
};
```

Langkah pertama adalah memetakan setiap pernyataan dan keputusan pada kode ke simpul graf alir. Pemetaan tersebut ditunjukkan pada Tabel 6.9, sedangkan graf alir yang terbentuk ditunjukkan pada Gambar 6.4. Simpul predikat, yaitu simpul yang memuat keputusan, diarsir abu-abu pada graf alir.

**Tabel 6.9 Simpul graf alir `normalizeFeature`**

| Simpul | Baris | Pernyataan |
|---|---|---|
| 1 | 102 | Menyusun hak: hanya aksi yang berlaku pada fitur dan bernilai `true` |
| 2 | 103 | Ada aksi tambah, ubah, atau hapus yang menyala? (predikat) |
| 3 | 103 | Hak lihat dinyalakan |
| 4 | 104 | Fitur termasuk data dasar navigasi? (predikat) |
| 5 | 104 | Hak lihat dinyalakan |
| 6 | 105 | Mengembalikan hak |

Keterangan: kolom Baris merujuk nomor baris pada Algoritme 12; (predikat) menandai simpul keputusan.

**Gambar 6.4 Graf alir `normalizeFeature`**

![Graf alir normalizeFeature](Gambar/Graf/Gambar 6.4 Graf alir normalizeFeature.png){lebar=3.2cm}

Langkah kedua adalah menghitung kompleksitas siklomatis. Graf alir pada Gambar 6.4 terdiri atas 6 simpul, 7 sisi, dan 2 simpul predikat, yaitu simpul 2 dan 4. Dengan Persamaan 2.1 dan Persamaan 2.2, kompleksitas siklomatisnya dihitung sebagai berikut.

$V(G) = E - N + 2 = 7 - 6 + 2 = 3$

$V(G) = P + 1 = 2 + 1 = 3$

Kedua persamaan menghasilkan nilai 3. Langkah ketiga adalah menentukan jalur independen. Sesuai nilai tersebut, graf alir `normalizeFeature` memiliki tiga jalur independen berikut.

1. Jalur 1: 1-2-4-6
2. Jalur 2: 1-2-3-4-6
3. Jalur 3: 1-2-4-5-6

Langkah terakhir adalah menyusun satu kasus uji untuk setiap jalur. Kasus uji beserta hasilnya ditunjukkan pada Tabel 6.10.

**Tabel 6.10 Kasus uji jalur dasar `normalizeFeature`**

| Jalur | Masukan (fitur, hak) | Hasil yang diharapkan | Hasil yang didapatkan | Status |
|---|---|---|---|---|
| 1 | Progres, lihat menyala, tambah mati | Nilai dipertahankan | Nilai dipertahankan | Lulus |
| 2 | Foto sesudah perbaikan, lihat mati, tambah dan ubah menyala | Lihat dan tambah menyala; ubah dibuang karena tidak berlaku | Lihat dan tambah menyala; ubah dibuang karena tidak berlaku | Lulus |
| 3 | Klaster tanpa isian | Lihat menyala karena klaster termasuk data dasar | Lihat menyala karena klaster termasuk data dasar | Lulus |

Keterangan: nomor jalur merujuk daftar jalur independen di atas; kasus uji jalur 1 sampai 3 dijalankan di Vitest dengan kode WB-F4-J1 sampai WB-F4-J3.

#### 6.1.2.5 F5 `applyParentRule`

Fungsi `applyParentRule` menerapkan aturan ketergantungan 4 dan 5, yaitu hak fitur anak mengikuti hak lihat fitur induknya. Kode fungsi ini ditunjukkan pada Algoritme 13.

**Algoritme 13: Fungsi applyParentRule**

```js {baris=109}
export const applyParentRule = (f, p, parent) => {
  if (!parent) return p;
  const q = { ...p };
  if (f.key === 'foto_perbaikan') q.lihat = parent.lihat;
  if (!parent.lihat) q.lihat = false;
  if (!q.lihat) Object.assign(q, { tambah: false, ubah: false, hapus: false });
  return q;
};
```

Langkah pertama adalah memetakan setiap pernyataan dan keputusan pada kode ke simpul graf alir. Pemetaan tersebut ditunjukkan pada Tabel 6.11, sedangkan graf alir yang terbentuk ditunjukkan pada Gambar 6.5. Simpul predikat, yaitu simpul yang memuat keputusan, diarsir abu-abu pada graf alir.

**Tabel 6.11 Simpul graf alir `applyParentRule`**

| Simpul | Baris | Pernyataan |
|---|---|---|
| 1 | 110 | Fitur tanpa induk? (predikat) |
| 2 | 110 | Mengembalikan hak tanpa perubahan |
| 3 | 111–112 | Menyalin hak; fitur foto sesudah perbaikan? (predikat) |
| 4 | 112 | Hak lihat mengikuti hak lihat induk |
| 5 | 113 | Induk tidak dapat dilihat? (predikat) |
| 6 | 113 | Hak lihat dimatikan |
| 7 | 114 | Hak lihat mati? (predikat) |
| 8 | 114 | Hak tambah, ubah, dan hapus dimatikan |
| 9 | 115 | Mengembalikan hak hasil aturan |
| 10 | 116 | Akhir |

Keterangan: kolom Baris merujuk nomor baris pada Algoritme 13; (predikat) menandai simpul keputusan.

**Gambar 6.5 Graf alir `applyParentRule`**

![Graf alir applyParentRule](Gambar/Graf/Gambar 6.5 Graf alir applyParentRule.png){lebar=4.6cm}

Langkah kedua adalah menghitung kompleksitas siklomatis. Graf alir pada Gambar 6.5 terdiri atas 10 simpul, 13 sisi, dan 4 simpul predikat, yaitu simpul 1, 3, 5, dan 7. Dengan Persamaan 2.1 dan Persamaan 2.2, kompleksitas siklomatisnya dihitung sebagai berikut.

$V(G) = E - N + 2 = 13 - 10 + 2 = 5$

$V(G) = P + 1 = 4 + 1 = 5$

Kedua persamaan menghasilkan nilai 5. Langkah ketiga adalah menentukan jalur independen. Sesuai nilai tersebut, graf alir `applyParentRule` memiliki lima jalur independen berikut.

1. Jalur 1: 1-2-10
2. Jalur 2: 1-3-5-7-9-10
3. Jalur 3: 1-3-4-5-7-9-10
4. Jalur 4: 1-3-5-6-7-8-9-10
5. Jalur 5: 1-3-5-7-8-9-10

Langkah terakhir adalah menyusun satu kasus uji untuk setiap jalur. Kasus uji beserta hasilnya ditunjukkan pada Tabel 6.12.

**Tabel 6.12 Kasus uji jalur dasar `applyParentRule`**

| Jalur | Masukan (fitur, hak, hak induk) | Hasil yang diharapkan | Hasil yang didapatkan | Status |
|---|---|---|---|---|
| 1 | Progres, lihat dan tambah, tanpa induk | Tidak berubah | Tidak berubah | Lulus |
| 2 | Pembayaran, lihat dan tambah, kepemilikan dapat dilihat | Tidak berubah | Tidak berubah | Lulus |
| 3 | Foto sesudah perbaikan, tambah, keluhan dapat dilihat | Lihat menyala mengikuti keluhan | Lihat menyala mengikuti keluhan | Lulus |
| 4 | Pembayaran, seluruh hak, kepemilikan tidak dapat dilihat | Seluruh hak mati | Seluruh hak mati | Lulus |
| 5 | Keluhan, lihat mati, retensi dapat dilihat | Seluruh hak mati | Seluruh hak mati | Lulus |

Keterangan: nomor jalur merujuk daftar jalur independen di atas; kasus uji jalur 1 sampai 5 dijalankan di Vitest dengan kode WB-F5-J1 sampai WB-F5-J5.

#### 6.1.2.6 F6 `uploadPermissionPairs`

Fungsi `uploadPermissionPairs` menentukan hak yang wajib dimiliki staf sebelum mengunggah berkas, menurut jenis unggahan. Kode fungsi ini ditunjukkan pada Algoritme 6 di subbab 5.1.3.3.

Langkah pertama adalah memetakan setiap pernyataan dan keputusan pada kode ke simpul graf alir. Pemetaan tersebut ditunjukkan pada Tabel 6.13, sedangkan graf alir yang terbentuk ditunjukkan pada Gambar 6.6. Simpul predikat, yaitu simpul yang memuat keputusan, diarsir abu-abu pada graf alir.

**Tabel 6.13 Simpul graf alir `uploadPermissionPairs`**

| Simpul | Baris | Pernyataan |
|---|---|---|
| 1 | 238 | Berkas melekat pada progres? (predikat) |
| 2 | 238 | Wajib hak tambah foto dokumentasi progres |
| 3 | 240 | Jenis `foto`? (predikat) |
| 4 | 240 | Wajib hak tambah atau ubah pembayaran |
| 5 | 241 | Jenis `handover`? (predikat) |
| 6 | 242 | Jenis `dokumen`? (predikat) |
| 7 | 242 | Wajib hak tambah atau ubah serah terima |
| 8 | 243 | Jenis `unit`? (predikat) |
| 9 | 243 | Wajib hak tambah atau ubah unit |
| 10 | 244 | Jenis `logo`? (predikat) |
| 11 | 244 | Wajib hak ubah data proyek |
| 12 | 245 | Jenis `retention`? (predikat) |
| 13 | 245 | Wajib hak tambah atau ubah keluhan, atau tambah foto sesudah perbaikan |
| 14 | 246 | Jenis lain: wajib hak tambah foto dokumentasi progres |
| 15 | 248 | Akhir |

Keterangan: kolom Baris merujuk nomor baris pada Algoritme 6; (predikat) menandai simpul keputusan.

**Gambar 6.6 Graf alir `uploadPermissionPairs`**

![Graf alir uploadPermissionPairs](Gambar/Graf/Gambar 6.6 Graf alir uploadPermissionPairs.png){lebar=5.1cm}

Langkah kedua adalah menghitung kompleksitas siklomatis. Graf alir pada Gambar 6.6 terdiri atas 15 simpul, 21 sisi, dan 7 simpul predikat, yaitu simpul 1, 3, 5, 6, 8, 10, dan 12. Dengan Persamaan 2.1 dan Persamaan 2.2, kompleksitas siklomatisnya dihitung sebagai berikut.

$V(G) = E - N + 2 = 21 - 15 + 2 = 8$

$V(G) = P + 1 = 7 + 1 = 8$

Kedua persamaan menghasilkan nilai 8. Langkah ketiga adalah menentukan jalur independen. Sesuai nilai tersebut, graf alir `uploadPermissionPairs` memiliki delapan jalur independen berikut.

1. Jalur 1: 1-2-15
2. Jalur 2: 1-3-4-15
3. Jalur 3: 1-3-5-7-15
4. Jalur 4: 1-3-5-6-7-15
5. Jalur 5: 1-3-5-6-8-9-15
6. Jalur 6: 1-3-5-6-8-10-11-15
7. Jalur 7: 1-3-5-6-8-10-12-13-15
8. Jalur 8: 1-3-5-6-8-10-12-14-15

Langkah terakhir adalah menyusun satu kasus uji untuk setiap jalur. Kasus uji beserta hasilnya ditunjukkan pada Tabel 6.14.

**Tabel 6.14 Kasus uji jalur dasar `uploadPermissionPairs`**

| Jalur | Masukan (jenis, melekat pada progres) | Hasil yang diharapkan | Hasil yang didapatkan | Status |
|---|---|---|---|---|
| 1 | `foto`, ya | Hak tambah foto dokumentasi progres | Hak tambah foto dokumentasi progres | Lulus |
| 2 | `foto`, tidak (bukti pembayaran) | Hak tambah atau ubah pembayaran | Hak tambah atau ubah pembayaran | Lulus |
| 3 | `handover`, tidak | Hak tambah atau ubah serah terima | Hak tambah atau ubah serah terima | Lulus |
| 4 | `dokumen`, tidak | Hak tambah atau ubah serah terima | Hak tambah atau ubah serah terima | Lulus |
| 5 | `unit`, tidak | Hak tambah atau ubah unit | Hak tambah atau ubah unit | Lulus |
| 6 | `logo`, tidak | Hak ubah data proyek | Hak ubah data proyek | Lulus |
| 7 | `retention`, tidak | Hak tambah atau ubah keluhan, atau tambah foto sesudah perbaikan | Hak tambah atau ubah keluhan, atau tambah foto sesudah perbaikan | Lulus |
| 8 | `video`, tidak | Hak tambah foto dokumentasi progres | Hak tambah foto dokumentasi progres | Lulus |

Keterangan: nomor jalur merujuk daftar jalur independen di atas; kasus uji jalur 1 sampai 8 dijalankan di Vitest dengan kode WB-F6-J1 sampai WB-F6-J8.

Seluruh 43 kasus uji jalur dasar pada keenam fungsi F1 sampai F6 lulus. Kasus uji tersebut dijalankan dengan Vitest melalui terminal dan hasil eksekusinya ditunjukkan pada Gambar 6.7. Setiap baris pada Gambar 6.7 memuat kode kasus uji, jalur yang ditempuh, dan uraian singkat kasus, sedangkan tanda centang menunjukkan bahwa kasus tersebut lulus. Pada nama kasus uji, awalan "..." menyingkat bagian awal jalur yang sama dengan jalur sebelumnya; jalur lengkapnya tercantum pada daftar jalur independen setiap fungsi. Tangkapan layar diambil dari eksekusi ulang pada 18 Desember 2026 terhadap kode akhir inkremen kedua sehingga sekaligus menunjukkan bahwa kasus uji inkremen pertama tetap lulus sesudah inkremen kedua ditambahkan.

**Gambar 6.7 Hasil eksekusi pengujian *white box* inkremen 1**

![Hasil eksekusi pengujian white box inkremen 1](Gambar/Terminal/Eksekusi white box inkremen 1.png){lebar=11.5cm}

### 6.1.3 Pengujian *Black Box*

Pengujian *black box* pada subbab 2.2.15 terdiri atas lima kelompok kasus uji, yaitu kasus uji per kebutuhan fungsional, *equivalence partitioning* atas sakelar hak peran operasional, kelas peran berhak tetap, pembatasan per perusahaan dan regresi fitur lama, serta unggah berkas dan aturan ketergantungan.

#### 6.1.3.1 Kasus Uji per Kebutuhan Fungsional

Setiap kebutuhan fungsional inkremen pertama diuji dengan sedikitnya dua kasus uji, yaitu aksi yang harus diizinkan dan aksi yang harus ditolak. Hasilnya ditunjukkan pada Tabel 6.15.

**Tabel 6.15 Hasil kasus uji per kebutuhan fungsional**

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

Keterangan: KF = kebutuhan fungsional pada Tabel 4.8; KNF = kebutuhan nonfungsional pada Tabel 4.10; KU = kode kasus uji *black box*.

#### 6.1.3.2 *Equivalence Partitioning* Sakelar Hak

Setiap sakelar hak tim teknis dan CS membentuk dua kelas ekuivalen. Kelas pertama adalah sakelar menyala, sehingga permintaan tidak boleh ditolak dengan kode 403. Kelas kedua adalah sakelar mati, sehingga permintaan harus ditolak dengan kode 403. Setiap kasus dimulai dari pengaturan awal, lalu pengawas menyalakan atau mematikan satu sakelar melalui antarmuka pengaturan hak akses, dan peran yang bersangkutan memanggil titik akhir yang mewakili fitur dan aksi tersebut. Aksi tambah, ubah, dan hapus memakai pengenal data acak sehingga permintaan yang diizinkan berakhir dengan kode 400 atau 404 tanpa mengubah data.

Setiap peran operasional memiliki 45 sakelar. Dengan dua peran dan dua kelas untuk setiap sakelar, terdapat 180 kasus uji. Hasil tim teknis dan CS sama pada setiap sakelar sehingga keduanya disajikan dalam satu tabel. Hasilnya ditunjukkan pada Tabel 6.16, dengan satu kolom untuk setiap aksi.

**Tabel 6.16 Hasil *equivalence partitioning* sakelar hak (KU-34)**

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

Seluruh 180 kasus lulus. Hasil ini menunjukkan bahwa setiap sakelar pada menu Hak Akses benar-benar ditegakkan di peladen, baik ketika hak diberikan maupun ketika hak dicabut.

#### 6.1.3.3 Kelas Peran Berhak Tetap

Pengawas, *owner*, direksi, pembeli, dan peran lama `admin` tidak diatur melalui menu Hak Akses. Hak setiap peran ini diuji terhadap 45 pasangan fitur dan aksi yang sama dengan KU-34 sehingga terdapat 225 kelas. Nilai yang diharapkan diturunkan dari rancangan pada subbab 5.1.2.1, bukan dari kode. Hasilnya ditunjukkan pada Tabel 6.17.

**Tabel 6.17 Hasil pengujian kelas peran berhak tetap (KU-35)**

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

Pembeli dapat menambah dan mengubah keluhan karena pembeli mengajukan keluhan atas unitnya sendiri melalui aplikasi pembeli. Pada sistem lama, atribut foto sesudah perbaikan berada pada titik akhir pengubahan keluhan yang sama, dan hak peran pembeli atas titik akhir tersebut dipertahankan tanpa perubahan sesuai batasan pada subbab 1.5 serta KNF-03. Teknik *boundary value analysis* direncanakan untuk batas masa simpan data terhapus. Masukan tersebut baru ada pada inkremen kedua sehingga teknik ini belum dipakai pada inkremen pertama.

#### 6.1.3.4 Pembatasan per Perusahaan dan Regresi

Pembatasan per perusahaan berasal dari sistem lama dan harus tetap berlaku sesudah pemeriksaan hak aksi ditambahkan. Fungsi lama, termasuk antarmuka yang dibaca aplikasi pembeli, juga diuji ulang untuk memenuhi KNF-03. Hasilnya ditunjukkan pada Tabel 6.18.

**Tabel 6.18 Hasil pengujian pembatasan per perusahaan dan regresi**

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

Kelompok terakhir menguji hak unggah menurut jenis unggahan dan aturan ketergantungan antar fitur. Hasilnya ditunjukkan pada Tabel 6.19.

**Tabel 6.19 Hasil pengujian unggah berkas dan aturan ketergantungan**

| Kode | Kasus uji | Hasil |
|---|---|---|
| KU-44 | Unggah berkas diperiksa menurut jenis unggahan. Bukti pembayaran, foto dan dokumen serah terima, foto unit, dan logo proyek diizinkan bagi CS dan ditolak bagi tim teknis. Foto progres diizinkan bagi tim teknis dan ditolak bagi CS. Foto keluhan diizinkan bagi keduanya (14 kasus) | Lulus |
| KU-45 | Mematikan hak lihat kepemilikan unit mematikan seluruh hak pembayaran | Lulus |
| KU-46 | Tanpa hak lihat kepemilikan unit, daftar unit tetap tampil dengan status terjual | Lulus |
| KU-47 | Data dasar navigasi (proyek, klaster, dan unit) selalu dapat dilihat staf | Lulus |
| KU-48 | Pemegang hak tambah kepemilikan unit dapat memilih pembeli tanpa hak lihat akun pembeli | Lulus |

Keterangan: KU-44 sampai KU-48 = kode kasus uji *black box*.

Pada KU-44, berkas yang dikirim berekstensi gambar, tetapi isinya bukan gambar. Bila peran berhak, unggahan ditolak oleh pemeriksaan isi berkas dengan kode 400 sebelum dikirim ke penyimpanan. Bila peran tidak berhak, unggahan ditolak dengan kode 403. Dengan cara ini, pengujian tidak mengunggah berkas apa pun.

Selain pengujian otomatis, akibat aturan ketergantungan pada tampilan diperiksa melalui peramban. Pengawas mematikan hak lihat kepemilikan unit untuk CS, lalu sakelar pembayaran CS ikut mati dan tidak dapat dinyalakan sebelum hak lihat kepemilikan unit dinyalakan kembali. Sesudah disimpan, daftar unit pada Proyek A02 Blok A yang dibuka CS tetap memuat 21 unit dengan 16 unit berstatus terjual, sedangkan tab penugasan pada detail unit tidak tampil. Pemeriksaan ini tidak menemukan permintaan yang ditolak di luar bagian yang memang disembunyikan.

Kasus uji *black box* inkremen pertama dijalankan dengan Vitest melalui terminal dari dua berkas uji, yaitu berkas kasus uji per kebutuhan fungsional (33 kasus) dan berkas kasus uji sakelar hak, peran berhak tetap, pembatasan per perusahaan, regresi, serta unggah berkas (433 kasus). Hasil eksekusinya ditunjukkan pada Gambar 6.8. Opsi `--silent` dan saringan baris dipakai agar terminal hanya menampilkan ringkasan setiap berkas dan jumlah kasus uji karena peladen mencetak *log* untuk setiap permintaan sehingga rincian kasus tertutup oleh *log* tersebut. Seluruh 466 kasus uji lulus.

**Gambar 6.8 Hasil eksekusi pengujian *black box* inkremen 1**

![Hasil eksekusi pengujian black box inkremen 1](Gambar/Terminal/Eksekusi black box inkremen 1.png){lebar=13cm}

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

### 6.2.1 Lingkungan dan Ringkasan Hasil

Pengujian inkremen kedua dijalankan pada lingkungan uji yang sama dengan inkremen pertama, dengan basis data yang sudah menjalankan migrasi inkremen kedua. Pengujian *white box* F7, F9, dan F10 dijalankan langsung pada basis data karena keputusan F7 berada di dalam *trigger* basis data. Setiap kasus berjalan di dalam transaksi yang dibatalkan di akhir kasus sehingga data dan catatan *log* aktivitas tidak berubah. F8 diuji tanpa basis data. Pengujian *black box* memanggil antarmuka pemrograman aplikasi dengan token pengawas, tim teknis, dan CS. Data yang dihapus oleh kasus uji dipulihkan kembali sesudahnya. Seluruh kasus uji inkremen pertama dijalankan ulang sebagai regresi. Ringkasan hasil pengujian ditunjukkan pada Tabel 6.20.

**Tabel 6.20 Ringkasan hasil pengujian inkremen 2**

| Pengujian | Cakupan | Kasus uji | Lulus | Gagal |
|---|---|---|---|---|
| *White box* | Jalur dasar empat fungsi pembentukan catatan *log* aktivitas dan pemulihan data terhapus | 22 | 22 | 0 |
| *Black box* | Kasus uji per kebutuhan fungsional, batas masa simpan, dan KNF-02 | 26 | 26 | 0 |
| *Black box* | Cakupan *log* aktivitas per pasangan entitas dan operasi | 41 | 41 | 0 |
| *Black box* | Regresi seluruh kasus uji inkremen 1 | 509 | 509 | 0 |
| **Jumlah** | | **598** | **598** | **0** |

Keterangan: KNF-02 = kebutuhan nonfungsional kedua pada Tabel 4.10.

Seluruh 598 kasus uji lulus pada pengujian akhir tanggal 17 Desember 2026. Dengan demikian, inkremen kedua memenuhi syarat lulus pengujian pada subbab 3.6.4.

### 6.2.2 Pengujian *White Box*

Dua fungsi inkremen kedua pada Tabel 3.3 diwujudkan oleh empat fungsi pada implementasi. Pembentukan catatan *log* aktivitas diwujudkan oleh *trigger* `pr_catat_aktivitas` (F7). Pemulihan data terhapus diwujudkan oleh `authorize` untuk hak memulihkan (F8), `ambilKelompok` untuk keberadaan data terhapus (F9), dan `pulihkan` untuk masa simpan dan pemasukan ulang data (F10). Keempat fungsi diuji dengan teknik dan aturan penyusunan graf alir yang sama dengan subbab 6.1.2. Hasil perhitungan kompleksitas siklomatis ditunjukkan pada Tabel 6.21.

**Tabel 6.21 Kompleksitas siklomatis fungsi inkremen 2 yang diuji**

| Kode | Fungsi | Keputusan yang diuji | N | E | P | V(G) | Kasus uji | Lulus |
|---|---|---|---|---|---|---|---|---|
| F7 | `pr_catat_aktivitas` | Jenis operasi, identitas baris menurut entitas, ada tidaknya nilai yang berubah, penanda kata sandi, dan penyalinan ke arsip | 19 | 26 | 8 | 9 | 9 | 9 |
| F8 | `authorize` | Pengguna ada dan berperan pengawas | 4 | 5 | 2 | 3 | 3 | 3 |
| F9 | `ambilKelompok` | Kode kelompok sah dan data terhapus ditemukan | 7 | 8 | 2 | 3 | 3 | 3 |
| F10 | `pulihkan` | Masa simpan, keberhasilan pemasukan ulang, jenis galat, dan hitung ulang progres unit | 16 | 21 | 6 | 7 | 7 | 7 |
|  | **Jumlah** |  |  |  |  |  | **22** | **22** |

Keterangan: F7 sampai F10 = kode fungsi yang diuji; N = jumlah simpul; E = jumlah sisi; P = jumlah simpul predikat; V(G) = kompleksitas siklomatis, yaitu jumlah jalur independen.

Seperti pada Tabel 6.2, kedua persamaan menghasilkan nilai V(G) yang sama pada setiap fungsi. Fungsi F8 berasal dari sistem lama, tetapi ikut diuji karena fungsi inilah yang memastikan bahwa hanya pengawas yang dapat memulihkan data. Pengujian setiap fungsi diuraikan pada subbab 6.2.2.1 sampai 6.2.2.4 dengan empat langkah yang sama seperti subbab 6.1.2.

#### 6.2.2.1 F7 `pr_catat_aktivitas`

*Trigger* `pr_catat_aktivitas` dipasang pada 14 tabel dan dijalankan basis data pada setiap penyisipan, perubahan, dan penghapusan baris. Kode fungsi ini ditunjukkan pada Algoritme 9 di subbab 5.2.3.2.

Langkah pertama adalah memetakan setiap pernyataan dan keputusan pada kode ke simpul graf alir. Pemetaan tersebut ditunjukkan pada Tabel 6.22, sedangkan graf alir yang terbentuk ditunjukkan pada Gambar 6.9. Simpul predikat, yaitu simpul yang memuat keputusan, diarsir abu-abu pada graf alir.

**Tabel 6.22 Simpul graf alir `pr_catat_aktivitas`**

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

Keterangan: kolom Baris merujuk nomor baris pada Algoritme 9; (predikat) menandai simpul keputusan.

**Gambar 6.9 Graf alir `pr_catat_aktivitas`**

![Graf alir pr_catat_aktivitas](Gambar/Graf/Gambar 6.7 Graf alir pr_catat_aktivitas.png){lebar=7.5cm}

Langkah kedua adalah menghitung kompleksitas siklomatis. Graf alir pada Gambar 6.9 terdiri atas 19 simpul, 26 sisi, dan 8 simpul predikat, yaitu simpul 1, 3, 6, 7, 10, 11, 13, dan 16. Dengan Persamaan 2.1 dan Persamaan 2.2, kompleksitas siklomatisnya dihitung sebagai berikut.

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

Langkah terakhir adalah menyusun satu kasus uji untuk setiap jalur. Kasus uji beserta hasilnya ditunjukkan pada Tabel 6.23.

**Tabel 6.23 Kasus uji jalur dasar `pr_catat_aktivitas`**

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

Keterangan: nomor jalur merujuk daftar jalur independen di atas; kasus uji jalur 1 sampai 9 dijalankan di Vitest dengan kode WB-F7-J1 sampai WB-F7-J9; KNF-06 = kebutuhan nonfungsional keenam pada Tabel 4.10.

Jalur 6 dan jalur 7 menunjukkan dua keputusan yang menentukan isi *log* aktivitas. Perubahan yang bukan tindakan pengguna tidak dicatat, sedangkan kata sandi tidak pernah tersimpan di *log* aktivitas (KNF-06). Jalur 9 menunjukkan bahwa penghapusan data yang dapat dipulihkan selalu disertai salinan arsip.

#### 6.2.2.2 F8 `authorize`

Fungsi `authorize` berasal dari sistem lama dan dipasang pada seluruh rute *log* aktivitas dan data terhapus dengan peran pengawas sebagai satu-satunya peran berhak. Kode fungsi ini ditunjukkan pada Algoritme 14.

**Algoritme 14: Fungsi authorize**

```js {baris=2}
export function authorize(...roles) {
  return async (request, reply) => {
    // request.user di-inject otomatis oleh fastifyJwt jika lolos 'authenticate'
    if (!request.user || !roles.includes(request.user.role)) {
      return reply.code(403).send({
        success: false,
        message: 'Forbidden: Insufficient privileges',
        errors: []
      });
    }
  };
}
```

Langkah pertama adalah memetakan setiap pernyataan dan keputusan pada kode ke simpul graf alir. Pemetaan tersebut ditunjukkan pada Tabel 6.24, sedangkan graf alir yang terbentuk ditunjukkan pada Gambar 6.10. Simpul predikat, yaitu simpul yang memuat keputusan, diarsir abu-abu pada graf alir.

**Tabel 6.24 Simpul graf alir `authorize`**

| Simpul | Baris | Pernyataan |
|---|---|---|
| 1 | 5 | Pengguna kosong? (predikat) |
| 2 | 5 | Peran pengguna tidak termasuk peran berhak? (predikat) |
| 3 | 6–10 | Menolak dengan kode 403 |
| 4 | 12 | Akhir, permintaan diteruskan bila tidak ditolak |

Keterangan: kolom Baris merujuk nomor baris pada Algoritme 14; (predikat) menandai simpul keputusan.

**Gambar 6.10 Graf alir `authorize`**

![Graf alir authorize](Gambar/Graf/Gambar 6.8 Graf alir authorize.png){lebar=3.7cm}

Langkah kedua adalah menghitung kompleksitas siklomatis. Graf alir pada Gambar 6.10 terdiri atas 4 simpul, 5 sisi, dan 2 simpul predikat, yaitu simpul 1 dan 2. Dengan Persamaan 2.1 dan Persamaan 2.2, kompleksitas siklomatisnya dihitung sebagai berikut.

$V(G) = E - N + 2 = 5 - 4 + 2 = 3$

$V(G) = P + 1 = 2 + 1 = 3$

Kedua persamaan menghasilkan nilai 3. Langkah ketiga adalah menentukan jalur independen. Sesuai nilai tersebut, graf alir `authorize` memiliki tiga jalur independen berikut.

1. Jalur 1: 1-3-4
2. Jalur 2: 1-2-3-4
3. Jalur 3: 1-2-4

Langkah terakhir adalah menyusun satu kasus uji untuk setiap jalur. Kasus uji beserta hasilnya ditunjukkan pada Tabel 6.25.

**Tabel 6.25 Kasus uji jalur dasar `authorize`**

| Jalur | Masukan | Hasil yang diharapkan | Hasil yang didapatkan | Status |
|---|---|---|---|---|
| 1 | Permintaan tanpa pengguna | Ditolak 403 | Ditolak 403 | Lulus |
| 2 | Pengguna berperan CS | Ditolak 403 | Ditolak 403 | Lulus |
| 3 | Pengguna berperan pengawas | Diteruskan | Diteruskan | Lulus |

Keterangan: nomor jalur merujuk daftar jalur independen di atas; kasus uji jalur 1 sampai 3 dijalankan di Vitest dengan kode WB-F8-J1 sampai WB-F8-J3; 403 = kode status HTTP untuk permintaan yang ditolak karena tidak berhak.

#### 6.2.2.3 F9 `ambilKelompok`

Fungsi `ambilKelompok` mengambil seluruh baris satu kelompok penghapusan dari tabel arsip. Kode fungsi ini ditunjukkan pada Algoritme 15.

**Algoritme 15: Fungsi ambilKelompok**

```js {baris=211}
export const ambilKelompok = async (id) => {
  if (!/^\d+$/.test(String(id))) throw new AppError('Kelompok data terhapus tidak dikenal.', 400);
  const rows = await db.execute(sql`
    SELECT id, tabel, row_id, data, unit_id, deleted_at FROM deleted_records WHERE tx_id = ${String(id)}::bigint
  `);
  if (rows.length === 0) throw new AppError('Data terhapus tidak ditemukan atau sudah dimusnahkan.', 404);
  return rows;
};
```

Langkah pertama adalah memetakan setiap pernyataan dan keputusan pada kode ke simpul graf alir. Pemetaan tersebut ditunjukkan pada Tabel 6.26, sedangkan graf alir yang terbentuk ditunjukkan pada Gambar 6.11. Simpul predikat, yaitu simpul yang memuat keputusan, diarsir abu-abu pada graf alir.

**Tabel 6.26 Simpul graf alir `ambilKelompok`**

| Simpul | Baris | Pernyataan |
|---|---|---|
| 1 | 212 | Kode kelompok bukan bilangan? (predikat) |
| 2 | 212 | Menolak dengan kode 400 |
| 3 | 213–215 | Membaca baris kelompok dari `deleted_records` |
| 4 | 216 | Tidak ada baris? (predikat) |
| 5 | 216 | Menolak dengan kode 404 |
| 6 | 217 | Mengembalikan baris kelompok |
| 7 | 218 | Akhir |

Keterangan: kolom Baris merujuk nomor baris pada Algoritme 15; (predikat) menandai simpul keputusan.

**Gambar 6.11 Graf alir `ambilKelompok`**

![Graf alir ambilKelompok](Gambar/Graf/Gambar 6.9 Graf alir ambilKelompok.png){lebar=3.7cm}

Langkah kedua adalah menghitung kompleksitas siklomatis. Graf alir pada Gambar 6.11 terdiri atas 7 simpul, 8 sisi, dan 2 simpul predikat, yaitu simpul 1 dan 4. Dengan Persamaan 2.1 dan Persamaan 2.2, kompleksitas siklomatisnya dihitung sebagai berikut.

$V(G) = E - N + 2 = 8 - 7 + 2 = 3$

$V(G) = P + 1 = 2 + 1 = 3$

Kedua persamaan menghasilkan nilai 3. Langkah ketiga adalah menentukan jalur independen. Sesuai nilai tersebut, graf alir `ambilKelompok` memiliki tiga jalur independen berikut.

1. Jalur 1: 1-2-7
2. Jalur 2: 1-3-4-5-7
3. Jalur 3: 1-3-4-6-7

Langkah terakhir adalah menyusun satu kasus uji untuk setiap jalur. Kasus uji beserta hasilnya ditunjukkan pada Tabel 6.27.

**Tabel 6.27 Kasus uji jalur dasar `ambilKelompok`**

| Jalur | Masukan | Hasil yang diharapkan | Hasil yang didapatkan | Status |
|---|---|---|---|---|
| 1 | Kode kelompok `1 OR 1=1` | Ditolak 400 | Ditolak 400 | Lulus |
| 2 | Kode kelompok yang tidak ada | Ditolak 404 | Ditolak 404 | Lulus |
| 3 | Kode kelompok penghapusan satu progres | Satu baris arsip progres | Satu baris arsip progres | Lulus |

Keterangan: nomor jalur merujuk daftar jalur independen di atas; kasus uji jalur 1 sampai 3 dijalankan di Vitest dengan kode WB-F9-J1 sampai WB-F9-J3; 400 = kode status HTTP untuk permintaan yang isinya tidak sah; 404 = kode status HTTP untuk data yang tidak ditemukan.

#### 6.2.2.4 F10 `pulihkan`

Fungsi `pulihkan` mengembalikan satu kelompok data terhapus ke tabel asalnya. Kode fungsi ini ditunjukkan pada Algoritme 10 di subbab 5.2.3.3. Fungsi pembanding di dalam `some`, `sort`, `filter`, dan `map` tidak dihitung sebagai simpul predikat karena merupakan fungsi tersendiri yang tidak mengubah alur `pulihkan`. Sebaliknya, pemasukan ulang baris pada simpul 6 dihitung sebagai simpul predikat karena memiliki dua keluaran, yaitu kembali ke perulangan bila berhasil atau berpindah ke penanganan galat bila basis data menolak baris tersebut.

Langkah pertama adalah memetakan setiap pernyataan dan keputusan pada kode ke simpul graf alir. Pemetaan tersebut ditunjukkan pada Tabel 6.28, sedangkan graf alir yang terbentuk ditunjukkan pada Gambar 6.12. Simpul predikat, yaitu simpul yang memuat keputusan, diarsir abu-abu pada graf alir.

**Tabel 6.28 Simpul graf alir `pulihkan`**

| Simpul | Baris | Pernyataan |
|---|---|---|
| 1 | 260–262 | Mengambil kelompok dan masa simpan; menghitung batas waktu |
| 2 | 263 | Ada baris yang melewati masa simpan? (predikat) |
| 3 | 264 | Menolak dengan kode 410 |
| 4 | 267–269 | Mengurutkan baris dari induk ke anak; menandai transaksi pemulihan |
| 5 | 271 | Masih ada baris? (predikat) |
| 6 | 272–275 | Memasukkan baris dengan isi semula; berhasil? (predikat) |
| 7 | 278–279 | Mengambil kode galat; induk tidak ditemukan? (predikat) |
| 8 | 280 | Menolak dengan kode 409, induk masih terhapus |
| 9 | 282 | Identitas sudah ada? (predikat) |
| 10 | 283 | Menolak dengan kode 409, identitas sudah ada |
| 11 | 285 | Meneruskan galat lain |
| 12 | 287–291 | Melepas tanda pemulihan; menghapus kelompok dari arsip; mengumpulkan unit progres |
| 13 | 292 | Masih ada unit? (predikat) |
| 14 | 292 | Menghitung ulang persentase progres unit |
| 15 | 294–295 | Membersihkan *cache* dasbor; mengembalikan jumlah baris |
| 16 | 296 | Akhir |

Keterangan: kolom Baris merujuk nomor baris pada Algoritme 10; (predikat) menandai simpul keputusan.

**Gambar 6.12 Graf alir `pulihkan`**

![Graf alir pulihkan](Gambar/Graf/Gambar 6.10 Graf alir pulihkan.png){lebar=8cm}

Langkah kedua adalah menghitung kompleksitas siklomatis. Graf alir pada Gambar 6.12 terdiri atas 16 simpul, 21 sisi, dan 6 simpul predikat, yaitu simpul 2, 5, 6, 7, 9, dan 13. Dengan Persamaan 2.1 dan Persamaan 2.2, kompleksitas siklomatisnya dihitung sebagai berikut.

$V(G) = E - N + 2 = 21 - 16 + 2 = 7$

$V(G) = P + 1 = 6 + 1 = 7$

Kedua persamaan menghasilkan nilai 7. Langkah ketiga adalah menentukan jalur independen. Sesuai nilai tersebut, graf alir `pulihkan` memiliki tujuh jalur independen berikut.

1. Jalur 1: 1-2-3-16
2. Jalur 2: 1-2-4-5-6-5-12-13-15-16
3. Jalur 3: 1-2-4-5-6-5-12-13-14-13-15-16
4. Jalur 4: 1-2-4-5-6-7-8-16
5. Jalur 5: 1-2-4-5-6-7-9-10-16
6. Jalur 6: 1-2-4-5-6-7-9-11-16
7. Jalur 7: 1-2-4-5-6-5-6-5-12-13-15-16

Jalur 7 menempuh siklus 5-6 lebih dari satu kali, yaitu sekali untuk setiap baris dalam kelompok, sehingga independen terhadap jalur 2. Siklus 13-14 hanya ditempuh oleh jalur 3.

Langkah terakhir adalah menyusun satu kasus uji untuk setiap jalur. Kasus uji beserta hasilnya ditunjukkan pada Tabel 6.29.

**Tabel 6.29 Kasus uji jalur dasar `pulihkan`**

| Jalur | Masukan | Hasil yang diharapkan | Hasil yang didapatkan | Status |
|---|---|---|---|---|
| 1 | Kelompok progres yang dihapus 31 hari lalu dengan masa simpan 30 hari | Ditolak 410 | Ditolak 410 | Lulus |
| 2 | Kelompok berisi satu pembayaran | Satu baris dipulihkan; total pembayaran kembali seperti sebelum dihapus; tidak ada unit yang dihitung ulang | Satu baris dipulihkan; total pembayaran kembali seperti sebelum dihapus; tidak ada unit yang dihitung ulang | Lulus |
| 3 | Kelompok berisi satu progres tanpa foto | Progres kembali dan persentase unit dihitung ulang | Progres kembali dan persentase unit dihitung ulang | Lulus |
| 4 | Kelompok pembayaran yang kepemilikan unitnya juga terhapus | Ditolak 409, induk masih terhapus | Ditolak 409, induk masih terhapus | Lulus |
| 5 | Kelompok progres yang barisnya sudah dibuat ulang | Ditolak 409, identitas sudah ada | Ditolak 409, identitas sudah ada | Lulus |
| 6 | Kelompok progres yang isi arsipnya tidak memuat tahap | Galat basis data `23502` diteruskan tanpa kode penolakan aplikasi | Galat basis data `23502` diteruskan tanpa kode penolakan aplikasi | Lulus |
| 7 | Kelompok kepemilikan unit beserta seluruh pembayarannya | Seluruh baris dipulihkan bersama; jumlah pembayaran kembali seperti semula | Seluruh baris dipulihkan bersama; jumlah pembayaran kembali seperti semula | Lulus |

Keterangan: nomor jalur merujuk daftar jalur independen di atas; kasus uji jalur 1 sampai 7 dijalankan di Vitest dengan kode WB-F10-J1 sampai WB-F10-J7; 409 = kode status HTTP untuk permintaan yang bertentangan dengan keadaan data; 410 = kode status HTTP untuk data yang sudah melewati masa simpan; `23502` = kode galat PostgreSQL untuk kolom wajib yang kosong.

Jalur 1, 4, dan 5 merupakan cabang penolakan yang menjaga keutuhan data. Data yang melewati masa simpan tidak dapat dikembalikan, data anak tidak dipulihkan tanpa induknya, dan data yang sudah ada tidak tertimpa. Pada ketiga jalur tersebut, seluruh pemasukan ulang dibatalkan karena berada di dalam satu transaksi.

Keempat fungsi diuji dengan Vitest melalui terminal dan hasil eksekusinya ditunjukkan pada Gambar 6.13. Seluruh 22 kasus uji jalur dasar lulus.

**Gambar 6.13 Hasil eksekusi pengujian *white box* inkremen 2**

![Hasil eksekusi pengujian white box inkremen 2](Gambar/Terminal/Eksekusi white box inkremen 2.png){lebar=12.5cm}

### 6.2.3 Pengujian *Black Box*

Pengujian *black box* inkremen kedua terdiri atas tiga kelompok, yaitu kasus uji per kebutuhan fungsional, kasus uji cakupan *log* aktivitas per pasangan entitas dan operasi, serta regresi seluruh kasus uji inkremen pertama.

#### 6.2.3.1 Kasus Uji per Kebutuhan Fungsional

Setiap kebutuhan fungsional KF-05 sampai KF-10 diuji dengan sedikitnya satu kasus uji. Teknik *boundary value analysis* diterapkan pada masukan masa simpan data terhapus yang dibatasi 1 sampai 365 hari, sedangkan KNF-02 diuji dengan menggagalkan proses di tengah permintaan. Hasilnya ditunjukkan pada Tabel 6.30.

**Tabel 6.30 Hasil kasus uji per kebutuhan inkremen 2**

| Kebutuhan | Kode | Kasus uji | Hasil |
|---|---|---|---|
| KF-05 | KU-49 | Perubahan progres oleh tim teknis tercatat dengan pelaku, nilai lama, dan nilai baru | Lulus |
| KF-05 | KU-50 | Pembuatan pembayaran oleh CS tercatat sebagai operasi buat | Lulus |
| KF-05, KNF-06 | KU-51 | Kata sandi tidak disimpan di *log* aktivitas, hanya ditandai berubah | Lulus |
| KF-06 | KU-52 | Tidak ada rute untuk mengubah atau menghapus catatan *log* aktivitas | Lulus |
| KF-06 | KU-53 | Basis data menolak perubahan dan penghapusan langsung catatan *log* aktivitas | Lulus |
| KF-07 | KU-54 | Pengawas mencari *log* aktivitas per unit dan per pelaku (2 kasus) | Lulus |
| KF-07, KF-08 | KU-55 | Tim teknis dan CS tidak dapat membuka *log* aktivitas, data terhapus, dan pemulihan | Lulus |
| KF-08 | KU-56 | Progres yang dihapus tidak tampil dan tersimpan bersama fotonya | Lulus |
| KF-08 | KU-57 | Pengawas melihat data terhapus beserta pelaku dan sisa masa simpan | Lulus |
| KF-09 | KU-58 | Pemulihan mengembalikan progres, fotonya, dan persentase unit | Lulus |
| KF-09 | KU-59 | Data yang masa simpannya berakhir tidak dapat dipulihkan | Lulus |
| KF-10 | KU-60 | Tugas terjadwal memusnahkan data yang melewati masa simpan | Lulus |
| KF-10 | KU-61 | Pemusnahan mengosongkan isi catatan *log* pembayaran, sedangkan pelaku dan waktu tetap | Lulus |
| KF-10 | KU-62 | Pengawas memusnahkan data sebelum masa simpan berakhir | Lulus |
| KF-08 | KU-63 | Masa simpan 0, 1, 2, 364, 365, dan 366 hari, bukan angka, dan pecahan (8 kasus), serta penolakan perubahan masa simpan oleh CS | Lulus |
| KNF-02 | KU-64 | Perubahan data dan catatan *log* aktivitas satu permintaan berada dalam satu transaksi dan batal bersama bila proses gagal (2 kasus) | Lulus |

Keterangan: KF = kebutuhan fungsional pada Tabel 4.8; KNF = kebutuhan nonfungsional pada Tabel 4.10; KU = kode kasus uji *black box*.

Pada KU-63, nilai 0 dan 366 hari, bukan angka, serta pecahan ditolak dengan kode 400, sedangkan nilai 1, 2, 364, dan 365 hari diterima. Pada KU-64, kasus pertama memeriksa bahwa catatan *log* aktivitas dan perubahan datanya memiliki nomor transaksi yang sama. Kasus kedua menggagalkan proses sesudah data diubah dan memeriksa bahwa perubahan data maupun catatannya tidak tersimpan.

#### 6.2.3.2 Cakupan *Log* Aktivitas per Pasangan Entitas dan Operasi

KF-05 diuji dengan satu kasus uji untuk setiap pasangan entitas dan operasi pada Tabel 4.9. Setiap kasus menjalankan operasi melalui antarmuka pemrograman aplikasi dengan peran yang berhak menurut matriks hak akses inkremen pertama. Sesudah operasi berjalan, catatan *log* aktivitasnya diperiksa menurut definisi catatan lengkap pada subbab 3.8. Catatan harus memuat pelaku dan perannya, waktu, dan identitas data. Selain itu, catatan pembuatan harus memuat nilai baru, catatan perubahan harus memuat nilai lama dan nilai baru, dan catatan penghapusan harus memuat nilai lama. Untuk penghapusan, data juga harus tersimpan sebagai data terhapus.

Sistem lama menolak penghapusan selama data turunannya masih ada, misalnya serah terima sebelum retensinya dihapus. Karena itu, data uji dihapus dari anak ke induk, lalu dipulihkan dari induk ke anak. Data uji dibuat baru pada perusahaan akun uji dan dimusnahkan sesudah pengujian. Hasilnya ditunjukkan pada Tabel 6.31.

**Tabel 6.31 Hasil pengujian cakupan *log* aktivitas**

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

Keterangan: ✓ lulus; – tidak berlaku (Tabel 4.9); KU = kode kasus uji *black box*. ¹ Berupa penonaktifan akun, tercatat sebagai perubahan status dari aktif menjadi nonaktif.

Seluruh 39 pasangan menghasilkan catatan *log* aktivitas yang lengkap. Dengan Persamaan 3.3, cakupan *log* aktivitas sistem sesudah pengembangan pada lingkungan uji sama dengan 39/39 × 100% = 100%. Kelompok ini juga memuat dua kasus lain. Kasus pertama memeriksa bahwa ke-39 pasangan seluruhnya telah dijalankan, dan kasus kedua (KU-104) memeriksa bahwa perubahan status jadwal oleh CS tercatat.

#### 6.2.3.3 Regresi Inkremen 1

Seluruh 509 kasus uji inkremen pertama pada subbab 6.1 dijalankan ulang sesudah migrasi inkremen kedua dan tetap lulus. Hasil ini menunjukkan bahwa pembungkus transaksi dan *trigger* pencatat tidak mengubah pemeriksaan hak akses, pembatasan per perusahaan, maupun fungsi lama yang dibaca aplikasi pembeli (KNF-03, KNF-04).

Gambar 6.14 menunjukkan eksekusi seluruh berkas uji melalui terminal sesudah inkremen kedua selesai. Eksekusi tersebut mencakup kasus uji *black box* inkremen kedua pada berkas kasus uji per kebutuhan (26 kasus) dan berkas cakupan *log* aktivitas (41 kasus), kasus uji *white box* kedua inkremen, serta seluruh kasus uji inkremen pertama sebagai regresi. Seperti pada Gambar 6.8, opsi `--silent` dan saringan baris dipakai agar hanya ringkasan setiap berkas yang tampil. Keenam berkas uji dengan 598 kasus uji lulus seluruhnya.

**Gambar 6.14 Hasil eksekusi seluruh kasus uji sesudah inkremen 2**

![Hasil eksekusi seluruh kasus uji sesudah inkremen 2](Gambar/Terminal/Eksekusi seluruh kasus uji inkremen 2.png){lebar=13cm}

### 6.2.4 Temuan dan Perbaikan

Pengujian inkremen kedua menemukan empat cacat pada hasil inkremen ini. Keempatnya diperbaiki sebelum pengujian akhir.

1. Permintaan pengubah data tertahan. Sebagian pengendali rute sistem lama mengakhiri penanganannya dengan mengembalikan objek balasan yang bersifat *thenable*. Akibatnya, penanganan baru dianggap selesai sesudah respons terkirim, padahal pengiriman respons menunggu transaksi disimpan. Pembungkus transaksi diubah agar transaksi disimpan ketika penanganan selesai atau ketika respons mulai dikirim, tergantung mana yang terjadi lebih dahulu (Algoritme 8).
2. Bentuk pertama `pr_catat_aktivitas` memeriksa jenis operasi di empat tempat terpisah dan memiliki 17 simpul predikat. Karena pemeriksaan tersebut saling bergantung, sebagian jalur dasar tidak dapat ditempuh, misalnya jalur yang menyalin baris ke arsip pada operasi ubah. Fungsi tersebut disusun ulang sehingga setiap jenis operasi ditangani pada cabangnya sendiri. Seluruh 534 kasus uji yang sudah ada sebelum penyusunan ulang tetap lulus sehingga perilaku pencatatannya tidak berubah.
3. Perubahan status jadwal secara manual tidak tercatat. Kolom status jadwal semula dianggap kolom turunan karena dihitung ulang dari progres, padahal staf juga dapat mengubahnya secara langsung. Migrasi `0007_log_status_jadwal.sql` memasang ulang *trigger* jadwal sehingga kolom tersebut dicatat. Fungsi F7 tidak berubah sehingga hasil pengujian *white box* tetap berlaku, dan perbaikan ini diuji dengan KU-104.
4. Ringkasan baris perubahan pada menu Log Aktivitas tidak bermakna. Ringkasan dibentuk dari nilai baru, padahal nilai baru pada catatan perubahan hanya memuat kolom yang berubah sehingga ringkasan progres tampil tanpa tahap dan dengan persentase 0%. Cacat ini ditemukan saat tangkapan layar Gambar 5.10 disiapkan. Ringkasan catatan perubahan diganti dengan daftar kolom yang diubah.

Pengujian juga menemukan dua cacat yang berasal dari sistem lama dan tidak berkaitan dengan inkremen ini. Pertama, pembuatan kepemilikan unit tanpa tanggal pembelian berakhir dengan galat peladen 500, bukan pesan validasi, karena skema antarmuka pemrograman membolehkan isian tersebut kosong, sedangkan kolom basis datanya wajib diisi. Kedua, pengubahan progres yang hanya mengirim sebagian isian mengembalikan tahap dan persentase progres ke nilai bawaan karena isian yang tidak dikirim diganti nilai bawaan sebelum disimpan. Cacat kedua terlihat dari catatan *log* aktivitas, yang menunjukkan tahap dan persentase ikut berubah padahal hanya catatan progres yang diubah. Panel admin selalu mengirim seluruh isian sehingga cacat ini tidak terpicu pada pemakaian biasa. Kasus uji KU-49 dan KU-64 semula hanya mengirim catatan progres sehingga setiap kali dijalankan ikut mengubah tahap dan persentase progres uji pada basis data kerja. Kedua kasus uji tersebut diubah agar mengirim isian lengkap seperti panel admin, dan progres uji dikembalikan ke nilai pada salinan 12 Oktober 2026. Kedua cacat tidak diperbaiki agar perilaku fungsi lama tidak berubah (KNF-03) dan dicatat sebagai saran pada Bab 7.

Selain cacat sistem, dua kasus uji inkremen pertama sempat gagal karena hak jadwal tim teknis dan CS pada basis data kerja tertukar. Catatan *log* aktivitas menunjukkan bahwa keadaan tersebut sudah ada sebelum pengujian sehingga yang bergeser adalah data, bukan kode. Hak dikembalikan ke pengaturan awal, lalu seluruh kasus lulus.

### 6.2.5 Kesimpulan Pengujian Inkremen 2

Pengujian inkremen kedua menghasilkan tiga temuan. Pertama, seluruh jalur independen pada fungsi pembentukan catatan *log* aktivitas dan pemulihan data terhapus berjalan sesuai harapan, termasuk cabang penolakan pemulihan. Kedua, setiap kebutuhan fungsional KF-05 sampai KF-10 terpenuhi, seluruh 39 pasangan entitas dan operasi tercatat lengkap, dan perubahan data serta catatannya berhasil atau gagal bersama (KNF-02). Ketiga, seluruh kasus uji inkremen pertama tetap lulus sehingga pengembangan inkremen kedua tidak mengubah fungsi yang sudah ada.

Pengujian ini membuktikan bahwa fungsi inkremen kedua berjalan benar terhadap rancangannya. Kesesuaian rancangan tersebut dengan kebutuhan perusahaan dinilai pada tahap evaluasi inkremen (subbab 5.2.5), sedangkan pengaruhnya terhadap keterlacakan tindakan dan pemulihan data dinilai pada analisis perbandingan (subbab 6.4).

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
