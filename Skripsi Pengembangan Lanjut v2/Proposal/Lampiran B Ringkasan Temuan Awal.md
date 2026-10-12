# Ringkasan Temuan Awal Basis Data dan Kode

<!-- Diringkas dari Analisis/Temuan Basis Data 29 Agustus 2026.md (12 Oktober 2026). Hanya angka agregat; tanpa data pribadi. -->

Angka pada subbab 1.1 diperoleh dari dua sumber. Pertama, salinan basis data PodoRukun Track per 29 Agustus 2026 ditelaah dengan skrip, dan hasilnya disajikan dalam bentuk angka agregat tanpa mencantumkan data pribadi. Kedua, kode sumber sistem ditelaah untuk mengetahui pengendalian akses, pencatatan audit, dan cara penghapusan data. Temuan dibedakan menjadi fakta, yaitu yang langsung terbaca dari data atau kode, dan indikasi, yaitu pola yang mengarah pada kesalahan tetapi belum membuktikannya. Indikasi akan dikonfirmasi pada kunjungan pertama (Lampiran A).

## Temuan

| Masalah | Temuan | Cara memperoleh | Jenis |
|---|---|---|---|
| M1 | Peran operasional staf hanya admin; pembatasan data hanya per perusahaan | Penelaahan kode pembatasan akses dan otorisasi rute | Fakta |
| M1 | 382 progres, 1.712 foto, dan 1.332 pembayaran diisi melalui empat akun admin | Penghitungan pengisi pada tabel progres, dokumentasi, dan pembayaran | Fakta |
| M1 | 562 dari 572 catatan audit (98%) tercatat atas nama akun admin | Penghitungan pelaku pada tabel catatan audit | Fakta |
| M2 | Progres yang disimpan langsung tampil kepada pembeli dan memicu notifikasi, termasuk saat diubah | Penelaahan kode layanan progres | Fakta |
| M2 | 198 dari 382 progres pernah diubah setelah dibuat; isi, alasan, dan pelaku perubahan tidak diketahui | Perbandingan waktu pembuatan dan waktu perubahan terakhir | Fakta; alasan perubahan belum diketahui |
| M3 | Catatan audit hanya mencakup pembayaran, penjualan, dan pengguna; progres dan foto tidak tercatat | Penghitungan jenis entitas pada tabel catatan audit dan penelaahan kode | Fakta |
| M3 | 141 perubahan pembayaran tercatat tanpa nilai lama; 43 penghapusan pembayaran tanpa nominal yang dihapus | Penelaahan isi catatan audit | Fakta |
| M3 | 30 dari 43 penghapusan pembayaran terjadi kurang dari sehari setelah diinput | Perbandingan waktu input dan waktu penghapusan pada catatan audit | Indikasi koreksi salah input |
| M3 | Penghapusan progres, foto, dan pembayaran bersifat permanen | Penelaahan kode penghapusan | Fakta |
