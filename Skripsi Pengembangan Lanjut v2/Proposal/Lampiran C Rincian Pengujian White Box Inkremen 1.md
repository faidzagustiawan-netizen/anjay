# LAMPIRAN C RINCIAN PENGUJIAN *WHITE BOX* INKREMEN 1

<!-- Draf 1, 5 Desember 2026. Disalin dari Pengujian/Hasil Pengujian Inkremen 1.md bagian 2.2-2.6.
Graf alir dari Alat/gambar_graf_alir_inkremen1.py. Nomor baris merujuk kode cabang skripsi-v2 (1f337f0). -->
<!-- Kode sumber: format Template Skripsi Filkom v3.0 (tabel "Algoritme C.n: ..."), nomor baris asli.
F3 getTenantScope (111 baris, kode sistem lama milik perusahaan) sengaja tidak dimuat; F6 = Algoritme 6 di Bab 5. -->

Lampiran ini memuat simpul, graf alir, dan kasus uji jalur dasar fungsi F2 sampai F6 pada Tabel 6.2. Simpul predikat pada graf alir diarsir abu-abu. Uraian F1 disajikan pada subbab 6.1.2. Kode fungsi F2, F4, dan F5 ditunjukkan pada Algoritme C.1 sampai Algoritme C.3, sedangkan kode F6 ditunjukkan pada Algoritme 6 di subbab 5.1.3.3. Kode F3 tidak dimuat karena fungsi tersebut merupakan bagian sistem lama milik perusahaan, sedangkan pernyataan pada setiap simpulnya dimuat pada Tabel C.3. Kolom Baris pada tabel simpul merujuk nomor baris pada algoritme yang bersangkutan.

## C.1 F2 `hasPermission`

Kode fungsi `hasPermission` ditunjukkan pada Algoritme C.1.

**Algoritme C.1: Fungsi hasPermission**

```js {baris=172}
export const hasPermission = async (role, fitur, aksi) => {
  if (!FEATURE_BY_KEY[fitur] || !ACTIONS.includes(aksi)) return false;
  if (role === LEGACY_ROLE) return true;
  if (!OPERATIONAL_ROLES.includes(role)) return false;
  return (await loadPermissions())[role][fitur][aksi];
};
```

**Tabel C.1 Simpul graf alir `hasPermission`**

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

**Gambar C.1 Graf alir `hasPermission`**

![Graf alir hasPermission](Gambar/Graf/Gambar C.1 Graf alir hasPermission.png){lebar=4.4cm}

**Tabel C.2 Kasus uji jalur dasar `hasPermission`**

| Kode | Jalur | Masukan (peran, fitur, aksi) | Hasil yang diharapkan | Hasil |
|---|---|---|---|---|
| WB-F2-J1 | 1-3-9 | `tim_teknis`, `log_aktivitas`, lihat | `false` | Lulus |
| WB-F2-J2 | 1-2-3-9 | `tim_teknis`, `progres`, `pulihkan` | `false` | Lulus |
| WB-F2-J3 | 1-2-4-5-9 | `admin`, `pembayaran`, hapus | `true` | Lulus |
| WB-F2-J4 | 1-2-4-6-7-9 | `super_admin`, `progres`, ubah | `false` | Lulus |
| WB-F2-J5 | 1-2-4-6-8-9 | `tim_teknis`, `pembayaran`, lihat dan tambah | `true` dan `false`, sesuai tabel hak | Lulus |

## C.2 F3 `getTenantScope`

**Tabel C.3 Simpul graf alir `getTenantScope`**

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

**Gambar C.2 Graf alir `getTenantScope`**

![Graf alir getTenantScope](Gambar/Graf/Gambar C.2 Graf alir getTenantScope.png){lebar=10.3cm}

Setiap jalur berakhir di simpul 32. Awalan "…" pada kolom jalur mengikuti jalur sebelumnya sampai simpul yang disebut pertama.

**Tabel C.4 Kasus uji jalur dasar `getTenantScope`**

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

## C.3 F4 `normalizeFeature`

Kode fungsi `normalizeFeature` ditunjukkan pada Algoritme C.2.

**Algoritme C.2: Fungsi normalizeFeature**

```js {baris=101}
export const normalizeFeature = (f, src = {}) => {
  const p = Object.fromEntries(ACTIONS.map((a) => [a, f.aksi.includes(a) && src[a] === true]));
  if (WRITE_ACTIONS.some((a) => p[a])) p.lihat = true;
  if (f.dasar) p.lihat = true;
  return p;
};
```

**Tabel C.5 Simpul graf alir `normalizeFeature`**

| Simpul | Baris | Pernyataan |
|---|---|---|
| 1 | 102 | `p` = aksi yang berlaku pada fitur dan bernilai `true` |
| 2 | 103 | `WRITE_ACTIONS.some((a) => p[a])` (predikat) |
| 3 | 103 | `p.lihat = true` |
| 4 | 104 | `f.dasar` (predikat) |
| 5 | 104 | `p.lihat = true` |
| 6 | 105 | `return p` |

**Gambar C.3 Graf alir `normalizeFeature`**

![Graf alir normalizeFeature](Gambar/Graf/Gambar C.3 Graf alir normalizeFeature.png){lebar=3.2cm}

**Tabel C.6 Kasus uji jalur dasar `normalizeFeature`**

| Kode | Jalur | Masukan | Hasil yang diharapkan | Hasil |
|---|---|---|---|---|
| WB-F4-J1 | 1-2-4-6 | progres, lihat menyala, tambah mati | nilai dipertahankan | Lulus |
| WB-F4-J2 | 1-2-3-4-6 | foto sesudah perbaikan, lihat mati, tambah dan ubah menyala | lihat menyala, tambah menyala, ubah dibuang karena tidak berlaku | Lulus |
| WB-F4-J3 | 1-2-4-5-6 | klaster tanpa isian | lihat menyala (data dasar) | Lulus |

## C.4 F5 `applyParentRule`

Kode fungsi `applyParentRule` ditunjukkan pada Algoritme C.3.

**Algoritme C.3: Fungsi applyParentRule**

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

**Tabel C.7 Simpul graf alir `applyParentRule`**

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

**Gambar C.4 Graf alir `applyParentRule`**

![Graf alir applyParentRule](Gambar/Graf/Gambar C.4 Graf alir applyParentRule.png){lebar=4.6cm}

**Tabel C.8 Kasus uji jalur dasar `applyParentRule`**

| Kode | Jalur | Masukan (fitur, hak, hak induk) | Hasil yang diharapkan | Hasil |
|---|---|---|---|---|
| WB-F5-J1 | 1-2-10 | progres, lihat dan tambah, tanpa induk | tidak berubah | Lulus |
| WB-F5-J2 | 1-3-5-7-9-10 | pembayaran, lihat dan tambah, kepemilikan dilihat | tidak berubah | Lulus |
| WB-F5-J3 | 1-3-4-5-7-9-10 | foto sesudah perbaikan, tambah, keluhan dilihat | lihat menyala mengikuti keluhan | Lulus |
| WB-F5-J4 | 1-3-5-6-7-8-9-10 | pembayaran, seluruh hak, kepemilikan tidak dilihat | seluruh hak mati | Lulus |
| WB-F5-J5 | 1-3-5-7-8-9-10 | keluhan, lihat mati, retensi dilihat | seluruh hak mati | Lulus |

## C.5 F6 `uploadPermissionPairs`

Kode fungsi `uploadPermissionPairs` ditunjukkan pada Algoritme 6 di subbab 5.1.3.3.

**Tabel C.9 Simpul graf alir `uploadPermissionPairs`**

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

**Gambar C.5 Graf alir `uploadPermissionPairs`**

![Graf alir uploadPermissionPairs](Gambar/Graf/Gambar C.5 Graf alir uploadPermissionPairs.png){lebar=5.1cm}

**Tabel C.10 Kasus uji jalur dasar `uploadPermissionPairs`**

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
