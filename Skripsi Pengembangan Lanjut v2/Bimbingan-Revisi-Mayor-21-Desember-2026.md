# Revisi mayor 21 Desember 2026

Dasar: arahan terbaru dosen yang dikomunikasikan penulis; Panduan Skripsi FILKOM v3.0 bagian 2.5.1.2 dan B.1.1.4; riwayat R01–R31. Cabang ini merupakan draf revisi berbasis Markdown repository, bukan pengganti final DOCX Fix.

## Dikerjakan
- DSR dan kerangka evaluasi tambahan dihapus; SDLC incremental menjadi acuan pengembangan.
- FURPS dihapus sebagai klasifikasi. KNF keamanan, keandalan, dan kompatibilitas dijelaskan dengan alasan, sifat yang diperlukan, dan cara pembuktian; kode KNF dan KF dipertahankan.
- HPR dan klasifikasi heuristik dihapus, tetapi bukti masalah, alasan solusi, dan model proses tetap dipertahankan.
- Pengumpulan data dan analisis awal digabung; diagram alur dan sumber draw.io disesuaikan. Dua keputusan pada siklus inkremen dipertahankan.
- Analisis kebutuhan Bab 4 dipisah menjadi inkremen 1 dan 2. Tabel perubahan kebutuhan hasil wawancara 15 Desember dipindahkan dari Bab 5. Model kumulatif diberi batas yang jelas terhadap tiap inkremen.
- Pengulangan analisis kebutuhan Bab 5 dihapus; nomor subbab serta tabel disesuaikan. Bab 1 dan 6 diselaraskan dengan metode. Bukti uji tidak diubah.
- Aturan revisi lama R06 dan R30 diganti sesuai arahan terbaru, serta R32 ditambahkan pada salinan skill Claude dan Codex.

## Sinkronisasi Dokumen Fix
- Penulis menegaskan bahwa Dokumen Fix merupakan acuan hasil UAT (33/33 lulus pada pelaksanaan UAT). Bab 6, Bab 7, abstrak, dan Lampiran E diselaraskan berdasarkan dokumen tersebut. Tidak dilakukan pengujian baru.
- Lampiran E ditranskripsikan dari Word; 8 skenario tim teknis, 9 skenario CS, dan 16 skenario pengawas dipertahankan. Citra tanda tangan tidak disalin ke Markdown; lembar asli tetap tersedia pada dokumen Fix.
- Lampiran F dirakit dari kelima belas gambar yang identik dengan aset GitHub berdasarkan SHA blob dan keterangan pada dokumen Fix.
- Rincian white box F2–F6 dan F8–F10 serta tabel kasus uji fungsional lengkap dipindahkan ke Lampiran G. Bab 6 tetap menampilkan ringkasan, contoh F1 dan F7, bukti eksekusi, hasil pengujian cakupan, temuan, UAT, serta perbandingan. Nomor tabel dan gambar diperbarui. Skrip perakitan memuat Lampiran E, F, dan G.
- Redaksi yang berubah di Word terkait penelitian terdahulu, akun bersama, definisi SDLC, serta hasil UAT diselaraskan.

## Verifikasi dan batasan
- Pemeriksaan statis penomoran tabel/gambar, lebar kolom tabel Markdown, jumlah skenario UAT (33 lulus), dan keberadaan rujukan subbab dilakukan pada Bab 1–7 dan Lampiran E–G.
- Perakitan Word dan pengecekan tata letak PDF belum dilakukan. Dokumen Fix asli dan cabang main tidak diubah.
- Pertahankan perbandingan SDLC termasuk RAD (R07), titik henti inkremen (R08), sumber wawancara per KF (R20), dan kategori kebutuhan yang relevan tanpa FURPS (R30 baru).
