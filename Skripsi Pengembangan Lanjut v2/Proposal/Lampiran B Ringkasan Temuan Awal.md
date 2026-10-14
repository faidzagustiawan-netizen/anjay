# Ringkasan Temuan Awal Basis Data dan Kode

<!-- Diringkas dari Analisis/Temuan Basis Data.md bagian 6 (salinan 12 Oktober 2026). Hanya angka agregat; tanpa data pribadi. -->

Angka pada subbab 1.1 diperoleh dari dua sumber. Pertama, salinan basis data PodoRukun Track per 12 Oktober 2026 ditelaah dengan skrip, dan hasilnya disajikan dalam bentuk angka agregat tanpa mencantumkan data pribadi. Catatan audit pada salinan tersebut mencakup 4 Agustus sampai 12 Oktober 2026. Kedua, kode sumber sistem ditelaah untuk mengetahui pengendalian akses, pencatatan audit, dan cara penghapusan data. Temuan dibedakan menjadi fakta, yaitu yang langsung terbaca dari data atau kode, dan indikasi, yaitu pola yang mengarah pada kesalahan tetapi belum membuktikannya. Indikasi akan dikonfirmasi pada kunjungan pertama (Lampiran A).

## Temuan

| Masalah | Temuan | Cara memperoleh | Jenis |
|---|---|---|---|
| Akun admin dipakai bersama | Peran operasional staf hanya admin; pembatasan data hanya per perusahaan | Penelaahan kode pembatasan akses dan otorisasi rute | Fakta |
| Akun admin dipakai bersama | 410 progres, 2.324 foto, dan 1.488 pembayaran diisi melalui empat akun admin | Penghitungan pengisi pada tabel progres, dokumentasi, dan pembayaran | Fakta |
| Akun admin dipakai bersama | 988 dari 1.001 catatan audit (99%) tercatat atas nama akun admin | Penghitungan pelaku pada tabel catatan audit | Fakta |
| Progres terbit tanpa pemeriksaan orang kedua | Progres yang disimpan langsung tampil kepada pembeli dan memicu notifikasi, termasuk saat diubah | Penelaahan kode layanan progres | Fakta |
| Progres terbit tanpa pemeriksaan orang kedua | 236 dari 410 progres pernah diubah setelah dibuat; isi, alasan, dan pelaku perubahan tidak diketahui | Perbandingan waktu pembuatan dan waktu perubahan terakhir | Fakta; alasan perubahan belum diketahui |
| Perubahan dan penghapusan tidak tertelusur | Catatan audit hanya mencakup pembayaran, penjualan, dan pengguna; progres dan foto tidak tercatat | Penghitungan jenis entitas pada tabel catatan audit dan penelaahan kode | Fakta |
| Perubahan dan penghapusan tidak tertelusur | 261 perubahan pembayaran tercatat tanpa nilai lama; 74 penghapusan pembayaran tanpa nominal yang dihapus | Penelaahan isi catatan audit | Fakta |
| Perubahan dan penghapusan tidak tertelusur | Dari 37 penghapusan pembayaran yang waktu inputnya tercatat, 31 terjadi kurang dari sehari setelah diinput | Perbandingan waktu input dan waktu penghapusan pada catatan audit | Indikasi koreksi salah input |
| Perubahan dan penghapusan tidak tertelusur | Penghapusan progres, foto, dan pembayaran bersifat permanen | Penelaahan kode penghapusan | Fakta |
