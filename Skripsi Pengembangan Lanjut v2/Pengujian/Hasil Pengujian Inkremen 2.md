# Hasil Pengujian Inkremen 2

<!-- Bahan Bab 6 subbab pengujian inkremen 2. Dihasilkan dari keluaran Vitest pada 2026-12-16; KU-54 per pelaku ditambahkan pada hari yang sama.
Log lengkap: "Log Vitest Inkremen 2.txt" di folder yang sama. Kode uji:
Sistem/backend/tests/inkremen2-whitebox.test.js dan inkremen2-aktivitas.test.js.
Graf alir: Proposal/Gambar/Graf/*.drawio (draw.io). Rincian F8-F10: Proposal/Draf Bab 6.md subbab 6.2.2.
Uji cakupan per pasangan data dan operasi (KU-65..KU-103, bagian 3.1) ditambahkan 17 Desember 2026:
tests/inkremen2-cakupan.test.js. -->

## 1. Ringkasan

Pengujian inkremen 2 terdiri atas pengujian *white box* dan pengujian *black box* sesuai subbab 3.6.4. Seluruh kasus uji dijalankan otomatis dengan Vitest. Kasus uji inkremen 1 dijalankan ulang sebagai uji regresi.

| Pengujian | Berkas uji | Kasus uji | Lulus | Gagal |
|---|---|---|---|---|
| *White box* (jalur dasar) | `inkremen2-whitebox.test.js` | 22 | 22 | 0 |
| *Black box* log aktivitas dan hapus sementara | `inkremen2-aktivitas.test.js` | 26 | 26 | 0 |
| *Black box* cakupan *log* per pasangan data dan operasi | `inkremen2-cakupan.test.js` | 41 | 41 | 0 |
| Regresi inkremen 1 | tiga berkas `inkremen1-*.test.js` | 509 | 509 | 0 |
| **Jumlah** | | **598** | **598** | **0** |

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

Graf alir: `Proposal/Gambar/Graf/Gambar 6.7 Graf alir pr_catat_aktivitas.png`.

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

Simpul, graf alir, dan kasus uji F8 `authorize`, F9 `ambilKelompok`, dan F10 `pulihkan` ada di Bab 6 subbab 6.2.2.2 sampai 6.2.2.4 (Tabel 6.24 sampai 6.29). Seluruh 13 kasus uji lulus.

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

### 3.1 Cakupan *log* aktivitas per pasangan data dan operasi

KF-05 menetapkan satu kasus uji *black box* untuk setiap pasangan data dan operasi pada `Hasil Wawancara Inkremen 2.md` bagian E.3 (39 pasangan). Setiap kasus menjalankan operasi melalui antarmuka pemrograman aplikasi dengan peran yang berhak menurut matriks hak akses inkremen 1. Pengawas membuat dan menghapus proyek serta mengelola akun dan hak peran. Tim teknis mengelola progres dan foto, sedangkan CS mengelola data lainnya. Pemulihan selalu dijalankan pengawas.

Sesudah setiap operasi, catatan *log* aktivitas diperiksa kelengkapannya menurut definisi subbab 3.8. Catatan harus memuat pelaku dan perannya, waktu, dan identitas data. Selain itu, catatan pembuatan harus memuat nilai baru, catatan perubahan memuat nilai lama dan nilai baru, dan catatan penghapusan memuat nilai lama. Kasus dinyatakan lulus bila operasi berhasil dan catatannya lengkap. Untuk penghapusan, data juga harus tersimpan sebagai data terhapus.

Sistem lama menolak penghapusan selama data turunannya masih ada, misalnya serah terima sebelum retensinya dihapus. Karena itu seluruh data uji dihapus dari anak ke induk (KU-85 sampai KU-93), lalu dipulihkan dari induk ke anak (KU-94 sampai KU-102). Data uji dibuat baru pada perusahaan akun uji, lalu dimusnahkan sesudah pengujian. Unggah foto memakai penyimpanan tiruan karena penyimpanan berkas R2 tidak aktif di lingkungan uji.

**Tabel 6.x Hasil pengujian cakupan *log* aktivitas**

| Data | Buat | Ubah | Hapus | Pulihkan | Pelaku |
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
| Hak peran | – | KU-84 ✓ | – | – | Pengawas |

Keterangan: ✓ lulus; – tidak berlaku (bagian E.3). ¹ Berupa penonaktifan akun, tercatat sebagai perubahan status dari aktif menjadi nonaktif.

Seluruh 39 pasangan menghasilkan catatan *log* aktivitas yang lengkap, sehingga cakupan *log* aktivitas versi sesudah pengembangan pada lingkungan uji sama dengan 39/39 × 100% = 100% (Persamaan 3.3). Berkas uji juga memuat dua kasus lain. Kasus pertama memeriksa bahwa ke-39 pasangan tersebut seluruhnya telah dijalankan. Kasus kedua, KU-104, memeriksa bahwa perubahan status jadwal oleh CS tercatat (temuan 6).

## 4. Temuan selama pengujian

1. **Transaksi permintaan tertahan.** Controller sistem lama mengakhiri penangan dengan `return reply.send(…)`, sedangkan objek balasan Fastify bersifat *thenable*. Akibatnya janji penangan baru selesai sesudah respons terkirim, padahal pengiriman respons menunggu transaksi disimpan, sehingga permintaan tertahan. Pembungkus transaksi diubah agar transaksi disimpan pada saat yang lebih dahulu terjadi, yaitu penangan selesai atau respons mulai dikirim.
2. **Hak jadwal bergeser pada basis data kerja.** Dua kasus uji inkremen 1 gagal karena hak jadwal tim teknis dan CS tertukar. Catatan *log* aktivitas menunjukkan bahwa keadaan tersebut sudah ada sebelum pengujian, sehingga yang bergeser adalah data, bukan kode. Hak dikembalikan ke pengaturan awal migrasi 0005, lalu seluruh kasus lulus.
3. **Persentase unit pada data lama.** Sebagian unit menyimpan persentase progres yang tidak sesuai rumus sistem karena nama tahap progres tidak cocok dengan nama tugas jadwal. Sesudah pemulihan, persentase unit dihitung ulang dengan rumus yang sama seperti saat progres diubah, sehingga kasus uji membandingkan hasilnya dengan rumus sistem.
4. **Bentuk *trigger* pencatat.** Lihat bagian 2.2.
5. **Tanggal pembelian kosong pada kepemilikan unit (di luar inkremen 2).** Skema antarmuka pemrograman sistem lama membolehkan `tanggal_pembelian` dikosongkan, sedangkan kolom basis datanya wajib diisi. Pembuatan kepemilikan tanpa tanggal pembelian berakhir dengan galat server 500, bukan pesan validasi. Temuan ini berasal dari sistem lama, tidak berkaitan dengan *log* aktivitas, dan tidak diperbaiki agar perilaku fungsi lama tidak berubah (KNF-03). Kasus uji KU-68 mengisi tanggal pembelian. Temuan dicatat sebagai bahan saran.
6. **Perubahan status jadwal secara manual tidak tercatat (diperbaiki).** Kolom `status` jadwal pembangunan termasuk kolom yang diabaikan pencatat pada `0006_log_aktivitas.sql`, karena sistem menghitung ulang kolom itu dari progres. Akan tetapi, antarmuka pemrograman jadwal juga membolehkan staf mengubah `status` secara langsung, sehingga perubahan manual tersebut tidak tercatat. Penulis memutuskan perubahan itu dicatat. Migrasi `0007_log_status_jadwal.sql` memasang ulang *trigger* jadwal tanpa `status` pada daftar kolom yang diabaikan, sedangkan fungsi `pr_catat_aktivitas` (F7) tidak berubah sehingga hasil pengujian *white box* tetap berlaku. Sejak migrasi tersebut, perubahan status karena perhitungan ulang progres juga tercatat atas nama staf yang mengubah progres, karena keduanya berjalan dalam satu transaksi. Perbaikan diuji dengan KU-104 dan lulus, dan seluruh kasus uji inkremen 2 serta *white box* inkremen 1 dijalankan ulang dan tetap lulus.
7. **Pengubahan progres sebagian mengembalikan tahap dan persentase ke nilai bawaan (di luar inkremen 2, 17 Desember 2026).** `normalizeProgressInput` sistem lama mengganti isian yang tidak dikirim dengan `tahap = 'Progress'` dan persentase 0 sebelum `COALESCE`, sehingga PATCH yang hanya mengirim `catatan` ikut mengubah tahap dan persentase. Terlihat dari *log* aktivitas saat tangkapan layar disiapkan. Panel admin selalu mengirim seluruh isian. Tidak diperbaiki (KNF-03), bahan saran Bab 7. Akibat pada pengujian: KU-49 dan KU-64 semula mengirim `catatan` saja sehingga progres uji 9888b9b8 berubah menjadi tahap Progress 0%. Kedua kasus kini mengirim isian lengkap (`isianProgres()`), dan progres uji dikembalikan ke nilai snapshot 12 Oktober (Tahap 1, 90%) lewat API tim teknis.
8. **Ringkasan baris ubah pada menu Log Aktivitas (diperbaiki).** Ringkasan dibentuk dari `nilai_baru` yang hanya memuat kolom berubah, sehingga tampil "- 0%". Diganti "Kolom diubah: ..." (`aktivitas.service.js` baris 122, jumlah baris tetap sehingga nomor baris F9/F10 tidak bergeser).

Pengujian akhir sesudah temuan 6-8: 17 Desember 2026 22.08, 598 kasus lulus (`Log Vitest Akhir Inkremen 2.txt`).
