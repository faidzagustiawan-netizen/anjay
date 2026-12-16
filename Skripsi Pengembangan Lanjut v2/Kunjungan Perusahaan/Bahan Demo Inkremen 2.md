# Bahan Demo dan Evaluasi Inkremen 2

**Penelitian:** Pengembangan lanjut PodoRukun Track (skripsi, Universitas Brawijaya)
**Peneliti:** Muhammad Faidz Agustiawan (235150400111013)
**Narasumber / jabatan:** ........................ **Tanggal:** ........................
**Tempat / cara:** ........................ **Mulai–selesai:** ........................

Lembar ini dipakai pada tahap penyerahan dan evaluasi inkremen 2. Peneliti memperagakan hasil pengembangan di lingkungan uji melalui berbagi layar, lalu pengawas menilai apakah hasilnya sesuai dengan kebutuhan yang disampaikan pada wawancara 15 Desember 2026. Lingkungan uji memakai salinan data 12 Oktober 2026 yang nama, surel, dan nomor teleponnya sudah disamarkan. Sistem yang sedang dipakai perusahaan tidak diubah.

## 1. Apa yang berubah pada inkremen 2

| Sebelum | Sesudah inkremen 2 |
|---|---|
| Perusahaan tidak dapat mengetahui siapa yang mengubah atau menghapus data | Setiap pembuatan, perubahan, penghapusan, dan pemulihan data tercatat beserta pelaku dan waktunya |
| Catatan riwayat hanya berisi jenis aksi, tanpa isi data | Catatan perubahan memuat isi sebelum dan sesudah diubah; catatan penghapusan memuat isi data yang dihapus |
| Data yang dihapus langsung hilang dan tidak dapat dikembalikan | Data yang dihapus disimpan selama masa simpan 30 hari dan dapat dipulihkan pengawas beserta fotonya |
| – | Pengawas dapat mengubah masa simpan dan memusnahkan data terhapus lebih awal |
| – | Catatan riwayat tidak dapat diubah atau dihapus oleh siapa pun dan disimpan selama 30 hari |

Pembagian hak inkremen 1 tetap berlaku. Menu Log Aktivitas dan Data Terhapus hanya tersedia bagi pengawas.

## 2. Data yang dicatat

Daftar ini sama dengan daftar yang disetujui pada wawancara 15 Desember 2026 (B6). Tanda ✓ berarti operasi dicatat, dan – berarti tidak berlaku.

| Data | Dibuat | Diubah | Dihapus | Dapat dipulihkan |
|---|---|---|---|---|
| Progres | ✓ | ✓ | ✓ | ✓ |
| Foto dokumentasi | ✓ | – | ✓ | ✓ |
| Pembayaran | ✓ | ✓ | ✓ | ✓ |
| Kepemilikan unit | ✓ | ✓ | ✓ | ✓ |
| Proyek | ✓ | ✓ | ✓ | ✓ |
| Klaster | ✓ | ✓ | ✓ | ✓ |
| Unit | ✓ | ✓ | ✓ | ✓ |
| Jadwal pembangunan | ✓ | ✓ | ✓ | ✓ |
| Serah terima dan retensi | ✓ | ✓ | ✓ | ✓ |
| Akun staf | ✓ | ✓ | ✓ (dinonaktifkan) | – |
| Hak peran (menu Hak Akses) | – | ✓ | – | – |

Kata sandi tidak pernah disimpan di catatan. Perubahan kata sandi hanya ditandai "(diubah)".

## 3. Skenario demo

Seluruh skenario memakai satu unit Perusahaan A. Peneliti masuk bergantian sebagai tim teknis, CS, dan pengawas. Kolom **Hasil** diisi S (sesuai) atau TS (tidak sesuai), dan kolom **Catatan** diisi tanggapan pengawas.

| Kode | Pelaku | Langkah | Yang diharapkan | Hasil | Catatan |
|---|---|---|---|---|---|
| D1 | Tim teknis | Membuka unit, tab Progress & Docs, lalu mengubah catatan satu tahap progres | Perubahan tersimpan | | |
| D2 | Pengawas | Membuka menu Log Aktivitas, memilih unit yang sama pada saringan Unit | Tampil catatan Ubah progres dengan pelaku tim teknis, waktu, serta isi catatan sebelum dan sesudah diubah | | |
| D3 | CS, lalu pengawas | CS mencatat satu transaksi pembayaran pada unit yang sama. Pengawas memilih akun CS pada saringan Pelaku | Pembayaran tersimpan; hanya catatan dengan pelaku CS yang tampil, termasuk catatan Buat pembayaran | | |
| D4 | Tim teknis, lalu CS | Melihat menu, lalu membuka alamat halaman Log Aktivitas secara langsung | Menu Log Aktivitas dan Data Terhapus tidak ada; halaman tidak dapat dibuka | | |
| D5 | Pengawas | Membuka satu catatan pada Log Aktivitas | Catatan hanya dapat dibaca; tidak ada tombol ubah atau hapus | | |
| D6 | Tim teknis | Menghapus satu tahap progres yang memiliki foto | Tahap dan fotonya hilang dari halaman unit; persentase progres unit menyesuaikan | | |
| D7 | CS | Menghapus pembayaran dari D3 | Pembayaran hilang dari daftar; jumlah sudah dibayar berkurang | | |
| D8 | Pengawas | Membuka menu Data Terhapus | Tampil progres beserta fotonya dan pembayaran dari D6–D7, lengkap dengan penghapus, waktu hapus, dan sisa masa simpan; pada Log Aktivitas tampil catatan Hapus beserta isi data yang dihapus | | |
| D9 | Pengawas | Memulihkan progres dari D6 | Tahap progres kembali tampil bersama fotonya; persentase progres unit kembali; tercatat sebagai Pulihkan | | |
| D10 | Pengawas | Memulihkan pembayaran dari D7 | Pembayaran kembali tampil; jumlah sudah dibayar kembali bertambah | | |
| D11 | Pengawas | Mengubah masa simpan data terhapus menjadi 45 hari, lalu mengembalikannya ke 30 hari | Sisa masa simpan pada daftar ikut berubah; kedua perubahan tercatat pada Log Aktivitas | | |
| D12 | CS, lalu pengawas | CS menghapus pembayaran dari D3 sekali lagi. Pengawas memusnahkannya dari menu Data Terhapus | Pembayaran hilang dari Data Terhapus dan tidak dapat dipulihkan; isi catatan pembayaran tersebut pada Log Aktivitas dikosongkan, sedangkan pelaku dan waktunya tetap | | |
| D13 | Pengawas | Mengubah satu hak CS pada menu Hak Akses, lalu mengembalikannya | Kedua perubahan tercatat sebagai Ubah hak peran | | |
| D14 | Pengawas | Mengganti kata sandi akun uji tim teknis dari menu Pengguna | Pada Log Aktivitas, kata sandi hanya ditandai "(diubah)" tanpa isi | | |

## 4. Pertanyaan evaluasi

| Kode | Pertanyaan | Jawaban |
|---|---|---|
| E1 | Apakah isi setiap catatan (pelaku, waktu, aksi, isi sebelum dan sesudah) cukup untuk mengetahui siapa yang mengubah atau menghapus data? | |
| E2 | Log Aktivitas dapat dicari menurut unit, jenis data, pelaku, dan rentang tanggal. Apakah cara pencarian ini cukup? | |
| E3 | Apakah informasi pada menu Data Terhapus (data, penghapus, waktu, sisa masa simpan) cukup untuk memutuskan data mana yang perlu dipulihkan? | |
| E4 | Apakah hasil pemulihan progres beserta fotonya dan pembayaran beserta jumlah sudah dibayar sudah sesuai harapan? | |
| E5 | Setelah pembayaran dimusnahkan, isi catatannya dikosongkan, sedangkan pelaku dan waktunya tetap. Apakah hal ini sesuai? | |
| E6 | Akun pembeli juga tercatat saat dibuat, diubah, dan dihapus, tetapi akun pembeli yang dihapus tidak dapat dipulihkan. Apakah hal ini sesuai, atau akun pembeli juga perlu dapat dipulihkan? | |
| E7 | Pada evaluasi inkremen 1 disebutkan 12 akun perorangan untuk tiga perusahaan dan lima akun admin bersama. Siapa pemegang dua akun admin bersama lainnya (cukup bidang), dan apakah kelimanya boleh dinonaktifkan setelah akun perorangan dibuat? | |
| E8 | Kapan inkremen 1 dan 2 dapat dipasang pada sistem yang dipakai perusahaan, dan siapa yang perlu dihubungi? | |
| E9 | Adakah kebutuhan lain terkait catatan riwayat dan pemulihan data yang belum tercakup? | |

## 5. Kesimpulan evaluasi inkremen 2

| Pilihan | Centang |
|---|---|
| Diterima tanpa perubahan | ☐ |
| Diterima dengan perubahan (tuliskan pada catatan) | ☐ |
| Belum diterima (tuliskan alasannya pada catatan) | ☐ |

**Perubahan yang diminta:**

...........................................................................................................

...........................................................................................................

...........................................................................................................

| Pengawas | Peneliti |
|---|---|
| <br><br><br>(........................) | <br><br><br>Muhammad Faidz Agustiawan |

---

## Lampiran peneliti (tidak dicetak untuk narasumber)

### Persiapan sebelum demo

1. Kirim lembar ini kepada pengawas sebelum demo daring (B5.2). Sesudah demo, minta lembar terisi dan bertanda tangan dikirim kembali dalam bentuk foto atau pindaian.
2. Nyalakan Docker Desktop, lalu `.\lokal.ps1 start` di folder `Sistem`.
3. `.\lokal.ps1 reset` agar data kembali ke salinan 12 Oktober; migrasi 0004, 0005, dan 0006 serta akun uji dibuat otomatis. Kredensial ada di `Sistem/.local/akun-uji.txt`.
4. Jalankan backend (`npm run start` di `backend`) dan frontend (`npm run dev` di `frontend`), atau lewat konfigurasi `prtrack-backend` dan `prtrack-frontend`.
5. Jalankan `npx vitest run` di `backend`; pastikan seluruh 557 kasus uji lulus (509 inkremen 1, 22 *white box* dan 26 *black box* inkremen 2; rincian di `Pengujian/Hasil Pengujian Inkremen 2.md`).
6. Unit demo: Proyek A02, Blok A, Unit A-04 (Perusahaan A; 3 tahap progres, 5 foto, 18 pembayaran). Untuk D6 pilih tahap yang memiliki foto.
7. Buka tiga jendela peramban terpisah (misalnya profil berbeda atau jendela penyamaran) untuk akun `uji.teknis`, `uji.cs`, dan `uji.lokal` agar perpindahan peran tidak memerlukan keluar-masuk.
8. Sesudah D13 dan D14, pastikan hak CS kembali ke pengaturan awal dan catat kata sandi baru akun uji tim teknis, atau jalankan `.\lokal.ps1 reset` setelah demo.
9. Siapkan rekaman layar setiap skenario sebagai cadangan bila sambungan daring terganggu.

### Pemetaan skenario ke kebutuhan dan kasus uji

| Skenario | Kebutuhan | Kasus uji otomatis |
|---|---|---|
| D1, D2, D3 | KF-05, KF-07 | KU-49, KU-50, KU-54, WB-F7-J1, WB-F7-J5 |
| D4 | KF-07 | KU-55 |
| D5 | KF-06 | KU-52, KU-53 |
| D6, D7, D8 | KF-05, KF-08 | KU-56, KU-57, WB-F7-J9 |
| D9, D10 | KF-09 | KU-58, WB-F10-J2, WB-F10-J3 |
| D11 | KF-08 | KU-63, WB-F7-J3 |
| D12 | KF-10 | KU-61, KU-62 |
| D13 | KF-05 | WB-F7-J2 |
| D14 | KNF-06 | KU-51, WB-F7-J7 |

KF-06 bagian masa simpan *log* (pemusnahan otomatis catatan berumur lebih dari 30 hari), KF-08 bagian pemusnahan otomatis data terhapus (KU-59, KU-60), KNF-02 (KU-64), dan KNF-04 tidak diperagakan karena membutuhkan waktu berlalu atau kegagalan buatan; seluruhnya dibuktikan oleh kasus uji otomatis.

### Sesudah demo

- Salin jawaban E1–E9 dan kesimpulan ke berkas hasil evaluasi (kode jawaban E2.x) untuk dipakai sebagai bukti tahap penyerahan dan evaluasi inkremen 2 di Bab 5.
- Jawaban E6 menutup butir konfirmasi akun pembeli dan jawaban E7 menutup butir akun admin bersama pada `Hasil Wawancara Inkremen 2.md` bagian F.4.
- Catat perubahan yang benar-benar terjadi akibat evaluasi, atau nyatakan tidak ada perubahan beserta alasannya.
