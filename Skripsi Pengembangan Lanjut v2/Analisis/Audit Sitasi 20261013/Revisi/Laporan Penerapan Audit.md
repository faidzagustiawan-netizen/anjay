# Penerapan audit dan catatan penulis

Revisi 13 Oktober 2026 diterapkan pada kedua DOCX berlabel `sitasi Mendeley`, draf Bab 1–3, dua berkas BibTeX, dan catatan referensi v2. PDF diekspor melalui Microsoft Word dengan pembaruan daftar isi, daftar tabel, dan daftar gambar. Cadangan sebelum revisi ada pada folder `Sebelum revisi`.

## Lima catatan penulis

| Catatan | Keputusan dan hasil |
|---|---|
| 1. Pengulangan Kim dan Moh | Memakai saran A. Kalimat Kim yang mengulang Bab 1 dihapus dari 2.3; uraian Moh pada 2.4 hanya mempertahankan kompromi keamanan dan kemudahan akses. |
| 2. Aplikasi pembeli | Memakai saran. Batasan masalah menjelaskan aplikasi tidak diubah, tetapi dampak pada progres dan waktu notifikasi diperiksa melalui regresi subbab 3.7 dan U2 Tabel 3.2. |
| 3. Penelaahan dokumen | Memakai pilihan A setelah memeriksa tiga dokumen yang benar-benar tersedia: skema basis data, spesifikasi API, dan arsitektur sistem. Metode menyatakan isinya dicocokkan dengan kode dan salinan basis data. |
| 4. Tanda “-” Ginting | Memakai saran: “Pemeriksaan: -; laporan progres dapat dilihat pelanggan (p.159). Ajuan sendiri: -”. |
| 5. Nama metode | Memakai saran A. Agile-Kanban dan Agile di Tabel 2.1 dibuat miring. Singkatan tetap tegak. |

Dokumen pada catatan 3:

- [DatabaseSchema.md](</D:/PodoRukun/Podorukuntrack/Dokumen/DatabaseSchema.md>): struktur tabel, relasi, migrasi, dan perbedaan skema.
- [APISpecification.md](</D:/PodoRukun/Podorukuntrack/Dokumen/APISpecification.md>): kontrak API, otorisasi, progres, audit, serta notifikasi.
- [SystemArchitecture.md](</D:/PodoRukun/Podorukuntrack/Dokumen/SystemArchitecture.md>): arsitektur modul, penjaga peran, cakupan data, dan komponen komunikasi.

Ketiganya merupakan bahan teknis sistem, bukan dokumen dari arsip skripsi v1. Keberadaan uraian dalam dokumentasi tidak diperlakukan sebagai bukti tunggal implementasi: salinan kode dan basis data tetap menjadi pembanding.

## Hasil audit yang diterapkan

1. **Herdiansah:** Tabel 2.1 mencatat penghapusan dengan konfirmasi pada hlm. 458–459. Simpulan kelompok A dibatasi pada belum dijelaskannya pemulihan, bukan ketiadaan penghapusan.
2. **Waterfall:** klaim iterasi tidak tersedia dihapus. Tabel dan alasan pemilihan model mengakui iterasi secara tidak langsung, dengan rujukan Pressman hlm. 40; pemilihan incremental tetap berdasarkan kebutuhan kasus.
3. **Batas bukti:** Majid, Wantah, dan Dewi diringkas berdasarkan fitur yang dijelaskan artikel. Ketiadaan uraian tidak lagi dinyatakan sebagai kepastian fitur tidak ada.
4. **SoD statis:** perbedaan peran tidak lagi dinilai otomatis sebagai pembatasan kombinasi peran. Uraian F1 menjelaskan bahwa matriks izin baru menegakkan SoD statis jika disertai larangan kombinasi peran.
5. **Suharso:** autentikasi JWT dan UAT 88,75% ditambahkan; JWT tidak disamakan dengan bukti RBAC.
6. **UU PDP:** syarat jadwal retensi pada Pasal 44 dikembalikan. Pilihan hapus sementara dinyatakan sebagai rancangan penelitian dengan mempertimbangkan ketentuan hukum.
7. **Putri:** tahun dalam sitasi, metadata tertanam, daftar referensi, BibTeX, dan catatan referensi diselaraskan menjadi 2026 mengikuti tanggal publikasi dan format sitasi [penerbit TeIKa](https://jurnal.unai.edu/teika/article/view/4426). Nomor terbitan tetap 15(2), yang berlabel 2025; kunci BibTeX `putri2025` dipertahankan untuk kompatibilitas.
8. **Cakupan:** “seluruhnya membangun” menjadi “merancang atau membangun”. Klaim tentang Mary dibatasi pada sembilan penelitian Tabel 2.1 dan menyebut RBAC serta pembatasan laju permintaan.
9. **Temuan historis:** Rehman dibatasi pada tinjauan 2022; uraian Osborne–Chikofsky tidak lagi mengklaim proporsi seluruh perangkat lunak; Kuhrmann dibatasi pada sampel 69 praktisi Eropa.
10. **Atribusi dan pedoman:** definisi SoD memakai sitasi sekunder Botha–Eloff melalui Kim; pemodelan keadaan memakai sitasi sekunder Beizer melalui Pressman. OWASP Top 10 tetap dirujuk melalui survei Anas dengan atribusi eksplisit. Panduan Filkom versi 3.0 ditambahkan sebagai sumber institusional tahun 2018, sesuai halaman judul dan riwayat rilis pedoman.

Konflik metadata Dewi dan Yuricha, serta tahun asli/terjemahan McLeod, tidak diselesaikan dengan menebak atau mengganti identitas sumber. Nama Ayu dipertahankan sesuai penerbit.

## Pemeriksaan dan tata letak

Pemeriksaan kedua DOCX mencakup integritas ZIP/XML, keluaran CSL, kesesuaian kontrol sitasi dengan registri add-in, identitas sumber terhadap daftar referensi, sitasi sekunder, tahun Putri, dan kedua istilah Agile yang dimiringkan. DOCX juga dibuka, disimpan, dan diekspor dengan Word.

Jarak antarbutir pada daftar Bab 1, jarak antarentri referensi, dan jarak paragraf dalam sel Lampiran B dirapikan untuk mengurangi limpahan beberapa baris. Ukuran huruf dan tinggi baris tetap dipertahankan. Dua frasa ringkasan Bab 2 dan Bab 3 dalam sistematika dipadatkan agar penutup Bab 1 tidak terpisah pada halaman tersendiri.

Hasil akhir: **33 halaman PDF, 84 kontrol sitasi, 32 sumber unik dan 32 entri referensi, 39 rujukan halaman, 5 sitasi sekunder**. Tidak ada tampilan sitasi DOCX yang hilang dari PDF. Kedua versi lulus pemeriksaan.

Hasil otomatis akhir dan hash berkas tersimpan pada `hasil-verifikasi-akhir.json`. Pratinjau seluruh halaman dan halaman yang diubah digunakan untuk memeriksa tata letak. Dokumen yang lebih lama tanpa label `sitasi Mendeley` tidak ditimpa, karena sudah memiliki perubahan tersendiri sebelum pekerjaan ini.

## Pustaka Mendeley

Kontrol sitasi dan metadata dalam DOCX telah diperbarui. Pustaka akun/aplikasi Mendeley tidak ditulis oleh skrip ini. Referensi pedoman baru ditanam sebagai item sementara; tersedia `Panduan Filkom 2018.ris` untuk memasukkannya ke pustaka. Sebelum menyegarkan seluruh sitasi dari pustaka akun, selaraskan tahun artikel Putri menjadi 2026 dan masukkan pedoman 2018 agar metadata lama tidak menggantikan hasil revisi dokumen.

Ini tidak memengaruhi PDF yang sudah diekspor. Kesesuaian registri yang diuji adalah registri di dalam DOCX, bukan status sinkronisasi akun Mendeley.


## Penambahan gambar incremental

Atas permintaan penulis, Gambar 3.1 Penerapan model incremental ditambahkan ke subbab 3.3 dengan tiga inkremen dan lima tahap per inkremen, penyerahan di lingkungan uji, serta umpan balik. Sumber adaptasi memakai kontrol Mendeley Pressman (2010, p.42). Alur penelitian berubah menjadi Gambar 3.2; nomor dan daftar gambar diperbarui dengan Word. Versi setelah penambahan gambar: **34 halaman, 85 kontrol sitasi, 32 referensi, dan 40 rujukan halaman**. Kedua versi lulus pemeriksaan dan seluruh tampilan sitasi ditemukan dalam PDF. Bukti versi ini tersimpan di `Gambar Incremental/hasil-gambar-incremental.json`.


## Penggantian dengan gambar asli Pressman

Atas arahan penulis, ilustrasi penerapan diganti dengan diagram asli Figure 2.5, Pressman (2010), halaman 42. Diagram diambil langsung dari PDF referensi; hanya area diagram dipilih dan ukurannya disesuaikan untuk halaman proposal. Warna, label, serta isi diagram tidak digambar ulang. Judul berubah menjadi Gambar 3.1 Model incremental; sumber di bawah gambar menyebut Pressman (2010, p.42), Figure 2.5. Pengantar dibedakan antara model teori dan penerapannya pada tiga inkremen penelitian. Gambar 3.2 tetap menjadi alur penelitian. Suntingan yang belum disimpan dalam Word dipertahankan. Keterangan tahun terjemahan McLeod–Schell 2008 dan tahun artikel Putri 2026 yang berubah saat bibliografi disegarkan dikembalikan sesuai audit sebelumnya. Pustaka akun Mendeley tetap perlu diselaraskan sebelum penyegaran berikutnya. Hasil kedua PDF: 34 halaman, 85 kontrol sitasi, 32 referensi, dan 40 rujukan halaman; pemeriksaan akhir lulus. Bukti versi terbaru berada pada `Gambar Pressman Asli/hasil-verifikasi.json`.
