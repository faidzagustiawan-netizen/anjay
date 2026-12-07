# Hasil Pengujian Inkremen 1

<!-- Bahan Bab 6 subbab pengujian inkremen 1. Dihasilkan dari keluaran Vitest pada 2026-12-01,
sesudah matriks hak akses diperinci menjadi 13 fitur x lihat/tambah/ubah/hapus
(Analisis/Rancangan Matriks Hak Akses Rinci.md). Log lengkap: "Log Vitest Inkremen 1.txt"
di folder yang sama. Kode uji: Sistem/backend/tests/. -->

## 1. Ringkasan

Pengujian inkremen 1 terdiri atas pengujian *white box* dan pengujian *black box* sesuai subbab 3.6.4. Seluruh kasus uji dijalankan otomatis dengan Vitest sehingga status lulus atau gagal ditentukan oleh pelari uji.

| Pengujian | Berkas uji | Kasus uji | Lulus | Gagal |
|---|---|---|---|---|
| *White box* (jalur dasar) | `inkremen1-whitebox.test.js` | 43 | 43 | 0 |
| *Black box* per kebutuhan fungsional | `inkremen1-hak-akses.test.js` | 33 | 33 | 0 |
| *Black box* saklar hak, peran hak tetap, pembatasan perusahaan, regresi, unggah, dan aturan ketergantungan | `inkremen1-blackbox.test.js` | 433 | 433 | 0 |
| **Jumlah** | | **509** | **509** | **0** |

Lingkungan pengujian adalah sebagai berikut.

1. Node.js 25.5.0, Vitest 3.2.6, Fastify 5.8, dan PostgreSQL 18 di laptop peneliti.
2. Basis data `podorukuntrack_dev`, yaitu salinan 12 Oktober 2026 yang data pribadinya sudah disamarkan, dengan migrasi `0004_role_permissions.sql` dan `0005_role_permissions_rinci.sql` serta akun uji `uji.lokal`, `uji.teknis`, dan `uji.cs`.
3. Uji *white box* memakai basis data tiruan sehingga hanya bergantung pada kode. Uji *black box* memanggil antarmuka pemrograman aplikasi melalui `app.inject` dengan token setiap peran.
4. Berkas uji dijalankan berurutan (`vitest.config.js`) karena sebagian kasus mengubah hak peran sementara. Hak peran dikembalikan ke pengaturan awal sesudah setiap kasus.

Inkremen 1 dinyatakan lulus pengujian karena seluruh kasus uji *white box* dan *black box* lulus.

## 2. Pengujian *white box*

Fungsi pemeriksaan hak akses (Tabel 3.3) diwujudkan oleh enam fungsi. Pengujian memakai teknik jalur dasar: graf alir digambar dari kode, kompleksitas siklomatis dihitung dengan Persamaan 2.1 dan diperiksa dengan Persamaan 2.2, lalu satu kasus uji disusun untuk setiap jalur independen.

| Fungsi | Berkas | Keputusan yang diuji | N | E | P | V(G) = E − N + 2 | V(G) = P + 1 |
|---|---|---|---|---|---|---|---|
| F1 `authorizeFeature` (penangan) | `src/shared/utils/permissions.js` baris 202–208 | Peran ada; peran berhak tetap; peran operasional berhak atas fitur dan aksi | 8 | 10 | 3 | 4 | 4 |
| F2 `hasPermission` | `src/shared/utils/permissions.js` baris 172–177 | Fitur dan aksi dikenal; peran lama; peran operasional | 9 | 12 | 4 | 5 | 5 |
| F3 `getTenantScope` | `src/shared/utils/scopes.js` baris 14–124 | Data berada pada perusahaan pengguna (staf); data milik pembeli; pengecualian perusahaan penguji (pengawas dan owner) | 32 | 48 | 17 | 18 | 18 |
| F4 `normalizeFeature` | `src/shared/utils/permissions.js` baris 101–106 | Aturan ketergantungan 1–3: aksi tak berlaku dibuang; tambah, ubah, atau hapus menyalakan lihat; data dasar selalu dapat dilihat | 6 | 7 | 2 | 3 | 3 |
| F5 `applyParentRule` | `src/shared/utils/permissions.js` baris 109–116 | Aturan ketergantungan 4–5: fitur anak dibatasi lihat fitur induk; foto sesudah perbaikan mengikuti keluhan | 10 | 13 | 4 | 5 | 5 |
| F6 `uploadPermissionPairs` | `src/shared/utils/permissions.js` baris 237–248 | Hak unggah menurut tujuan unggahan (jenis berkas) | 15 | 21 | 7 | 8 | 8 |

Kondisi majemuk (`||` dan `&&` di dalam `if`) dipecah menjadi simpul predikat tersendiri. Operator `||` atau `??` yang hanya memilih nilai bawaan tidak dihitung sebagai predikat karena tidak mengubah alur. Pernyataan `switch` diperlakukan sebagai rangkaian perbandingan, satu predikat untuk setiap label `case`.

### 2.1 F1 `authorizeFeature`

| Simpul | Baris | Pernyataan |
|---|---|---|
| 1 | 203–204 | `role = request.user?.role`; `if (!role)` (predikat) |
| 2 | 204 | tolak 403 "Insufficient privileges" |
| 3 | 205 | `if (alsoRoles.includes(role))` (predikat) |
| 4 | 205 | `return` (diteruskan) |
| 5 | 206 | `if (await hasPermission(role, fitur, aksi))` (predikat) |
| 6 | 206 | `return` (diteruskan) |
| 7 | 207 | tolak 403 "Peran Anda tidak memiliki hak …" |
| 8 | 208 | akhir |

```mermaid
flowchart TD
  1((1)) -->|tanpa peran| 2((2))
  1 -->|ada peran| 3((3))
  3 -->|hak tetap| 4((4))
  3 -->|bukan| 5((5))
  5 -->|berhak| 6((6))
  5 -->|tidak| 7((7))
  2 --> 8((8))
  4 --> 8
  6 --> 8
  7 --> 8
```

| Kode | Jalur | Masukan | Hasil yang diharapkan | Hasil |
|---|---|---|---|---|
| WB-F1-J1 | 1-2-8 | `request.user` kosong | 403 "Forbidden: Insufficient privileges" | Lulus |
| WB-F1-J2 | 1-3-4-8 | `super_admin`, progres lihat, `alsoRoles` memuat `super_admin` | Diteruskan, tanpa 403 | Lulus |
| WB-F1-J3 | 1-3-5-6-8 | `tim_teknis`, progres hapus | Diteruskan, tanpa 403 | Lulus |
| WB-F1-J4 | 1-3-5-7-8 | `cs`, progres hapus | 403 "Peran Anda tidak memiliki hak menghapus progres pembangunan.", kode `FORBIDDEN_PERMISSION` | Lulus |

### 2.2 F2 `hasPermission`

| Simpul | Baris | Pernyataan |
|---|---|---|
| 1 | 173 | `!FEATURE_BY_KEY[fitur]` (predikat) |
| 2 | 173 | `!ACTIONS.includes(aksi)` (predikat) |
| 3 | 173 | `return false` |
| 4 | 174 | `role === LEGACY_ROLE` (predikat) |
| 5 | 174 | `return true` |
| 6 | 175 | `!OPERATIONAL_ROLES.includes(role)` (predikat) |
| 7 | 175 | `return false` |
| 8 | 176 | `return (await loadPermissions())[role][fitur][aksi]` |
| 9 | 177 | akhir |

```mermaid
flowchart TD
  1((1)) -->|fitur tak dikenal| 3((3))
  1 -->|dikenal| 2((2))
  2 -->|aksi tak dikenal| 3
  2 -->|dikenal| 4((4))
  4 -->|admin| 5((5))
  4 -->|bukan| 6((6))
  6 -->|bukan operasional| 7((7))
  6 -->|operasional| 8((8))
  3 --> 9((9))
  5 --> 9
  7 --> 9
  8 --> 9
```

| Kode | Jalur | Masukan (peran, fitur, aksi) | Hasil yang diharapkan | Hasil |
|---|---|---|---|---|
| WB-F2-J1 | 1-3-9 | `tim_teknis`, `log_aktivitas`, lihat | `false` | Lulus |
| WB-F2-J2 | 1-2-3-9 | `tim_teknis`, `progres`, `pulihkan` | `false` | Lulus |
| WB-F2-J3 | 1-2-4-5-9 | `admin`, `pembayaran`, hapus | `true` | Lulus |
| WB-F2-J4 | 1-2-4-6-7-9 | `super_admin`, `progres`, ubah | `false` | Lulus |
| WB-F2-J5 | 1-2-4-6-8-9 | `tim_teknis`, `pembayaran`, lihat dan tambah | `true` dan `false`, sesuai tabel hak | Lulus |

### 2.3 F3 `getTenantScope`

| Simpul | Baris | Pernyataan |
|---|---|---|
| 1 | 18 | `!user` (predikat) |
| 2 | 18 | `!user.role` (predikat) |
| 3 | 19 | `return sql\`false\`` |
| 4 | 24 | `role === 'super_admin'` (predikat) |
| 5 | 24 | `role === 'owner'` (predikat) |
| 6 | 29–30 | `companyCol = …`; `if (!companyCol)` (predikat) |
| 7 | 30 | `return undefined` |
| 8 | 32 | `return notTestCompany(…)` |
| 9 | 37 | `role === 'customer'` (predikat) |
| 10 | 39–42 | `userId` terisi (bagian pertama `isValidUserId`) (predikat) |
| 11 | 40–42 | `UUID_REGEX.test(userId)` (predikat) |
| 12 | 43 | `return sql\`false\`` |
| 13 | 48 | `table.userId` (predikat) |
| 14 | 49–52 | saring `user_id` |
| 15 | 57 | `table.unitId` (predikat) |
| 16 | 58–60 | saring unit milik pembeli |
| 17 | 65 | `table.assignmentId` (predikat) |
| 18 | 66–68 | saring kepemilikan pembeli |
| 19 | 72 | `table.namaProyek` (predikat) |
| 20 | 73–79 | saring proyek unit pembeli |
| 21 | 83 | `table.namaCluster` (predikat) |
| 22 | 84–89 | saring klaster unit pembeli |
| 23 | 92–96 | `!userCompanyId` (predikat) |
| 24 | 96 | `!tableCompanyCol` (predikat) |
| 25 | 97 | `return undefined` |
| 26 | 101–104 | saring `company_id` pembeli |
| 27 | 108–110 | `!tableCompanyCol` staf (predikat) |
| 28 | 111 | `return undefined` |
| 29 | 114–116 | `!userCompanyId` staf (predikat) |
| 30 | 117 | `return sql\`false\`` |
| 31 | 120–123 | saring `company_id` staf |
| 32 | 124 | akhir |

```mermaid
flowchart TD
  1((1)) -->|tanpa pengguna| 3((3))
  1 --> 2((2))
  2 -->|tanpa peran| 3
  2 --> 4((4))
  4 -->|super_admin| 6((6))
  4 --> 5((5))
  5 -->|owner| 6
  5 --> 9((9))
  6 -->|tanpa kolom| 7((7))
  6 --> 8((8))
  9 -->|customer| 10((10))
  9 -->|staf| 27((27))
  10 -->|id kosong| 12((12))
  10 --> 11((11))
  11 -->|bukan UUID| 12
  11 --> 13((13))
  13 -->|ya| 14((14))
  13 --> 15((15))
  15 -->|ya| 16((16))
  15 --> 17((17))
  17 -->|ya| 18((18))
  17 --> 19((19))
  19 -->|ya| 20((20))
  19 --> 21((21))
  21 -->|ya| 22((22))
  21 --> 23((23))
  23 -->|tanpa perusahaan| 25((25))
  23 --> 24((24))
  24 -->|tanpa kolom| 25
  24 --> 26((26))
  27 -->|tanpa kolom| 28((28))
  27 --> 29((29))
  29 -->|tanpa perusahaan| 30((30))
  29 --> 31((31))
  3 --> 32((32))
  7 --> 32
  8 --> 32
  12 --> 32
  14 --> 32
  16 --> 32
  18 --> 32
  20 --> 32
  22 --> 32
  25 --> 32
  26 --> 32
  28 --> 32
  30 --> 32
  31 --> 32
```

Setiap jalur berakhir di simpul 32. Awalan "…" pada kolom jalur mengikuti jalur sebelumnya sampai simpul yang disebut pertama.

| Kode | Jalur | Masukan | Hasil yang diharapkan | Hasil |
|---|---|---|---|---|
| WB-F3-J1 | 1-3 | pengguna kosong | `false` | Lulus |
| WB-F3-J2 | 1-2-3 | pengguna tanpa peran | `false` | Lulus |
| WB-F3-J3 | 1-2-4-6-7 | `super_admin`, tabel tanpa `company_id` | tanpa saringan | Lulus |
| WB-F3-J4 | 1-2-4-6-8 | `super_admin`, tabel ber-`company_id` | kecualikan perusahaan penguji | Lulus |
| WB-F3-J5 | 1-2-4-5-6-8 | `owner`, tabel ber-`company_id` | kecualikan perusahaan penguji | Lulus |
| WB-F3-J6 | 1-2-4-5-9-10-12 | `customer` tanpa id | `false` | Lulus |
| WB-F3-J7 | …-10-11-12 | `customer`, id bukan UUID | `false` | Lulus |
| WB-F3-J8 | …-11-13-14 | `customer`, tabel ber-`user_id` | `user_id` = id pembeli | Lulus |
| WB-F3-J9 | …-13-15-16 | `customer`, tabel ber-`unit_id` | unit milik pembeli | Lulus |
| WB-F3-J10 | …-15-17-18 | `customer`, tabel ber-`assignment_id` | kepemilikan milik pembeli | Lulus |
| WB-F3-J11 | …-17-19-20 | `customer`, tabel proyek | proyek unit pembeli | Lulus |
| WB-F3-J12 | …-19-21-22 | `customer`, tabel klaster | klaster unit pembeli | Lulus |
| WB-F3-J13 | …-21-23-25 | `customer` tanpa perusahaan | tanpa saringan | Lulus |
| WB-F3-J14 | …-23-24-25 | `customer` berperusahaan, tabel tanpa `company_id` | tanpa saringan | Lulus |
| WB-F3-J15 | …-23-24-26 | `customer` berperusahaan, tabel ber-`company_id` | `company_id` = perusahaan pembeli | Lulus |
| WB-F3-J16 | 1-2-4-5-9-27-28 | `tim_teknis`, tabel tanpa `company_id` | tanpa saringan | Lulus |
| WB-F3-J17 | …-27-29-30 | `cs` tanpa perusahaan | `false` | Lulus |
| WB-F3-J18 | …-27-29-31 | `cs` berperusahaan | `company_id` = perusahaan staf | Lulus |

Jalur J13, J14, dan J16 menghasilkan "tanpa saringan" karena tabelnya tidak memiliki kolom perusahaan. Pada tabel seperti itu, pembatasan per perusahaan dilakukan oleh repositori melalui gabungan ke tabel proyek. Perilaku ini berasal dari sistem lama dan diuji dari sisi masukan dan keluaran pada KU-36 sampai KU-38.

### 2.4 F4 `normalizeFeature`

| Simpul | Baris | Pernyataan |
|---|---|---|
| 1 | 102 | `p` = aksi yang berlaku pada fitur dan bernilai `true` |
| 2 | 103 | `WRITE_ACTIONS.some((a) => p[a])` (predikat) |
| 3 | 103 | `p.lihat = true` |
| 4 | 104 | `f.dasar` (predikat) |
| 5 | 104 | `p.lihat = true` |
| 6 | 105 | `return p` |

```mermaid
flowchart TD
  1((1)) --> 2((2))
  2 -->|ada aksi tulis| 3((3))
  2 -->|tidak| 4((4))
  3 --> 4
  4 -->|data dasar| 5((5))
  4 -->|bukan| 6((6))
  5 --> 6
```

| Kode | Jalur | Masukan | Hasil yang diharapkan | Hasil |
|---|---|---|---|---|
| WB-F4-J1 | 1-2-4-6 | progres, lihat menyala, tambah mati | nilai dipertahankan | Lulus |
| WB-F4-J2 | 1-2-3-4-6 | foto sesudah perbaikan, lihat mati, tambah dan ubah menyala | lihat menyala, tambah menyala, ubah dibuang karena tidak berlaku | Lulus |
| WB-F4-J3 | 1-2-4-5-6 | klaster tanpa isian | lihat menyala (data dasar) | Lulus |

### 2.5 F5 `applyParentRule`

| Simpul | Baris | Pernyataan |
|---|---|---|
| 1 | 110 | `!parent` (predikat) |
| 2 | 110 | `return p` |
| 3 | 111–112 | `q = { ...p }`; `f.key === 'foto_perbaikan'` (predikat) |
| 4 | 112 | `q.lihat = parent.lihat` |
| 5 | 113 | `!parent.lihat` (predikat) |
| 6 | 113 | `q.lihat = false` |
| 7 | 114 | `!q.lihat` (predikat) |
| 8 | 114 | tambah, ubah, dan hapus dimatikan |
| 9 | 115 | `return q` |
| 10 | 116 | akhir |

```mermaid
flowchart TD
  1((1)) -->|tanpa induk| 2((2))
  1 -->|ada induk| 3((3))
  3 -->|foto sesudah perbaikan| 4((4))
  3 -->|bukan| 5((5))
  4 --> 5
  5 -->|induk tidak dilihat| 6((6))
  5 -->|induk dilihat| 7((7))
  6 --> 7
  7 -->|lihat mati| 8((8))
  7 -->|lihat menyala| 9((9))
  8 --> 9
  2 --> 10((10))
  9 --> 10
```

| Kode | Jalur | Masukan (fitur, hak, hak induk) | Hasil yang diharapkan | Hasil |
|---|---|---|---|---|
| WB-F5-J1 | 1-2-10 | progres, lihat dan tambah, tanpa induk | tidak berubah | Lulus |
| WB-F5-J2 | 1-3-5-7-9-10 | pembayaran, lihat dan tambah, kepemilikan dilihat | tidak berubah | Lulus |
| WB-F5-J3 | 1-3-4-5-7-9-10 | foto sesudah perbaikan, tambah, keluhan dilihat | lihat menyala mengikuti keluhan | Lulus |
| WB-F5-J4 | 1-3-5-6-7-8-9-10 | pembayaran, seluruh hak, kepemilikan tidak dilihat | seluruh hak mati | Lulus |
| WB-F5-J5 | 1-3-5-7-8-9-10 | keluhan, lihat mati, retensi dilihat | seluruh hak mati | Lulus |

### 2.6 F6 `uploadPermissionPairs`

| Simpul | Baris | Pernyataan |
|---|---|---|
| 1 | 238 | `hasProgressId` (predikat) |
| 2 | 238 | hak tambah foto dokumentasi progres |
| 3 | 240 | `case 'foto'` (predikat) |
| 4 | 240 | hak tambah atau ubah pembayaran |
| 5 | 241 | `case 'handover'` (predikat) |
| 6 | 242 | `case 'dokumen'` (predikat) |
| 7 | 242 | hak tambah atau ubah serah terima |
| 8 | 243 | `case 'unit'` (predikat) |
| 9 | 243 | hak tambah atau ubah unit |
| 10 | 244 | `case 'logo'` (predikat) |
| 11 | 244 | hak ubah data proyek |
| 12 | 245 | `case 'retention'` (predikat) |
| 13 | 245 | hak tambah atau ubah keluhan, atau tambah foto sesudah perbaikan |
| 14 | 246 | `default`: hak tambah foto dokumentasi progres |
| 15 | 248 | akhir |

```mermaid
flowchart TD
  1((1)) -->|melekat pada progres| 2((2))
  1 -->|tidak| 3((3))
  3 -->|foto| 4((4))
  3 --> 5((5))
  5 -->|handover| 7((7))
  5 --> 6((6))
  6 -->|dokumen| 7
  6 --> 8((8))
  8 -->|unit| 9((9))
  8 --> 10((10))
  10 -->|logo| 11((11))
  10 --> 12((12))
  12 -->|retention| 13((13))
  12 -->|lainnya| 14((14))
  2 --> 15((15))
  4 --> 15
  7 --> 15
  9 --> 15
  11 --> 15
  13 --> 15
  14 --> 15
```

| Kode | Jalur | Masukan (jenis, melekat pada progres) | Hasil yang diharapkan | Hasil |
|---|---|---|---|---|
| WB-F6-J1 | 1-2-15 | foto, ya | tambah foto dokumentasi progres | Lulus |
| WB-F6-J2 | 1-3-4-15 | foto, tidak (bukti pembayaran) | tambah atau ubah pembayaran | Lulus |
| WB-F6-J3 | 1-3-5-7-15 | handover | tambah atau ubah serah terima | Lulus |
| WB-F6-J4 | 1-3-5-6-7-15 | dokumen | tambah atau ubah serah terima | Lulus |
| WB-F6-J5 | …-6-8-9-15 | unit | tambah atau ubah unit | Lulus |
| WB-F6-J6 | …-8-10-11-15 | logo | ubah data proyek | Lulus |
| WB-F6-J7 | …-10-12-13-15 | retention | tambah atau ubah keluhan, atau tambah foto sesudah perbaikan | Lulus |
| WB-F6-J8 | …-12-14-15 | video | tambah foto dokumentasi progres | Lulus |

## 3. Pengujian *black box*

### 3.1 Kasus uji per kebutuhan fungsional

| Kode | Kasus uji | Hasil |
|---|---|---|
| KU-01 | tim teknis boleh menghapus progres | Lulus |
| KU-02 | CS tidak boleh menghapus progres | Lulus |
| KU-03 | CS boleh melihat progres | Lulus |
| KU-04 | CS boleh menghapus pembayaran | Lulus |
| KU-05 | tim teknis tidak boleh menghapus pembayaran | Lulus |
| KU-06 | tim teknis boleh melihat kepemilikan unit | Lulus |
| KU-07 | tim teknis tidak boleh menghapus klaster, unit, dan jadwal | Lulus |
| KU-08 | CS boleh menghapus unit dan jadwal | Lulus |
| KU-09 | tim teknis tidak boleh menghapus serah terima dan retensi | Lulus |
| KU-10 | hanya pengawas yang membuat dan menghapus proyek | Lulus |
| KU-11 | pengawas, direksi, dan owner hanya melihat data operasional | Lulus |
| KU-12 | log aktivitas hanya dibaca pengawas | Lulus |
| KU-13 | akun pembeli: CS boleh, tim teknis tidak | Lulus |
| KU-14 | regresi: akun admin lama tetap memegang hak penuh selama masa peralihan | Lulus |
| KU-15 | pembeli tetap melihat progres unitnya dan tidak dapat menghapusnya | Lulus |
| KU-16 | hak efektif dikirim ke frontend sesuai peran, dalam empat aksi | Lulus |
| KU-17 | pengawas membaca matriks dua peran operasional x 13 fitur x empat aksi | Lulus |
| KU-18 | peran operasional tidak dapat membuka pengaturan hak akses | Lulus |
| KU-19 | hak membaca log dan memulihkan data tidak dapat diberikan ke peran operasional | Lulus |
| KU-20 | hak hanya dapat diatur untuk peran operasional | Lulus |
| KU-21 | perubahan hak langsung ditegakkan tanpa mengubah kode | Lulus |
| KU-22 | tambah tanpa lihat dinormalkan menjadi lihat dan tambah | Lulus |
| KU-23 | pengawas membuat akun tim teknis dan CS perorangan | Lulus |
| KU-24 | akun tim teknis dan CS wajib terikat ke perusahaan | Lulus |
| KU-25 | peran admin bersama tidak dapat diberikan lagi | Lulus |
| KU-26 | hanya pengawas yang membuat akun staf | Lulus |
| KU-27 | akun tim teknis tidak dapat dijadikan pengawas (KF-02) | Lulus |
| KU-28 | akun pengawas tidak dapat dijadikan peran operasional (KF-02) | Lulus |
| KU-29 | peran tim teknis dan CS dapat ditukar oleh pengawas | Lulus |
| KU-30 | akun staf operasional tidak dihapus, hanya dinonaktifkan | Lulus |
| KU-31 | akun yang dinonaktifkan tidak dapat masuk | Lulus |
| KU-32 | tim teknis hanya boleh mengubah foto sesudah perbaikan pada keluhan | Lulus |
| KU-33 | CS boleh mengubah seluruh isian keluhan | Lulus |

### 3.2 *Equivalence partitioning* saklar hak peran operasional (KU-34)

Setiap saklar hak tim teknis dan CS membentuk dua kelas ekuivalen. Kelas sah adalah saklar menyala, sehingga permintaan tidak boleh ditolak 403. Kelas tidak sah adalah saklar mati, sehingga permintaan harus ditolak 403. Setiap kasus dimulai dari pengaturan awal, lalu pengawas menyalakan atau mematikan satu saklar melalui antarmuka pengaturan hak akses, dan peran yang bersangkutan memanggil titik akhir wakil fitur dan aksi tersebut (Rancangan bagian 7). Aksi tambah, ubah, dan hapus memakai id acak sehingga permintaan yang diizinkan berakhir 400 atau 404 tanpa mengubah data. Khusus foto sesudah perbaikan, uji memakai satu keluhan sementara yang dibuat dan dihapus oleh uji, dan hak ubah keluhan dimatikan lebih dahulu agar saklar foto sesudah perbaikan teruji tersendiri.

Jumlah saklar adalah 45 untuk setiap peran operasional. Dengan dua peran dan dua kelas untuk setiap saklar, terdapat 180 kasus uji. Isi sel menunjukkan hasil kedua kelas: ✓ berarti kelas menyala diizinkan dan kelas mati ditolak 403, sedangkan – berarti aksi tidak dapat diatur.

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
| Purna jual | Serah terima | ✓ / ✓ / ✓ / ✓ | ✓ / ✓ / ✓ / ✓ |
| Purna jual | Retensi | ✓ / ✓ / ✓ / ✓ | ✓ / ✓ / ✓ / ✓ |
| Purna jual | Keluhan retensi | ✓ / ✓ / ✓ / ✓ | ✓ / ✓ / ✓ / ✓ |
| Purna jual | Foto sesudah perbaikan | – / ✓ / – / ✓ | – / ✓ / – / ✓ |
| Akun | Akun pembeli | ✓ / ✓ / ✓ / ✓ | ✓ / ✓ / ✓ / ✓ |

### 3.3 Kelas peran dengan hak tetap (KU-35)

Pengawas, owner, direksi, pembeli, dan peran lama `admin` tidak diatur melalui menu Hak Akses. Hak setiap peran ini diuji terhadap 45 pasangan fitur dan aksi yang sama dengan KU-34, sehingga terdapat 225 kelas. Nilai harapan diturunkan dari Rancangan bagian 4, bukan dari kode. Tanda ✓ berarti diizinkan dan lulus, sedangkan ✗ berarti ditolak 403 sesuai harapan dan lulus.

| Fitur | Pengawas | Owner dan direksi | Pembeli | Admin (lama) |
|---|---|---|---|---|
| Progres, foto progres, jadwal, kepemilikan, pembayaran, serah terima, retensi | L ✓; T, U, H ✗ | L ✓; T, U, H ✗ | L ✓; T, U, H ✗ | L, T, U, H ✓ |
| Data proyek, klaster, unit | T, U, H ✗ | T, U, H ✗ | T, U, H ✗ | T, U, H ✓ |
| Keluhan retensi | L ✓; T, U, H ✗ | L ✓; T, U, H ✗ | L, T, U ✓; H ✗ | L, T, U, H ✓ |
| Foto sesudah perbaikan | T, H ✗ | T, H ✗ | T, H ✓ | T, H ✓ |
| Akun pembeli | L, T, U, H ✓ | L, T, U, H ✗ | L, T, U, H ✗ | L, T, U, H ✓ |

Pembeli mengajukan dan mengubah keluhan atas unitnya sendiri melalui aplikasi pembeli. Perilaku ini berasal dari sistem lama dan dipertahankan (KNF-03).

Teknik *boundary value analysis* direncanakan untuk batas masa simpan data terhapus. Masukan tersebut baru ada pada inkremen 2 sehingga teknik ini belum dipakai pada inkremen 1.

### 3.4 Pembatasan per perusahaan dan regresi fitur lama

| Kode | Kasus uji | Hasil |
|---|---|---|
| KU-36 | tim teknis dan CS tidak dapat membaca unit perusahaan lain | Lulus |
| KU-37 | tim teknis tidak dapat mengubah progres perusahaan lain | Lulus |
| KU-38 | daftar progres tim teknis hanya memuat perusahaannya | Lulus |
| KU-39 | aplikasi pembeli tetap membaca data unitnya | Lulus |
| KU-40 | pembeli tetap dapat mengajukan keluhan dan menanggapi serah terima | Lulus |
| KU-41 | dasbor tetap terbuka bagi pengawas, owner, direksi, dan staf | Lulus |
| KU-42 | daftar perusahaan tetap dapat dibaca staf | Lulus |
| KU-43 | permintaan tanpa sesi tetap ditolak 401 | Lulus |

### 3.5 Unggah berkas, aturan ketergantungan, dan data dasar navigasi

| Kode | Kasus uji | Hasil |
|---|---|---|
| KU-44 | unggah berkas diperiksa menurut jenis unggahan: bukti pembayaran, foto dan dokumen serah terima, foto unit, dan logo proyek boleh bagi CS dan ditolak bagi tim teknis; foto progres boleh bagi tim teknis dan ditolak bagi CS; foto keluhan boleh bagi keduanya (14 kasus) | Lulus |
| KU-45 | mematikan Lihat Kepemilikan unit mematikan seluruh hak Pembayaran | Lulus |
| KU-46 | tanpa Lihat Kepemilikan unit, daftar unit tetap tampil dengan status terjual | Lulus |
| KU-47 | data dasar navigasi (proyek, klaster, unit) selalu dapat dilihat staf | Lulus |
| KU-48 | pemegang Tambah Kepemilikan unit dapat memilih pembeli tanpa Lihat Akun pembeli | Lulus |

Pada KU-44 berkas yang dikirim berekstensi `.jpg` tetapi isinya bukan gambar. Bila hak ada, unggahan ditolak pemeriksaan isi berkas (400) sebelum dikirim ke penyimpanan, sehingga uji tidak mengunggah berkas apa pun. Bila hak tidak ada, unggahan ditolak 403.

### 3.6 Pemeriksaan tampilan

Selain uji otomatis, tampilan diperiksa melalui peramban di lingkungan uji. Pengawas mematikan Lihat Kepemilikan unit untuk CS pada menu Hak Akses. Saklar Pembayaran CS ikut mati dan tidak dapat dinyalakan sebelum Lihat Kepemilikan unit dinyalakan kembali. Sesudah disimpan, CS membuka Proyek A02, Blok A: daftar unit tetap memuat 21 unit dengan 16 unit berstatus terjual. Pada Unit A-21, tab Penugasan tidak tampil, sedangkan tab Timelines dan Progress & Docs tetap dapat dibuka. Tab Progress & Docs hanya menampilkan bagian progres, dan tidak ada permintaan yang ditolak 403.

## 4. Temuan selama pengujian

Pengujian ini menemukan dua cacat pada sistem, dan keduanya sudah diperbaiki sebelum pengujian akhir.

1. **Daftar unit kosong bila hak membaca pembayaran dimatikan.** Daftar unit memuat data unit dan data kepemilikan dalam satu permintaan gabungan, sehingga penolakan data kepemilikan menggagalkan seluruh muatan. Cacat ini ditemukan saat penulis mencoba menu Hak Akses dan menjadi dasar perincian matriks hak. Perbaikan berupa status terjual yang diambil dari data unit dan pemuatan setiap bagian secara terpisah. Perbaikan ini dicakup oleh KU-46 dan pemeriksaan tampilan.
2. **Unggah berkas selalu ditolak di lingkungan uji.** Rute unggah memiliki skema isian (*body*), padahal isian multipart tidak dibaca ke dalam isian permintaan, sehingga setiap unggahan ditolak dengan pesan "must be object". Selain itu, hak unggah sebelumnya selalu memeriksa hak tulis progres, sehingga CS tidak dapat mengunggah bukti pembayaran dan foto serah terima. Skema isian dihapus dan hak unggah kini diperiksa menurut jenis unggahan. Perbaikan ini dicakup oleh KU-44 dan WB-F6.

Beberapa kasus sempat gagal karena kesalahan pada penulisan kasus ujinya, bukan pada sistem, dan diperbaiki sebelum pengujian akhir:

1. Contoh isian jadwal dan retensi memakai tanggal tanpa jam, padahal skema meminta format tanggal dan jam (ISO 8601). Validasi skema berjalan sebelum pemeriksaan hak sehingga kelas saklar mati menghasilkan 400, bukan 403.
2. Uji mengirim ratusan permintaan dari satu alamat sehingga terkena batas laju 500 permintaan per menit untuk pembeli. Uji kini memakai alamat asal acak untuk setiap permintaan.

Tiga kekurangan yang ditemukan pada gladi demo (keluhan retensi oleh tim teknis, pesan akun nonaktif, dan dialog perubahan peran) sudah diperbaiki sebelum pengujian ini. Perbaikan keluhan retensi dicakup oleh KU-32, KU-33, dan kelas foto sesudah perbaikan pada KU-34, sedangkan penolakan akun nonaktif dicakup oleh KU-31. Pesan pada halaman masuk dan dialog perubahan peran berada di antarmuka sehingga diperiksa melalui peramban dan skenario demo D13 dan D15.
