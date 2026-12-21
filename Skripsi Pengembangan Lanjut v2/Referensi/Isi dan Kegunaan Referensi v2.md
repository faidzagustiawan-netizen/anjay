# Isi dan Kegunaan Referensi Skripsi v2

> Catatan 20 Desember 2026: dokumen ini daftar lama. Folder `PDF/` sudah dipecah; daftar yang berlaku ada di `Laporan Cek Referensi.md`.

7 Oktober 2026 · Versi daring: https://claude.ai/code/artifact/af243eba-e148-4eb7-b3d9-60acab2902e6

## Cara membaca

Dokumen ini menjelaskan isi 36 referensi dan 5 peraturan skripsi v2, serta untuk apa masing-masing dipakai. Kode M1-M3 dan F1-F5 merujuk ke Tabel 1.1 di Draf Bab 1; kode subbab merujuk ke Kerangka Bab 1-4.

Setiap referensi memuat empat hal: **isi pokok**, **bagian yang dipakai** (dengan halaman tercetak bila sudah dicek), **dipakai di** (bab atau subbab), dan **status sumber**:

- **Dibaca dari PDF**: isi diringkas dari PDF lokal di `Referensi/PDF/`.
- **Dari abstrak**: PDF belum didapat; isi diringkas dari abstrak atau halaman penerbit dan belum boleh disitasi.

Ringkasan ini dibuat untuk membantu membaca, bukan pengganti membaca. Sebelum menyitasi, baca sendiri bagian yang disebut.

## K1 Penelitian terdahulu (16)

K1 mengisi Tabel 2.1 dan paragraf celah di 1.1. Pola umumnya sama: sistem dibangun dari nol untuk menggantikan pencatatan manual, dan **tidak satu pun menggabungkan pemisahan tugas sebelum data terbit ke pihak luar dengan jejak audit dan hapus yang dapat dipulihkan pada sistem yang sudah berjalan**. Itulah posisi skripsi ini. Semua entri dibaca dari PDF.

| Referensi | Isi pokok | Dipakai untuk |
| --- | --- | --- |
| **Majid, Santoso & Siswanto (2026)**, Jutisi 15(3) | Monitoring pembangunan perumahan PT Rahayu Lestari Sejahtera. Laravel + Filament, Agile-Kanban, RBAC tiga peran (mandor, staf konstruksi, pimpinan). Kebaruan: laporan mandor diverifikasi staf konstruksi sebelum tampil ke pimpinan; progres dihitung dari checklist berbobot. UAT 80%. Tidak ada jejak audit, hapus aman, maupun penyajian ke pembeli (hlm. 1142, 1144) | **Pembanding terdekat** (1.1 paragraf 5, Tabel 2.1). Dasar klaim celah: verifikasi untuk internal, bukan sebelum terbit ke pembeli |
| **Herdiansah, Pratama, Liesnaningsih & Mabrur (2025)**, JIKA 9(4) | Monitoring unit rumah Griya Harmoni. Analisis PIECES, RAD, Laravel, black box. Sistem baru menggantikan laporan manual; tanpa peran dan audit | 1.1 (pola penelitian terdahulu), Tabel 2.1 |
| **Wanita, Andryanto, Ramlah & Julianti (2023)**, BIT 20(1) | Monitoring progres Rachita Garden. Laporan dokumentasi sebelumnya lewat WhatsApp; Agile; UAT kuesioner 82% layak | 1.1, Tabel 2.1. Bukti bahwa pelaporan lewat aplikasi pesan adalah masalah umum |
| **Suharso & Rahman (2026)**, JTI UPR 20(2) | Dashboard BI penjualan + konstruksi Perumahan Citrayasa, Malang. **Model Incremental** per modul; Next.js + Laravel; black box EP + UAT | 1.1, Tabel 2.1, dan **preseden pemakaian Incremental** di 3.3 |
| **Rofi'ah & Lutfi (2024)**, Jamastika 3(1) | Monitoring proyek paving Dinas PU Banyuwangi; menggantikan Excel dan pemberitahuan ponsel; ada verifikasi oleh dinas dan manajemen akses | Tabel 2.1 (konteks instansi, cadangan) |
| **Asrofi, Kasmawi & Ristra (2026)**, JITIKA 20(2), SINTA 3 | SI masjid berbasis web dengan RBAC (admin, pengurus, bendahara, publik); diuji fungsional, uji akses per peran, keamanan dasar, dan waktu muat (±2,3 detik) | 2.4 dan Tabel 2.1. Contoh **pengujian akses per peran**, pola untuk kasus uji F1 |
| **Yuricha & Phan (2023)**, MALCOM 3(2) | RBAC pada SCM berbasis cloud dengan Laravel Spatie; akses tanpa otorisasi sebagai celah keamanan; hlm. 342: dalam satu bagian ada pengguna yang boleh membuat pesanan pembelian tetapi tidak boleh mengubahnya (tidak ada contoh persetujuan) | 2.4. Contoh matriks peran dan izin; mengakui RBAC baru di tingkat framework |
| **Al Imran dkk. (2026)**, JSAI 9(1), SINTA 4 | SI penerimaan mahasiswa berbasis workflow otomatis (pendaftaran, verifikasi dokumen, seleksi, pengumuman); Waterfall; validitas 100% | 2.3 dan Tabel 2.1. Contoh alur status verifikasi, pola untuk F3 |
| **Wantah dkk. (2026)**, BINER 4(2), SINTA belum dicek | Aplikasi pengadaan dengan approval workflow berjenjang (Staff, Approver, Admin), notifikasi, riwayat; black box 12 skenario | Tabel 2.1. Pembanding alur persetujuan + riwayat. Dibuang bila BINER tidak terakreditasi |
| **Dewi & Asmunin (2026)**, JMI 15(2) | Pencatatan transaksi Agen BRILink dengan **audit trail dan log aktivitas** + hak akses; Prototype; black box 20 skenario, UAT 89,06% | 2.5 dan Tabel 2.1. Contoh nasional jejak audit untuk keterlacakan |
| **Regueiro dkk. (2021)**, Algorithms 14(12) | Log audit penting untuk transparansi dan integritas, tetapi implementasi biasa rentan dimanipulasi; diusulkan jejak audit berbasis blockchain | 2.5. Dasar mengapa jejak audit harus tahan ubah; blockchain **tidak** ditiru, cukup batasan bahwa log hanya boleh ditambah |
| **Fedianto, Aditiawan & Al Haromainy (2024)**, JUPSIM 3(1) | Black box (equivalence partitioning) dan white box (basis path) pada sistem JDIH; tiga sampel uji gagal, efektivitas 62,5% | 2.9. Contoh teknik EP |
| **Ayu, Sari, Zein & Fadila (2024)**, CESS 9(2) | Black box dengan alat otomatis Katalon pada aplikasi helpdesk; analisis ISO 25010 | 2.9. Contoh **black box terotomasi**. ISO di dalamnya tidak dipakai (pelajaran sempro v1) |
| **Putri, Afriansyah & Prayesy (2026)**, TeIKa 15(2), terbitan berlabel 2025 | UAT 31 responden, 22 butir (kemudahan, kepuasan, fungsionalitas, kinerja), semua di atas 88% | 2.9. Pembanding rancangan UAT; skripsi ini memakai UAT berbasis skenario per peran, bukan kuesioner. Tahun mengikuti format sitasi penerbit. |
| **Sulaiman dkk. (2025)**, ZONAsi 7(3) | Analisis proses bisnis Mind Corpora dengan BPMN 2.0 dan simulasi Bizagi; as-is 16 hari 11 jam menjadi to-be 9 hari 11 jam | 2.7 dan Bab 4. Contoh pola **as-is ke to-be** |
| **Aprilisa & Aulia (2024)**, JUTIN 7(1) | SI inventory dengan Prototype dan DFD | Tabel 3.1 (pembanding SDLC), cadangan |

## K2 Landasan pengendalian (7)

K2 menjawab dua pertanyaan: **mengapa M1-M3 adalah masalah** (urgensi di 1.1 dan 4.2) dan **apa dasar rancangan F1-F5** (Bab 2.3-2.5). Lima dibaca dari PDF; Kim (2025) dan COSO (2013) belum didapat.

| Referensi | Isi pokok | Bagian yang dipakai | Dipakai untuk |
| --- | --- | --- | --- |
| **Kim, Gangolly, Ravi & Rosenkrantz (2020)**, Abacus 56(2) | Kerangka komputasional pemisahan tugas (SoD) pada sistem akuntansi: model alur kerja (workflow graph), urutan peran, empat aturan SoD, dan algoritme pemeriksaan kepatuhan. Membedakan **SoD statis** (pembatasan saat peran diberikan) dan **SoD dinamis** (pembatasan saat transaksi diproses) | hlm. 165-166: masalah SoD sering menjadi penyebab kelemahan pengendalian internal; SoD mencegah kecurangan dengan mempersempit kolusi. Catatan kaki 5: definisi SoD statis vs dinamis menurut literatur RBAC (Botha dan Eloff, 2001), bukan definisi Kim sendiri | 1.1 paragraf 1; 2.3. **Dasar bahwa F3 (pengaju tidak boleh menyetujui ajuannya sendiri) adalah SoD dinamis**, sehingga verifikasi progres termasuk pengendalian akses |
| **Kim, Hedley, Gangolly & Ravi (2025)**, IJAIS 56 | Kerangka SoD lanjutan: penugasan tugas dan peran, SoD statis dan dinamis, algoritme dan aturan SoD, audit komputasional | Dari abstrak | 2.3 sebagai penguat versi terbaru Kim (2020). **Belum didapat**; tidak wajib karena Kim (2020) sudah mencukupi |
| **Moh, Yang, Malkin & Mazurek (2024)**, SOUPS 2024 | Survei 300 warga AS tentang akun bersama: banyak sistem dibangun dengan anggapan satu akun satu pengguna, padahal berbagi akun lazim (hlm. 219); di tempat kerja rekan berbagi kredensial untuk berbagi berkas (hlm. 220, **kajian pustaka Moh yang mengutip Song, et al. 2019, bukan temuan Moh**; responden Moh terutama berbagi dengan keluarga, konteks kerja disebut penelitian lanjutan hlm. 230); pengguna akun bersama mengorbankan keamanan demi kemudahan; sepertiga memakai ulang kata sandi pribadi | hlm. 219-220 | 1.1 paragraf 3 (urgensi **M1**); 2.4. Menjelaskan *mengapa* akun bersama muncul dan risikonya |
| **Anas, Elgamal & Youssef (2024)**, IJECE 14(1) | Survei pendekatan deteksi dan pencegahan *broken access control* pada aplikasi web; kendali akses yang rusak membuat penyerang melakukan aksi di luar haknya | Abstrak dan kategori pendekatan | 2.4. Dasar bahwa matriks hak akses harus ditegakkan di sisi server dan diuji |
| **Committee of Sponsoring Organizations (2013)**, *Internal Control - Integrated Framework* | Lima komponen dan 17 prinsip pengendalian internal. Prinsip 10: manajemen memisahkan tugas yang tidak sejalan; bila tidak memungkinkan, dipilih aktivitas pengendalian pengganti | Prinsip 10 (dari sumber sekunder) | 2.3. **Belum didapat**; ringkasan eksekutif gratis di coso.org cukup untuk prinsip 10 |
| **NIST (2020)**, NIST SP 800-53 Rev. 5 | Katalog kendali keamanan dan privasi untuk sistem informasi | **AC-2(9)** hlm. 22: akun bersama hanya diizinkan dengan syarat karena menghilangkan akuntabilitas. **AC-5** hlm. 36: identifikasi tugas yang harus dipisah dan otorisasi akses yang mendukungnya. **AU-3** hlm. 67: isi catatan audit (jenis, waktu, tempat, sumber, hasil, identitas pelaku). **IA-2** hlm. 132: setiap pengguna diidentifikasi secara unik | 1.1 paragraf 1; 2.3-2.5; 4.2 (urgensi M1 dan M3); **kriteria isi jejak audit F5** |
| **OWASP Foundation (2021)**, ASVS 4.0.3 | Standar verifikasi keamanan aplikasi web, 286 persyaratan dalam 14 bab | **V4** hlm. 36: 4.1.1 kendali akses ditegakkan di sisi server; 4.1.3 hak minimum; 4.1.5 gagal dengan aman; 4.2.1 perlindungan IDOR pada CRUD. **V7** hlm. 44-45: 7.1.3 mencatat kegagalan kendali akses; 7.1.4 setiap log cukup untuk menelusuri kronologi; 7.3.3 log dilindungi dari akses dan perubahan tidak sah | 2.4-2.5; **sumber kasus uji black box** F1, F2, F5 (Bab 3.8 dan bab pengujian) |

## K3 Metode (9)

K3 menopang Bab 3 dan cara menyusun Bab 4. Inti yang wajib dibaca: **Pressman hlm. 41-42** (Incremental) dan **Dumas bab 5, 6, 8** (temuan, analisis, dan rancangan ulang proses). ISO 14764, SWEBOK, dan Sommerville belum didapat; cukup salah satu dari ISO atau SWEBOK.

| Referensi | Isi pokok | Bagian yang dipakai | Dipakai untuk |
| --- | --- | --- | --- |
| **Pressman (2010)**, *Software Engineering* ed. 7 | Buku rekayasa perangkat lunak: model proses, pemodelan, pengujian | hlm. 39-40 Waterfall; **hlm. 41-42 Incremental**: kebutuhan awal cukup jelas, inkremen pertama berupa produk inti yang "dipakai pelanggan *atau dievaluasi rinci*"; hlm. 43-44 Prototyping; hlm. 45-46 Spiral; hlm. 450-451 verifikasi dan validasi; hlm. 497-498 black box (EP, BVA); Appendix 1 hlm. 841-862 UML | 2.6, 2.8, 2.9; **Tabel 3.1 perbandingan SDLC**; 3.3 dasar evaluasi di staging tanpa produksi |
| **Kuhrmann dkk. (2019)**, IEEE Software 36(4) | Survei industri Eropa: hampir semua perusahaan memadukan pendekatan tradisional dan agile; pendekatan dipilih menurut konteks proyek, bukan satu model untuk semua | Abstrak dan temuan utama (naskah penulis) | 3.3. Dasar bahwa **model dipilih sesuai kondisi kasus (S1-S7)**; pengganti Clarke & O'Connor (2012) yang terlalu lama |
| **McLeod & Schell (2007; terjemahan 2008)**, *Sistem Informasi Manajemen* ed. 10 | SDLC tradisional, prototipe evolusioner dan persyaratan, RAD, pengembangan berfase | hlm. 200 SDLC; hlm. 201-204 prototipe; hlm. 203-208 RAD; **hlm. 208: prototyping untuk sistem kecil, RAD untuk sistem besar** | Tabel 3.1, alasan menolak RAD dan Prototyping. Foto halaman di arsip v1 |
| **Sommerville (2016)**, *Software Engineering* ed. 10 | Proses perangkat lunak, *incremental development* dan *incremental delivery*, evolusi perangkat lunak | Belum didapat | Opsional, sumber kedua Tabel 3.1. Berguna karena memisahkan pengembangan inkremental dari pengiriman ke pengguna |
| **ISO/IEC/IEEE 14764:2022** | Proses pemeliharaan perangkat lunak; jenis pemeliharaan korektif, adaptif, **perfektif** (menambah fungsi atau nilai), preventif | Dari halaman penjual standar | 2.2. Dasar bahwa pengembangan lanjut = pemeliharaan perfektif. **Belum didapat**, berbayar |
| **Washizaki (ed.) (2024)**, SWEBOK v4.0 | Badan pengetahuan rekayasa perangkat lunak, 18 area termasuk Software Maintenance | Belum didapat | 2.2, pengganti gratis ISO 14764 (perlu registrasi di computer.org) |
| **Dumas, La Rosa, Mendling & Reijers (2018)**, *Fundamentals of BPM* ed. 2 | Siklus BPM lengkap dengan notasi BPMN | Bab 3 (hlm. 75) pemodelan BPMN; **bab 5 (hlm. 159) penemuan proses**: wawancara, dokumen, pemodelan; **bab 6 (hlm. 213) analisis kualitatif**: nilai tambah, *issue register* (hlm. 229), akar masalah (hlm. 237); **bab 8 (hlm. 297) rancangan ulang proses**; Lampiran A (hlm. 501) heuristik rancangan ulang | 2.7; **4.1-4.3** (BPMN as-is, analisis masalah, BPMN to-be); 3.9 analisis perbandingan as-is vs to-be |
| **Object Management Group (2013)**, BPMN 2.0.2 | Spesifikasi resmi notasi BPMN; juga terbit sebagai ISO/IEC 19510 | Elemen notasi (pool, lane, task, gateway, event) | 2.7; notasi Gambar BPMN di Bab 4 |
| **Object Management Group (2017)**, UML 2.5.1 | Spesifikasi resmi UML | Bab 9 klasifikasi/kelas (hlm. 99); **bab 14 state machine (hlm. 305)**; bab 17 interaksi/sekuens (hlm. 565); **bab 18 use case (hlm. 639)** | 2.8; diagram use case (4.6), kelas dan sekuens (Bab 5), **state machine status progres F3** |

## K4 Domain (4)

K4 menjelaskan **mengapa informasi progres yang benar penting bagi pembeli** (urgensi M2, 1.1 paragraf 4). Sejak lingkup berubah ke seluruh sistem, K4 menjadi pendukung, bukan inti; Wong & Cheung belum didapat dan boleh tidak dipakai.

| Referensi | Isi pokok | Bagian yang dipakai | Dipakai untuk |
| --- | --- | --- | --- |
| **Shabrina & Aminah (2022)**, Notarius 15(2) | Studi yuridis empiris keterlambatan penyerahan rumah oleh pengembang (putusan 930 K/Pdt.Sus-BPSK/2016): hak konsumen hanya sebagian terlindungi | Simpulan hlm. 906-907: hak dalam **Pasal 4 huruf c UUPK** (informasi yang benar, jelas, jujur) termasuk yang belum terpenuhi | 1.1 paragraf 4, pendamping UU 8/1999. Bukti nyata bahwa hak informasi pembeli rumah sering terabaikan |
| **Alvita (2021)**, Indonesian Notary 3(1) | Kepastian hukum PPJB rumah susun menurut UU Rumah Susun dan Permen PUPR 11/2019; syarat PPJB yang tidak dipenuhi merugikan pembeli | Abstrak dan pembahasan syarat PPJB | Cadangan untuk 1.1 paragraf 4; buang bila tidak dipakai |
| **Wong & Cheung (2020)**, Economic and Political Studies 8(1) | Eksperimen alami atas aturan keterbukaan informasi penjualan rumah baru di Hong Kong: pembeli rumah inden tidak dapat memeriksa bangunan, pengembang dapat memilih informasi yang dibuka; aturan keterbukaan mengurangi sebaran harga akibat asimetri informasi | Dari abstrak | Opsional untuk sudut pandang internasional M2. **Belum didapat** |
| **Rehman, Shafiq & Ullah (2022)**, Buildings 12(7) | Tinjauan sistematis pemantauan progres konstruksi berbasis visi komputer 2011-2021: praktik masih manual dan berbasis dokumen; otomasi visual masih eksperimental dan tetap butuh campur tangan manusia | Abstrak dan simpulan | 1.1 atau 2.1 (posisi): penelitian ini memilih **verifikasi oleh manusia**, bukan otomasi visual, sesuai kondisi perusahaan kecil |

## Peraturan (5, di luar hitungan)

Temuan terpenting: **UU 27/2022 Pasal 31 mewajibkan perekaman seluruh kegiatan pemrosesan data pribadi**. Pasal ini memperkuat F5 jauh lebih dari yang direncanakan, karena data pembeli (nama, telepon) diproses di PodoRukun Track. Semua dibaca dari PDF.

| Peraturan | Pasal yang relevan | Dipakai untuk |
| --- | --- | --- |
| **Permen PUPR 11/PRT/M/2019** tentang Sistem PPJB | Pasal 11 ayat (2) huruf e: PPJB memuat hak dan kewajiban para pihak. **Lampiran angka 6 huruf b butir 3: kewajiban pelaku pembangunan menginformasikan kemajuan pembangunan kepada pembeli**. Pasal 3 ayat (3): informasi pemasaran harus benar dan jelas | 1.1 paragraf 4 (urgensi M2) |
| **UU 8/1999** tentang Perlindungan Konsumen | Pasal 4 huruf c: hak konsumen atas informasi yang benar, jelas, dan jujur | 1.1 paragraf 4 (urgensi M2) |
| **UU 27/2022** tentang Pelindungan Data Pribadi | **Pasal 31: pengendali wajib merekam seluruh kegiatan pemrosesan data pribadi**. Pasal 16 ayat (2) huruf d: pemrosesan harus akurat, lengkap, tidak menyesatkan, dan dapat dipertanggungjawabkan. Pasal 43-44: kewajiban menghapus dan memusnahkan data pribadi (masa retensi) | 2.5 dan 4.2 (urgensi M3); **dasar F5 jejak audit**; batas retensi F4 (data terhapus tidak boleh disimpan tanpa batas); 3.10 etika data |
| **UU 1/2011** tentang Perumahan dan Kawasan Permukiman | Pasal 42: rumah dalam proses pembangunan dapat dipasarkan melalui PPJB setelah syarat tertentu terpenuhi. Pasal 134: larangan membangun tidak sesuai yang diperjanjikan | Latar 1.1 (pembeli membeli rumah yang belum jadi); boleh tidak dipakai bila 1.1 sudah cukup dengan Permen PUPR |
| **PP 12/2021** (perubahan PP 14/2016) | Pasal 1: definisi Sistem PPJB dan PPJB | Cadangan; definisi PPJB bila diperlukan di Bab 2 |

## Peta pemakaian dan urutan baca

Sebelum P1 tanggal 20 Oktober, cukup baca sembilan sumber pertama di daftar urutan baca; sisanya dibaca saat bab terkait ditulis.

| Bab / subbab | Referensi |
| --- | --- |
| 1.1 Latar belakang | Kim (2020), NIST, Moh (2024), Permen PUPR 11/2019, UU 8/1999, Majid (2026), Wanita (2023), Herdiansah (2025), Suharso (2026), Pressman (2010) |
| 2.1 Kajian pustaka (Tabel 2.1) | Majid, Herdiansah, Wanita, Suharso, Rofi'ah, Asrofi, Yuricha, Al Imran, Wantah, Dewi, Regueiro |
| 2.2 Pengembangan lanjut | ISO 14764 atau SWEBOK, Pressman |
| 2.3 Pemisahan tugas | Kim (2020), Kim (2025), COSO, NIST AC-5 |
| 2.4 Identitas unik dan kendali akses | NIST AC-2(9) dan IA-2, Moh, Anas, OWASP V4, Asrofi, Yuricha |
| 2.5 Jejak audit dan hapus aman | NIST AU-3, OWASP V7, Regueiro, Dewi, UU 27/2022 |
| 2.6 dan 3.3 Model Incremental | Pressman hlm. 41-42, Kuhrmann, McLeod, Suharso, Aprilisa |
| 2.7 dan Bab 4 Proses bisnis | Dumas bab 5, 6, 8; OMG BPMN; Sulaiman |
| 2.8 Pemodelan berorientasi objek | OMG UML bab 14 dan 18, Pressman Appendix 1 |
| 2.9 dan 3.8 Pengujian | Pressman hlm. 497-498, OWASP V4/V7, Fedianto, Ayu, Putri |

**Urutan baca:**

1. Majid dkk. (2026): seluruhnya, 13 halaman. Pembanding terdekat; harus dikuasai untuk menjawab penguji.
2. Kim dkk. (2020) hlm. 165-168: SoD dan definisi statis/dinamis.
3. NIST SP 800-53: AC-2(9) hlm. 22, AC-5 hlm. 36, AU-3 hlm. 67, IA-2 hlm. 132 (masing-masing satu halaman).
4. Moh dkk. (2024) hlm. 219-221: abstrak dan pendahuluan.
5. Permen PUPR 11/2019 Pasal 11 dan Lampiran angka 6; UU 8/1999 Pasal 4; UU 27/2022 Pasal 16, 31, 43-44.
6. Pressman (2010) hlm. 39-46: Waterfall sampai Spiral, untuk Tabel 3.1.
7. Dumas dkk. (2018) bab 5, 6, 8: untuk Bab 4.
8. OWASP ASVS V4 hlm. 36 dan V7 hlm. 44-45.
9. Wanita (2023), Herdiansah (2025), Suharso (2026): abstrak dan simpulan untuk Tabel 2.1.
10. Sisanya saat Bab 2 dan Bab 3 ditulis.

## Tambahan landasan evaluasi (13 Oktober 2026)

- ISTQB (2019): 2.1–2.2, hlm. 15–16, menghubungkan kebutuhan, kriteria penerimaan, dan kasus uji; 3.2, hlm. 20, mendasari pemilihan jalur dan aturan bisnis sebagai cakupan uji terima. Penerapan pada subbab 2.9 dan 3.8 terbatas pada bagian tersebut.
- NIST (2022), NIST SP 800-53A Rev. 5: 2.4, hlm. 11–12, mendasari tujuan, objek, metode, dan bukti penilaian; 3.3, hlm. 31, menjelaskan temuan terpenuhi dan belum terpenuhi, termasuk bukti tidak cukup. Penerapan pada subbab 2.10 dan 3.9 memakai penelaahan dan pengujian kontrol terpilih.
- Tabel 3.3 menghubungkan U1–U5 ke teori dan kebutuhan bisnis. U4 berasal dari kebutuhan pemulihan F4 dan masalah M3; tidak dinyatakan sebagai kewajiban penghapusan sementara dari NIST. Perbandingan dua versi bersifat deskriptif dalam lingkungan uji.
