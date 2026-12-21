# LAMPIRAN G RINCIAN PENGUJIAN

Lampiran ini memuat rincian pengujian yang melengkapi ringkasan dan contoh pengujian pada Bab 6. Kode kasus uji, jalur independen, masukan, dan hasil aktual dipertahankan.

## G.1 F2 `hasPermission`

Fungsi `hasPermission` menjawab apakah suatu peran memiliki hak atas pasangan fitur dan aksi tertentu menurut tabel hak peran. Kode fungsi ini ditunjukkan pada Algoritme 9.

**Algoritme 9: Fungsi hasPermission**

```js {baris=172}
export const hasPermission = async (role, fitur, aksi) => {
  if (!FEATURE_BY_KEY[fitur] || !ACTIONS.includes(aksi)) return false;
  if (role === LEGACY_ROLE) return true;
  if (!OPERATIONAL_ROLES.includes(role)) return false;
  return (await loadPermissions())[role][fitur][aksi];
};
```

Langkah pertama adalah memetakan setiap pernyataan dan keputusan pada kode ke simpul graf alir. Pemetaan tersebut ditunjukkan pada Tabel G.1, sedangkan graf alir yang terbentuk ditunjukkan pada Gambar G.1. Simpul predikat, yaitu simpul yang memuat keputusan, diarsir abu-abu pada graf alir.

**Tabel G.1 Simpul graf alir `hasPermission`**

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

Keterangan: kolom Baris merujuk nomor baris pada Algoritme 9; (predikat) menandai simpul keputusan.

**Gambar G.1 Graf alir `hasPermission`**

![Graf alir hasPermission](Gambar/Graf/Gambar 6.2 Graf alir hasPermission.png){lebar=4.0cm}

Langkah kedua adalah menghitung kompleksitas siklomatis. Graf alir pada Gambar G.1 terdiri atas 9 simpul, 12 sisi, dan 4 simpul predikat, yaitu simpul 1, 2, 4, dan 6. Dengan Persamaan 2.1 dan Persamaan 2.2, kompleksitas siklomatisnya dihitung sebagai berikut.

$V(G) = E - N + 2 = 12 - 9 + 2 = 5$

$V(G) = P + 1 = 4 + 1 = 5$

Kedua persamaan menghasilkan nilai 5. Langkah ketiga adalah menentukan jalur independen. Sesuai nilai tersebut, graf alir `hasPermission` memiliki lima jalur independen berikut.

1. Jalur 1: 1-3-9
2. Jalur 2: 1-2-3-9
3. Jalur 3: 1-2-4-5-9
4. Jalur 4: 1-2-4-6-7-9
5. Jalur 5: 1-2-4-6-8-9

Langkah terakhir adalah menyusun satu kasus uji untuk setiap jalur. Kasus uji beserta hasilnya ditunjukkan pada Tabel G.2.

**Tabel G.2 Kasus uji jalur dasar `hasPermission`**

| Jalur | Masukan (peran, fitur, aksi) | Hasil yang diharapkan | Hasil yang didapatkan | Status |
|---|---|---|---|---|
| 1 | Tim teknis, `log_aktivitas`, lihat | `false`, fitur tidak dikenal | `false`, fitur tidak dikenal | Lulus |
| 2 | Tim teknis, `progres`, `pulihkan` | `false`, aksi tidak dikenal | `false`, aksi tidak dikenal | Lulus |
| 3 | `admin`, `pembayaran`, hapus | `true`, peran lama berhak penuh | `true`, peran lama berhak penuh | Lulus |
| 4 | Pengawas, `progres`, ubah | `false`, bukan peran operasional | `false`, bukan peran operasional | Lulus |
| 5 | Tim teknis, `pembayaran`, lihat dan tambah | `true` untuk lihat dan `false` untuk tambah, sesuai tabel hak | `true` untuk lihat dan `false` untuk tambah, sesuai tabel hak | Lulus |

Keterangan: nomor jalur merujuk daftar jalur independen di atas; kasus uji jalur 1 sampai 5 dijalankan di Vitest dengan kode WB-F2-J1 sampai WB-F2-J5.

## G.2 F3 `getTenantScope`

Fungsi `getTenantScope` menentukan saringan data menurut perusahaan dan pemilik data sesudah hak aksi staf diperiksa. Kode fungsi ini tidak dimuat karena merupakan bagian sistem lama milik perusahaan sehingga pernyataan pada setiap simpul diuraikan pada tabel simpul.

Langkah pertama adalah memetakan setiap pernyataan dan keputusan pada kode ke simpul graf alir. Pemetaan tersebut ditunjukkan pada Tabel G.3, sedangkan graf alir yang terbentuk ditunjukkan pada Gambar G.2. Simpul predikat, yaitu simpul yang memuat keputusan, diarsir abu-abu pada graf alir.

**Tabel G.3 Simpul graf alir `getTenantScope`**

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

Langkah kedua adalah menghitung kompleksitas siklomatis. Graf alir pada Gambar G.2 terdiri atas 32 simpul, 48 sisi, dan 17 simpul predikat, yaitu simpul 1, 2, 4, 5, 6, 9, 10, 11, 13, 15, 17, 19, 21, 23, 24, 27, dan 29. Dengan Persamaan 2.1 dan Persamaan 2.2, kompleksitas siklomatisnya dihitung sebagai berikut.

**Gambar G.2 Graf alir `getTenantScope`**

![Graf alir getTenantScope](Gambar/Graf/Gambar 6.3 Graf alir getTenantScope.png){lebar=7.8cm}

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

Langkah terakhir adalah menyusun satu kasus uji untuk setiap jalur. Kasus uji beserta hasilnya ditunjukkan pada Tabel G.4.

**Tabel G.4 Kasus uji jalur dasar `getTenantScope`**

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

## G.3 F4 `normalizeFeature`

Fungsi `normalizeFeature` merapikan hak satu fitur sebelum disimpan, yaitu membuang aksi yang tidak berlaku dan menyalakan hak lihat bila ada aksi tulis atau bila fitur termasuk data dasar navigasi. Kode fungsi ini ditunjukkan pada Algoritme 10.

**Algoritme 10: Fungsi normalizeFeature**

```js {baris=101}
export const normalizeFeature = (f, src = {}) => {
  const p = Object.fromEntries(ACTIONS.map((a) => [a, f.aksi.includes(a) && src[a] === true]));
  if (WRITE_ACTIONS.some((a) => p[a])) p.lihat = true;
  if (f.dasar) p.lihat = true;
  return p;
};
```

Langkah pertama adalah memetakan setiap pernyataan dan keputusan pada kode ke simpul graf alir. Pemetaan tersebut ditunjukkan pada Tabel G.5, sedangkan graf alir yang terbentuk ditunjukkan pada Gambar G.3. Simpul predikat, yaitu simpul yang memuat keputusan, diarsir abu-abu pada graf alir.

**Tabel G.5 Simpul graf alir `normalizeFeature`**

| Simpul | Baris | Pernyataan |
|---|---|---|
| 1 | 102 | Menyusun hak: hanya aksi yang berlaku pada fitur dan bernilai `true` |
| 2 | 103 | Ada aksi tambah, ubah, atau hapus yang menyala? (predikat) |
| 3 | 103 | Hak lihat dinyalakan |
| 4 | 104 | Fitur termasuk data dasar navigasi? (predikat) |
| 5 | 104 | Hak lihat dinyalakan |
| 6 | 105 | Mengembalikan hak |

Keterangan: kolom Baris merujuk nomor baris pada Algoritme 10; (predikat) menandai simpul keputusan.

**Gambar G.3 Graf alir `normalizeFeature`**

![Graf alir normalizeFeature](Gambar/Graf/Gambar 6.4 Graf alir normalizeFeature.png){lebar=3.2cm}

Langkah kedua adalah menghitung kompleksitas siklomatis. Graf alir pada Gambar G.3 terdiri atas 6 simpul, 7 sisi, dan 2 simpul predikat, yaitu simpul 2 dan 4. Dengan Persamaan 2.1 dan Persamaan 2.2, kompleksitas siklomatisnya dihitung sebagai berikut.

$V(G) = E - N + 2 = 7 - 6 + 2 = 3$

$V(G) = P + 1 = 2 + 1 = 3$

Kedua persamaan menghasilkan nilai 3. Langkah ketiga adalah menentukan jalur independen. Sesuai nilai tersebut, graf alir `normalizeFeature` memiliki tiga jalur independen berikut.

1. Jalur 1: 1-2-4-6
2. Jalur 2: 1-2-3-4-6
3. Jalur 3: 1-2-4-5-6

Langkah terakhir adalah menyusun satu kasus uji untuk setiap jalur. Kasus uji beserta hasilnya ditunjukkan pada Tabel G.6.

**Tabel G.6 Kasus uji jalur dasar `normalizeFeature`**

| Jalur | Masukan (fitur, hak) | Hasil yang diharapkan | Hasil yang didapatkan | Status |
|---|---|---|---|---|
| 1 | Progres, lihat menyala, tambah mati | Nilai dipertahankan | Nilai dipertahankan | Lulus |
| 2 | Foto sesudah perbaikan, lihat mati, tambah dan ubah menyala | Lihat dan tambah menyala; ubah dibuang karena tidak berlaku | Lihat dan tambah menyala; ubah dibuang karena tidak berlaku | Lulus |
| 3 | Klaster tanpa isian | Lihat menyala karena klaster termasuk data dasar | Lihat menyala karena klaster termasuk data dasar | Lulus |

Keterangan: nomor jalur merujuk daftar jalur independen di atas; kasus uji jalur 1 sampai 3 dijalankan di Vitest dengan kode WB-F4-J1 sampai WB-F4-J3.

## G.4 F5 `applyParentRule`

Fungsi `applyParentRule` menerapkan aturan ketergantungan 4 dan 5, yaitu hak fitur anak mengikuti hak lihat fitur induknya. Kode fungsi ini ditunjukkan pada Algoritme 11.

**Algoritme 11: Fungsi applyParentRule**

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

Langkah pertama adalah memetakan setiap pernyataan dan keputusan pada kode ke simpul graf alir. Pemetaan tersebut ditunjukkan pada Tabel G.7, sedangkan graf alir yang terbentuk ditunjukkan pada Gambar G.4. Simpul predikat, yaitu simpul yang memuat keputusan, diarsir abu-abu pada graf alir.

**Tabel G.7 Simpul graf alir `applyParentRule`**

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

Keterangan: kolom Baris merujuk nomor baris pada Algoritme 11; (predikat) menandai simpul keputusan.

**Gambar G.4 Graf alir `applyParentRule`**

![Graf alir applyParentRule](Gambar/Graf/Gambar 6.5 Graf alir applyParentRule.png){lebar=4.0cm}

Langkah kedua adalah menghitung kompleksitas siklomatis. Graf alir pada Gambar G.4 terdiri atas 10 simpul, 13 sisi, dan 4 simpul predikat, yaitu simpul 1, 3, 5, dan 7. Dengan Persamaan 2.1 dan Persamaan 2.2, kompleksitas siklomatisnya dihitung sebagai berikut.

$V(G) = E - N + 2 = 13 - 10 + 2 = 5$

$V(G) = P + 1 = 4 + 1 = 5$

Kedua persamaan menghasilkan nilai 5. Langkah ketiga adalah menentukan jalur independen. Sesuai nilai tersebut, graf alir `applyParentRule` memiliki lima jalur independen berikut.

1. Jalur 1: 1-2-10
2. Jalur 2: 1-3-5-7-9-10
3. Jalur 3: 1-3-4-5-7-9-10
4. Jalur 4: 1-3-5-6-7-8-9-10
5. Jalur 5: 1-3-5-7-8-9-10

Langkah terakhir adalah menyusun satu kasus uji untuk setiap jalur. Kasus uji beserta hasilnya ditunjukkan pada Tabel G.8.

**Tabel G.8 Kasus uji jalur dasar `applyParentRule`**

| Jalur | Masukan (fitur, hak, hak induk) | Hasil yang diharapkan | Hasil yang didapatkan | Status |
|---|---|---|---|---|
| 1 | Progres, lihat dan tambah, tanpa induk | Tidak berubah | Tidak berubah | Lulus |
| 2 | Pembayaran, lihat dan tambah, kepemilikan dapat dilihat | Tidak berubah | Tidak berubah | Lulus |
| 3 | Foto sesudah perbaikan, tambah, keluhan dapat dilihat | Lihat menyala mengikuti keluhan | Lihat menyala mengikuti keluhan | Lulus |
| 4 | Pembayaran, seluruh hak, kepemilikan tidak dapat dilihat | Seluruh hak mati | Seluruh hak mati | Lulus |
| 5 | Keluhan, lihat mati, retensi dapat dilihat | Seluruh hak mati | Seluruh hak mati | Lulus |

Keterangan: nomor jalur merujuk daftar jalur independen di atas; kasus uji jalur 1 sampai 5 dijalankan di Vitest dengan kode WB-F5-J1 sampai WB-F5-J5.

## G.5 F6 `uploadPermissionPairs`

Fungsi `uploadPermissionPairs` menentukan hak yang wajib dimiliki staf sebelum mengunggah berkas, menurut jenis unggahan. Kode fungsi ini ditunjukkan pada Algoritme 4 di subbab 5.1.2.3.

Langkah pertama adalah memetakan setiap pernyataan dan keputusan pada kode ke simpul graf alir. Pemetaan tersebut ditunjukkan pada Tabel G.9, sedangkan graf alir yang terbentuk ditunjukkan pada Gambar G.5. Simpul predikat, yaitu simpul yang memuat keputusan, diarsir abu-abu pada graf alir.

**Tabel G.9 Simpul graf alir `uploadPermissionPairs`**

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

Keterangan: kolom Baris merujuk nomor baris pada Algoritme 4; (predikat) menandai simpul keputusan.

**Gambar G.5 Graf alir `uploadPermissionPairs`**

![Graf alir uploadPermissionPairs](Gambar/Graf/Gambar 6.6 Graf alir uploadPermissionPairs.png){lebar=3.6cm}

Langkah kedua adalah menghitung kompleksitas siklomatis. Graf alir pada Gambar G.5 terdiri atas 15 simpul, 21 sisi, dan 7 simpul predikat, yaitu simpul 1, 3, 5, 6, 8, 10, dan 12. Dengan Persamaan 2.1 dan Persamaan 2.2, kompleksitas siklomatisnya dihitung sebagai berikut.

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

Langkah terakhir adalah menyusun satu kasus uji untuk setiap jalur. Kasus uji beserta hasilnya ditunjukkan pada Tabel G.10.

**Tabel G.10 Kasus uji jalur dasar `uploadPermissionPairs`**

| Jalur | Masukan | Hasil yang diharapkan | Hasil yang didapatkan | Status |
|---|---|---|---|---|
| 1 | `foto`, ya | Hak tambah foto dokumentasi progres | Hak tambah foto dokumentasi progres | Lulus |
| 2 | `foto`, tidak (bukti pembayaran) | Hak tambah atau ubah pembayaran | Hak tambah atau ubah pembayaran | Lulus |
| 3 | `handover`, tidak | Hak tambah atau ubah serah terima | Hak tambah atau ubah serah terima | Lulus |
| 4 | `dokumen`, tidak | Hak tambah atau ubah serah terima | Hak tambah atau ubah serah terima | Lulus |
| 5 | `unit`, tidak | Hak tambah atau ubah unit | Hak tambah atau ubah unit | Lulus |
| 6 | `logo`, tidak | Hak ubah data proyek | Hak ubah data proyek | Lulus |
| 7 | `retention`, tidak | Hak tambah atau ubah keluhan, atau tambah foto sesudah perbaikan | Hak tambah atau ubah keluhan, atau tambah foto sesudah perbaikan | Lulus |
| 8 | `video`, tidak | Hak tambah foto dokumentasi progres | Hak tambah foto dokumentasi progres | Lulus |

Keterangan: nomor jalur merujuk daftar jalur independen di atas; kasus uji jalur 1 sampai 8 dijalankan di Vitest dengan kode WB-F6-J1 sampai WB-F6-J8; masukan = jenis unggahan dan status melekat pada progres.

## G.6 F8 `authorize`

Fungsi `authorize` berasal dari sistem lama dan dipasang pada seluruh rute *log* aktivitas dan data terhapus dengan peran pengawas sebagai satu-satunya peran berhak. Kode fungsi ini ditunjukkan pada Algoritme 12.

**Algoritme 12: Fungsi authorize**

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

Langkah pertama adalah memetakan setiap pernyataan dan keputusan pada kode ke simpul graf alir. Pemetaan tersebut ditunjukkan pada Tabel G.11, sedangkan graf alir yang terbentuk ditunjukkan pada Gambar G.6. Simpul predikat, yaitu simpul yang memuat keputusan, diarsir abu-abu pada graf alir.

**Tabel G.11 Simpul graf alir `authorize`**

| Simpul | Baris | Pernyataan |
|---|---|---|
| 1 | 5 | Pengguna kosong? (predikat) |
| 2 | 5 | Peran pengguna tidak termasuk peran berhak? (predikat) |
| 3 | 6–10 | Menolak dengan kode 403 |
| 4 | 12 | Akhir, permintaan diteruskan bila tidak ditolak |

Keterangan: kolom Baris merujuk nomor baris pada Algoritme 12; (predikat) menandai simpul keputusan.

**Gambar G.6 Graf alir `authorize`**

![Graf alir authorize](Gambar/Graf/Gambar 6.8 Graf alir authorize.png){lebar=2.5cm}

Langkah kedua adalah menghitung kompleksitas siklomatis. Graf alir pada Gambar G.6 terdiri atas 4 simpul, 5 sisi, dan 2 simpul predikat, yaitu simpul 1 dan 2. Dengan Persamaan 2.1 dan Persamaan 2.2, kompleksitas siklomatisnya dihitung sebagai berikut.

$V(G) = E - N + 2 = 5 - 4 + 2 = 3$

$V(G) = P + 1 = 2 + 1 = 3$

Kedua persamaan menghasilkan nilai 3. Langkah ketiga adalah menentukan jalur independen. Sesuai nilai tersebut, graf alir `authorize` memiliki tiga jalur independen berikut.

1. Jalur 1: 1-3-4
2. Jalur 2: 1-2-3-4
3. Jalur 3: 1-2-4

Langkah terakhir adalah menyusun satu kasus uji untuk setiap jalur. Kasus uji beserta hasilnya ditunjukkan pada Tabel G.12.

**Tabel G.12 Kasus uji jalur dasar `authorize`**

| Jalur | Masukan | Hasil yang diharapkan | Hasil yang didapatkan | Status |
|---|---|---|---|---|
| 1 | Permintaan tanpa pengguna | Ditolak 403 | Ditolak 403 | Lulus |
| 2 | Pengguna berperan CS | Ditolak 403 | Ditolak 403 | Lulus |
| 3 | Pengguna berperan pengawas | Diteruskan | Diteruskan | Lulus |

Keterangan: nomor jalur merujuk daftar jalur independen di atas; kasus uji jalur 1 sampai 3 dijalankan di Vitest dengan kode WB-F8-J1 sampai WB-F8-J3; 403 = kode status HTTP untuk permintaan yang ditolak karena tidak berhak.

## G.7 F9 `ambilKelompok`

Fungsi `ambilKelompok` mengambil seluruh baris satu kelompok penghapusan dari tabel arsip. Kode fungsi ini ditunjukkan pada Algoritme 13.

**Algoritme 13: Fungsi ambilKelompok**

```js {baris=241}
export const ambilKelompok = async (id) => {
  if (!/^\d+$/.test(String(id))) throw new AppError('Kelompok data terhapus tidak dikenal.', 400);
  const rows = await db.execute(sql`
    SELECT id, tabel, row_id, data, unit_id, deleted_at FROM deleted_records WHERE tx_id = ${String(id)}::bigint
  `);
  if (rows.length === 0) throw new AppError('Data terhapus tidak ditemukan atau sudah dimusnahkan.', 404);
  return rows;
};
```

Langkah pertama adalah memetakan setiap pernyataan dan keputusan pada kode ke simpul graf alir. Pemetaan tersebut ditunjukkan pada Tabel G.13, sedangkan graf alir yang terbentuk ditunjukkan pada Gambar G.7. Simpul predikat, yaitu simpul yang memuat keputusan, diarsir abu-abu pada graf alir.

**Tabel G.13 Simpul graf alir `ambilKelompok`**

| Simpul | Baris | Pernyataan |
|---|---|---|
| 1 | 242 | Kode kelompok bukan bilangan? (predikat) |
| 2 | 242 | Menolak dengan kode 400 |
| 3 | 243–245 | Membaca baris kelompok dari `deleted_records` |
| 4 | 246 | Tidak ada baris? (predikat) |
| 5 | 246 | Menolak dengan kode 404 |
| 6 | 247 | Mengembalikan baris kelompok |
| 7 | 248 | Akhir |

Keterangan: kolom Baris merujuk nomor baris pada Algoritme 13; (predikat) menandai simpul keputusan.

**Gambar G.7 Graf alir `ambilKelompok`**

![Graf alir ambilKelompok](Gambar/Graf/Gambar 6.9 Graf alir ambilKelompok.png){lebar=3.0cm}

Langkah kedua adalah menghitung kompleksitas siklomatis. Graf alir pada Gambar G.7 terdiri atas 7 simpul, 8 sisi, dan 2 simpul predikat, yaitu simpul 1 dan 4. Dengan Persamaan 2.1 dan Persamaan 2.2, kompleksitas siklomatisnya dihitung sebagai berikut.

$V(G) = E - N + 2 = 8 - 7 + 2 = 3$

$V(G) = P + 1 = 2 + 1 = 3$

Kedua persamaan menghasilkan nilai 3. Langkah ketiga adalah menentukan jalur independen. Sesuai nilai tersebut, graf alir `ambilKelompok` memiliki tiga jalur independen berikut.

1. Jalur 1: 1-2-7
2. Jalur 2: 1-3-4-5-7
3. Jalur 3: 1-3-4-6-7

Langkah terakhir adalah menyusun satu kasus uji untuk setiap jalur. Kasus uji beserta hasilnya ditunjukkan pada Tabel G.14.

**Tabel G.14 Kasus uji jalur dasar `ambilKelompok`**

| Jalur | Masukan | Hasil yang diharapkan | Hasil yang didapatkan | Status |
|---|---|---|---|---|
| 1 | Kode kelompok `1 OR 1=1` | Ditolak 400 | Ditolak 400 | Lulus |
| 2 | Kode kelompok yang tidak ada | Ditolak 404 | Ditolak 404 | Lulus |
| 3 | Kode kelompok penghapusan satu progres | Satu baris arsip progres | Satu baris arsip progres | Lulus |

Keterangan: nomor jalur merujuk daftar jalur independen di atas; kasus uji jalur 1 sampai 3 dijalankan di Vitest dengan kode WB-F9-J1 sampai WB-F9-J3; 400 = kode status HTTP untuk permintaan yang isinya tidak sah; 404 = kode status HTTP untuk data yang tidak ditemukan.

## G.8 F10 `pulihkan`

Fungsi `pulihkan` mengembalikan satu kelompok data terhapus ke tabel asalnya. Kode fungsi ini ditunjukkan pada Algoritme 8 di subbab 5.2.2.3. Fungsi pembanding di dalam `some`, `sort`, `filter`, dan `map` tidak dihitung sebagai simpul predikat karena merupakan fungsi tersendiri yang tidak mengubah alur `pulihkan`. Sebaliknya, pemasukan ulang baris pada simpul 6 dihitung sebagai simpul predikat karena memiliki dua keluaran, yaitu kembali ke perulangan bila berhasil atau berpindah ke penanganan galat bila basis data menolak baris tersebut.

Langkah pertama adalah memetakan setiap pernyataan dan keputusan pada kode ke simpul graf alir. Pemetaan tersebut ditunjukkan pada Tabel G.15, sedangkan graf alir yang terbentuk ditunjukkan pada Gambar G.8. Simpul predikat, yaitu simpul yang memuat keputusan, diarsir abu-abu pada graf alir.

**Tabel G.15 Simpul graf alir `pulihkan`**

| Simpul | Baris | Pernyataan |
|---|---|---|
| 1 | 290–292 | Mengambil kelompok dan masa simpan; menghitung batas waktu |
| 2 | 293 | Ada baris yang melewati masa simpan? (predikat) |
| 3 | 294 | Menolak dengan kode 410 |
| 4 | 297–299 | Mengurutkan baris dari induk ke anak; menandai transaksi pemulihan |
| 5 | 301 | Masih ada baris? (predikat) |
| 6 | 302–305 | Memasukkan baris dengan isi semula; berhasil? (predikat) |
| 7 | 308–309 | Mengambil kode galat; induk tidak ditemukan? (predikat) |
| 8 | 310 | Menolak dengan kode 409, induk masih terhapus |
| 9 | 312 | Identitas sudah ada? (predikat) |
| 10 | 313 | Menolak dengan kode 409, identitas sudah ada |
| 11 | 315 | Meneruskan galat lain |
| 12 | 317–321 | Melepas tanda pemulihan; menghapus kelompok dari arsip; mengumpulkan unit progres |
| 13 | 322 | Masih ada unit? (predikat) |
| 14 | 322 | Menghitung ulang persentase progres unit |
| 15 | 324–325 | Membersihkan *cache* dasbor; mengembalikan jumlah baris |
| 16 | 326 | Akhir |

Keterangan: kolom Baris merujuk nomor baris pada Algoritme 8; (predikat) menandai simpul keputusan.

**Gambar G.8 Graf alir `pulihkan`**

![Graf alir pulihkan](Gambar/Graf/Gambar 6.10 Graf alir pulihkan.png){lebar=7.2cm}

Langkah kedua adalah menghitung kompleksitas siklomatis. Graf alir pada Gambar G.8 terdiri atas 16 simpul, 21 sisi, dan 6 simpul predikat, yaitu simpul 2, 5, 6, 7, 9, dan 13. Dengan Persamaan 2.1 dan Persamaan 2.2, kompleksitas siklomatisnya dihitung sebagai berikut.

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

Langkah terakhir adalah menyusun satu kasus uji untuk setiap jalur. Kasus uji beserta hasilnya ditunjukkan pada Tabel G.16.

**Tabel G.16 Kasus uji jalur dasar `pulihkan`**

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

## G.9 Rincian kasus uji fungsional inkremen 1

**Tabel G.17 Hasil kasus uji per kebutuhan fungsional**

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

Keterangan: KF = kebutuhan fungsional pada Tabel 4.8 dan Tabel 4.13; KNF = kebutuhan nonfungsional pada Tabel 4.23; KU = kode kasus uji *black box*.

## G.10 Rincian kasus uji fungsional inkremen 2

**Tabel G.18 Hasil kasus uji per kebutuhan inkremen 2**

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
| KF-08 | KU-60 | Tugas terjadwal memusnahkan data yang melewati masa simpan | Lulus |
| KF-10 | KU-61 | Pemusnahan mengosongkan isi catatan *log* pembayaran, sedangkan pelaku dan waktu tetap | Lulus |
| KF-10 | KU-62 | Pengawas memusnahkan data sebelum masa simpan berakhir | Lulus |
| KF-08 | KU-63 | Masa simpan 0, 1, 2, 364, 365, dan 366 hari, bukan angka, dan pecahan (8 kasus), serta penolakan perubahan masa simpan oleh CS | Lulus |
| KNF-02 | KU-64 | Perubahan data dan catatan *log* aktivitas satu permintaan berada dalam satu transaksi dan batal bersama bila proses gagal (2 kasus) | Lulus |

Keterangan: KF = kebutuhan fungsional pada Tabel 4.8 dan Tabel 4.13; KNF = kebutuhan nonfungsional pada Tabel 4.23; KU = kode kasus uji *black box*.

## G.11 Kode Pelengkap Implementasi

Kode pembentukan tabel hak peran dan penguncian sakelar antarmuka dipindahkan dari Bab 5. Keduanya menjelaskan implementasi pendukung KF-03 tanpa mengulang rancangan skema dan perilaku utama pada Bab 5.

**Algoritme 14: Tabel hak peran**

```sql {baris=35}
CREATE TABLE IF NOT EXISTS public.role_permissions (
    role        varchar(50) NOT NULL,
    fitur       varchar(50) NOT NULL,
    lihat       boolean     NOT NULL DEFAULT false,
    tambah      boolean     NOT NULL DEFAULT false,
    ubah        boolean     NOT NULL DEFAULT false,
    hapus       boolean     NOT NULL DEFAULT false,
    updated_by  uuid REFERENCES public.users(id) ON DELETE SET NULL,
    updated_at  timestamp   NOT NULL DEFAULT now(),
    CONSTRAINT role_permissions_pkey PRIMARY KEY (role, fitur),
    CONSTRAINT role_permissions_role_check
        CHECK (role IN ('tim_teknis', 'cs')),
    CONSTRAINT role_permissions_fitur_check
        CHECK (fitur IN ('progres', 'foto_progres', 'jadwal', 'kepemilikan', 'pembayaran',
                         'data_proyek', 'klaster', 'unit',
                         'serah_terima', 'retensi', 'keluhan', 'foto_perbaikan',
                         'akun_pembeli'))
);
```

**Algoritme 15: Sakelar hak yang terkunci oleh fitur induk**

```jsx {baris=133}
    const induk = f.induk ? featureByKey[f.induk] : null;
    const lockedByParent = induk && !draft[r.key][induk.key].lihat;
    return (
      <td key={key} className={cls}>
        <input
          type="checkbox"
          aria-label={`${r.label} ${ACTION_LABELS[aksi]} ${f.label}`}
          title={lockedByParent ? `Nyalakan Lihat ${induk.label} lebih dahulu` : undefined}
          className="w-4 h-4 accent-indigo-600 cursor-pointer disabled:cursor-not-allowed disabled:opacity-40"
          checked={value}
          disabled={lockedByParent}
          onChange={() => toggle(r.key, f.key, aksi)}
        />
      </td>
    );
```

