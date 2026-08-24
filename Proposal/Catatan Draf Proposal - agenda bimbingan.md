# Catatan Draf Proposal — PodoRukunTrack

Disusun 24 Agustus 2026. Menyertai berkas `Proposal Skripsi - PodoRukunTrack (draf Bab 1-3).docx`.

## Status

Praproposal sudah diajukan ke Kaprodi, **belum ada bimbingan lanjutan** setelah konsultasi 11 Agustus 2026. Draf proposal ini disusun mendahului ACC praproposal, jadi ada risiko rework kalau dosen mengubah judul/metode. Perlakukan sebagai bahan diskusi, bukan naskah final.

## Yang perlu ditanyakan ke dosen pembimbing

1. **Posisi Black Box Testing.** Dosen menolak blackbox sebagai metode utama ("masih subyektif peneliti dan kurang kuat"). Di draf ini blackbox ditempatkan sebagai verifikasi fungsional ringan di Bab 3.10.1, karena Panduan Filkom Lampiran B.1.1.1 hlm. 132 mensyaratkannya secara tertulis untuk bidang PSI. **Kompromi ini belum dikonfirmasi ke beliau.**
2. **Sifat rekonstruktif penelitian.** Modul progres dan retensi sudah selesai dibangun sebelum penelitian dimulai; rekayasa persyaratan, perancangan, dan implementasi disusun ulang dari bukti (riwayat commit, wawancara). Ini titik yang paling mungkin dipertanyakan penguji — sebaiknya disampaikan terbuka dan dimintakan persetujuan bentuk buktinya.
3. **Batasan desain retrospective pretest-posttest.** Sibthorp et al. (2007) menyatakan desain ini lebih tepat mengukur persepsi diri (sikap, niat perilaku) daripada perilaku aktual. Draf ini menanggapinya di Bab 3.10.3 lewat pertanyaan yang spesifik pada aktivitas konkret dan triangulasi dengan data sistem. Konfirmasikan apakah mitigasi ini dianggap cukup.
4. **Pendekatan pemodelan.** Berorientasi objek (UML: use case, sequence, class) atau terstruktur (DFD)? Ini menentukan isi Bab 2.2.6, Bab 3.8, dan seluruh Bab 5.
5. **Penamaan Bab 4-7.** Draf memakai contoh struktur Implementatif-Pengembangan dari panduan: Rekayasa Persyaratan / Perancangan dan Implementasi / Pengujian dan Evaluasi / Penutup.

## Yang perlu dilengkapi sendiri

Semua ditandai `[CATATAN DRAF: ...]` berwarna merah di dalam dokumen. Ringkasnya:

- **Nama dan NIM** — masih placeholder di sampul (juga masih placeholder di praproposal).
- **Sitasi yang belum ada sumbernya** — Bab 1.1 (premis KPR/pembelian bertahap), Bab 2.2.1 (sistem informasi), Bab 2.2.3 (definisi masa retensi — cari peraturan jasa konstruksi), Bab 2.2.10 (metodologi kualitatif), Bab 2.2.11 (sampling jenuh), Bab 2.2.12 (teknologi). Draf ini sengaja **tidak mencantumkan sitasi yang belum diverifikasi langsung dari sumbernya**.
- **Penelitian terdahulu** — baru 3, disarankan tambah 2-4 lagi, terutama yang memakai desain retrospective pretest-posttest atau evaluasi kualitatif sistem informasi.
- **Gambar 2.1** (siklus Prototyping) dan **Gambar 3.1** (diagram alir tahapan penelitian) — belum disisipkan.
- **Panduan wawancara lengkap** — perlu disusun sebagai lampiran, sepasang pertanyaan (dahulu/sekarang) per aspek di Bab 3.10.2.
- **Nama 3 perusahaan** pengguna sistem, atau pernyataan bahwa nama disamarkan; plus surat izin penelitian dari pengelola sistem.
- **Spesifikasi peralatan** dan versi Node.js, PostgreSQL, React, Flutter.
- **Jadwal penelitian** (Tabel 3.1) — sesuaikan dengan kalender akademik.
- **Daftar Isi** — buka di Word, klik kanan pada daftar isi, pilih Update Field.

## Format

Sudah mengikuti Panduan Skripsi Filkom v3.0: Calibri 12 pt, spasi 1, margin kiri 4 cm / atas-kanan-bawah 3 cm, judul bab 16 pt bold, subbab 14 pt bold, nomor halaman tengah bawah (romawi kecil untuk bagian awal, arab mulai Bab 1), sitasi Harvard-Anglia. Tetap cek ulang terhadap Lampiran A template resmi sebelum diserahkan.
