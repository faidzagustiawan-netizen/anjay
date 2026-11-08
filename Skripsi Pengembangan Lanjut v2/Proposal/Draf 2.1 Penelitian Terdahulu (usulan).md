## 2.1 Penelitian Terdahulu

<!--
Usulan pengganti 2.1, 8 November 2026 (revisi 3: sumber utama 2021 ke atas). Belum dipasang ke Draf Bab 2.
Prinsip: setiap keputusan rancangan didukung penelitian bereputasi. Sumber utama terbit 2021 ke atas
(Parameter Penilaian Ujian v2, Kriteria 1: literatur 5 tahun terakhir); sumber lama hanya pendamping
karena datanya belum tergantikan. Komposisi: 9 dari 12 sumber terbit 2021 ke atas.
Penelitian berobjek perumahan (Majid, Herdiansah) hanya disebut di paragraf celah sebagai konteks objek.

DASAR SETIAP KLAIM (semua sudah dicek ke PDF di Referensi/PDF; nomor = halaman tercetak):
- Song, et al. (2019), Proc. ACM HCI 3(CSCW) art. 83. [pendamping] Survei N = 98 (83:5) dan N = 288 (83:14).
  83:9-83:10: semua aksi melekat pada satu akun sehingga sulit membedakan siapa melakukan apa; contoh P8:
  informasi keliru dimasukkan ke akun keuangan dan pelakunya tidak dapat dipastikan. 83:11: kesalahan kecil,
  termasuk menghapus berkas orang lain tanpa sengaja, sulit dideteksi dan dibatalkan.
- Moh, et al. (2024), SOUPS, hlm. 219-220 (sudah dicek sesi sebelumnya).
- Groll, Fuchs dan Pernul (2025), ACM Computing Surveys 57(7) art. 180. 180:1: pemisahan tugas mencegah kecurangan;
  180:2: pemisahan tugas juga mencegah pengguna membuat kesalahan proses dan melanggar kebijakan.
- Kim, et al. (2025), International Journal of Accounting Information Systems 56: 100725. hlm. 1: pengendalian
  membantu mencegah, mendeteksi, dan menanggapi kesalahan atau kecurangan; pemisahan tugas menurut AICPA.
  hlm. 3: peran adalah sekumpulan hak (privilege). JANGAN pakai hlm. 2 (peluang naik seiring besar organisasi),
  karena PodoRukun kecil.
- Renaud, et al. (2024), Information & Management 61: 103877. hlm. 1: orang dalam menyebabkan pelanggaran
  secara tidak sengaja maupun sengaja. hlm. 4: survei 154 eksekutif (C-suite). hlm. 10 (C2 fallible): manusia
  pasti berbuat salah (slip, misalnya menekan tombol yang salah; lapse), dan pelatihan tidak akan pernah
  mencegahnya. hlm. 11: hak akses minimum sebagai pertahanan terbaik; tindakan teknis pengendalian akses
  penting; strategi untuk mencegah (sebelum) atau meredam dan memulihkan (sesudah).
- Padayachee (2016), DSS 92: 47-56. [pendamping] Delphi, 23 pakar (hlm. 50). Tabel 1 hlm. 51: least privilege
  91%, pemisahan tugas 73%, kendali akses lebih rinci 73%, RBAC 64%. CATATAN: pemantauan 36% dan audit trail
  tamperproof 9% pada kategori "increase the risk" (hlm. 52); jangan klaim log sebagai penangkal.
- Ullah, et al. (2024), Heliyon 10: e34407. hlm. 1: tanpa jejak audit akses muncul celah akuntabilitas, perubahan
  data tanpa izin terjadi tanpa terdeteksi; sistem rentan penyalahgunaan yang disengaja maupun tidak; pengguna
  dapat mengubah atau menghapus data tanpa dapat ditelusuri ke pengubahnya (hlm. 1-2). hlm. 2: perlu dicatat
  siapa, peran, kapan, aksi apa, termasuk penambahan, pengeditan, koreksi, dan penghapusan. HANYA bagian masalah
  yang dipakai; solusi blockchain dan studi kasus fiktif (hlm. 2) tidak disitir.
- Adler-Milstein, et al. (2020), J. Biomedical Informatics 101: 103343. [pendamping] hlm. 1: log mencatat siapa,
  aksi apa, kapan. hlm. 2: standar log sempit sehingga isi log berbeda antarsistem.
- Marco-Pérez, et al. (2026), ACM Computing Surveys 58(7) art. 174 (terbitan Jan 2026). 174:1: metafora tempat
  sampah. 174:4-174:5: penghapusan logis menandai data tidak berlaku, tetapi data masih tersimpan dan dapat
  dipulihkan.
- Ayala-Rivera, Portillo-Dominguez dan Pasquale (2024), Journal of Systems and Software 216: 112144. hlm. 1: regulasi pelindungan data
  menuntut organisasi mengembangkan sistem yang ada agar memuat kendali teknis; pelanggaran data pribadi mencakup
  perusakan, kehilangan, atau perubahan yang tidak disengaja. hlm. 2: pendekatan SoCo menyisipkan kendali pada
  diagram sekuens tahap perancangan; dievaluasi pada FenixEdu, 285 alur data. hlm. 7 (Tabel 2): kendali Logging
  untuk perubahan data, operasi sensitif, kegagalan akses; contoh mencatat semua perubahan pengguna pada data
  mahasiswa. hlm. 8 (Tabel 3): RBAC dan kebijakan masa simpan. hlm. 13 (Tabel 4): kurang akuntabilitas diatasi
  database auditing; akses tanpa izin diatasi RBAC.

DIKELUARKAN pada revisi 3 (diganti sumber 2021+): Boxwala 2011 (diganti Renaud, Groll, Kim), King dan Williams
2012 (diganti Ullah), da Cruz 2003 (diganti Ayala-Rivera). Wang 2019 sudah dikeluarkan sejak revisi 2.

KUARTIL: cek manual di scimagojr.com sebelum menyebut "Q1" saat bimbingan. Heliyon perlu dicek khusus
(jurnal akses terbuka multidisiplin). Proc. ACM HCI dan SOUPS: prosiding.

CELAH SUMBER YANG MASIH TERBUKA:
- Nilai lama dan nilai baru pada catatan log belum didukung langsung. Dasar terdekat: Ullah hlm. 2 (perubahan
  data harus dicatat) dan Ayala-Rivera hlm. 7 (mencatat semua perubahan pada data), ditambah NIST AU-3 di 2.2.4.
-->

Penelitian terdahulu ditelaah untuk menguji setiap keputusan rancangan modul pengelolaan aktivitas pengguna, yaitu akun per staf, pembatasan fitur per peran, *log* aktivitas, pemulihan data terhapus, dan pengembangan pada sistem yang sudah berjalan. Setiap keputusan didukung penelitian yang menunjukkan bahwa masalah serupa terjadi di organisasi lain beserta pengendalian yang dipakai untuk mengatasinya. Ringkasan penelitian dan implikasinya ditunjukkan pada Tabel 2.1.

**Tabel 2.1 Penelitian terdahulu sebagai dasar keputusan rancangan**

| Keputusan rancangan | Penelitian | Objek dan metode | Temuan yang dipakai | Implikasi bagi penelitian ini |
|---|---|---|---|---|
| Akun per staf | Moh, et al. (2024)<br>*Understanding how people share passwords* | 300 responden; survei | Banyak sistem dirancang dengan anggapan satu akun dipakai satu orang, padahal berbagi akun lazim | Akun per staf harus tetap mudah dipakai agar staf tidak kembali berbagi akun |
| | Song, et al. (2019)<br>*Normal and easy: account sharing practices in the workplace* | Pekerja di berbagai tempat kerja; dua survei (98 dan 288 responden) | Semua aksi pada akun bersama melekat pada satu akun sehingga pelaku kesalahan input tidak dapat dipastikan | Akun admin bersama diganti akun per staf |
| Pembatasan fitur per peran | Renaud, et al. (2024)<br>*VISTA: an inclusive insider threat taxonomy, with mitigation strategies* | Tinjauan literatur ancaman orang dalam dan survei 154 eksekutif | Kesalahan manusia, seperti menekan tombol yang salah, tidak dapat dicegah dengan pelatihan; hak akses minimum dan pengendalian akses secara teknis menjadi pertahanan utama | Pembatasan dilakukan di sistem, bukan hanya lewat aturan kerja |
| | Groll, Fuchs dan Pernul (2025)<br>*Separation of duty in information security* | Tinjauan literatur pemisahan tugas pada keamanan informasi | Pemisahan tugas mencegah kecurangan sekaligus kesalahan proses dan pelanggaran kebijakan | Hak setiap peran dibatasi pada fitur bidangnya |
| | Kim, et al. (2025)<br>*Segregation of duties in accounting systems: a framework* | Kerangka pemisahan tugas pada sistem akuntansi | Pengendalian membantu mencegah, mendeteksi, dan menanggapi kesalahan atau kecurangan; peran merupakan sekumpulan hak | Matriks hak akses disusun sebagai kumpulan hak per peran |
| | Padayachee (2016)<br>*An assessment of opportunity-reducing techniques in information security: an insider threat perspective* | 23 pakar keamanan informasi; teknik Delphi | Hak akses minimum dinilai paling efektif (91%), disusul pemisahan tugas (73%) dan kendali akses berbasis peran (64%) | Urutan prioritas pengendalian mengikuti penilaian pakar |
| *Log* aktivitas | Ullah, et al. (2024)<br>*Blockchain-enabled EHR access auditing: enhancing healthcare data security* | Sistem rekam medis elektronik; perancangan dan evaluasi jejak audit akses | Tanpa jejak audit, perubahan dan penghapusan data tidak dapat ditelusuri ke pelakunya; catatan perlu memuat pelaku, peran, waktu, dan aksi | Setiap perubahan dan penghapusan data dicatat beserta pelakunya |
| | Adler-Milstein, et al. (2020)<br>*EHR audit logs: a new goldmine for health services research?* | Kajian pemanfaatan *log* rekam medis elektronik | Isi *log* berbeda antarsistem karena standarnya sempit | Isi catatan ditetapkan sejak analisis kebutuhan |
| Pemulihan data terhapus | Marco-Pérez, et al. (2026)<br>*The many faces of data deletion: on the significance and implications of deleting data* | Tinjauan istilah dan teknologi penghapusan data | Penghapusan logis menandai data tidak berlaku tanpa memusnahkannya sehingga data masih dapat dipulihkan | Penghapusan progres, foto, dan pembayaran diubah menjadi penghapusan logis selama masa simpan |
| | Song, et al. (2019)<br>*Normal and easy: account sharing practices in the workplace* | Lihat di atas | Pada akun bersama, kesalahan seperti menghapus berkas orang lain sulit dideteksi dan dibatalkan | Penghapusan perlu dapat ditelusuri dan dibatalkan |
| Pengembangan pada sistem berjalan | Ayala-Rivera, Portillo-Dominguez dan Pasquale (2024)<br>*GDPR compliance via software evolution: weaving security controls in software design* | Aplikasi akademik sumber terbuka (285 alur data); studi kasus | Kendali *logging*, kendali akses berbasis peran, dan kebijakan masa simpan dapat disisipkan ke rancangan sistem yang sudah ada | Modul ditambahkan ke PodoRukun Track yang sudah berjalan, dirancang lewat diagram sekuens |

Keputusan pertama adalah mengganti akun admin bersama dengan akun per staf. Moh, et al. (2024) mencatat bahwa banyak sistem dirancang dengan anggapan satu akun dipakai satu orang, padahal berbagi akun lazim terjadi. Song, et al. (2019) menunjukkan akibatnya: semua aksi pada akun bersama melekat pada satu akun, sehingga pelaku suatu aksi sulit dibedakan. Salah satu responden melaporkan informasi keliru yang dimasukkan ke akun keuangan tanpa dapat dipastikan siapa pelakunya. Kedua penelitian menunjukkan bahwa masalah akun admin bersama pada PodoRukun Track juga terjadi di organisasi lain, dan bahwa akun per staf perlu tetap mudah dipakai agar staf tidak kembali berbagi akun.

Keputusan kedua adalah membatasi fitur yang dapat dipakai setiap peran. Renaud, et al. (2024) menjelaskan bahwa manusia pasti berbuat salah, misalnya menekan tombol yang salah, dan pelatihan tidak akan pernah sepenuhnya mencegahnya. Karena itu, hak akses minimum dan pengendalian akses secara teknis menjadi pertahanan utama. Groll, Fuchs dan Pernul (2025) dan Kim, et al. (2025) menambahkan bahwa pemisahan tugas dan pembagian hak per peran tidak hanya mencegah kecurangan, tetapi juga kesalahan proses. Penilaian pakar dalam Padayachee (2016) sejalan dengan temuan tersebut: hak akses minimum dinilai paling efektif, disusul pemisahan tugas dan kendali akses berbasis peran. Pada PodoRukun Track, masalah yang dilaporkan berupa kesalahan input dan penghapusan, bukan kecurangan. Karena itu, hak setiap peran dibatasi pada fitur bidangnya melalui sistem, bukan hanya melalui aturan kerja.

Keputusan ketiga adalah mencatat setiap perubahan dan penghapusan data dalam *log* aktivitas. Ullah, et al. (2024) menunjukkan bahwa tanpa jejak audit, pengguna dapat mengubah atau menghapus data tanpa dapat ditelusuri ke pelakunya, baik disengaja maupun tidak. Catatan yang dibutuhkan mencakup pelaku, perannya, waktu, dan aksi yang dilakukan, termasuk penambahan, pengeditan, dan penghapusan. Adler-Milstein, et al. (2020) mencatat bahwa standar isi *log* masih sempit, sehingga isi *log* berbeda antarsistem. Karena itu, isi catatan *log* aktivitas pada penelitian ini ditetapkan sejak analisis kebutuhan.

Keputusan keempat adalah membuat penghapusan data dapat dipulihkan. Song, et al. (2019) menemukan bahwa pada akun bersama, kesalahan seperti menghapus berkas orang lain tanpa sengaja sulit dideteksi dan dibatalkan. Marco-Pérez, et al. (2026) membedakan penghapusan yang dapat dipulihkan dan yang tidak. Penghapusan logis menandai data sebagai tidak berlaku dan tidak dapat diakses, tetapi data masih tersimpan sehingga dapat dipulihkan. Pada PodoRukun Track, penghapusan progres, foto, dan pembayaran selama ini berlangsung permanen. Penelitian ini mengubahnya menjadi penghapusan logis yang dapat dipulihkan selama masa simpan.

Keputusan kelima adalah menambahkan modul pada sistem yang sudah berjalan, bukan membangun sistem baru. Ayala-Rivera, Portillo-Dominguez dan Pasquale (2024) menunjukkan bahwa regulasi pelindungan data menuntut organisasi mengembangkan sistem yang ada agar memuat kendali teknis. Dalam studi kasus pada aplikasi akademik sumber terbuka, kendali *logging*, kendali akses berbasis peran, dan kebijakan masa simpan disisipkan ke rancangan sistem melalui diagram sekuens. Ketiga kendali tersebut sejalan dengan isi modul pada penelitian ini. Temuan ini menjadi dasar penambahan modul pada PodoRukun Track yang sudah berjalan dan perancangannya melalui diagram sekuens.

Penelitian-penelitian tersebut membahas setiap pengendalian secara terpisah dan berlatar organisasi besar, seperti institusi kesehatan dan perguruan tinggi. Penelitian sistem informasi pembangunan perumahan di Indonesia umumnya membangun sistem baru dan belum membahas akun bersama maupun penelusuran perubahan data (Herdiansah, et al., 2025; Majid, Santoso dan Siswanto, 2026). Karena itu, penelitian ini menggabungkan akun per staf, pembatasan fitur per peran, *log* aktivitas, dan pemulihan data sebagai satu modul pengelolaan aktivitas pengguna pada sistem yang sudah berjalan di perusahaan pengembang perumahan.
