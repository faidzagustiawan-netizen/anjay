# Catatan Draf Proposal — PodoRukunTrack

Diperbarui 27 Agustus 2026. Menyertai `Proposal Skripsi - PodoRukunTrack (draf Bab 1-3, rev metode gabungan).docx`.

## Status

Praproposal sudah diajukan ke Kaprodi, **belum ada bimbingan lanjutan** setelah konsultasi 11 Agustus 2026. Draf proposal disusun mendahului ACC praproposal, jadi masih berisiko rework. Perlakukan sebagai bahan diskusi.

## Perubahan besar pada revisi ini: metode evaluasi jadi dua untai

Evaluasi Rumusan Masalah 3 sekarang memakai rancangan gabungan konvergen:

- **Untai kuantitatif (baru)** — indikator proses kerja dihitung dari data operasional yang terekam di basis data PodoRukunTrack. Unit amatannya catatan kegiatan, bukan orang, sehingga jumlah amatan tidak terkunci di angka 6.
- **Untai kualitatif (tetap utama)** — wawancara semi-terstruktur dengan 6 pengguna, kerangka retrospective pretest-posttest.
- **Integrasi** — matriks penggabungan per aspek: temuan kuantitatif, temuan kualitatif, simpulan gabungan, dan keterangan apakah keduanya menguatkan, melengkapi, atau bertentangan.

Alasannya: data operasional terbentuk dari kerja sehari-hari, bukan karena diteliti. Ini yang menjawab kritik dosen soal "subyektif peneliti" tanpa melawan arahan beliau untuk memakai metode kualitatif bersampel kecil.

## PEKERJAAN PERTAMA: audit ketersediaan data

Seluruh untai kuantitatif bergantung pada apa yang benar-benar tersimpan di basis data. Lakukan audit ini **sebelum seminar proposal** — kalau jawabannya tidak seperti yang diharapkan, isi Bab 3.10.2 dan 3.11.1 harus disesuaikan. Lihat Tabel 3.2 di dalam dokumen.

Lima pertanyaan yang harus dijawab dari skema basis data:

1. **Apakah sistem menyimpan riwayat perubahan status keluhan, bukan hanya status terkini?** Ini yang paling menentukan. Kalau hanya status terkini, indikator waktu tanggap (K2) dan waktu penyelesaian (K3) tidak bisa dihitung sama sekali.
2. **Apakah data yang dimigrasikan Juli 2026 menyimpan tanggal kejadian asli, bukan tanggal migrasi?** Menentukan Skenario A (bisa banding sebelum-sesudah) atau Skenario B (hanya karakterisasi periode penggunaan).
3. **Apakah entri progres punya medan tanggal pekerjaan yang terpisah dari tanggal input?** Menentukan apakah indikator jeda pencatatan (P4) bisa dipakai.
4. **Apakah ketiga perusahaan mulai memakai sistem pada waktu berbeda?** Kalau ya, ada pembanding alamiah antarperusahaan — bonus yang memperkuat analisis.
5. **Apakah semua keluhan masuk lewat sistem, atau sebagian masih lewat WhatsApp?** Menentukan seberapa lengkap cakupan datanya.

Skenario B tetap layak dan jujur: klaimnya bukan besaran peningkatan, tapi kapabilitas pencatatan dan penelusuran yang sebelumnya nihil, disertai gambaran terukur bagaimana kapabilitas itu dipakai.

## Yang perlu ditanyakan ke dosen pembimbing

1. **Rancangan dua untai ini** — apakah beliau setuju data operasional sistem dipakai sebagai untai kuantitatif pendukung, dengan wawancara tetap sebagai untai utama.
2. **Posisi Black Box Testing.** Ditempatkan sebagai verifikasi fungsional di Bab 3.10.1 karena Panduan Filkom Lampiran B.1.1.1 poin 6 hlm. 132 mensyaratkannya. Belum dikonfirmasi.
3. **Sifat rekonstruktif penelitian.** Modul sudah selesai dibangun sebelum penelitian dimulai. Sampaikan terbuka, mintakan persetujuan bentuk buktinya.
4. **Pendekatan pemodelan.** UML berorientasi objek atau DFD terstruktur. Ini syarat (B.1.1.1 Keunikan poin 4) dan menentukan isi Bab 2, 3, dan seluruh Bab 5.
5. **Penamaan Bab 4-7.**

## Yang perlu dilengkapi sendiri

Ditandai `[CATATAN DRAF: ...]` merah di dalam dokumen.

- **Nama dan NIM** — masih placeholder di sampul.
- **Sitasi yang belum ada sumbernya** — premis KPR (1.1), teori Sistem Informasi (2.2.1), definisi masa retensi (2.2.3), pemodelan UML/DFD (2.2.6), metodologi kualitatif (2.2.10), data jejak sistem / ukuran nonreaktif (2.2.11), statistik deskriptif (2.2.12), mixed methods dan triangulasi (2.2.13), sampling jenuh (2.2.14), teknologi (2.2.15). Draf ini sengaja tidak mencantumkan sitasi yang belum diverifikasi langsung.
- **Penelitian terdahulu** — baru 3, disarankan tambah 2-4 lagi. Kalau ada yang memakai data log sistem untuk evaluasi sistem informasi, itu paling menguatkan posisi metodemu sekarang.
- **Gambar 2.1** (siklus Prototyping), **Gambar 3.1** (rancangan dua untai), **Gambar 3.2** (diagram alir tahapan).
- **Panduan wawancara** sebagai lampiran. Catatan penting: satu aspek wawancara berisi konfirmasi pola yang muncul pada data operasional, jadi wawancara sebaiknya dijadwalkan **setelah** ekstraksi data selesai.
- **Izin tertulis** dari pengelola sistem — sekarang mencakup izin mengakses data operasional, bukan cuma izin penelitian.
- **Nama 3 perusahaan** atau pernyataan bahwa nama disamarkan.
- **Spesifikasi peralatan** dan versi PostgreSQL serta perangkat pengolah data.
- **Jadwal** (Tabel 3.3) disesuaikan kalender akademik.
- **Daftar Isi** — buka di Word, klik kanan, Update Field.

## Format

Sudah mengikuti Panduan Skripsi Filkom v3.0: Calibri 12 spasi 1, margin kiri 4 cm / atas-kanan-bawah 3 cm, judul bab 16 pt bold, subbab 14 pt bold, nomor halaman tengah bawah (romawi kecil bagian awal, arab mulai Bab 1), sitasi Harvard-Anglia. Tetap cek ulang terhadap Lampiran A template resmi sebelum diserahkan.
