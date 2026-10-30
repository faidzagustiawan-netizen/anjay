# Koreksi Sitasi 13 Oktober 2026

Pemeriksaan seluruh 83 sitasi (31 sumber) terhadap PDF sumber, Crossref, dan Panduan Filkom v3.0 bagian 3.6.6.3. Tidak ada sitasi tanpa entri daftar referensi atau sebaliknya. Yang dikoreksi adalah isi yang tidak didukung sumber, atribusi, lokator, dan format.

Skrip: `Proposal/koreksi_sitasi_20261013.py`. Cadangan: `... - sebelum koreksi sitasi 20261013.docx`. QA: `QA Mendeley/periksa_filkom.py` (lolos, 34 halaman).

## Perubahan naskah

| Bagian | Sebelum | Sesudah | Dasar di sumber |
|---|---|---|---|
| 1.1 par. 1 | kelemahannya ... penyebab gagalnya pengendalian internal | masalahnya ... salah satu penyebab lemahnya pengendalian internal | Kim hlm. 166: "contributing causes of internal control weaknesses" |
| 1.1 par. 3 | Moh menemukan berbagi akun di tempat kerja lazim ... | Moh mencatat banyak sistem dibangun dengan anggapan satu akun satu pengguna, padahal berbagi akun lazim | Moh hlm. 219; klaim tempat kerja hanya kutipan Song et al. 2019 (hlm. 220) |
| 2.1 dan Tabel 2.1 | Ginting: progres langsung tampil tanpa tahap pemeriksaan | tanpa menyebut tahap pemeriksaan; sel tabel "Tidak dibahas" | Ginting hlm. 159 tidak membahas pemeriksaan |
| 2.2 | (Pressman, 2010, p.763) | (Osborne dan Chikofsky, 1990 disitasi dalam Pressman, 2010, p.763) | kutipan [Osb90] di Pressman |
| 2.3 | Kim membedakan dua bentuk SoD | Kim mencatat dua bentuk SoD yang dikenal dalam literatur RBAC | Kim hlm. 167 catatan kaki 5 (Botha dan Eloff, 2001) |
| 2.4 | berbagi akun lazim karena banyak sistem ... | ... meskipun banyak sistem ... | Moh hlm. 219: pertentangan, bukan sebab |
| 2.4 | boleh membuat pesanan tetapi tidak boleh menyetujuinya (Yuricha dan Phan, 2023) | ... tidak boleh mengubah pesanan yang sudah dibuat (..., p.342) | Yuricha hlm. 342; tidak ada kata "setuju" di artikel |
| 2.6 | Survei terhadap perusahaan ... dipilih dan dipadukan sesuai kebutuhan tiap proyek | Survei terhadap praktisi ... perpaduan pendekatan dipakai hampir semua perusahaan dan diterapkan per proyek | Kuhrmann: survei HELENA ke praktisi |
| 2.7 | (p.159), (p.22) | (pp.165–172), (p.21) | Dumas: metode penemuan hlm. 165–172; to-be hlm. 21 |
| 3.3 | pendekatan perlu disesuaikan dengan konteks proyek | dalam praktik pendekatan diterapkan sesuai proyek | Kuhrmann deskriptif |
| 3.3 | prototyping lazim bila kebutuhan belum jelas, seperti pada Aprilisa dan Aulia | Aprilisa dan Aulia memakai prototyping agar kebutuhan lebih dipahami | Aprilisa hlm. 334 |
| Tabel 3.1 | Spiral (Pressman, 2010, p.45) | (Boehm, 2001 disitasi dalam Pressman, 2010, p.45) | kutipan [Boe01a] |
| Tabel 3.1 | XP (Pressman, 2010, p.74) | p.76 | hlm. 74 hanya gambar |
| Tabel 3.1 | (McLeod Jr. dan Schell, 2008, ...) | 2007 | Panduan: tahun karya asli |
| Daftar referensi | McLeod 2008 tanpa penerjemah | 2007 ... Diterjemahkan dari Bahasa Inggris oleh A.A. Yulianto dan A.R. Fitriati. 2008. | Panduan butir 6 |
| Daftar referensi | Suharso DOI 10.47111/jti.v20i2.25283 | URL artikel, diakses 13 Okt 2026 | DOI tidak terdaftar (doi.org 404) |
| 7 sitasi | (Kim et al., 2020) dst. | (Kim, et al., 2020) | contoh Panduan "(Berndtsson, et al., 2008)" |
| Daftar referensi | paragraf kosong di akhir | dihapus | tumpah menjadi halaman kosong |

## Gaya CSL

`Referensi/CSL Filkom/filkom-harvard-anglia-id.csl` (cadangan `gaya-sebelum-koreksi-etal-20261013.csl`): koma sebelum "et al." pada sitasi, istilah penerjemah "Diterjemahkan dari Bahasa Inggris oleh", titik sesudah nama penerjemah. Harness uji: `render_sitasi.cjs`.

## Masih perlu dikerjakan penulis

1. ~~Unggah CSL baru ke style Mendeley `filkom-ub-harvard-anglia-indonesia`.~~ Selesai 13 Okt 2026 (updated 08:19:16 UTC); keluaran gaya online sama persis dengan naskah untuk 83 sitasi dan 31 entri.
2. ~~Ubah pustaka Mendeley: McLeod (tahun 2007, penerjemah), Suharso (hapus DOI, isi URL dan tanggal akses).~~ Selesai 13 Okt 2026 lewat Mendeley web.
3. Refresh di Mendeley Cite kini aman.
4. Sesudah setiap refresh daftar referensi: tambahkan lagi "2008. " sebelum "Jakarta: Salemba Empat" pada entri McLeod, dan hapus paragraf kosong di akhir daftar bila muncul halaman kosong.
5. ~~Simpan PDF Ginting (2024) dan Mary dan Febriyani (2025) ke `Referensi/PDF/`.~~ Selesai 13 Okt 2026 (Ginting 614.745 byte; Mary 524.202 byte, SHA-256 06cd4396…1698).

Klaim Mary dicek ke PDF (13 Okt 2026, lewat penampil PDF situs jurnal): hlm. 473 Website Sekolah XYZ yang sering diretas dan dialihkan ke situs judi; hlm. 475 pengujian di lingkungan lokal; hlm. 478–479 skor kualitas kode sebelum dan sesudah, skala 10; hlm. 479 "tidak ada logging eksplisit, bisa ditambahkan untuk tracking admin actions". Label "website sekolah" pada Tabel 2.1 benar; abstrak Inggris di halaman situs dan Crossref yang menyebut "news information system" berbeda dari PDF.

## Koreksi bahasa dan tanggal akses (13 Oktober 2026)

Skrip `Proposal/koreksi_bahasa_20261013.py` (cadangan `... - sebelum koreksi bahasa 20261013.docx`): 17 koma sebelum anak kalimat dihapus, "masing-masing + nomina" diganti "setiap", singkatan RAD/SDLC/XP/SWAT/RBAC/UAT/EP/BVA dijelaskan, "Monitoring" menjadi "Pemantauan" di Tabel 2.1, cetak miring diseragamkan, enam perbaikan kalimat efektif. Gambar 3.1 dikecilkan ke tinggi 550 pt agar tetap 34 halaman.

Tanggal akses: Panduan Filkom (3.6.6.3 butir 10, 11, 14, 18) mewajibkan [Tanggal diakses] untuk sumber yang dirujuk lewat URL; entri ber-DOI tidak memerlukannya. Putri (10.36342/ztavmp10) dan Wanita (10.36080/bit.v20i1.2320) ternyata punya DOI terdaftar, jadi kini memakai DOI tanpa tanggal akses (dokumen dan pustaka Mendeley). Delapan entri ber-URL memakai tanggal akses pertama, 7 Oktober 2026, sesuai keputusan penulis: kedelapan PDF sumbernya diunduh pada tanggal itu (waktu pembuatan file, commit 63bf43a). Diterapkan lewat `Proposal/koreksi_tanggal_akses_20261013.py` dan kolom Date accessed di pustaka Mendeley; URL Moh juga ditambahkan ke pustaka Mendeley agar sama dengan naskah.
