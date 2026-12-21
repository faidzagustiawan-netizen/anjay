# Laporan Cek Referensi

Diperiksa 20 Desember 2026 terhadap `Proposal/Skripsi Bimsillah alhamdulillah semoga S.kom semester ini.pdf`. Naskah tidak diubah.

## Ringkasan

| Pemeriksaan | Hasil |
|---|---|
| Entri daftar referensi | 37; semuanya disitasi di naskah |
| Keberadaan sumber | Tidak ada referensi fiktif. 26 DOI pada daftar tercatat di Crossref; sisanya diperiksa dari PDF, foto buku, atau laman penerbit |
| Mendeley (dicek di aplikasi, 20 Desember 2026) | 37 ada; 9 di antaranya diimpor pada 20 Desember 2026 |
| Lampiran PDF di Mendeley | Salinan lokal menunjukkan belum ada PDF yang terlampir |
| Berkas sumber | 36 PDF lengkap dan 1 foto halaman buku (McLeod) |
| Sitasi di Word | Teks biasa, tidak terhubung dengan Mendeley Cite |

## Yang perlu diperbaiki di naskah

Keenam poin sudah diterapkan pada `Proposal/Skripsi v2 - Lengkap (sitasi dibetulkan).docx` (20 Desember 2026). Kalimat akhirnya dapat sedikit berbeda dari usulan di bawah.

1. **Renaud, et al. (2024), subbab 2.1 dan Tabel 2.1.** Naskah menyimpulkan hak akses minimum sebagai pertahanan utama terhadap kesalahan manusia ("Karena itu, ..."). Pada sumber, hak akses minimum disebut pertahanan terbaik untuk kategori C5 (pelanggar yang sengaja) dan pengendalian akses secara teknis disebut penting untuk C7 (berniat jahat), bukan untuk C2 (kesalahan tidak sengaja).
   Usulan: "Karena pelatihan tidak sepenuhnya mencegah kesalahan, penelitian ini membatasi hak akses melalui sistem. Hak akses minimum juga dinilai paling efektif oleh para pakar dalam Padayachee (2016)." Kolom temuan pada Tabel 2.1 perlu disesuaikan.
2. **Padayachee (2016), Tabel 2.1.** Naskah menulis 23 pakar. Angka 91%, 73%, dan 64% dinilai oleh kelompok inti yang terdiri atas 11 pakar; 23 pakar hanya terlibat pada putaran pertama.
   Usulan: "23 pakar keamanan informasi, 11 di antaranya menilai teknik; teknik Delphi".
3. **Kuhrmann, et al. (2019), subbab 2.2.6.** Frasa "sesuai proyek masing-masing" tidak didukung sumber. Hanya 27,5% responden yang menyatakan setiap proyek bebas memilih pendekatan, sedangkan 52,2% memakai proses yang berlaku untuk semua proyek.
   Usulan: "... menemukan bahwa hampir semua perusahaan memakai perpaduan beberapa pendekatan pengembangan (Kuhrmann, et al., 2019)."
4. **McLeod dan Schell (2007), subbab 2.2.6.** Definisi SDLC ("mengembangkan, memelihara, dan mengganti sistem informasi") tidak ada pada halaman 200 sampai 209 yang difoto. Pengertian SDLC di naskah diganti dengan lima fase menurut NIST SP 800-53A (NIST, 2022), catatan kaki 14 pada hlm. 17 PDF. McLeod dan Schell tetap dirujuk untuk RAD pada Tabel 2.3.
5. **Moh, et al. (2024), subbab 2.2.3.** Kata "cenderung" terlalu kuat karena sumber menulis *sometimes*.
   Usulan: "Pengguna akun bersama kadang-kadang mengorbankan keamanan demi kemudahan akses (Moh, et al., 2024)."
6. **Dumas, et al. (2018), subbab 4.3.** Pernyataan bahwa *control addition* biasanya menambah waktu atau biaya merupakan simpulan, bukan kalimat eksplisit pada sumber.

## Mendeley

Ke-37 referensi sudah ada. ISTQB (2019) dan NIST SP 800-53A (2022) ditambahkan pada 13 Oktober 2026; Adler-Milstein, Ayala-Rivera, Braun dan Clarke, Marco-Pérez, Padayachee, Peffers, Renaud, Ullah, dan Venable diimpor pada 20 Desember 2026. Berkas .bib tidak perlu diimpor lagi.

Metadata yang berbeda dari naskah:

- Putri, et al.: tahun di Mendeley sudah dibetulkan dari 2025 menjadi 2026 (20 Desember 2026).
- NIST SP 800-53 (2020) dan SP 800-53A (2022): penulis di Mendeley sudah diubah dari "Joint Task Force" menjadi "NIST" (20 Desember 2026).
- Fedianto, et al.: Crossref mencatat 3(3), hlm. 22-30, sedangkan PDF artikelnya mencatat 3(1), hlm. 213-221 seperti pada naskah. Naskah tidak perlu diubah.

## Cara membaca PDF bertanda

- Catatan di pojok kiri atas halaman pertama memuat subbab yang memakai sumber, kegunaannya, dan daftar halaman yang bertanda.
- **Kuning** adalah dasar klaim di naskah. **Oranye** adalah bagian yang perlu diperhatikan.
- Klik atau arahkan kursor ke tanda untuk membaca komentarnya. Nomor halaman di bawah adalah nomor halaman PDF.

## Daftar referensi terpakai


### A. Penelitian Terdahulu

| Berkas | Dipakai di | Kegunaan | Halaman bertanda | Mendeley | Kesesuaian isi |
|---|---|---|---|---|---|
| Adler-Milstein dkk (2020) - Standar isi log masih sempit | 2.1 (Tabel 2.1) | Dasar menetapkan isi log sejak analisis kebutuhan. | 2 | Ada | Sesuai |
| Ayala-Rivera dkk (2024) - Kendali disisipkan ke sistem berjalan | 2.1 (Tabel 2.1) | Dasar pengembangan pada sistem yang sudah ada: logging, RBAC, dan masa simpan. | 1, 2, 8 | Ada | Sesuai |
| Groll dkk (2025) - Pemisahan tugas dan RBAC | 2.1 (Tabel 2.1); 2.2.3 | Dasar pemisahan tugas mencegah kesalahan proses dan definisi peran sebagai perantara. | 2, 8 | Ada | Sesuai |
| Herdiansah dkk (2025) - Sistem baru monitoring unit rumah | 1.1; 2.1 (Tabel 2.2) | Contoh penelitian yang membangun sistem baru pengganti pelaporan manual. | 1 | Ada | Sesuai |
| Kim dkk (2025) - Peran sebagai kumpulan hak | 2.1 (Tabel 2.1); 2.2.3 | Dasar matriks hak akses: peran adalah sekumpulan hak. | 1, 4 | Ada | Sesuai |
| Majid dkk (2026) - Pembanding terdekat, RBAC dan riwayat laporan | 1.1; 2.1 (Tabel 2.2) | Pembanding terdekat: sistem baru pemantauan perumahan dengan RBAC, verifikasi, dan riwayat laporan. Celahnya: nilai lama/nilai baru dan pemulihan data tidak dijelaskan. | 1, 5, 8 | Ada | Sesuai |
| Marco-Perez dkk (2026) - Penghapusan logis dapat dipulihkan | 2.1 (Tabel 2.1) | Dasar penghapusan sementara (soft delete). | 4, 5 | Ada | Sesuai |
| Moh dkk (2024) - Akun bersama lazim terjadi | 1.1; 2.1 (Tabel 2.1); 2.2.3 | Dasar masalah akun admin bersama. Respondennya warga AS yang terutama berbagi dengan keluarga/pasangan, bukan rekan kerja. | 2, 3 | Ada | Perlu dihaluskan |
| Padayachee (2016) - Penilaian pakar atas hak minimum | 2.1 (Tabel 2.1) | Dasar angka 91%, 73%, dan 64% dari pakar (Delphi). | 4, 5 | Ada | **Perlu diluruskan** |
| Renaud dkk (2024) - Kesalahan manusia dan ancaman orang dalam | 2.1 (Tabel 2.1) | Dasar bahwa pelatihan tidak mencegah slip/lapse. Hati-hati: hak minimum di sumber ini bukan ditujukan untuk kesalahan tidak sengaja. | 4, 10, 11 | Ada | **Perlu diluruskan** |
| Song dkk (2019) - Akun bersama di tempat kerja | 2.1 (Tabel 2.1) | Dasar utama akun per staf dan pemulihan data: pelaku sulit dipastikan, kesalahan sulit dibatalkan. | 5, 10, 11, 14 | Ada | Sesuai |
| Suharso & Rahman (2026) - Preseden model incremental pada perumahan | 1.1; 2.1 (Tabel 2.2); 2.2.6 | Dasbor penjualan dan konstruksi dengan model incremental; preseden pemilihan model. | 1, 2 | Ada | Sesuai |
| Ullah dkk (2024) - Tanpa log, perubahan tidak terlacak | 2.1 (Tabel 2.1) | Dasar keputusan mencatat perubahan dan penghapusan. Hanya bagian masalah yang dipakai, bukan blockchain. | 1, 2 | Ada | Sesuai |
| Wanita dkk (2023) - Sistem baru pengganti laporan WhatsApp | 1.1; 2.1 (Tabel 2.2) | Contoh penelitian yang menggantikan pelaporan melalui aplikasi pesan. | 1, 4 | Ada | Sesuai |

### B. Kendali Akses dan Log Aktivitas

| Berkas | Dipakai di | Kegunaan | Halaman bertanda | Mendeley | Kesesuaian isi |
|---|---|---|---|---|---|
| Anas dkk (2024) - Kendali akses rusak peringkat satu OWASP | 2.2.3 | Dasar urgensi pengujian hak akses. | 2 | Ada | Sesuai |
| Kim dkk (2020) - Pemisahan tugas mencegah kecurangan | 2.2.3 | Dasar teori pemisahan tugas dari akuntansi. | 1, 2 | Ada | Sesuai |
| NIST (2020) SP 800-53 - Kontrol AC-2, AC-5, AC-6, AU-2, AU-3, IA-2 | 1.1; 2.2.3; 2.2.4; 3.7; 4.3; 6.5 | Sumber semua kode kontrol di naskah. | 49, 63, 93, 94, 159 | Ada | Sesuai |
| NIST (2022) SP 800-53A - Cara menilai pemenuhan kontrol | 2.2.4; 2.2.6 | Dasar metode examine, interview, test serta temuan satisfied / other than satisfied; lima fase SDLC. | 17, 22, 42 | Ada | Sesuai |
| OWASP (2021) ASVS 4.0.3 - Syarat kendali akses dan log | 2.2.3; 2.2.4; 3.7; 4.3 | Sumber nomor persyaratan 4.1.1, 4.1.3, 4.1.5, 4.2.1, 7.1.3, 7.1.4, dan 7.3.3. | 36, 44, 45 | Ada | Sesuai |
| Regueiro dkk (2021) - Log biasa rentan dimanipulasi | 2.2.4 | Dasar log tidak dapat diubah lewat aplikasi. Blockchain tidak ditiru. | 2 | Ada | Sesuai |
| UU 27-2022 - Pasal 31, 43, 44 perekaman dan pemusnahan data pribadi | 1.1; 1.5; 2.2.4; 3.4; 4.2; 4.6 | Dasar hukum perekaman pemrosesan dan masa simpan. | 14, 18 | Ada | Sesuai |
| Yuricha & Phan (2023) - Contoh izin berbeda dalam satu bagian | 2.2.3 | Contoh matriks izin per pengguna. | 4 | Ada | Sesuai |

### C. Metode Penelitian

| Berkas | Dipakai di | Kegunaan | Halaman bertanda | Mendeley | Kesesuaian isi |
|---|---|---|---|---|---|
| Peffers dkk (2007) - Enam aktivitas design science | 2.2.5 | Dasar alur penelitian (DSR). | 8, 11, 12 | Ada | Sesuai |
| Venable dkk (2016) - Evaluasi formatif-sumatif dan artifisial-naturalistik | 2.2.5 | Dasar strategi evaluasi (FEDS). | 4, 5, 6 | Ada | Sesuai |
| Braun & Clarke (2006) - Definisi dan enam fase analisis tematik | 2.2.9; 3.4; 4.2 | Definisi, pengertian tema, pengodean induktif dan teoretis, serta enam fase. | 4, 7, 8, 9, 11, 12, 18 | Ada | Sesuai |

### D. Model dan Kualitas Pengembangan

| Berkas | Dipakai di | Kegunaan | Halaman bertanda | Mendeley | Kesesuaian isi |
|---|---|---|---|---|---|
| Aprilisa & Aulia (2024) - Contoh pemakaian model prototyping | 2.2.6 | Pembanding SDLC: alasan prototyping dipakai pada kasus lain. | 2 | Ada | Sesuai |
| Kuhrmann dkk (2019) - Perusahaan memadukan model pengembangan | 2.2.6 | Dasar bahwa hampir semua perusahaan memadukan pendekatan. PDF ini naskah penulis, halamannya berbeda dari versi terbit. | 2, 3, 5 | Ada | **Perlu diluruskan** |
| McLeod & Schell (2007) - Empat unsur RAD (foto halaman) | 2.2.6 | Prasyarat RAD pada Tabel 2.3. | 9, 12 | Ada | Sesuai |
| Pressman (2010) - Model proses, incremental, FURPS, dan pengujian | 2.2.2; 2.2.6-2.2.8; 2.2.12-2.2.16 | Buku acuan utama. Semua bagian penting yang disitasi ditandai. Halaman tercetak = halaman PDF dikurangi 29. | 44, 60, 68, 70, 71, 72, 74, 156, 165, 215, 249, 250, 480, 491, 497, 514, 516, 517, 524, 526, 527, 791, 792, 871 | Ada | Sesuai |

### E. Proses Bisnis dan Pemodelan

| Berkas | Dipakai di | Kegunaan | Halaman bertanda | Mendeley | Kesesuaian isi |
|---|---|---|---|---|---|
| Dumas dkk (2018) - Penemuan proses, issue register, heuristik rancang ulang | 2.2.8; 2.2.10; 2.2.11; 4.2; 4.3 | Dasar analisis as-is, issue register, dan heuristik to-be. Halaman tercetak = halaman PDF dikurangi 24. | 45, 49, 184, 189, 193, 194, 199, 253, 339, 340, 341, 525, 526 | Ada | Sesuai, satu catatan |
| OMG (2013) BPMN 2.0.2 - Notasi model proses | 2.2.10 (Tabel 2.4) | Dasar kategori dan simbol BPMN. | 55, 56 | Ada | Sesuai |
| OMG (2017) UML 2.5.1 - Notasi use case, class, dan sequence | 2.2.12 (Tabel 2.5, 2.7, 2.8) | Dasar definisi dan simbol UML. | 43, 143, 614, 619, 625, 681, 682, 727 | Ada | Sesuai |
| Sulaiman dkk (2025) - Contoh perbandingan as-is dan to-be | 2.2.10 | Preseden membandingkan model as-is dan to-be dengan BPMN. | 1 | Ada | Sesuai |

### F. Pengujian

| Berkas | Dipakai di | Kegunaan | Halaman bertanda | Mendeley | Kesesuaian isi |
|---|---|---|---|---|---|
| Ayu dkk (2024) - Contoh black box otomatis | 2.2.15 | Preseden pengujian black box otomatis (Katalon). ISO 25010 di artikel ini tidak dipakai. | 1, 2 | Ada | Sesuai, satu catatan |
| Fedianto dkk (2024) - Contoh white box dan black box | 2.2.14; 2.2.15 | Preseden basis path dan equivalence partitioning. | 1, 2 | Ada | Sesuai |
| ISTQB (2019) - Dasar uji penerimaan pengguna | 2.2.16 | Dasar bentuk uji penerimaan dan kriteria penerimaan. | 8, 11, 16, 20 | Ada | Sesuai |
| Putri dkk (2026) - Contoh UAT dengan kuesioner | 2.2.16 | Pembanding UAT berbasis kuesioner. Crossref mencatat terbit 20 Januari 2026. | 1, 4 | Ada | Sesuai |

## Susunan folder

- `1. Terpakai/`: sumber yang disitasi, sudah diberi tanda dan komentar.
- `2. Tidak Terpakai/`: 14 artikel dan laporan, 4 peraturan, serta teks mentah yang tidak disitasi.
- `3. PDF Asli Tanpa Catatan/`: berkas asli sumber terpakai dengan nama lama, misalnya untuk dilampirkan ke Mendeley.
