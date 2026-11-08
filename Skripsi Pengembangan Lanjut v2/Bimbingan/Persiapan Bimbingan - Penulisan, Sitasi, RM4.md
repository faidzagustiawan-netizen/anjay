# Persiapan Bimbingan: Penulisan, Sitasi, dan Rumusan Masalah 4

Bawa cetakan Panduan Skripsi Filkom v3.0 hlm. 53, 67, dan 68.

## A. Penulisan

**Titik dua di tengah kalimat diganti kata hubung.** Dosen sudah menegaskan ini.

| Sebelum | Sesudah |
|---|---|
| …mengikuti prinsip hak minimum: pengguna hanya mendapat akses… | …mengikuti prinsip hak minimum, yaitu pengguna hanya mendapat akses… |

Kata hubung yang bisa dipakai: *yaitu* (penjelasan), *antara lain* atau *seperti* (contoh), *berupa* (wujud). Titik dua tetap boleh dipakai sebelum daftar bernomor.

Jawaban: "Baik, Bu. Semua titik dua di tengah kalimat saya ganti dengan kata hubung."

**Daftar referensi ("perbaiki penulisan")**
- Spasi renggang muncul karena paragraf rata kiri-kanan. Perbaikannya: ubah menjadi rata kiri.
- Bentuk entri belum seragam. Dewi dan Asmunin memakai "[online] Tersedia di …", sedangkan entri lain memakai DOI.
- Tanyakan kepada dosen: "Apakah format p./pp. di daftar referensi juga perlu diubah, Bu?"

## B. Cara mengutip

**Dasar:** Panduan Skripsi Filkom v3.0, Subbab 3.6.6, gaya Harvard-Anglia adaptasi Filkom (hlm. 53).

| Kasus | Bentuk | Dasar panduan |
|---|---|---|
| Parafrase umum | (Pressman, 2010) | Butir 1 |
| Parafrase atas halaman tertentu | (Pressman, 2010, p.462) | Butir 25, hlm. 67 |
| Rentang halaman | (Joint Task Force, 2022, pp.11–12) | Butir 25, hlm. 67 |
| Kutipan langsung | "…" (Basalamah, 2009, p.40) | Butir 26, hlm. 67 |
| Dua atau tiga penulis | (Rumbaugh, Jacobson dan Booch, 2005) | Butir 2 |
| Empat penulis atau lebih | (Kim, et al., 2020) | Butir 2 |
| Sumber yang dikutip sumber lain | (Botha dan Eloff, 2001 disitasi dalam Kim, et al., 2020, p.167) | Butir 27, hlm. 68 |

**Kemungkinan pertanyaan dosen**

1. *"Kenapa ada p.?"*
   Jawaban: "Panduan Filkom butir 25 menyebutkan nomor halaman membantu pembaca melacak sumber, terutama untuk parafrase kalimat tertentu. Kalau Ibu menginginkan format lain, misalnya hlm. atau tanpa halaman, saya ikuti."
   Lalu pastikan dua hal: bentuk yang diminta, dan apakah perubahannya berlaku juga di daftar referensi.
2. *"Kenapa memakai 'disitasi dalam'?"*
   Jawaban: "Saya tidak membaca naskah asli Chikofsky (1990) dan Botha dan Eloff (2001), hanya ringkasannya di Pressman dan Kim. Panduan butir 27 mengatur bentuk ini. Kalau naskah aslinya dapat saya peroleh, saya ganti dengan sitasi langsung."
3. *"Apakah semua sumber sudah kamu baca?"*
   Jawaban: "Sudah, Bu. Pada 13 Oktober saya mencocokkan setiap klaim dengan halaman sumbernya. Ada temuan yang sedang diperbaiki, misalnya Herdiansah hlm. 458 ternyata membahas penghapusan data."

## C. Rumusan masalah 4: perbandingan sebelum dan sesudah

RM4: *Bagaimana perbandingan kemampuan pengendalian sistem sebelum dan sesudah pengembangan lanjut?*

### Penjelasan singkat (hafalkan)

> "Yang dibandingkan adalah **kemampuan sistem mengendalikan kesalahan**, bukan efisiensi kerja perusahaan. Caranya, **skenario yang sama** dijalankan di **dua salinan sistem**, yaitu sistem lama dan sistem hasil pengembangan, dengan **data awal yang sama**. Hasilnya dinilai dengan lima ukuran pada Tabel 3.2."

### Asal data "sebelum" (dua jenis, jangan tertukar)

| Jenis | Asal | Cara mengambil | Kegunaan |
|---|---|---|---|
| Kondisi awal | Salinan basis data asli per 12 Oktober 2026, sudah dianonimkan | Skrip menghitung data, misalnya 988 dari 1.001 catatan audit atas nama akun admin, 261 perubahan pembayaran tanpa nilai lama, dan 74 penghapusan permanen | Membuktikan bahwa masalahnya ada (Bab 1 dan Bab 4). **Tidak dibandingkan langsung** dengan hasil skenario |
| Hasil skenario pada sistem lama | Salinan sistem lama di lingkungan uji | Lima skenario kesalahan dijalankan, lalu hasilnya dicatat | Angka "sebelum" pada perbandingan |

### Asal data "sesudah"

Lima skenario yang sama dijalankan pada sistem hasil pengembangan. Data dikembalikan ke kondisi awal sebelum setiap skenario agar perbandingannya adil.

Kelima skenario disusun dari pola kesalahan yang ditemukan di basis data:
1. Progres keliru diajukan, lalu progres yang sudah terbit diubah.
2. Staf menyetujui ajuannya sendiri.
3. Staf mengubah atau menghapus data di luar bidangnya.
4. Nominal pembayaran diubah, lalu perubahannya ditelusuri.
5. Pembayaran terhapus keliru, lalu datanya dipulihkan.

### Cara memeriksa (adaptasi NIST SP 800-53A, metode telaah dan uji)

1. **Telaah:** memeriksa matriks hak akses, aturan verifikasi, dan struktur catatan audit.
2. **Uji:** menjalankan skenario, lalu mencocokkan empat bukti:
   - respons sistem (diterima atau ditolak),
   - isi basis data sebelum dan sesudah aksi (hasil query),
   - catatan audit (pelaku, waktu, nilai lama dan baru),
   - tampilan aplikasi pembeli dan notifikasi.
3. Bukti setiap skenario disimpan (tangkapan layar dan hasil query), lalu dihitung menurut rumus Tabel 3.2.

### Contoh yang mudah dijelaskan

**Skenario 4, nominal pembayaran diubah**

| Hal yang dicatat | Sistem lama | Sistem baru |
|---|---|---|
| Pelaku | Akun admin bersama, orangnya tidak diketahui | Akun perorangan |
| Nilai lama | Tidak tercatat (sesuai temuan 261 kasus) | Tercatat |
| Nilai baru | Tercatat | Tercatat |
| Hasil ukuran | Keterlacakan dan cakupan audit tidak terpenuhi | Terpenuhi |

**Skenario 2, staf menyetujui ajuannya sendiri**

| Sistem lama | Sistem baru |
|---|---|
| Tidak ada tahap persetujuan. Progres yang disimpan langsung tampil ke pembeli. | Sistem menolak aksi itu. Progres belum tampil sampai orang lain menyetujui. |

### Keterbatasan (akui sebelum ditanya)

- Pengujian berlangsung di lingkungan uji, bukan sistem produksi (Batasan 1.5 no. 2). Karena itu tidak ada data "sesudah" dari pemakaian nyata.
- Skenario disusun peneliti. Untuk mengurangi bias, skenario diturunkan dari pola kesalahan di basis data.
- Sistem lama tidak punya aksi persetujuan, sehingga diuji dengan tindakan yang setara secara bisnis, yaitu menyimpan langsung.
- Persetujuan yang tercatat belum menjamin isi progres benar-benar diperiksa.

### Bila dosen meminta perbaikan metode, opsi yang bisa ditawarkan

- **Lembar pengamatan per skenario**: tabel berisi langkah, hasil yang diharapkan, hasil aktual, dan bukti, untuk kedua sistem.
- **Pengawas perusahaan ikut menjalankan atau menyaksikan skenario**, agar hasilnya tidak hanya dinilai peneliti.
- **Uji coba singkat dengan data nyata**, hanya bila perusahaan mengizinkan. Ini mengubah batasan penelitian, jadi perlu persetujuan dosen.

### Celah di naskah yang perlu diperbaiki

- Tujuan 4 menyebut "berdasarkan ukuran pada **Tabel 1.1**", padahal kelima ukuran didefinisikan pada **Tabel 3.2**. Tabel 1.1 hanya memetakan masalah ke ukuran. Kalau ditanya, jawab bahwa definisi ukuran ada di Tabel 3.2 dan rujukan di Tujuan 4 akan dibetulkan.
