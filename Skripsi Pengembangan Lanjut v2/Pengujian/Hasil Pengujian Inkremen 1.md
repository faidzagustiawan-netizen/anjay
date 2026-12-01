# Hasil Pengujian Inkremen 1

<!-- Bahan Bab 6 subbab pengujian inkremen 1. Dihasilkan dari keluaran Vitest pada 2026-12-01.
Log lengkap: "Log Vitest Inkremen 1.txt" di folder yang sama. Kode uji: Sistem/backend/tests/. -->

## 1. Ringkasan

Pengujian inkremen 1 terdiri atas pengujian *white box* dan pengujian *black box* sesuai subbab 3.6.3. Seluruh kasus uji dijalankan otomatis dengan Vitest sehingga status lulus atau gagal ditentukan oleh pelari uji.

| Pengujian | Berkas uji | Kasus uji | Lulus | Gagal |
|---|---|---|---|---|
| *White box* (jalur dasar) | `inkremen1-whitebox.test.js` | 28 | 28 | 0 |
| *Black box* per kebutuhan fungsional | `inkremen1-hak-akses.test.js` | 33 | 33 | 0 |
| *Black box* matriks hak, pembatasan perusahaan, dan regresi | `inkremen1-blackbox.test.js` | 85 | 85 | 0 |
| **Jumlah** | | **146** | **146** | **0** |

Lingkungan pengujian adalah sebagai berikut.

1. Node.js 25.5.0, Vitest 3.2.6, Fastify 5, dan PostgreSQL 18 di laptop peneliti.
2. Basis data `podorukuntrack_dev`, yaitu salinan 12 Oktober 2026 yang data pribadinya sudah disamarkan, dengan migrasi `0004_role_permissions.sql` dan akun uji `uji.lokal`, `uji.teknis`, dan `uji.cs`.
3. Uji *white box* memakai basis data tiruan sehingga hanya bergantung pada kode. Uji *black box* memanggil antarmuka pemrograman aplikasi melalui `app.inject` dengan token setiap peran.
4. Berkas uji dijalankan berurutan (`vitest.config.js`) karena KU-21 mengubah hak peran sementara.

Inkremen 1 dinyatakan lulus pengujian karena seluruh kasus uji *white box* dan *black box* lulus.

## 2. Pengujian *white box*

Fungsi pemeriksaan hak akses (Tabel 3.3) diwujudkan oleh tiga fungsi. Pengujian memakai teknik jalur dasar: graf alir digambar dari kode, kompleksitas siklomatis dihitung dengan Persamaan 2.1 dan diperiksa dengan Persamaan 2.2, lalu satu kasus uji disusun untuk setiap jalur independen.

| Fungsi | Berkas | Keputusan yang diuji | N | E | P | V(G) = E − N + 2 | V(G) = P + 1 |
|---|---|---|---|---|---|---|---|
| F1 `authorizeFeature` (penangan) | `src/shared/utils/permissions.js` baris 134–143 | Peran ada; peran berhak tetap; peran operasional berhak atas fitur dan aksi | 8 | 10 | 3 | 4 | 4 |
| F2 `hasPermission` | `src/shared/utils/permissions.js` baris 112–118 | Fitur dan aksi dikenal; peran lama; peran operasional; kolom baca atau tulis | 12 | 16 | 5 | 6 | 6 |
| F3 `getTenantScope` | `src/shared/utils/scopes.js` baris 14–124 | Data berada pada perusahaan pengguna (staf); data milik pembeli; pengecualian perusahaan penguji (pengawas dan owner) | 32 | 48 | 17 | 18 | 18 |

Kondisi majemuk (`||` dan `&&` di dalam `if`) dipecah menjadi simpul predikat tersendiri. Operator `||` yang hanya memilih nilai bawaan, seperti `user.sub || user.id`, tidak dihitung sebagai predikat karena tidak mengubah alur.

### 2.1 F1 `authorizeFeature`

| Simpul | Baris | Pernyataan |
|---|---|---|
| 1 | 135–136 | `role = request.user?.role`; `if (!role)` (predikat) |
| 2 | 136 | tolak 403 "Insufficient privileges" |
| 3 | 137 | `if (alsoRoles.includes(role))` (predikat) |
| 4 | 137 | `return` (diteruskan) |
| 5 | 138 | `if (await hasPermission(role, fitur, aksi))` (predikat) |
| 6 | 138 | `return` (diteruskan) |
| 7 | 139–142 | tolak 403 "Peran Anda tidak memiliki hak …" |
| 8 | 143 | akhir |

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
| WB-F1-J2 | 1-3-4-8 | `super_admin`, fitur progres baca, `alsoRoles` memuat `super_admin` | Diteruskan, tanpa 403 | Lulus |
| WB-F1-J3 | 1-3-5-6-8 | `tim_teknis`, progres tulis | Diteruskan, tanpa 403 | Lulus |
| WB-F1-J4 | 1-3-5-7-8 | `cs`, progres tulis | 403 "Peran Anda tidak memiliki hak mengubah fitur ini.", kode `FORBIDDEN_PERMISSION` | Lulus |

### 2.2 F2 `hasPermission`

| Simpul | Baris | Pernyataan |
|---|---|---|
| 1 | 113 | `!FEATURE_KEYS.includes(fitur)` (predikat) |
| 2 | 113 | `!ACTIONS.includes(aksi)` (predikat) |
| 3 | 113 | `return false` |
| 4 | 114 | `role === LEGACY_ROLE` (predikat) |
| 5 | 114 | `return true` |
| 6 | 115 | `!OPERATIONAL_ROLES.includes(role)` (predikat) |
| 7 | 115 | `return false` |
| 8 | 116 | `perm = (await loadPermissions())[role][fitur]` |
| 9 | 117 | `aksi === 'baca'` (predikat) |
| 10 | 117 | `perm.baca` |
| 11 | 117 | `perm.tulis` |
| 12 | 118 | akhir |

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
  8 --> 9((9))
  9 -->|baca| 10((10))
  9 -->|tulis| 11((11))
  3 --> 12((12))
  5 --> 12
  7 --> 12
  10 --> 12
  11 --> 12
```

| Kode | Jalur | Masukan (peran, fitur, aksi) | Hasil yang diharapkan | Hasil |
|---|---|---|---|---|
| WB-F2-J1 | 1-3-12 | `tim_teknis`, `log_aktivitas`, baca | `false` | Lulus |
| WB-F2-J2 | 1-2-3-12 | `tim_teknis`, `progres`, `pulihkan` | `false` | Lulus |
| WB-F2-J3 | 1-2-4-5-12 | `admin`, `pembayaran`, tulis | `true` | Lulus |
| WB-F2-J4 | 1-2-4-6-7-12 | `super_admin`, `progres`, tulis | `false` | Lulus |
| WB-F2-J5 | 1-2-4-6-8-9-10-12 | `tim_teknis`, `pembayaran`, baca | `true` (kolom baca) | Lulus |
| WB-F2-J6 | 1-2-4-6-8-9-11-12 | `tim_teknis`, `pembayaran`, tulis | `false` (kolom tulis) | Lulus |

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

Jalur J13, J14, dan J16 menghasilkan "tanpa saringan" karena tabelnya tidak memiliki kolom perusahaan. Pada tabel seperti itu, pembatasan per perusahaan dilakukan oleh repositori melalui gabungan ke tabel proyek. Perilaku ini berasal dari sistem lama dan diuji dari sisi masukan dan keluaran pada KU-35 sampai KU-37.

## 3. Pengujian *black box*

### 3.1 Kasus uji per kebutuhan fungsional

| Kode | Kasus uji | Hasil |
|---|---|---|
| KU-01 | tim teknis boleh menulis progres | Lulus |
| KU-02 | CS tidak boleh menulis progres | Lulus |
| KU-03 | CS boleh membaca progres | Lulus |
| KU-04 | CS boleh menulis pembayaran | Lulus |
| KU-05 | tim teknis tidak boleh menulis pembayaran | Lulus |
| KU-06 | tim teknis boleh membaca kepemilikan dan pembayaran | Lulus |
| KU-07 | tim teknis tidak boleh mengubah klaster, unit, dan jadwal | Lulus |
| KU-08 | CS boleh mengubah klaster, unit, dan jadwal | Lulus |
| KU-09 | tim teknis tidak boleh mengubah serah terima dan retensi | Lulus |
| KU-10 | hanya pengawas yang membuat dan menghapus proyek | Lulus |
| KU-11 | pengawas, direksi, dan owner hanya membaca data operasional | Lulus |
| KU-12 | log aktivitas hanya dibaca pengawas | Lulus |
| KU-13 | akun pembeli: CS boleh, tim teknis tidak | Lulus |
| KU-14 | regresi: akun admin lama tetap dapat menulis selama masa peralihan | Lulus |
| KU-15 | pembeli tetap membaca progres unitnya dan tidak dapat menulis | Lulus |
| KU-16 | hak efektif dikirim ke frontend sesuai peran | Lulus |
| KU-32 | tim teknis hanya boleh mengubah foto sesudah perbaikan pada keluhan | Lulus |
| KU-33 | CS boleh mengubah seluruh isian keluhan | Lulus |
| KU-17 | pengawas membaca matriks dua peran operasional x enam fitur | Lulus |
| KU-18 | peran operasional tidak dapat membuka pengaturan hak akses | Lulus |
| KU-19 | hak membaca log dan memulihkan data tidak dapat diberikan ke peran operasional | Lulus |
| KU-20 | hak hanya dapat diatur untuk peran operasional | Lulus |
| KU-21 | perubahan hak langsung ditegakkan tanpa mengubah kode | Lulus |
| KU-22 | tulis tanpa baca dinormalkan menjadi baca dan tulis | Lulus |
| KU-23 | pengawas membuat akun tim teknis dan CS perorangan | Lulus |
| KU-24 | akun tim teknis dan CS wajib terikat ke perusahaan | Lulus |
| KU-25 | peran admin bersama tidak dapat diberikan lagi | Lulus |
| KU-26 | hanya pengawas yang membuat akun staf | Lulus |
| KU-27 | akun tim teknis tidak dapat dijadikan pengawas (KF-02) | Lulus |
| KU-28 | akun pengawas tidak dapat dijadikan peran operasional (KF-02) | Lulus |
| KU-29 | peran tim teknis dan CS dapat ditukar oleh pengawas | Lulus |
| KU-30 | akun staf operasional tidak dihapus, hanya dinonaktifkan | Lulus |
| KU-31 | akun yang dinonaktifkan tidak dapat masuk | Lulus |

### 3.2 *Equivalence partitioning* peran, fitur, dan aksi (KU-34)

Setiap kombinasi peran, fitur, dan aksi diperlakukan sebagai satu kelas ekuivalen. Kelas sah adalah kombinasi yang diizinkan Tabel 4.7, sedangkan kelas tidak sah adalah kombinasi yang dilarang. Nilai harapan diturunkan dari Tabel 4.7, bukan dari kode. Setiap kelas diwakili satu titik akhir, yaitu `GET` daftar untuk aksi baca dan penghapusan id acak untuk aksi tulis. Aksi baca yang diizinkan harus menghasilkan 200, aksi tulis yang diizinkan tidak boleh menghasilkan 403, dan aksi yang dilarang harus menghasilkan 403.

Isi sel adalah hasil uji untuk aksi baca (B) dan tulis (T). Tanda ✓ berarti diizinkan dan lulus, ✗ berarti ditolak 403 sesuai harapan dan lulus, dan – berarti kelas tidak diuji pada matriks.

| Peran | Progres | Pembayaran | Data proyek | Serah terima | Foto perbaikan | Akun pembeli |
|---|---|---|---|---|---|---|
| Tim teknis | B ✓, T ✓ | B ✓, T ✗ | B ✓, T ✗ | B ✓, T ✗ | B –, T ✓ | B ✗, T ✗ |
| CS | B ✓, T ✗ | B ✓, T ✓ | B ✓, T ✓ | B ✓, T ✓ | B –, T ✓ | B ✓, T ✓ |
| Pengawas | B ✓, T ✗ | B ✓, T ✗ | B ✓, T ✗ | B ✓, T ✗ | B –, T ✗ | B ✓, T ✓ |
| Owner | B ✓, T ✗ | B ✓, T ✗ | B ✓, T ✗ | B ✓, T ✗ | B –, T ✗ | B ✗, T ✗ |
| Direksi | B ✓, T ✗ | B ✓, T ✗ | B ✓, T ✗ | B ✓, T ✗ | B –, T ✗ | B ✗, T ✗ |
| Pembeli | B ✓, T ✗ | B ✓, T ✗ | B ✓, T ✗ | B ✓, T ✗ | B –, T – | B ✗, T ✗ |
| Admin (lama) | B ✓, T ✓ | B ✓, T ✓ | B ✓, T ✓ | B ✓, T ✓ | B –, T ✓ | B ✓, T ✓ |

Peran `admin` adalah peran lama yang memegang hak penuh selama masa peralihan (KNF-03). Foto sesudah perbaikan oleh pembeli adalah fitur lama keluhan retensi dan diuji pada KU-39. Fitur foto sesudah perbaikan tidak memiliki titik akhir baca tersendiri karena dibaca bersama data retensi.

Teknik *boundary value analysis* direncanakan untuk batas masa simpan data terhapus. Masukan tersebut baru ada pada inkremen 2 sehingga teknik ini belum dipakai pada inkremen 1.

### 3.3 Pembatasan per perusahaan dan regresi fitur lama

| Kode | Kasus uji | Hasil |
|---|---|---|
| KU-35 | tim teknis dan CS tidak dapat membaca unit perusahaan lain | Lulus |
| KU-36 | tim teknis tidak dapat mengubah progres perusahaan lain | Lulus |
| KU-37 | daftar progres tim teknis hanya memuat perusahaannya | Lulus |
| KU-38 | aplikasi pembeli tetap membaca data unitnya | Lulus |
| KU-39 | pembeli tetap dapat mengajukan keluhan dan menanggapi serah terima | Lulus |
| KU-40 | dasbor tetap terbuka bagi pengawas, owner, direksi, dan staf | Lulus |
| KU-41 | daftar perusahaan tetap dapat dibaca staf | Lulus |
| KU-42 | permintaan tanpa sesi tetap ditolak 401 | Lulus |

## 4. Temuan selama pengujian

Pengujian ini tidak menemukan cacat baru pada kode. Dua kasus sempat gagal karena kesalahan pada penulisan kasus ujinya, bukan pada sistem, dan diperbaiki sebelum pengujian akhir:

1. WB-F3-J4 dan WB-F3-J5 mencari teks `not in` dengan huruf kecil, padahal kueri memakai `NOT IN`.
2. Jumlah kelas KU-34 semula ditulis 81, padahal matriks Tabel 4.7 menghasilkan 76 kelas.

Tiga kekurangan yang ditemukan pada gladi demo (keluhan retensi oleh tim teknis, pesan akun nonaktif, dan dialog perubahan peran) sudah diperbaiki sebelum pengujian ini. Perbaikan keluhan retensi dicakup oleh KU-32 dan KU-33, sedangkan penolakan akun nonaktif dicakup oleh KU-31. Pesan pada halaman masuk dan dialog perubahan peran berada di antarmuka sehingga diperiksa melalui peramban dan skenario demo D13 dan D15.
