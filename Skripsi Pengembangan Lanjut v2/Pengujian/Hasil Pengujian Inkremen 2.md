# Hasil Pengujian Inkremen 2

<!-- Bahan Bab 6 subbab pengujian inkremen 2. Dihasilkan dari keluaran Vitest pada 2026-12-16; KU-54 per pelaku ditambahkan pada hari yang sama.
Log lengkap: "Log Vitest Inkremen 2.txt" di folder yang sama. Kode uji:
Sistem/backend/tests/inkremen2-whitebox.test.js dan inkremen2-aktivitas.test.js.
Graf alir: Alat/buat_graf_alir_inkremen2.py. Rincian F8-F10: Proposal/Lampiran D.
Bagian black box masih ringkas; tabel per pasangan Tabel 4.9 menyusul saat 6.2 ditulis. -->

## 1. Ringkasan

Pengujian inkremen 2 terdiri atas pengujian *white box* dan pengujian *black box* sesuai subbab 3.6.4. Seluruh kasus uji dijalankan otomatis dengan Vitest. Kasus uji inkremen 1 dijalankan ulang sebagai uji regresi.

| Pengujian | Berkas uji | Kasus uji | Lulus | Gagal |
|---|---|---|---|---|
| *White box* (jalur dasar) | `inkremen2-whitebox.test.js` | 22 | 22 | 0 |
| *Black box* log aktivitas dan hapus sementara | `inkremen2-aktivitas.test.js` | 26 | 26 | 0 |
| Regresi inkremen 1 | tiga berkas `inkremen1-*.test.js` | 509 | 509 | 0 |
| **Jumlah** | | **557** | **557** | **0** |

Lingkungan pengujian adalah sebagai berikut.

1. Node.js 25.5.0, Vitest 3.2.6, Fastify 5.8, PostgreSQL 18, dan Redis 7 di laptop peneliti.
2. Basis data `podorukuntrack_dev` dengan migrasi `0006_log_aktivitas.sql` serta akun uji `uji.lokal`, `uji.teknis`, dan `uji.cs`.
3. Uji *white box* F7, F9, dan F10 dijalankan langsung pada basis data karena keputusan F7 berada di dalam *trigger* basis data. Setiap kasus berjalan di dalam transaksi yang dibatalkan di akhir kasus sehingga data dan catatan *log* tidak berubah. F8 diuji tanpa basis data.
4. Uji *black box* memanggil antarmuka pemrograman aplikasi melalui `app.inject` dengan token setiap peran. Data yang dihapus uji dipulihkan kembali, dan catatan *log* yang dibuat uji dibersihkan sesudahnya dengan izin pemeliharaan *log*.

Inkremen 2 dinyatakan lulus pengujian karena seluruh kasus uji *white box* dan *black box* lulus dan seluruh kasus uji inkremen 1 tetap lulus.

## 2. Pengujian *white box*

Dua fungsi inkremen kedua pada Tabel 3.3 diwujudkan oleh empat fungsi kode. Pembentukan catatan *log* aktivitas diwujudkan oleh *trigger* `pr_catat_aktivitas` (F7). Pemulihan data terhapus diwujudkan oleh `authorize` untuk hak memulihkan (F8), `ambilKelompok` untuk keberadaan data terhapus (F9), dan `pulihkan` untuk masa simpan dan pemasukan ulang data (F10).

### 2.1 Kompleksitas siklomatis

**Tabel 6.x Kompleksitas siklomatis fungsi inkremen 2 yang diuji**

| Kode | Fungsi | Keputusan yang diuji | N | E | P | V(G) = E − N + 2 | V(G) = P + 1 | Kasus uji | Lulus |
|---|---|---|---|---|---|---|---|---|---|
| F7 | `pr_catat_aktivitas` | Jenis operasi, identitas baris menurut entitas, ada tidaknya nilai yang berubah, penanda kata sandi, dan penyalinan ke arsip | 19 | 26 | 8 | 9 | 9 | 9 | 9 |
| F8 | `authorize` | Pengguna ada dan berperan pengawas | 4 | 5 | 2 | 3 | 3 | 3 | 3 |
| F9 | `ambilKelompok` | Kode kelompok sah dan data terhapus ditemukan | 7 | 8 | 2 | 3 | 3 | 3 | 3 |
| F10 | `pulihkan` | Masa simpan, keberhasilan pemasukan ulang, jenis galat, dan hitung ulang progres unit | 16 | 21 | 6 | 7 | 7 | 7 | 7 |
| | **Jumlah** | | | | | | | **22** | **22** |

Keterangan: N jumlah simpul, E jumlah sisi, P jumlah simpul predikat.

### 2.2 Penyesuaian kode sebelum pengujian

Bentuk pertama `pr_catat_aktivitas` memeriksa jenis operasi (`TG_OP`) di empat tempat terpisah dan memiliki 17 simpul predikat. Karena pemeriksaan tersebut saling bergantung, sebagian jalur dasar tidak dapat ditempuh, misalnya jalur yang menyalin baris ke arsip pada operasi ubah. Fungsi tersebut disusun ulang sehingga setiap jenis operasi ditangani pada cabangnya sendiri, perulangan atas daftar kolom rahasia diganti operasi himpunan, dan kolom `last_login_at` serta `apple_refresh_token` dijadikan kolom yang diabaikan pada tabel akun. Perilaku pencatatan tidak berubah, yang dibuktikan dengan lulusnya seluruh 534 kasus uji yang sudah ada sebelum penyusunan ulang. Sesudah penyusunan ulang, F7 memiliki 8 simpul predikat dan seluruh 9 jalur independennya dapat ditempuh.

### 2.3 F7 `pr_catat_aktivitas`

*Trigger* `pr_catat_aktivitas` dipasang pada 14 tabel dan dijalankan oleh basis data pada setiap penyisipan, perubahan, dan penghapusan baris. Kode lengkapnya ada pada `drizzle/0006_log_aktivitas.sql` baris 128–199.

**Tabel 6.x Simpul graf alir `pr_catat_aktivitas`**

| Simpul | Baris | Pernyataan |
|---|---|---|
| 1 | 144 | `TG_TABLE_NAME = 'role_permissions'` (predikat) |
| 2 | 145 | identitas baris = peran:fitur |
| 3 | 146 | `TG_TABLE_NAME = 'app_settings'` (predikat) |
| 4 | 147 | identitas baris = kunci pengaturan |
| 5 | 149 | identitas baris = `id` |
| 6 | 151–154 | mencari unit dan perusahaan; `TG_OP = 'INSERT'` (predikat) |
| 7 | 155–156 | nilai baru tanpa kolom rahasia; `pr.operasi = 'pulihkan'` (predikat) |
| 8 | 157 | operasi = pulihkan |
| 9 | 159 | operasi = buat |
| 10 | 161 | `TG_OP = 'UPDATE'` (predikat) |
| 11 | 162–166 | nilai lama dan baru; hanya kolom turunan yang berubah (predikat) |
| 12 | 167 | `RETURN NULL`, tidak dicatat |
| 13 | 170 | `password_hash` berubah (predikat) |
| 14 | 171–172 | kata sandi ditandai "(diubah)" tanpa nilainya |
| 15 | 175–180 | menyimpan hanya kolom yang berubah; operasi = ubah |
| 16 | 182–186 | nilai lama tanpa kolom rahasia; operasi = hapus; `TG_ARGV[0] = 'arsip'` (predikat) |
| 17 | 187–188 | menyalin baris utuh ke `deleted_records` |
| 18 | 192–198 | menyisipkan catatan ke `activity_logs`; `RETURN OLD` |
| 19 | 199 | akhir |

Graf alir: `Proposal/Gambar/Graf/Gambar 6.2 Graf alir pr_catat_aktivitas.png`.

**Tabel 6.x Kasus uji jalur dasar `pr_catat_aktivitas`**

| Kode | Jalur | Masukan | Hasil yang diharapkan | Hasil |
|---|---|---|---|---|
| WB-F7-J1 | 1-3-5-6-10-11-13-15-18-19 | Tim teknis mengubah catatan progres | Operasi ubah; nilai lama dan baru hanya berisi kolom catatan; pelaku tim teknis | Lulus |
| WB-F7-J2 | 1-2-6-10-11-13-15-18-19 | Hak hapus jadwal CS diubah | Identitas baris `cs:jadwal`; hanya kolom hapus yang dicatat | Lulus |
| WB-F7-J3 | 1-3-4-6-10-11-13-15-18-19 | Masa simpan diubah menjadi 45 hari | Identitas baris `masa_simpan_hari`; nilai baru 45 | Lulus |
| WB-F7-J4 | 1-3-5-6-7-8-18-19 | Progres yang dihapus disisipkan kembali saat pemulihan | Operasi pulihkan; nilai lama kosong | Lulus |
| WB-F7-J5 | 1-3-5-6-7-9-18-19 | Progres baru disisipkan | Operasi buat | Lulus |
| WB-F7-J6 | 1-3-5-6-10-11-12-19 | Hanya waktu pembaruan progres yang berubah | Tidak ada catatan baru | Lulus |
| WB-F7-J7 | 1-3-5-6-10-11-13-14-15-18-19 | Kata sandi akun diubah | Nilai baru "(diubah)", nilai lama kosong; isi kata sandi tidak tersimpan | Lulus |
| WB-F7-J8 | 1-3-5-6-10-16-18-19 | Akun dihapus | Operasi hapus tanpa kata sandi; tidak masuk arsip | Lulus |
| WB-F7-J9 | 1-3-5-6-10-16-17-18-19 | Progres dihapus | Operasi hapus; baris utuh masuk arsip beserta unit dan pelaku | Lulus |

### 2.4 F8 sampai F10

Simpul, graf alir, dan kasus uji F8 `authorize`, F9 `ambilKelompok`, dan F10 `pulihkan` ada di Lampiran D (Tabel D.1 sampai D.6). Seluruh 13 kasus uji lulus.

## 3. Pengujian *black box*

| Kode | Kebutuhan | Kasus uji | Hasil |
|---|---|---|---|
| KU-49 | KF-05 | Perubahan progres oleh tim teknis tercatat dengan pelaku, nilai lama, dan nilai baru | Lulus |
| KU-50 | KF-05 | Pembuatan pembayaran oleh CS tercatat sebagai operasi buat | Lulus |
| KU-51 | KF-05, KNF-06 | Kata sandi tidak disimpan di *log*, hanya ditandai berubah | Lulus |
| KU-52 | KF-06 | Tidak ada rute untuk mengubah atau menghapus catatan *log* | Lulus |
| KU-53 | KF-06 | Basis data menolak perubahan dan penghapusan langsung catatan *log* | Lulus |
| KU-54 | KF-07 | Pengawas mencari *log* per unit dan per pelaku (2 kasus) | Lulus (2) |
| KU-55 | KF-07, KF-08 | Tim teknis dan CS tidak dapat membuka *log*, data terhapus, dan pemulihan | Lulus |
| KU-56 | KF-08 | Progres yang dihapus tidak tampil dan tersimpan bersama fotonya | Lulus |
| KU-57 | KF-08 | Pengawas melihat data terhapus beserta pelaku dan sisa masa simpan | Lulus |
| KU-58 | KF-09 | Pemulihan mengembalikan progres, fotonya, dan persentase unit | Lulus |
| KU-59 | KF-09 | Data yang masa simpannya berakhir tidak dapat dipulihkan | Lulus |
| KU-60 | KF-10 | Tugas terjadwal memusnahkan data yang melewati masa simpan | Lulus |
| KU-61 | KF-10 | Pemusnahan mengosongkan isi *log* pembayaran, sedangkan pelaku dan waktu tetap | Lulus |
| KU-62 | KF-10 | Pengawas memusnahkan data lebih awal | Lulus |
| KU-63 | Masa simpan | *Boundary value analysis* 0, 1, 2, 364, 365, 366 hari, bukan angka, dan pecahan (8 kasus), serta penolakan perubahan oleh CS | Lulus (9) |
| KU-64 | KNF-02 | Perubahan dan catatan *log* satu permintaan berada dalam satu transaksi dan batal bersama bila proses gagal (2 kasus) | Lulus (2) |

## 4. Temuan selama pengujian

1. **Transaksi permintaan tertahan.** Controller sistem lama mengakhiri penangan dengan `return reply.send(…)`, sedangkan objek balasan Fastify bersifat *thenable*. Akibatnya janji penangan baru selesai sesudah respons terkirim, padahal pengiriman respons menunggu transaksi disimpan, sehingga permintaan tertahan. Pembungkus transaksi diubah agar transaksi disimpan pada saat yang lebih dahulu terjadi, yaitu penangan selesai atau respons mulai dikirim.
2. **Hak jadwal bergeser pada basis data kerja.** Dua kasus uji inkremen 1 gagal karena hak jadwal tim teknis dan CS tertukar. Catatan *log* aktivitas menunjukkan bahwa keadaan tersebut sudah ada sebelum pengujian, sehingga yang bergeser adalah data, bukan kode. Hak dikembalikan ke pengaturan awal migrasi 0005, lalu seluruh kasus lulus.
3. **Persentase unit pada data lama.** Sebagian unit menyimpan persentase progres yang tidak sesuai rumus sistem karena nama tahap progres tidak cocok dengan nama tugas jadwal. Sesudah pemulihan, persentase unit dihitung ulang dengan rumus yang sama seperti saat progres diubah, sehingga kasus uji membandingkan hasilnya dengan rumus sistem.
4. **Bentuk *trigger* pencatat.** Lihat bagian 2.2.
