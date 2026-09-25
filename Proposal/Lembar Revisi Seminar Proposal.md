# Lembar Revisi Seminar Proposal

**Nama** : Muhammad Faidz Agustiawan
**NIM** : 235150400111013
**Judul** : Penerapan Metode Prototyping untuk Pengembangan Fitur Pelacakan Progres Konstruksi pada Sistem Informasi PT PodoRukun
**Seminar proposal** : 14 September 2026
**Naskah revisi** : Proposal Skripsi - PodoRukunTrack v11

---

## A. Revisi yang sudah dikerjakan

| No. | Catatan penguji | Tindakan | Letak pada naskah |
|---|---|---|---|
| 1 | Jangan menyebut ISO apabila tidak seluruh karakteristiknya dipakai. Pada rumusan masalah cukup sebutkan kriteria kualitas apa yang hendak diperiksa | Seluruh pernyataan yang menanggung klaim tidak lagi menyebut ISO. Rumusan masalah butir 3 dan tujuan butir 3 kini menyebut langsung kesesuaian fungsional, keandalan, dan keterpeliharaan. Daftar sembilan karakteristik dan uraian perubahan antaredisi dihapus. Ditambahkan pernyataan tegas bahwa penelitian ini tidak melakukan evaluasi kualitas produk secara menyeluruh menurut standar tersebut dan tidak menyatakan dirinya memenuhi standar tersebut. Standar dirujuk terbatas sebagai sumber definisi baku bagi ketiga atribut yang diuji | 1.2, 1.3, 1.5 butir 3, 1.6, 2.2.10, 3.4, 3.11, 3.11.1, Tabel 3.2 |
| 2 | Pemilihan metode Prototyping kurang kuat; alasan yang dipakai juga dipenuhi RAD. Diminta mempelajari model SDLC yang ada dan menyertakan perbandingan atau alasan pemilihan yang kuat | Ditambahkan subbab baru **3.2.1 Dasar Pemilihan Model Proses** beserta **Tabel 3.1** yang membandingkan enam model kandidat, yaitu Waterfall, Incremental, Rapid Application Development, Spiral, Extreme Programming dan Scrum, serta Prototyping. Penilaian dilakukan pada tiga lapis: prasyarat penerapan menurut sumbernya, kesesuaian dengan faktor situasional menurut kerangka Clarke dan O'Connor (2012), dan ketersediaan bukti pelaksanaan pada artefak pengembangan. Rapid Application Development dibahas khusus pada alinea tersendiri | 3.2.1 dan Tabel 3.1 |
| 3 | Pada gambar metode Prototyping, iterasinya berlangsung terus tanpa titik henti, sehingga ambigu kapan iterasi selesai | Dua langkah. Pertama, syarat berakhirnya iterasi dinyatakan pada landasan teori dengan rujukan Pressman (2010, hlm. 43-44), yaitu iterasi berakhir ketika kebutuhan pemangku kepentingan telah terpenuhi, disertai penegasan Pressman bahwa aturan penerapan metode harus ditetapkan sejak awal. Kedua, syarat tersebut diterjemahkan menjadi **aturan penutupan iterasi yang operasional dan dapat ditelusuri ulang** pada tahap pengumpulan data | 2.2.4 dan 3.6.1 |
| 4 | Hapus kata "admin" pada judul | Judul menjadi "Penerapan Metode Prototyping untuk Pengembangan Fitur Pelacakan Progres Konstruksi pada Sistem Informasi PT PodoRukun" (14 kata, masih dalam anjuran Panduan Skripsi Filkom 10-15 kata). Frasa "fitur admin" juga dihapus dari rumusan masalah, tujuan, dan latar belakang agar sejajar dengan judul. Frasa "panel admin" dipertahankan pada batasan masalah dan bagian metodologi karena di sana fungsinya menyatakan batas lingkup, bukan menamai objek | Sampul, 1.1, 1.2, 1.3, 2.1 |

### Isi Tabel 3.1 secara ringkas

| Model proses | Putusan | Dasar penolakan atau pemilihan |
|---|---|---|
| Waterfall | Ditolak | Menuntut kebutuhan lengkap dan mantap sejak awal; tidak terdapat dokumen kebutuhan awal, dan aturan bisnis diubah setelah diterapkan |
| Incremental | Ditolak | Menuntut kebutuhan inti yang telah dipahami dan penyerahan irisan fungsi yang direncanakan; keduanya tidak terpenuhi |
| Rapid Application Development | Ditolak | Menuntut tim kecil beranggotakan pengembang dan pengguna yang berwenang mengambil keputusan rancangan, lokakarya perancangan bersama, dan kotak waktu dengan tenggat yang tidak digeser; ketiganya tidak terdapat pada riwayat pengembangan |
| Spiral | Ditolak | Menuntut analisis risiko tiap putaran dan anchor point milestone; dokumennya tidak ada |
| Extreme Programming dan Scrum | Ditolak | Menuntut artefak dan ritual yang benar-benar dijalankan; sprint backlog, catatan retrospektif, dan peran yang ditetapkan tidak ada |
| **Prototyping** | **Dipakai** | Prasyaratnya terpenuhi, faktor situasionalnya sesuai, dan kelima tahapnya meninggalkan jejak yang dapat ditunjuk pada riwayat pengembangan |

### Sumber baru yang ditambahkan ke daftar referensi

- Beynon-Davies, P., Carne, C., Mackay, H. & Tudhope, D., 1999. Rapid application development (RAD): an empirical review. *European Journal of Information Systems*, 8(3), pp.211-223.
- Clarke, P. & O'Connor, R.V., 2012. The situational factors that affect the software development process: towards a comprehensive reference framework. *Information and Software Technology*, 54(5), pp.433-447.
- Hindle, A., 2010. *Evidence-based software process recovery*. Disertasi doktor. Waterloo: University of Waterloo.

Ketiganya diperoleh dan dibaca langsung. Berkasnya tersimpan bersama sumber lain yang dipakai naskah ini.

---

## B. Revisi yang masih dalam proses

| No. | Catatan penguji | Keadaan | Rencana penyelesaian |
|---|---|---|---|
| 5 | Gambar metode Prototyping yang dijadikan rujukan memperlihatkan iterasi tanpa titik henti | Penelusuran terhadap lima sumber menunjukkan bahwa seluruh penggambaran siklus Prototyping memang berbentuk siklus tertutup tanpa cabang keluar, yaitu Pressman (2010) Figure 2.6, Pressman dan Maxim (2020), Aprilisa dan Aulia (2024), serta dua sumber lain yang menggambar ulang keduanya. Syarat berakhirnya iterasi memang berada pada uraian teks Pressman, bukan pada gambarnya | Sedang ditelaah kemungkinan memindahkan rujukan model ke McLeod dan Schell, *Management Information Systems*, edisi 10, Pearson, 2007, yang model prototipenya digambarkan beserta titik keputusan dan langkah akhir. Buku tersebut tersedia di perpustakaan dan akan diperiksa langsung. Usulan perpindahan ini akan dikonsultasikan lebih dahulu kepada dosen pembimbing karena berdampak pada susunan Bab 2 dan Bab 3 |

Sementara menunggu, syarat berakhirnya iterasi sudah dinyatakan pada naskah melalui dua jalan yang disebut pada butir 3, yaitu rujukan tekstual Pressman (2010, hlm. 43-44) dan aturan penutupan iterasi yang operasional pada subbab 3.6.1.

---

## C. Aturan penutupan iterasi yang ditambahkan pada 3.6.1

Butir ini dicantumkan tersendiri karena merupakan jawaban pokok atas keberatan mengenai titik henti iterasi.

1. Perubahan kode yang menyentuh modul pelacakan progres konstruksi beserta berkas pendukungnya diurutkan menurut waktu.
2. Dua hari kerja aktif yang berjarak lebih dari tujuh hari dinyatakan memisahkan dua iterasi. Ambang tujuh hari ditetapkan setara satu pekan kerja dan dinyatakan secara terbuka sebagai ketetapan peneliti.
3. Iterasi ditutup pada perubahan terakhir sebelum jeda tersebut.
4. Iterasi terakhir ditutup pada batas lingkup penelitian, yaitu perubahan kode terakhir pada Agustus 2026.
5. Kepekaan hasil pengelompokan terhadap pemilihan ambang diperiksa dan dilaporkan.
6. Setiap iterasi dipetakan ke tahapan metode Prototyping, dan tahap yang tidak meninggalkan jejak dinyatakan tidak ditemukan, bukan diandaikan ada.

Dengan aturan ini, jumlah iterasi bukan ditetapkan peneliti melainkan merupakan temuan yang dapat diperiksa ulang oleh orang lain dari repositori yang sama.
