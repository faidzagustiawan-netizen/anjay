---
name: bersihkan-metadata
description: Membersihkan metadata pribadi dari berkas skripsi (DOCX, XLSX, PPTX, PDF, JPG, PNG, serta MD/TXT/HTML/TEX untuk karakter tak terlihat) sebelum dikirim ke dosen pembimbing, perusahaan, atau diunggah — nama penulis/pengubah terakhir, nomor revisi, waktu penyuntingan, nama perusahaan, properti kustom, metadata/XMP PDF, EXIF/GPS foto, chunk teks PNG — serta membuang karakter tak terlihat sisa copy-paste yang merusak format Word. Juga melaporkan komentar, tracked changes, dan jalur lokal (C:\Users\...) yang masih tertinggal. Gunakan ketika pengguna menyebut metadata, properti dokumen, EXIF, "hapus nama saya dari berkas", "Inspect Document", privasi berkas sebelum kirim, foto lapangan/tangkapan layar berisi lokasi, atau karakter aneh/spasi hilang setelah tempel teks, meski kata "metadata" tidak disebut. Tidak menulis ulang isi teks.
---

# Bersihkan metadata berkas skripsi

Tujuan: berkas yang dikirim keluar tidak membawa data pribadi atau jejak lingkungan kerja (nama akun Windows, jalur folder, lokasi GPS foto, riwayat revisi), sementara isi naskah tetap utuh.

Skill ini **tidak** menulis ulang, memparafrasekan, atau menyamarkan teks. Kalau pengguna meminta menghapus jejak/watermark AI atau membuat teks lolos detektor AI, tolak bagian itu — itu menyembunyikan asal-usul naskah dari kampus — dan tawarkan pernyataan penggunaan AI sebagai gantinya.

## Alur

1. **Periksa dulu** tanpa menulis apa pun, lalu tunjukkan temuan ke pengguna:
   ```bash
   python .claude/skills/bersihkan-metadata/scripts/bersihkan.py "jalur/berkas.docx" --periksa
   ```
   Banyak berkas sekaligus boleh: sebutkan semuanya atau pakai glob shell.

2. **Bersihkan.** Hasil ditulis sebagai `<nama>_bersih.<ext>` di samping berkas asli; berkas asli tidak pernah ditimpa, supaya pengguna bisa membandingkan dan tidak kehilangan apa pun.
   ```bash
   python .claude/skills/bersihkan-metadata/scripts/bersihkan.py "berkas.docx" "foto.jpg" [--keluaran folder] [--penulis "Nama Mahasiswa"]
   ```
   `--penulis`: pakai bila pengguna ingin namanya tetap tercantum sebagai penulis (wajar untuk naskah skripsi). Bawaan: dikosongkan. Tanyakan bila tidak jelas.

3. **Laporkan** singkat: apa yang dibuang per berkas, jalur hasil, dan semua baris berawalan `PERLU TINDAKAN`.

## Yang ditangani otomatis vs. manual

| Format | Otomatis | Dilaporkan saja (`PERLU TINDAKAN`) |
|---|---|---|
| DOCX/XLSX/PPTX | penulis, pengubah terakhir, revisi, kata kunci, deskripsi, Company, Manager, TotalTime, properti kustom; karakter tak terlihat & spasi eksotis di teks | komentar, tracked changes, jalur lokal / tautan ke berkas lokal |
| PDF | Info dictionary, XMP; berkas ditulis ulang penuh | anotasi/komentar halaman |
| JPG | EXIF (termasuk GPS, kamera, tanggal), XMP, IPTC, komentar | — |
| PNG | chunk tEXt/zTXt/iTXt/eXIf/tIME (perangkat lunak, tanggal, dsb.) | — |
| MD/TXT/HTML/TEX/CSV/BIB | karakter tak terlihat, spasi eksotis, BOM; akhir baris CRLF/LF dipertahankan | jalur lokal di teks |

## Lapis A watermarks-remover

Deteksi karakter tak terlihat memakai `scripts/lapis_a/text_unicode.py`, salinan
Lapis A dari [watermarks-remover](https://github.com/guillaumemeyer/watermarks-remover)
(lisensi MIT di `scripts/lapis_a/LICENSE`). Daftarnya lebih lengkap dari regex
bawaan (pemilih varian liar, karakter tag, filler, karakter cadangan) dan tetap
mempertahankan ZWJ emoji serta penghubung aksara yang sah. Bila folder `lapis_a/`
hilang, skrip kembali ke regex bawaan.

Penyesuaian untuk skripsi:
- Karakter Private Use (U+E000–F8FF) **tidak dibuang**: Word memakainya untuk
  simbol font Symbol/Wingdings.
- NBSP tetap dipertahankan (`normalize_spaces=False`).
- **Hanya Lapis A yang dipasang.** Lapis B (penulisan ulang/parafrase agar lolos
  detektor AI), skor stylometri, dan penghapusan C2PA/Content Credentials pada
  gambar buatan AI sengaja tidak disertakan, sesuai aturan di atas.

Komentar dan tracked changes tidak dihapus otomatis karena bisa berisi isi yang masih diperlukan; minta pengguna menerima/menolak perubahan dan menghapus komentar di Word (Review → Accept All / Delete All Comments), lalu jalankan skrip lagi.

## Catatan yang perlu diketahui

- `customXml/` di DOCX **dipertahankan**: Word menyimpan sumber sitasi (References → Manage Sources) di sana; menghapusnya merusak daftar pustaka.
- NBSP (U+00A0) dipertahankan karena sah dipakai untuk mencegah pemisahan "Gambar 3.1" di akhir baris.
- JPG dengan orientasi EXIF ≠ 1 diputar piksel-nya lalu disimpan ulang (kualitas 95); tanpa itu foto akan tampil miring setelah EXIF dibuang. Sebutkan ini ke pengguna bila terjadi.
- PDF membutuhkan PyMuPDF (`fitz`). Bila tidak terpasang: `pip install pymupdf`. Alternatif: bersihkan DOCX-nya lalu ekspor ulang ke PDF.
- Gambar yang ditempel di dalam DOCX bisa membawa EXIF sendiri. Untuk foto lapangan, bersihkan fotonya dulu sebelum disisipkan.
- Untuk data lapangan (dump basis data, transkrip wawancara), metadata hanya sebagian dari anonimisasi; isi berkas tetap perlu diperiksa manual.
