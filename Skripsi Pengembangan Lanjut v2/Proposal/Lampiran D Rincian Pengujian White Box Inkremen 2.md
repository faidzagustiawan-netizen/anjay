# LAMPIRAN D RINCIAN PENGUJIAN *WHITE BOX* INKREMEN 2

<!-- Draf 1, 16 Desember 2026. Bahan: Pengujian/Hasil Pengujian Inkremen 2.md bagian 2.
Graf alir dari Alat/buat_graf_alir_inkremen2.py. Nomor baris merujuk kode cabang skripsi-v2
sesudah commit inkremen 2 (src/middleware/authorize.js, src/modules/aktivitas/aktivitas.service.js).
F7 pr_catat_aktivitas disajikan di Bab 6 (subbab pengujian white box inkremen 2), bukan di lampiran ini.
Nomor tabel subbab 6.2 belum final; rujukan "Tabel 6.x" disesuaikan saat Bab 6.2 ditulis. -->

Lampiran ini memuat simpul, graf alir, dan kasus uji jalur dasar fungsi F8 sampai F10 pada pengujian *white box* inkremen kedua. Ketiga fungsi tersebut mewujudkan keputusan pemulihan data terhapus pada Tabel 3.3, yaitu pengguna berhak memulihkan (F8), data terhapus ditemukan (F9), dan data masih dalam masa simpan (F10). Simpul predikat pada graf alir diarsir abu-abu. Uraian F7 disajikan pada Bab 6. Kolom Baris pada tabel simpul merujuk nomor baris pada algoritme yang bersangkutan.

## D.1 F8 `authorize`

Fungsi `authorize` berasal dari sistem lama dan dipasang pada seluruh rute log aktivitas dan data terhapus sehingga hanya pengawas yang dapat memulihkan data. Kode fungsi ini ditunjukkan pada Algoritme D.1.

**Algoritme D.1: Fungsi authorize**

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

**Tabel D.1 Simpul graf alir `authorize`**

| Simpul | Baris | Pernyataan |
|---|---|---|
| 1 | 5 | `!request.user` (predikat) |
| 2 | 5 | `!roles.includes(request.user.role)` (predikat) |
| 3 | 6–10 | `return reply.code(403).send(…)` |
| 4 | 12 | akhir, permintaan diteruskan |

**Gambar D.1 Graf alir `authorize`**

![Graf alir authorize](Gambar/Graf/Gambar D.1 Graf alir authorize.png){lebar=3.6cm}

**Tabel D.2 Kasus uji jalur dasar `authorize`**

| Kode | Jalur | Masukan | Hasil yang diharapkan | Hasil |
|---|---|---|---|---|
| WB-F8-J1 | 1-3-4 | Permintaan tanpa pengguna | Ditolak dengan status 403 | Lulus |
| WB-F8-J2 | 1-2-3-4 | Pengguna berperan `cs` | Ditolak dengan status 403 | Lulus |
| WB-F8-J3 | 1-2-4 | Pengguna berperan `super_admin` | Diteruskan tanpa status penolakan | Lulus |

## D.2 F9 `ambilKelompok`

Fungsi `ambilKelompok` mengambil seluruh baris satu kelompok penghapusan dari tabel arsip data terhapus. Satu kelompok berisi baris yang terhapus dalam satu aksi, misalnya kepemilikan unit beserta pembayarannya. Kode fungsi ini ditunjukkan pada Algoritme D.2.

**Algoritme D.2: Fungsi ambilKelompok**

```js {baris=200}
export const ambilKelompok = async (id) => {
  if (!/^\d+$/.test(String(id))) throw new AppError('Kelompok data terhapus tidak dikenal.', 400);
  const rows = await db.execute(sql`
    SELECT id, tabel, row_id, data, unit_id, deleted_at FROM deleted_records WHERE tx_id = ${String(id)}::bigint
  `);
  if (rows.length === 0) throw new AppError('Data terhapus tidak ditemukan atau sudah dimusnahkan.', 404);
  return rows;
};
```

**Tabel D.3 Simpul graf alir `ambilKelompok`**

| Simpul | Baris | Pernyataan |
|---|---|---|
| 1 | 201 | `!/^\d+$/.test(String(id))` (predikat) |
| 2 | 201 | `throw new AppError(…, 400)` |
| 3 | 202–204 | membaca baris kelompok dari `deleted_records` |
| 4 | 205 | `rows.length === 0` (predikat) |
| 5 | 205 | `throw new AppError(…, 404)` |
| 6 | 206 | `return rows` |
| 7 | 207 | akhir |

**Gambar D.2 Graf alir `ambilKelompok`**

![Graf alir ambilKelompok](Gambar/Graf/Gambar D.2 Graf alir ambilKelompok.png){lebar=3.6cm}

**Tabel D.4 Kasus uji jalur dasar `ambilKelompok`**

| Kode | Jalur | Masukan | Hasil yang diharapkan | Hasil |
|---|---|---|---|---|
| WB-F9-J1 | 1-2-7 | Kode kelompok `1 OR 1=1` | Ditolak dengan status 400 | Lulus |
| WB-F9-J2 | 1-3-4-5-7 | Kode kelompok yang tidak ada | Ditolak dengan status 404 | Lulus |
| WB-F9-J3 | 1-3-4-6-7 | Kode kelompok penghapusan satu progres | Satu baris arsip progres | Lulus |

## D.3 F10 `pulihkan`

Fungsi `pulihkan` memeriksa masa simpan kelompok data terhapus, memasukkan kembali setiap barisnya dengan isi semula, menghapus kelompok tersebut dari arsip, lalu menghitung ulang persentase progres unit bila yang dipulihkan adalah progres. Baris dimasukkan kembali menurut urutan induk lebih dahulu. Kode fungsi ini ditunjukkan pada Algoritme D.3.

**Algoritme D.3: Fungsi pulihkan**

```js {baris=248}
export const pulihkan = async (id) => {
  const baris = await ambilKelompok(id);
  const { masaSimpanHari } = await ambilMasaSimpan();
  const batas = Date.now() - masaSimpanHari * 86400000;
  if (baris.some((b) => new Date(b.deleted_at).getTime() < batas)) {
    throw new AppError('Masa simpan data ini sudah berakhir sehingga tidak dapat dipulihkan.', 410);
  }

  baris.sort((a, b) => URUTAN_PULIH.indexOf(a.tabel) - URUTAN_PULIH.indexOf(b.tabel) || Number(a.id) - Number(b.id));

  await db.execute(sql`SELECT set_config('pr.operasi', 'pulihkan', true)`);
  try {
    for (const b of baris) {
      await db.execute(sql`
        INSERT INTO ${sql.identifier(b.tabel)}
        SELECT * FROM jsonb_populate_record(NULL::${sql.identifier(b.tabel)}, ${JSON.stringify(b.data)}::jsonb)
      `);
    }
  } catch (err) {
    const kode = err.code ?? err.cause?.code;
    if (kode === '23503') {
      throw new AppError('Data induknya juga terhapus. Pulihkan data induknya lebih dahulu.', 409);
    }
    if (kode === '23505') {
      throw new AppError('Data dengan identitas yang sama sudah ada sehingga tidak dapat dipulihkan.', 409);
    }
    throw err;
  }
  await db.execute(sql`SELECT set_config('pr.operasi', '', true)`);

  await db.execute(sql`DELETE FROM deleted_records WHERE tx_id = ${String(id)}::bigint`);

  const unitProgres = [...new Set(baris.filter((b) => b.tabel === 'progress').map((b) => b.unit_id).filter(Boolean))];
  for (const unitId of unitProgres) await hitungUlangProgresUnit(unitId);

  await clearDashboardCache().catch(() => {});
  return { dipulihkan: baris.length };
};
```

Fungsi pembanding di dalam `some`, `sort`, `filter`, dan `map` tidak dihitung sebagai simpul predikat karena merupakan fungsi tersendiri yang tidak mengubah alur `pulihkan`. Pernyataan `INSERT` pada simpul 6 dihitung sebagai simpul predikat karena memiliki dua keluaran, yaitu kembali ke perulangan bila berhasil atau berpindah ke penanganan galat bila basis data menolak baris tersebut.

**Tabel D.5 Simpul graf alir `pulihkan`**

| Simpul | Baris | Pernyataan |
|---|---|---|
| 1 | 249–251 | `ambilKelompok(id)`, `ambilMasaSimpan()`, menghitung `batas` |
| 2 | 252 | `baris.some(…)`, ada baris yang melewati masa simpan (predikat) |
| 3 | 253 | `throw new AppError(…, 410)` |
| 4 | 256–258 | mengurutkan baris induk lebih dahulu; menandai operasi pulihkan |
| 5 | 260 | `for (const b of baris)`, masih ada baris (predikat) |
| 6 | 261–264 | `INSERT` baris dengan isi semula, berhasil atau gagal (predikat) |
| 7 | 267–268 | `kode = …`; `kode === '23503'` (predikat) |
| 8 | 269 | `throw new AppError(…, 409)`, induk masih terhapus |
| 9 | 271 | `kode === '23505'` (predikat) |
| 10 | 272 | `throw new AppError(…, 409)`, identitas sudah ada |
| 11 | 274 | `throw err` |
| 12 | 276–280 | melepas tanda operasi; menghapus kelompok dari arsip; mengumpulkan unit progres |
| 13 | 281 | `for (const unitId of unitProgres)`, masih ada unit (predikat) |
| 14 | 281 | `hitungUlangProgresUnit(unitId)` |
| 15 | 283–284 | membersihkan *cache* dasbor; `return { dipulihkan }` |
| 16 | 285 | akhir |

**Gambar D.3 Graf alir `pulihkan`**

![Graf alir pulihkan](Gambar/Graf/Gambar D.3 Graf alir pulihkan.png){lebar=6.2cm}

Jalur WB-F10-J7 melewati perulangan pada simpul 5 dan 6 lebih dari satu kali. Jalur ini independen terhadap jalur lain karena merupakan satu-satunya jalur yang menempuh siklus 5-6-5 lebih dari sekali, sedangkan siklus 13-14-13 hanya ditempuh oleh WB-F10-J3. Kasus uji ditunjukkan pada Tabel D.6.

**Tabel D.6 Kasus uji jalur dasar `pulihkan`**

| Kode | Jalur | Masukan | Hasil yang diharapkan | Hasil |
|---|---|---|---|---|
| WB-F10-J1 | 1-2-3-16 | Kelompok progres yang dihapus 31 hari lalu, masa simpan 30 hari | Ditolak dengan status 410 | Lulus |
| WB-F10-J2 | 1-2-4-5-6-5-12-13-15-16 | Kelompok berisi satu pembayaran | Satu baris dipulihkan; total pembayaran kembali seperti sebelum dihapus; tidak ada unit yang dihitung ulang | Lulus |
| WB-F10-J3 | 1-2-4-5-6-5-12-13-14-13-15-16 | Kelompok berisi satu progres tanpa foto | Progres kembali dan persentase unit dihitung ulang | Lulus |
| WB-F10-J4 | 1-2-4-5-6-7-8-16 | Kelompok pembayaran yang kepemilikan unitnya juga terhapus | Ditolak dengan status 409, induk masih terhapus | Lulus |
| WB-F10-J5 | 1-2-4-5-6-7-9-10-16 | Kelompok progres yang barisnya sudah dibuat ulang | Ditolak dengan status 409, identitas sudah ada | Lulus |
| WB-F10-J6 | 1-2-4-5-6-7-9-11-16 | Kelompok progres yang isi arsipnya tidak memuat tahap | Galat basis data `23502` diteruskan tanpa status penolakan aplikasi | Lulus |
| WB-F10-J7 | 1-2-4-5-6-(5-6)n-5-12-13-15-16 | Kelompok kepemilikan unit beserta seluruh pembayarannya | Seluruh baris dipulihkan bersama; jumlah pembayaran kembali seperti semula | Lulus |
