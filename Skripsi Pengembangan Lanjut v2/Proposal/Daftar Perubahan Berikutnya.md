# Daftar Perubahan Berikutnya (setelah v4, 8 November 2026)

**Status: semua butir sudah diterapkan dan v4 dirakit ulang (8 November 2026, 76 halaman, 37 referensi).** Sisa: cek kuartil SJR (terutama Heliyon); butir 1.10 dan 2.7 di Daftar Pertanyaan P1 masih menyebut penugasan per proyek.

## Bab 1
1. **1.1 paragraf masalah pertama**: hapus tiga kalimat angka basis data, tanpa pengganti.
   - Dihapus: "Basis data mencatat tiga akun admin yang dipakai sehari-hari, satu untuk setiap anak perusahaan. Melalui ketiga akun tersebut diisi 398 dari 410 catatan progres, 2.292 dari 2.324 foto, dan 1.469 dari 1.488 pembayaran, sedangkan sisanya berasal dari akun penguji (*tester*). Sebanyak 99% catatan *log* aktivitas yang sudah ada juga tercatat atas nama akun admin."
   - Angka tetap ada di Tabel 4.2, Bab 4 (analisis permasalahan), dan Lampiran B.
   - Periksa kalimat sesudahnya ("Menurut pengawas, di setiap anak perusahaan satu akun admin dipakai bersamaan ...") tetap nyambung.
   - Lampiran B kalimat pembuka "Angka pada subbab 1.1 ..." disesuaikan, karena 1.1 tidak lagi memuat angka itu (cek dulu apakah angka lain masih ada di 1.1).

## Bab 2
2. **2.1 Penelitian Terdahulu diganti** dengan `Proposal/Draf 2.1 Penelitian Terdahulu (usulan).md`: disusun per keputusan rancangan (akun per staf, pembatasan fitur per peran, *log* aktivitas, pemulihan, pengembangan bertahap), dengan sumber internasional.
   - Revisi 3 (8 November): sumber utama terbit 2021 ke atas, 9 dari 12 sumber. Sumber: Moh 2024, Song 2019 (pendamping), Renaud 2024, Groll 2025, Kim 2025, Padayachee 2016 (pendamping), Ullah 2024, Adler-Milstein 2020 (pendamping), Marco-Pérez 2026, Ayala-Rivera 2024, Herdiansah 2025, Majid 2026. Semua dibaca dan diberi halaman.
   - Dikeluarkan: Wang 2019 (PDF tidak bisa diakses), Boxwala 2011, King dan Williams 2012, da Cruz 2003 (diganti sumber 2021+).
   - Sisa: cek kuartil manual di SJR, terutama Heliyon.
   - Tahap pengembangan Bab 3 perlu menyebut diagram sekuens sebagai alat perancangan modul (dasar: Ayala-Rivera).
   - Ikutannya: tambah BibTeX baru ke `Referensi/referensi-v2.bib` dan `DISITASI` di `Alat/rakit_proposal.py`; delapan sumber lama yang tidak lagi disitir dikeluarkan dari Daftar Pustaka; cek 1.1 dan 2.2 yang masih menyitir Wanita, Herdiansah, Majid, Suharso, Mary, Asrofi, Wantah, Dewi.
   - Catatan persiapan bimbingan (Daftar Pertanyaan P1 bagian 2.x) disesuaikan.
3. **Bab 3: dasar alur penelitian** memakai Peffers dkk. (2007, JMIS) — enam langkah *design science* (identifikasi masalah, tujuan solusi, perancangan, demonstrasi, evaluasi, komunikasi) dipetakan ke RM 1–3 — dan Venable dkk. (2016, EJIS) untuk strategi evaluasi. Menjawab kritik "lebih mirip laporan PKL". Sudah dibaca: Peffers hlm. 52 (aktivitas 1 identifikasi masalah), hlm. 56 (aktivitas 5 evaluasi: membandingkan tujuan solusi dengan hasil pengamatan; pendekatan berpusat masalah dimulai dari aktivitas 1); Venable hlm. 78 (evaluasi formatif dan sumatif), hlm. 80–81 (evaluasi artifisial dan naturalistik). Pemetaan: pengujian per inkremen = formatif artifisial; uji terima dan perbandingan sebelum–sesudah di lingkungan uji = sumatif (artifisial, dengan pengguna nyata pada uji terima) — sekaligus dasar menjawab "kenapa tidak diuji di produksi".

## Gambar
4. Teks "log aktivitas" di gambar BPMN to-be dan *use case* (Gambar 4.7) masih tegak; samakan jadi miring.

## Bimbingan
5. Nomor batasan lama di `Bimbingan/Daftar Pertanyaan Bab 1-4 (P1).md` dan `Bimbingan/Persiapan Bimbingan - Penulisan, Sitasi, RM4.md` (Batasan 8, 9, 10, 11) disesuaikan ke batasan baru (8 butir). Batasan lama 11 (pemeriksaan orang kedua) sudah dihapus.
