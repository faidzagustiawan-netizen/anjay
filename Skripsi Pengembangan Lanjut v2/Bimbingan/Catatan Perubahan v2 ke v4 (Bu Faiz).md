# Catatan Perubahan Proposal v2 ke v4

Untuk: Ibu Faiz (Dosen Pembimbing 2)
Pembanding: Proposal v2 (14 Oktober 2026, yang diperiksa pada bimbingan 13–16 Oktober) dan Proposal v4 (9 November 2026).

## Ringkasan

1. Judul diganti menjadi **Pengembangan Lanjut Modul Pengelolaan Aktivitas Pengguna pada Sistem Informasi Progres Konstruksi PT PodoRukun Menggunakan Model Incremental**.
2. Masalah berkurang dari tiga menjadi dua, dan inkremen berkurang dari tiga menjadi dua. Alur verifikasi progres dan penugasan staf per proyek dikeluarkan berdasarkan hasil wawancara dengan pengawas.
3. Rumusan masalah berubah dari empat butir bergaya proyek menjadi tiga butir: kondisi dan faktor penyebab, pengembangan, serta efektivitas.
4. Bab 2 dan Bab 3 disusun ulang. Penelitian terdahulu disusun per keputusan rancangan, dan Bab 3 disusun satu subbab per tahap penelitian.
5. Bab 4 Analisis Kebutuhan sudah ditambahkan berdasarkan kunjungan 1 (21–23 Oktober) dan wawancara lanjutan (26 Oktober).
6. Proposal bertambah dari 31 halaman isi menjadi 69 halaman isi, terutama karena Bab 4 dan tabel notasi di Bab 2.

## 1. Judul

| v2 | v4 |
|---|---|
| Pengembangan Lanjut Fitur Pengendalian Akses dan Jejak Audit pada Sistem Informasi PT PodoRukun | Pengembangan Lanjut Modul Pengelolaan Aktivitas Pengguna pada Sistem Informasi Progres Konstruksi PT PodoRukun Menggunakan Model Incremental |

- Istilah "jejak audit" diganti "log aktivitas" di seluruh naskah, dan "integrasi" diganti "kompatibel" sesuai revisi dosen.
- Nama sistem ditambah "Progres Konstruksi" agar objeknya jelas. Model pengembangan dicantumkan di judul.

## 2. Bab 1 Pendahuluan

**Latar belakang**
- Paragraf pembuka tidak lagi dimulai dari pemisahan tugas pada sistem akuntansi, tetapi dari kontrol identitas unik, pembagian tugas, dan pencatatan kejadian (NIST SP 800-53).
- Bidang pengguna diperbaiki sesuai keterangan pengawas: tim teknis dan CS. Pada v2 tertulis bagian keuangan dan pemasaran.
- Sumber masalah kini dua: penelaahan basis data dan kode, serta wawancara dengan pengawas. Pada v2 masalah masih berupa dugaan yang "akan dikonfirmasi pada kunjungan pertama".
- **Masalah kedua v2 (belum ada pemeriksaan orang kedua sebelum progres terbit) dihapus.** Pengawas menyatakan perusahaan tidak menghendaki pemeriksaan orang kedua karena menambah waktu dan sumber daya (A2.2). Akibatnya, rujukan UU Nomor 8 Tahun 1999 dan Shabrina dan Aminah (2022) ikut dihapus.
- Masalah yang tersisa adalah (M1) akun admin dipakai bersama dan (M2) perubahan dan penghapusan data tidak tertelusur dan tidak dapat dipulihkan. Keduanya diperkuat dengan keterangan pengawas, misalnya satu akun dipakai empat orang dan pelaku salah isi tidak dapat diketahui.
- Ditambahkan definisi "pengelolaan aktivitas pengguna" (pembatasan fitur per peran, log aktivitas, pemulihan data) dan alasan urutan inkremen.

**Tabel 1.1** berubah dari tiga baris (tiga inkremen) menjadi dua baris. Penugasan staf per proyek dan alur verifikasi progres dihapus. Ukuran "progres yang terbit tanpa persetujuan tercatat" dihapus.

**Rumusan masalah dan tujuan**

| v2 (4 butir) | v4 (3 butir) |
|---|---|
| 1. Hasil analisis proses bisnis dan kebutuhan | 1. Kondisi dan faktor penyebab lemahnya pengelolaan aktivitas pengguna |
| 2. Rancangan dan implementasi yang terintegrasi | 2. Pengembangan modul berdasarkan faktor penyebab agar kompatibel dengan data dan fungsi lama |
| 3. Hasil pengujian black box dan uji terima | 3. Efektivitas modul berdasarkan hasil pengujian dan perbandingan sebelum dan sesudah |
| 4. Perbandingan sebelum dan sesudah | (digabung ke butir 3) |

Tujuan disesuaikan butir demi butir dengan rumusan masalah.

**Manfaat**: Manfaat bagi pembeli diganti manfaat bagi staf tim teknis dan CS. Manfaat bagi PT PodoRukun diperinci (pengawas dapat mengetahui pelaku perubahan dan memulihkan data).

**Batasan masalah** bertambah dari tiga butir menjadi delapan butir. Butir baru mencakup sumber data (pengawas) dan peserta uji terima, pembatasan hak per fitur dan bukan per proyek, cakupan log aktivitas dan pemulihan, data lama yang tidak direkonstruksi, batas pengujian white box, tidak ada uji kinerja dan uji penetrasi, serta batas rujukan UU Nomor 27 Tahun 2022.

**Sistematika pembahasan** diubah dari satu paragraf menjadi daftar per bab, termasuk rumusan masalah yang dijawab setiap bab.

## 3. Bab 2 Landasan Kepustakaan

Struktur Bab 2 berubah dari subbab 2.1–2.10 menjadi 2.1 Penelitian Terdahulu dan 2.2 Landasan Teori (2.2.1–2.2.14).

**2.1 Penelitian terdahulu**
- v2: delapan penelitian dalam dua kelompok (objek perumahan dan pola dari bidang lain), dibandingkan per kemampuan (kendali akses, verifikasi, tolak ajuan sendiri, jejak audit, pemulihan).
- v4: penelitian disusun per keputusan rancangan (akun per staf, pembatasan fitur per peran, log aktivitas, pemulihan data terhapus, pengembangan pada sistem berjalan). Setiap baris memuat objek dan metode, temuan yang dipakai, dan implikasinya bagi penelitian ini.
- Sumber utama kini jurnal internasional dan sebagian besar terbit 2021 ke atas.
- Sumber yang dikeluarkan adalah Asrofi, Kasmawi dan Ristra (2026), Dewi dan Asmunin (2026), Ginting, et al. (2024), Mary dan Febriyani (2025), Wantah, et al. (2026), Rehman, Shafiq dan Ullah (2022).
- Sumber yang ditambahkan adalah Song, et al. (2019), Renaud, et al. (2024), Groll, Fuchs dan Pernul (2025), Kim, et al. (2025), Padayachee (2016), Ullah, et al. (2024), Adler-Milstein, et al. (2020), Marco-Pérez, et al. (2026), Ayala-Rivera, Portillo-Dominguez dan Pasquale (2024).

**2.2 Landasan teori, perubahan utama**
- Subbab baru meliputi Profil Perusahaan dan PodoRukun Track (2.2.1), Design Science Research dan Strategi Evaluasi (2.2.5, Peffers, et al., 2007; Venable, Pries-Heje dan Baskerville, 2016), Interview-Based Discovery dan Analisis Tematik (2.2.8, Dumas, et al., 2018; Braun dan Clarke, 2006), Heuristic Process Redesign (2.2.10), White Box Testing (2.2.12).
- Pengembangan lanjut (2.2.2) ditambah empat hukum evolusi perangkat lunak Lehman.
- Pemisahan tugas, identitas unik, dan RBAC digabung menjadi 2.2.3 RBAC, dengan kode kontrol NIST (IA-2, AC-5, AC-6) dijelaskan.
- Jejak audit diganti 2.2.4 Log Aktivitas. Penilaian kemampuan pengendalian (NIST SP 800-53A) dipindahkan ke subbab ini.
- **Perbandingan enam model SDLC dipindahkan dari Bab 3 (Tabel 3.1) ke Bab 2 (Tabel 2.2, subbab 2.2.6)**, dan model incremental dijelaskan di 2.2.7 bersama Gambar 2.1.
- Ditambahkan tabel notasi: BPMN (Tabel 2.3), use case diagram (2.4), unsur use case scenario (2.5), class diagram (2.6), sequence diagram (2.7).
- Diagram state machine dihapus karena alur verifikasi progres sudah tidak ada. Teknik pemodelan keadaan hingga pada black box ikut dihapus.
- Nomor halaman pada sitasi dihapus di seluruh naskah sesuai revisi dosen.

## 4. Bab 3 Metodologi Penelitian

Struktur Bab 3 berubah dari subbab per topik (tipe, subjek, model proses, pengumpulan data, dan seterusnya) menjadi satu subbab per tahap penelitian:
3.1 Tahapan Penelitian, 3.2 Identifikasi Masalah, 3.3 Studi Literatur, 3.4 Pengumpulan Data, 3.5 Analisis Kebutuhan, 3.6 Pengembangan Inkremen (perancangan, implementasi, pengujian, evaluasi inkremen), 3.7 Uji Terima, 3.8 Analisis Perbandingan, 3.9 Penarikan Kesimpulan, 3.10 Jadwal Penelitian.

**Perubahan isi**
- Alur penelitian (Gambar 3.1) dipetakan ke enam aktivitas DSR Peffers, et al. Pengujian per inkremen ditetapkan sebagai evaluasi formatif, sedangkan uji terima dan analisis perbandingan sebagai evaluasi sumatif (Venable, Pries-Heje dan Baskerville, 2016). Pemetaan ini menjawab kritik bahwa metode "lebih mirip laporan PKL".
- Tipe penelitian dipindahkan ke pembuka Bab 3. Subjek dan lokasi penelitian digabung ke 3.4. Etika dan perlindungan data digabung ke 3.4. Peralatan penelitian dipindahkan ke 3.6.2.
- Pada **pengumpulan data (3.4)** ditambahkan Tabel 3.1 kelompok pertanyaan wawancara beserta dasar penyusunannya, triangulasi keterangan satu narasumber dengan bukti basis data dan kode, serta prosedur analisis tematik (kode teoretis dari kontrol di Bab 2, kode baru dari data, tema kondisi dan faktor penyebab, status fakta atau indikasi).
- **Analisis kebutuhan (3.5)** bertambah dari enam langkah menjadi tujuh. Langkah yang ditambahkan adalah perumusan solusi dengan Heuristic Process Redesign (split responsibilities dan control addition).
- Pada **implementasi (3.6.2)** ditambahkan alasan platform tidak dipilih ulang.
- Pada **pengujian (3.6.3)** ditambahkan pengujian white box dengan teknik jalur dasar pada tiga fungsi (pemeriksaan hak akses, pembentukan catatan log aktivitas, pemulihan data; Tabel 3.3). Black box memakai equivalence partitioning dan boundary value analysis.
- Pada **uji terima (3.7)** ditambahkan bentuk instrumen (Tabel 3.4), perhitungan tingkat penerimaan per peran, dan wawancara singkat dengan pengawas untuk menilai apakah setiap faktor penyebab sudah teratasi.
- Pada **analisis perbandingan (3.8)**, ukuran berkurang dari lima menjadi empat (keterlacakan tindakan ke orang, penolakan aksi di luar hak, cakupan log aktivitas, pemulihan penghapusan). Setiap ukuran kini memiliki rumus (Persamaan 3.1–3.4). Skenario kesalahan berkurang dari lima menjadi empat. Ditambah penjelasan bahwa perbandingan bertujuan membuktikan kendali bekerja, bukan menunjukkan keunggulan sistem baru.
- **Penarikan kesimpulan (3.9)** merupakan subbab baru. Efektivitas dinilai dengan menelusuri setiap faktor penyebab sampai ke bukti pengujian.
- Pada **jadwal (3.10)**, tanggal setelah analisis kebutuhan diubah menjadi durasi relatif (dua minggu per inkremen), karena kunjungan 2 dan 3 mundur (A7.13).

## 5. Bab 4 Analisis Kebutuhan (baru)

Bab ini belum ada pada v2. Isinya:
- 4.1 Sistem dan proses bisnis yang berjalan: hak akses saat ini (Tabel 4.1) dan BPMN as-is tiga proses (Gambar 4.1–4.3), dikonfirmasi pengawas.
- 4.2 Analisis permasalahan: hasil analisis tematik (Tabel 4.2, tema T1–T4 dan faktor F1–F5) dan issue register (Tabel 4.3). Bagian ini menjawab rumusan masalah pertama.
- 4.3 Rancangan ulang proses: pemasangan isu, heuristik, dan kontrol (Tabel 4.4).
- 4.4 Proses bisnis usulan: BPMN to-be (Gambar 4.4–4.6).
- 4.5 Peran usulan dan matriks hak akses (Tabel 4.6–4.7).
- 4.6 Kebutuhan fungsional KF-01–KF-10, pasangan entitas dan operasi log aktivitas (Tabel 4.9), kebutuhan nonfungsional KNF-01–KNF-06, dan perlakuan data lama (Tabel 4.11). Masa simpan data terhapus 30 hari.
- 4.7 Diagram use case (tiga aktor, enam use case) dan skenarionya.
- 4.8 Pembagian inkremen dan matriks penelusuran awal.

## 6. Lampiran

- **Lampiran A** berubah dari lembar konfirmasi kosong menjadi hasil wawancara dengan pengawas. Bagian yang ditambahkan adalah A.7 Wawancara lanjutan atas rancangan usulan (26 Oktober 2026, luring, menggantikan tinjauan daring).
- **Lampiran B** ditambah kolom keterangan wawancara yang merujuk butir Lampiran A.

## 7. Hal yang mohon ditinjau

1. Penghapusan alur verifikasi progres dan penugasan per proyek mempersempit lingkup menjadi dua masalah dan dua inkremen. Mohon arahan apakah lingkup ini sudah cukup untuk skripsi pengembangan lanjut.
2. Mohon tinjauan apakah rumusan masalah baru (kondisi dan faktor penyebab, pengembangan, efektivitas) sudah tidak bergaya proyek.
3. Analisis tematik memakai satu narasumber (pengawas) yang ditriangulasi dengan bukti basis data dan kode. Faktor F1 dan F5 masih berstatus indikasi dan akan dikonfirmasi ulang kepada pengawas.
4. Mohon arahan apakah pengujian white box pada tiga fungsi perlu dipertahankan atau cukup black box dan uji terima.
5. Mohon tinjauan atas kriteria lulus 100% pada keempat ukuran perbandingan dan penjelasan bahwa nilai rendah sistem lama sudah dapat diperkirakan (subbab 3.8).
6. Bab 4 sudah dimasukkan ke proposal. Mohon konfirmasi apakah Bab 4 tetap disertakan pada naskah proposal atau dipisahkan.
