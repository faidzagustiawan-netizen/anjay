"""Merakit artikel J-PTIIK dari templat resmi.

Pakai: python rakit_artikel.py <folder gambar> <keluaran.docx>
Folder gambar berisi 3.1.png, 4.3.png, 4.6.png, 5.5.png, 5.10.png yang diambil
dari naskah skripsi. Penanda teks: *miring*, **tebal**, ==sorot kuning==, ^naik^.
"""
import copy
import io
import re
import sys
from pathlib import Path

import docx
from docx.enum.text import WD_COLOR_INDEX
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm, Pt
from PIL import Image

AKAR = Path(__file__).resolve().parent.parent
TEMPLAT = AKAR / "Template" / "J-PTIIK Paper Template 20170407.docx"
GAMBAR = Path(sys.argv[1])
KELUAR = Path(sys.argv[2])

JUDUL = ("Pengembangan Lanjut Modul Pengelolaan Aktivitas Pengguna pada Sistem Informasi "
         "Progres Konstruksi PT PodoRukun Menggunakan Model *Incremental*")
PENULIS = "Muhammad Faidz Agustiawan^1^, Mahrus Ali^2^, Faizatul Amalia^3^"
PRODI = "Program Studi Sistem Informasi, Fakultas Ilmu Komputer, Universitas Brawijaya"
EMAIL = ("Email: ^1^muhammadfaidzagustiawan@gmail.com, ^2^mahrusali1606@ub.ac.id, "
         "^3^faiz_amalia@ub.ac.id")

ABSTRAK = (
    "PodoRukun Track adalah sistem informasi progres konstruksi yang dipakai tiga anak perusahaan PT PodoRukun. "
    "Satu akun admin dipakai bersama oleh beberapa staf, sedangkan perubahan dan penghapusan data tidak dapat "
    "ditelusuri maupun dipulihkan. Penelitian ini bertujuan mengidentifikasi faktor penyebab kelemahan tersebut, "
    "mengembangkan modul pengelolaan aktivitas pengguna, dan mengukur efektivitasnya. Data wawancara, basis data, "
    "dan kode sistem dianalisis secara tematik. Modul dikembangkan dengan model *incremental* dalam dua inkremen. "
    "Inkremen pertama menghasilkan akun per staf dan matriks hak akses, sedangkan inkremen kedua menghasilkan *log* "
    "aktivitas, penghapusan sementara, dan pemulihan data. Analisis menemukan lima faktor penyebab yang berasal dari "
    "sistem, prosedur, dan organisasi. Seluruh 598 kasus uji lulus sesudah cacat yang ditemukan diperbaiki. Uji "
    "penerimaan dengan 33 skenario menghasilkan tingkat penerimaan akhir 100%. Pada perbandingan di lingkungan uji, "
    "keterlacakan tindakan, penolakan aksi di luar hak, cakupan *log* aktivitas, dan pemulihan penghapusan mencapai "
    "100%, sedangkan nilai sistem lama berada pada rentang 0% sampai 10,3%. Modul efektif mengatasi faktor penyebab "
    "yang berjenis sistem dan faktor prosedur yang dapat ditopang sistem pada skenario yang diuji. Penelitian ini "
    "belum mengukur penurunan kesalahan operasional, dan faktor lainnya memerlukan tindak lanjut perusahaan."
)
KUNCI = ("kendali akses berbasis peran, log aktivitas, pemulihan data, pengembangan lanjut sistem informasi, "
         "model incremental, uji penerimaan")
ABSTRACT = (
    "PodoRukun Track is a construction progress information system used by three subsidiaries of PT PodoRukun. "
    "Several staff members shared one admin account, while data changes and deletions could be neither traced nor "
    "recovered. This study aimed to identify the causes of this weakness, develop a user activity management module, "
    "and measure its effectiveness. Interview data, the database, and source code were analyzed thematically. The "
    "module was developed using the incremental model in two increments. The first produced individual staff accounts "
    "and an access rights matrix, while the second produced activity logs, temporary deletion, and data recovery. The "
    "analysis found five causes originating from the system, procedures, and the organization. All 598 test cases "
    "passed after the defects found had been fixed. Acceptance testing with 33 scenarios yielded a final acceptance "
    "rate of 100%. In a test environment, action traceability, rejection of unauthorized actions, activity log "
    "coverage, and deletion recovery all reached 100%, whereas the old system scored between 0% and 10.3%. The module "
    "effectively addressed the system causes and the procedural cause that the system can support within the tested "
    "scenarios. This study has not measured any reduction in operational errors, and the other causes require "
    "follow-up by the company."
)
KEYWORDS = ("role-based access control, activity log, data recovery, information system enhancement, "
            "incremental model, user acceptance testing")

# Jenis unsur: H1, H2, P, GK (gambar satu kolom), GL (gambar dua kolom),
# T (tabel), EQ (persamaan), R (pustaka). Isi mengikuti "Proposal/Skripsi v2 - Fix.docx".
ISI = [
    ("H1", "PENDAHULUAN"),
    ("P", "Setiap pengguna sistem informasi perlu memiliki identitas sendiri agar setiap tindakan dapat dikaitkan "
          "dengan orang yang melakukannya. Katalog kontrol keamanan *Special Publication* (SP) 800-53 dari National Institute of Standards and "
          "Technology (NIST) hanya membolehkan akun bersama dengan syarat tertentu karena akun tersebut mengurangi "
          "akuntabilitas (NIST, 2020). Dalam praktik, berbagi akun lazim terjadi meskipun banyak sistem dirancang "
          "dengan anggapan bahwa satu akun dipakai oleh satu orang (Moh, et al., 2024). Pada akun bersama, pelaku "
          "kesalahan pengisian data sulit dipastikan karena seluruh aksi melekat pada satu akun (Song, et al., 2019)."),
    ("P", "Keadaan tersebut ditemukan pada Sistem Informasi Progres Konstruksi PT PodoRukun, yang selanjutnya disebut "
          "PodoRukun Track. Sistem berbasis *website* dan aplikasi bergerak ini dipakai oleh tiga anak perusahaan yang "
          "bertindak langsung sebagai pengembang perumahan. Melalui panel admin, tim teknis mencatat progres "
          "pembangunan dan foto, sedangkan bagian layanan pelanggan (*customer service*, CS) mencatat pembayaran dan "
          "penjualan unit. Menurut pengawas perusahaan, di setiap anak perusahaan satu akun admin dipakai bersama oleh "
          "empat orang, yaitu satu CS dan tiga anggota tim teknis. Akun ini dapat mengubah dan menghapus progres, foto, "
          "dan pembayaran tanpa membedakan bidang pemakainya."),
    ("P", "Perubahan dan penghapusan data juga tidak dapat ditelusuri maupun dipulihkan. Salinan basis data per "
          "12 Oktober 2026 menunjukkan bahwa 236 dari 410 catatan progres pernah diubah tanpa catatan *log* aktivitas. "
          "Sebanyak 261 perubahan pembayaran tercatat tanpa nilai lama, dan 74 penghapusan pembayaran berlangsung "
          "permanen tanpa pencatatan nominal yang dihapus. Catatan pembayaran terhubung dengan identitas pembeli "
          "sehingga keadaan ini menyulitkan perusahaan membuktikan perekaman pemrosesan data pribadi yang diwajibkan "
          "Undang-Undang Nomor 27 Tahun 2022."),
    ("P", "Penelitian tentang sistem pemantauan pembangunan perumahan umumnya membangun sistem baru untuk menggantikan "
          "pelaporan manual atau pelaporan melalui aplikasi pesan (Wanita, et al., 2023; Herdiansah, et al., 2025; "
          "Suharso dan Rahman, 2026). Majid, Santoso dan Siswanto (2026) menerapkan kendali akses berbasis peran dan "
          "menyimpan riwayat laporan, tetapi tidak menjelaskan pencatatan nilai lama dan nilai baru maupun pemulihan "
          "data terhapus. Pada bidang lain, Ayala-Rivera, Portillo-Dominguez dan Pasquale (2024) menunjukkan bahwa "
          "kendali pencatatan, kendali akses, dan kebijakan masa simpan dapat disisipkan ke rancangan sistem yang sudah "
          "ada. Penelitian yang ditelaah belum menerapkan akun per staf dengan hak per peran, *log* aktivitas dengan "
          "nilai lama dan nilai baru, serta pemulihan data secara bersama pada sistem yang sudah berjalan. Masing-masing pengendalian tersebut sudah dikenal sehingga penelitian ini tidak mengusulkan teknik baru. Kontribusinya terletak pada penerapan ketiganya secara bersama pada sistem yang sudah berjalan, dengan data dan fungsi lama yang tetap kompatibel, beserta pengukurannya terhadap sistem lama."),
    ("P", "Penelitian ini bertujuan mengidentifikasi kondisi dan faktor penyebab lemahnya pengelolaan aktivitas "
          "pengguna pada PodoRukun Track, mengembangkan modul pengelolaan aktivitas pengguna yang kompatibel dengan "
          "data dan fungsi yang sudah ada, serta mengukur efektivitas modul tersebut berdasarkan hasil pengujian dan "
          "perbandingan sebelum dan sesudah pengembangan. Pengelolaan aktivitas pengguna dalam penelitian ini meliputi "
          "pembatasan fitur sesuai peran, pencatatan perubahan data, dan pemulihan data yang terhapus. Pengembangan "
          "mencakup panel admin dan layanan *backend*, sedangkan aplikasi bergerak pembeli tidak diubah."),

    ("H1", "METODE PENELITIAN"),
    ("H2", "2.1. Tahapan Penelitian"),
    ("P", "Penelitian ini bertipe implementatif dengan pendekatan pengembangan lanjut. Alurnya mengikuti *design "
          "science research* yang berangkat dari masalah, lalu berlanjut ke perancangan, demonstrasi, dan evaluasi "
          "artefak (Peffers, et al., 2007). Gambar 1 menunjukkan dua belas tahap penelitian. Empat tahap pertama "
          "dikerjakan satu kali, sedangkan lima tahap di dalam bingkai putus-putus diulang pada setiap inkremen. "
          "Inkremen yang belum diterima pengawas diperbaiki di dalam siklus yang sama. Setelah inkremen terakhir "
          "diterima, penelitian berlanjut ke uji penerimaan, analisis perbandingan, dan penarikan kesimpulan."),
    ("P", "Evaluasi dibedakan menurut tujuannya (Venable, Pries-Heje dan Baskerville, 2016). Pengujian setiap inkremen "
          "berperan sebagai evaluasi formatif, sedangkan uji penerimaan dan analisis perbandingan berperan sebagai "
          "evaluasi sumatif. Seluruh evaluasi dilakukan di lingkungan uji dengan salinan basis data yang telah "
          "dianonimkan."),
    ("H2", "2.2. Pengumpulan dan Analisis Data"),
    ("P", "Data dikumpulkan melalui penelaahan kode sumber dan salinan basis data per 12 Oktober 2026, serta wawancara "
          "dengan pengawas yang mewakili ketiga anak perusahaan pada 21 dan 26 Oktober 2026. Kebutuhan inkremen kedua "
          "digali melalui wawancara tersendiri pada 15 Desember 2026, sesudah inkremen pertama dievaluasi."),
    ("GK", "3.1.png", 5.9, "Gambar 1. Tahapan penelitian"),
    ("P", "Jawaban wawancara dianalisis dengan analisis tematik (Braun dan Clarke, 2006). Kode awal diturunkan dari "
          "empat kendali pada NIST (2020), yaitu identitas unik, pemisahan tugas, hak minimum, dan pencatatan kejadian. "
          "Setiap tema dicocokkan dengan bukti dari basis data dan kode sistem. Tema yang didukung bukti sistem dicatat "
          "sebagai fakta, sedangkan tema yang hanya bersumber dari keterangan narasumber dicatat sebagai indikasi. "
          "Pembedaan ini diperlukan karena pengawas menjadi satu-satunya narasumber sekaligus penilai hasil "
          "pengembangan. Proses bisnis usulan dirumuskan dengan *Heuristic Process Redesign* (Dumas, et al., 2018)."),
    ("H2", "2.3. Pengembangan Modul"),
    ("P", "Modul dikembangkan dengan model *incremental*. Model ini berguna ketika kebutuhan awal cukup jelas, tetapi "
          "tenaga tidak cukup untuk menyelesaikan seluruh implementasi sebelum tenggat (Pressman, 2010). Keadaan "
          "tersebut sesuai dengan penelitian ini karena pengembangan dikerjakan oleh satu orang dengan tenggat tetap. "
          "Model *waterfall* menjadi pembanding terdekat, tetapi tidak dipilih karena kebutuhan rinci inkremen kedua "
          "bergantung pada evaluasi inkremen pertama. Inkremen pertama juga harus mendahului inkremen kedua karena "
          "*log* aktivitas membutuhkan identitas perorangan."),
    ("P", "Setiap inkremen menjalani analisis kebutuhan, perancangan, implementasi, pengujian, dan evaluasi oleh "
          "pengawas. Teknologinya mengikuti sistem yang berjalan, yaitu Fastify dan Drizzle ORM pada *backend*, "
          "PostgreSQL sebagai basis data, serta React pada panel admin."),
    ("H2", "2.4. Pengujian dan Evaluasi"),
    ("P", "Pengujian *white box* memakai teknik jalur dasar pada fungsi pemeriksaan hak akses, pencatatan *log* "
          "aktivitas, dan pemulihan data. Pengujian *black box* memakai *equivalence partitioning* dan *boundary value "
          "analysis* (Pressman, 2010), serta mencakup pengujian regresi atas fungsi lama. Seluruh kasus uji dijalankan "
          "otomatis dengan Vitest sehingga status lulus atau gagal tidak bergantung pada penilaian peneliti."),
    ("P", "Uji penerimaan memakai skenario per peran yang diturunkan dari kriteria penerimaan (ISTQB, 2019). Pesertanya "
          "adalah satu staf tim teknis dan satu staf CS dari salah satu anak perusahaan, serta pengawas. Staf dari satu perusahaan dipakai karena ketiga anak perusahaan menggunakan sistem, peran, dan matriks hak akses yang sama. Uji ini menilai kesesuaian sistem dengan skenario, bukan tingkat kepuasan pengguna. Setiap skenario dicocokkan dengan *log* aktivitas dan rekaman layar. Skenario yang belum sesuai atau belum "
          "terlaksana penuh diperbaiki bila diperlukan, lalu dijalankan ulang oleh peran yang sama."),
    ("P", "Analisis perbandingan menjalankan aksi dengan tujuan bisnis yang sama pada sistem lama dan sistem baru. "
          "Kedua versi memakai salinan data yang sama. Empat ukuran yang dipakai adalah keterlacakan tindakan ke orang, "
          "penolakan aksi di luar hak, cakupan *log* aktivitas, dan pemulihan penghapusan. Keempatnya diturunkan dari tujuan kendali NIST (2020) dan kebutuhan perusahaan hasil wawancara. Setiap ukuran dihitung dengan Persamaan (1)."),
    ("EQ",),
    ("P", "Pada Persamaan (1), *U* adalah nilai ukuran dalam persen, *n* adalah jumlah unit pengamatan yang memenuhi "
          "kriteria, dan *N* adalah jumlah seluruh unit pengamatan. Unit pengamatannya berturut-turut adalah aksi tulis, "
          "hapus, dan pulihkan dalam skenario; kombinasi peran dan aksi yang dilarang; pasangan entitas dan operasi yang "
          "wajib dicatat; serta penghapusan yang masih dalam masa simpan. Kriteria lulus setiap ukuran ditetapkan peneliti sebesar 100%, bukan diambil dari angka baku NIST. Satu unit pengamatan yang tidak memenuhi kriteria sudah menunjukkan bahwa kendali yang dirancang tidak bekerja pada kasus tersebut."),
    ("P", "Modul dinyatakan efektif terhadap suatu faktor penyebab bila kebutuhannya lulus pengujian, skenario uji "
          "penerimaannya diterima, dan ukuran perbandingannya memenuhi kriteria lulus. Faktor yang bergantung pada "
          "keputusan atasan atau sikap organisasi dijawab dengan rekomendasi kebijakan."),

    ("H1", "KONDISI DAN FAKTOR PENYEBAB"),
    ("H2", "3.1. Hasil Analisis Tematik"),
    ("P", "Analisis menghasilkan empat tema kondisi (T1 sampai T4) dan lima faktor penyebab (F1 sampai F5) yang "
          "ditunjukkan pada Tabel 1. Faktor F2 dan F3 berasal dari sistem, F1 dan F4 berasal dari prosedur, sedangkan "
          "F5 berasal dari organisasi."),
    ("P", "Temuan tersebut membentuk dua masalah. Masalah pertama (M1) adalah akun yang dipakai bersama sehingga "
          "pembagian tugas tidak ditegakkan dan tindakan tidak dapat ditelusuri ke orang. Masalah kedua (M2) adalah "
          "perubahan dan penghapusan data yang tidak dapat ditelusuri maupun dipulihkan. Faktor F1 dan F5 berstatus "
          "indikasi karena tidak dapat dibuktikan dari sistem. Kedua masalah tetap didukung oleh tema berstatus fakta "
          "sehingga rancangan modul tidak bertumpu pada keterangan narasumber saja."),
    ("P", "Angka pada Tabel 1 menunjukkan banyaknya kejadian yang tidak dapat ditelusuri, bukan banyaknya kesalahan. "
          "Menurut pengawas, penghapusan pembayaran kemungkinan besar berasal dari uji coba atau salah input. Perusahaan "
          "juga belum pernah menerima keluhan pembeli. Karena itu, perbaikan didasarkan pada lemahnya kemampuan "
          "pengendalian, bukan pada bukti kerugian."),
    ("T", "Tabel 1. Kondisi dan faktor penyebab", [0.95, 3.05, 3.5], [
        ("Kode", "Temuan", "Bukti"),
        ("T1", "Tindakan tidak dapat dikaitkan dengan orang", "99% catatan *log* aktivitas atas nama akun admin"),
        ("T2", "Pembagian tugas antarbidang tidak ditegakkan sistem",
         "Satu peran memegang hak tulis di semua modul operasional"),
        ("T3", "Riwayat perubahan dan penghapusan data hilang",
         "236 dari 410 progres diubah tanpa catatan; 261 perubahan pembayaran tanpa nilai lama"),
        ("T4", "Kesalahan baru disadari belakangan, sedangkan data terhapus tidak dapat dikembalikan",
         "74 pembayaran terhapus permanen; keterangan pengawas"),
        ("F1", "Atasan tidak mewajibkan akun per orang", "Keterangan pengawas"),
        ("F2", "Hanya ada satu peran operasional", "Kode pembatasan akses"),
        ("F3", "*Log* aktivitas belum lengkap dan penghapusan permanen",
         "Progres dan foto tidak tercatat; nilai lama tidak disimpan"),
        ("F4", "Progres diperbarui pada catatan yang sama", "58% progres pernah diubah"),
        ("F5", "Perusahaan mengutamakan fleksibilitas kerja", "Keterangan pengawas"),
    ], "cll"),
    ("H2", "3.2. Rancangan Ulang Proses"),
    ("P", "Dua heuristik yang menargetkan dimensi kualitas dipakai untuk merancang ulang proses (Dumas, et al., 2018). "
          "*Split responsibilities* menangani M1 dengan memisahkan tanggung jawab tim teknis dan CS melalui akun "
          "perorangan dan peran. *Control addition* menangani M2 dengan menambahkan pencatatan perubahan dan penghapusan "
          "yang dapat dipulihkan. Kendali tambahan dijalankan oleh sistem karena perusahaan tidak menghendaki "
          "pemeriksaan oleh orang kedua."),
    ("P", "Perubahan tersebut paling jelas terlihat pada proses koreksi dan penghapusan data. Pada proses yang berjalan "
          "(Gambar 2), staf dari bidang mana pun dapat menimpa atau menghapus data secara permanen. Pada proses usulan "
          "(Gambar 3), sistem memeriksa hak peran, menyimpan nilai lama dan nilai baru, serta menghapus data secara "
          "sementara. Pengawas dapat memulihkan data tersebut selama masa simpan 30 hari. Staf tetap dapat mengubah dan "
          "menghapus data staf lain di bidang yang sama demi fleksibilitas kerja."),
    ("GL", [("4.3.png", 16.0, "Gambar 2. Proses koreksi dan penghapusan data yang berjalan"),
            ("4.6.png", 16.0, "Gambar 3. Proses koreksi dan penghapusan data usulan")]),

    ("H1", "PENGEMBANGAN MODUL"),
    ("H2", "4.1. Kebutuhan dan Pembagian Inkremen"),
    ("P", "Analisis kebutuhan menghasilkan sepuluh kebutuhan fungsional (KF) dan enam kebutuhan nonfungsional. "
          "Kebutuhan fungsional dibagi ke dalam dua inkremen seperti yang ditunjukkan pada Tabel 2. Kebutuhan "
          "nonfungsional meliputi keterlacakan, keamanan saat galat, ketiadaan regresi, kompatibilitas aplikasi pembeli, "
          "kompatibilitas data lama, dan minimasi isi *log*."),
    ("H2", "4.2. Inkremen Pertama"),
    ("P", "Inkremen pertama memecah peran admin menjadi peran tim teknis dan CS. Setiap staf memakai akun sendiri yang "
          "terikat pada satu perusahaan. Akun staf dinonaktifkan, bukan dihapus, agar catatan lama tetap menunjuk "
          "pemiliknya. Matriks hak akses memuat 13 fitur dengan aksi lihat, tambah, ubah, dan hapus, yang membentuk "
          "45 sakelar hak untuk setiap peran operasional."),
    ("T", "Tabel 2. Kebutuhan fungsional setiap inkremen", [1.45, 6.05], [
        ("Kode", "Kebutuhan"),
        ("#Inkremen 1 (menangani M1)",),
        ("KF-01", "Pengelolaan akun perorangan oleh pengawas"),
        ("KF-02", "Larangan rangkap peran pengawas dan peran operasional"),
        ("KF-03", "Pengaturan hak setiap peran operasional"),
        ("KF-04", "Pemeriksaan hak pada setiap aksi"),
        ("#Inkremen 2 (menangani M2)",),
        ("KF-05", "Pencatatan *log* aktivitas dengan nilai lama dan nilai baru"),
        ("KF-06", "Perlindungan catatan dari perubahan pengguna"),
        ("KF-07", "Pembacaan dan pencarian *log* aktivitas oleh pengawas"),
        ("KF-08", "Penghapusan sementara selama masa simpan"),
        ("KF-09", "Pemulihan data terhapus beserta relasinya"),
        ("KF-10", "Pemusnahan data sebelum masa simpan berakhir"),
    ], "cl"),
    ("P", "Pengawas mengatur hak tersebut melalui menu Hak Akses pada Gambar 4 tanpa mengubah kode. Hak membaca *log* "
          "aktivitas, memulihkan data, mengelola akun staf, serta membuat dan menghapus proyek hanya dimiliki pengawas "
          "dan tidak dapat diberikan kepada peran operasional. Setiap hak ditegakkan di sisi peladen sesuai persyaratan "
          "kendali akses OWASP Foundation (2021), sedangkan pembatasan data per perusahaan dari sistem lama tetap "
          "berlaku."),
    ("P", "Pengawas menilai sesuai seluruh 16 skenario demo pada 15 Desember 2026 dan menerima inkremen pertama tanpa "
          "perubahan. Pengawas menyampaikan bahwa pilihan hak mudah dipahami, tetapi jumlah baris pada menu terlalu "
          "banyak. Masukan ini dicatat sebagai saran pengembangan."),
    ("GK", "5.5.png", 7.4, "Gambar 4. Menu Hak Akses"),
    ("H2", "4.3. Inkremen Kedua"),
    ("P", "Wawancara kebutuhan sesudah inkremen pertama memperluas cakupan *log* aktivitas dari 30 menjadi 39 pasangan "
          "entitas dan operasi pada 11 entitas. Pencatatan dijalankan oleh *trigger* basis data yang menyimpan pelaku, "
          "peran, waktu, nilai lama, dan nilai baru. Perubahan data dan catatannya berada dalam satu transaksi sehingga "
          "keduanya berhasil atau gagal bersama. Pengguna, termasuk pengawas, tidak dapat mengubah atau menghapus "
          "catatan tersebut."),
    ("P", "Data yang dihapus disalin ke tabel arsip beserta kelompok penghapusannya, misalnya progres bersama fotonya. "
          "Dengan cara ini, data tidak lagi tampil atau dihitung, tetapi dapat dipulihkan dengan identitas dan relasi "
          "semula. Pendekatan ini sejalan dengan penghapusan logis yang membuat data tidak berlaku tanpa langsung "
          "memusnahkannya (Marco-Pérez, et al., 2026). Pengawas juga dapat mengubah masa simpan dan memusnahkan data "
          "sebelum masa simpan berakhir."),
    ("P", "Gambar 5 menunjukkan menu *Log* Aktivitas yang hanya dapat dibuka pengawas. Seluruh 14 skenario demo inkremen "
          "kedua dinilai sesuai pada 19 Desember 2026, dan hasilnya diterima tanpa perubahan."),
    ("H2", "4.4. Kompatibilitas dengan Sistem Lama"),
    ("P", "Migrasi hanya menambah nilai peran, tabel, fungsi, dan *trigger* tanpa mengubah baris data operasional. "
          "Perbandingan sebelum dan sesudah migrasi menunjukkan bahwa 13.478 baris pada 18 tabel tetap sama, tidak ada "
          "baris yang kehilangan induk pada 28 relasi antartabel, dan total pembayaran pada 309 kepemilikan unit tidak "
          "berubah. Aplikasi pembeli tetap membaca antarmuka yang sama dan tidak menerima data yang terhapus."),

    ("GK", "5.10.png", 7.4, "Gambar 5. Menu *Log* Aktivitas"),
    ("H1", "HASIL PENGUJIAN DAN PEMBAHASAN"),
    ("H2", "5.1. Pengujian *White Box* dan *Black Box*"),
    ("P", "Tabel 3 merangkum hasil pengujian akhir. Pengujian *white box* mencakup sepuluh fungsi dengan 65 jalur "
          "independen. Pada inkremen kedua, 509 kasus uji inkremen pertama dijalankan ulang sebagai regresi sehingga "
          "pengujian akhir memuat 598 kasus uji. Seluruhnya lulus pada 17 Desember 2026 dan tetap lulus ketika "
          "dijalankan ulang pada 19 Desember 2026."),
    ("T", "Tabel 3. Hasil pengujian akhir", [4.6, 1.5, 1.4], [
        ("Kelompok kasus uji", "Jumlah", "Lulus"),
        ("*White box* inkremen 1", "43", "43"),
        ("*Black box* inkremen 1", "466", "466"),
        ("*White box* inkremen 2", "22", "22"),
        ("*Black box* inkremen 2", "67", "67"),
        ("Jumlah", "598", "598"),
    ], "lcc"),
    ("P", "Pengujian menemukan dua cacat pada inkremen pertama dan tiga cacat pada inkremen kedua. Cacat tersebut antara "
          "lain daftar unit yang kosong ketika hak lihat pembayaran dimatikan, unggahan berkas yang selalu ditolak, dan "
          "perubahan status jadwal yang tidak tercatat. Seluruhnya diperbaiki sebelum pengujian akhir. Seluruh "
          "39 pasangan entitas dan operasi juga menghasilkan catatan yang lengkap."),
    ("P", "Pengujian memiliki dua batas. Berakhirnya masa simpan hanya diuji dengan data yang dihapus 31 hari sebelumnya "
          "sehingga nilai 29 dan 30 hari belum diuji. Penghapusan otomatis catatan *log* aktivitas yang melewati masa "
          "simpan juga belum dibuktikan oleh kasus uji."),
    ("H2", "5.2. Uji Penerimaan"),
    ("P", "Uji penerimaan dilaksanakan secara luring di kantor perusahaan pada 19 Desember 2026. Instrumennya memuat "
          "33 skenario, yaitu 8 skenario tim teknis, 9 skenario CS, dan 16 skenario pengawas. Temuan pada pelaksanaan "
          "pertama diperbaiki, antara lain rincian *log* aktivitas yang belum menampilkan perubahan kata sandi dan hak "
          "peran secara lengkap. Sesudah perbaikan dan uji ulang, seluruh skenario setiap peran lulus sehingga tingkat "
          "penerimaan akhirnya 100%, dan pengawas menerima hasil pengembangan."),
    ("P", "Pengawas juga menilai bahwa seluruh kondisi dan faktor penyebab pada Tabel 1 sudah teratasi. Penilaian atas "
          "F1 dan F5 tidak dihitung sebagai bukti efektivitas modul karena kewajiban akun perorangan belum berjalan "
          "saat penelitian dilakukan dan kepastiannya bergantung pada atasan."),
    ("H2", "5.3. Perbandingan Sistem Lama dan Sistem Baru"),
    ("P", "Hasil perbandingan keempat ukuran ditunjukkan pada Tabel 4. Sistem baru memenuhi kriteria lulus pada seluruh "
          "ukuran."),
    ("T", "Tabel 4. Perbandingan sistem lama dan sistem baru", [2.9, 2.3, 2.3], [
        ("Ukuran", "Sistem lama", "Sistem baru"),
        ("Keterlacakan tindakan ke orang", "0/9 (0%)", "9/9 (100%)"),
        ("Penolakan aksi di luar hak", "2/43 (4,7%)", "43/43 (100%)"),
        ("Cakupan *log* aktivitas", "4/39 (10,3%)", "39/39 (100%)"),
        ("Pemulihan penghapusan", "0/4 (0%)", "2/2 (100%)"),
    ], "lcc"),
    ("P", "Pada sistem lama, empat dari sembilan aksi tercatat, tetapi seluruhnya atas nama akun admin bersama. Pada ukuran penolakan, 43 kombinasi yang dilarang terdiri atas 33 kombinasi tim teknis dan 10 kombinasi CS. Acuannya adalah matriks hak akses usulan yang disusun dari pembagian bidang menurut keterangan pengawas. Pembagian tersebut sudah berlaku dalam praktik kerja, tetapi belum ditegakkan sistem lama sehingga 41 dari 43 aksi terlarang diterima. Sistem baru menolak seluruh aksi tersebut "
          "dan tetap menerima 55 aksi yang diizinkan sehingga penolakannya tidak berasal dari pembatasan yang "
          "berlebihan. Jumlah penghapusan yang diamati berbeda karena dua penghapusan di luar bidang berhasil pada "
          "sistem lama, tetapi ditolak oleh sistem baru."),
    ("P", "Cakupan sistem lama sebesar 10,3% sudah dihitung secara longgar karena akun admin bersama tetap dianggap "
          "sebagai pelaku. Bila sembilan operasi pulihkan yang tidak tersedia pada sistem lama dikeluarkan, cakupannya "
          "menjadi 4/30 atau 13,3%, dan simpulan perbandingan tidak berubah."),
    ("P", "Empat skenario kesalahan pada Tabel 5 memperjelas perbedaan kedua versi. Pada skenario kedua, sistem baru "
          "mencegah kesalahan sebelum data berubah. Pada tiga skenario lain, kesalahan terjadi di dalam bidang staf "
          "sendiri sehingga tetap sampai kepada pembeli pada kedua versi. Perbedaannya terletak pada penanganan "
          "sesudahnya. Pada sistem baru, pelaku dan nilai lama diketahui sehingga data dapat dikembalikan."),
    ("T", "Tabel 5. Hasil empat skenario kesalahan", [2.3, 2.6, 2.6], [
        ("Skenario", "Sistem lama", "Sistem baru"),
        ("1. Tim teknis mengisi progres dan foto yang keliru", "Tidak tercatat; foto terhapus hilang permanen",
         "Persentase dikembalikan dari 95% ke 100%; foto dipulihkan"),
        ("2. Staf mengubah dan menghapus data di luar bidangnya", "Keempat aksi diterima; data berubah",
         "Keempat aksi ditolak; data tetap"),
        ("3. CS keliru mengubah nominal pembayaran", "Hanya nilai baru yang tercatat",
         "Nominal dikembalikan menjadi Rp395.000.000"),
        ("4. CS keliru menghapus pembayaran", "Hilang permanen tanpa catatan nominal",
         "Pembayaran dan totalnya dipulihkan"),
    ], "lll"),
    ("H2", "5.4. Pembahasan Efektivitas"),
    ("P", "Efektivitas modul dinilai dengan menelusuri setiap faktor penyebab sampai ke bukti pengujiannya. Tabel 6 "
          "menunjukkan bahwa faktor F2, F3, dan F4 teratasi pada skenario yang diuji. Faktor F2 dijawab oleh peran dan "
          "hak akses per bidang, sedangkan F3 dijawab oleh *log* aktivitas yang lengkap dan penghapusan sementara. Pada "
          "F4, staf tetap memperbarui progres pada catatan yang sama, tetapi nilai sebelumnya tidak lagi hilang. Faktor "
          "F1 dan F5 tidak dapat diatasi oleh modul karena bergantung pada keputusan atasan dan sikap organisasi."),
    ("T", "Tabel 6. Penelusuran efektivitas modul", [1.35, 1.9, 2.15, 2.1], [
        ("Faktor", "Kebutuhan", "Ukuran terkait", "Simpulan"),
        ("F2", "KF‑01 sampai KF‑04", "Keterlacakan; penolakan", "Teratasi"),
        ("F3", "KF‑05 sampai KF‑10", "Cakupan; pemulihan", "Teratasi"),
        ("F4", "KF‑05, KF‑07", "Keterlacakan; cakupan", "Teratasi melalui penyimpanan nilai lama"),
        ("F1, F5", "–", "–", "Dijawab dengan rekomendasi kebijakan"),
    ], "clll"),
    ("P", "Modul memadukan dua cara pengendalian. Matriks hak akses mencegah aksi di luar bidang, sejalan dengan "
          "pemisahan tugas yang mencegah kecurangan sekaligus kesalahan proses (Groll, Fuchs dan Pernul, 2025). *Log* "
          "aktivitas dan pemulihan data menangani kesalahan di dalam bidang yang tidak dapat dicegah tanpa mengurangi "
          "keleluasaan kerja staf. Kesalahan manusia memang tidak dapat sepenuhnya dicegah dengan pelatihan (Renaud, et "
          "al., 2024) sehingga sarana untuk menelusuri dan membatalkan kesalahan tetap diperlukan."),
    ("P", "Hasil pengembangan memiliki empat keterbatasan. Pertama, pemisahan tugas hanya diterapkan pada tingkat "
          "bidang. Pengawas juga mengelola hak akses sekaligus memeriksa *log* aktivitas, padahal NIST (2020) "
          "menganjurkan kedua fungsi tersebut dipegang orang yang berbeda. Kedua, catatan *log* aktivitas hanya disimpan "
          "selama 30 hari sehingga perubahan yang lebih lama tidak dapat ditelusuri lagi."),
    ("P", "Ketiga, foto sesudah perbaikan seharusnya hanya diisi tim teknis, tetapi CS masih dapat menambah dan menghapusnya melalui hak ubah keluhan retensi. Nilai penolakan 100% hanya berlaku terhadap matriks hak akses usulan, yang masih mengizinkan kedua aksi tersebut. Bila pengaturan awal menu Hak Akses yang lebih ketat dipakai "
          "sebagai acuan, nilainya menjadi 43/45 atau 95,6% sehingga kriteria lulus tidak terpenuhi. Keempat, *log* "
          "aktivitas sistem lama tidak ikut dikosongkan saat data dimusnahkan sehingga data pribadi pembeli masih dapat "
          "tersimpan di dalamnya."),
    ("P", "Simpulan efektivitas juga dibatasi oleh cara pengujiannya. Nilai rendah pada sistem lama berasal dari "
          "strukturnya sehingga selisih kedua versi tidak menunjukkan penurunan kesalahan operasional. Jumlah aksi pada "
          "ukuran keterlacakan dan pemulihan juga kecil. Uji penerimaan hanya melibatkan satu staf untuk setiap peran "
          "operasional dari satu perusahaan, dan peneliti mendampingi peserta selama pengujian."),

    ("H1", "KESIMPULAN"),
    ("P", "Pengelolaan aktivitas pengguna pada Sistem Informasi Progres Konstruksi PT PodoRukun lemah karena tindakan "
          "tidak dapat dikaitkan dengan orang, pembagian tugas antarbidang tidak ditegakkan sistem, riwayat perubahan "
          "dan penghapusan data hilang, serta data terhapus tidak dapat dikembalikan. Kondisi tersebut disebabkan oleh "
          "dua faktor sistem, dua faktor prosedur, dan satu faktor organisasi."),
    ("P", "Modul pengelolaan aktivitas pengguna dikembangkan dalam dua inkremen yang menghasilkan akun per staf, matriks "
          "hak akses, *log* aktivitas untuk 39 pasangan entitas dan operasi, penghapusan sementara, serta pemulihan "
          "data. Sesudah migrasi, 13.478 baris data dan total pembayaran pada 309 kepemilikan unit tetap sama, sedangkan "
          "kasus uji fungsi lama tetap lulus."),
    ("P", "Modul efektif mengatasi faktor penyebab yang berjenis sistem dan faktor prosedur yang dapat ditopang sistem "
          "pada skenario yang dijalankan di lingkungan uji. Seluruh 598 kasus uji dan 33 skenario uji penerimaan lulus sesudah perbaikan. "
          "Dibandingkan dengan sistem lama, keterlacakan tindakan meningkat dari 0% menjadi 100%, penolakan aksi di luar "
          "hak dari 4,7% menjadi 100%, cakupan *log* aktivitas dari 10,3% menjadi 100%, dan pemulihan penghapusan dari "
          "0% menjadi 100%. Hasil ini belum mengukur penurunan kesalahan operasional."),
    ("P", "Perusahaan disarankan mewajibkan satu akun untuk satu staf, menonaktifkan akun admin bersama, dan memeriksa "
          "*log* aktivitas secara berkala sebelum masa simpan berakhir. Penelitian selanjutnya dapat melibatkan staf "
          "dari ketiga anak perusahaan, memisahkan hak atas foto sesudah perbaikan, menambah kasus uji batas masa "
          "simpan, serta mengukur jumlah koreksi dan waktu penelusuran kesalahan sesudah modul diterapkan pada sistem "
          "produksi."),

    ("H1", "DAFTAR PUSTAKA"),
    ("R", "Ayala-Rivera, V., Portillo-Dominguez, A. O. & Pasquale, L. 2024. GDPR compliance via software "
          "evolution: weaving security controls in software design. *Journal of Systems and Software*, 216, "
          "112144."),
    ("R", "Braun, V. & Clarke, V. 2006. Using thematic analysis in psychology. *Qualitative Research in "
          "Psychology*, 3(2), 77-101."),
    ("R", "Dumas, M., La Rosa, M., Mendling, J. & Reijers, H. A. 2018. *Fundamentals of Business Process "
          "Management*. 2nd ed. Springer, Berlin."),
    ("R", "Groll, S., Fuchs, L. & Pernul, G. 2025. Separation of duty in information security. *ACM Computing "
          "Surveys*, 57(7), 1-35."),
    ("R", "Herdiansah, A., Pratama, R. A., Liesnaningsih & Mabrur, N. S. 2025. Sistem informasi proyek "
          "monitoring pembangunan unit rumah pada perumahan Griya Harmoni Cibugel. *JIKA (Jurnal "
          "Informatika)*, 9(4), 455-461."),
    ("R", "ISTQB. 2019. *Certified Tester Foundation Level Syllabus – Acceptance Testing*. Version 2019. "
          "International Software Testing Qualifications Board."),
    ("R", "Majid, M. H., Santoso, A. B. & Siswanto, E. 2026. Sistem informasi monitoring pembangunan pada PT. "
          "Rahayu Lestari Sejahtera. *Jutisi: Jurnal Ilmiah Teknik Informatika dan Sistem Informasi*, 15(3), "
          "1142-1154."),
    ("R", "Marco-Pérez, I., Pérez, B., Rubio García, A. L. & Zapata, M. A. 2026. The many faces of data "
          "deletion: on the significance and implications of deleting data. *ACM Computing Surveys*, 58(7), "
          "1-31."),
    ("R", "Moh, P., Yang, A., Malkin, N. & Mazurek, M. L. 2024. Understanding how people share passwords. "
          "*Twentieth Symposium on Usable Privacy and Security (SOUPS 2024)*. USENIX Association, "
          "Philadelphia. 219-237."),
    ("R", "NIST. 2020. *Security and Privacy Controls for Information Systems and Organizations*. NIST Special "
          "Publication 800-53 Rev. 5. National Institute of Standards and Technology, Gaithersburg."),
    ("R", "OWASP Foundation. 2021. *Application Security Verification Standard 4.0.3*. OWASP Foundation."),
    ("R", "Peffers, K., Tuunanen, T., Rothenberger, M. A. & Chatterjee, S. 2007. A design science research "
          "methodology for information systems research. *Journal of Management Information Systems*, 24(3), "
          "45-77."),
    ("R", "Pressman, R. S. 2010. *Software Engineering: A Practitioner's Approach*. 7th ed. McGraw-Hill, New "
          "York."),
    ("R", "Renaud, K., Warkentin, M., Pogrebna, G. & van der Schyff, K. 2024. VISTA: an inclusive insider "
          "threat taxonomy, with mitigation strategies. *Information & Management*, 61, 103877."),
    ("R", "Song, Y., Faklaris, C., Cai, Z., Hong, J. I. & Dabbish, L. 2019. Normal and easy: account sharing "
          "practices in the workplace. *Proceedings of the ACM on Human-Computer Interaction*, 3(CSCW), "
          "1-25."),
    ("R", "Suharso, W. & Rahman, K. F. 2026. Pengembangan dashboard business intelligence sebagai alat "
          "monitoring penjualan dan konstruksi unit perumahan menggunakan metode incremental. *Jurnal "
          "Teknologi Informasi: Jurnal Keilmuan dan Aplikasi Bidang Teknik Informatika*, 20(2), 55-68."),
    ("R", "Undang-Undang Republik Indonesia Nomor 27 Tahun 2022 tentang Pelindungan Data Pribadi. Kementerian "
          "Sekretariat Negara Republik Indonesia, Jakarta."),
    ("R", "Venable, J., Pries-Heje, J. & Baskerville, R. 2016. FEDS: a framework for evaluation in design science "
          "research. *European Journal of Information Systems*, 25(1), 77-89."),
    ("R", "Wanita, F., Andryanto, A., Ramlah & Julianti. 2023. Sistem informasi monitoring progres pembangunan "
          "perumahan Rachita Garden di Kabupaten Maros. *BIT (Fakultas Teknologi Informasi Universitas Budi "
          "Luhur)*, 20(1), 17-23."),
]

d = docx.Document(str(TEMPLAT))
body = d.element.body
ps = d.paragraphs
CONTOH = {"H1": ps[14], "H2": ps[27], "P": ps[15], "CT": ps[29], "CG": ps[35], "R": ps[51]}
CONTOH = {k: copy.deepcopy(v._p.pPr) for k, v in CONTOH.items()}
kol2 = copy.deepcopy(body.sectPr)


def tulis(p, teks, ukuran=11, tebal=False, miring=False):
    """Menambah teks bertanda ke paragraf."""
    for bagian in re.split(r"(\*\*.+?\*\*|\*.+?\*|==.+?==|\^.+?\^)", teks):
        if not bagian:
            continue
        b, i, sorot, naik = tebal, miring, False, False
        if bagian.startswith("**"):
            bagian, b = bagian[2:-2], True
        elif bagian.startswith("*"):
            bagian, i = bagian[1:-1], not miring
        elif bagian.startswith("=="):
            bagian, sorot = bagian[2:-2], True
        elif bagian.startswith("^"):
            bagian, naik = bagian[1:-1], True
        r = p.add_run(bagian)
        r.font.size = Pt(ukuran)
        r.font.name = "Times New Roman"
        r.bold, r.italic = b or None, i or None
        if sorot:
            r.font.highlight_color = WD_COLOR_INDEX.YELLOW
        if naik:
            r.font.superscript = True
    return p


def ganti(p, teks, **kw):
    for a in list(p._p):
        if a.tag != qn("w:pPr"):
            p._p.remove(a)
    return tulis(p, teks, **kw)


def baru(jenis=None):
    p = d.add_paragraph()
    if jenis:
        if p._p.pPr is not None:
            p._p.remove(p._p.pPr)
        p._p.insert(0, copy.deepcopy(CONTOH[jenis]))
    return p


def batas_bagian(kolom):
    """Menutup bagian berjalan dengan jumlah kolom tertentu (bersambung)."""
    p = d.add_paragraph()
    p.paragraph_format.line_spacing = Pt(1)
    p.paragraph_format.space_after = p.paragraph_format.space_before = Pt(0)
    s = copy.deepcopy(kol2)
    if kolom == 1:
        s.remove(s.find(qn("w:cols")))
    p._p.get_or_add_pPr().append(s)


def gambar(berkas, lebar, judul):
    p = d.add_paragraph()
    p.alignment = 1
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.keep_with_next = True
    # 400 dpi pada lebar cetak sudah cukup; citra asli lebih besar dari perlu.
    im = Image.open(GAMBAR / berkas).convert("RGB")
    im.thumbnail((int(lebar / 2.54 * 400), 10000), Image.LANCZOS)
    sementara = io.BytesIO()
    im.save(sementara, "PNG", optimize=True)
    sementara.seek(0)
    p.add_run().add_picture(sementara, width=Cm(lebar))
    doc_pr = p._p.xpath(".//wp:docPr")[0]
    doc_pr.set("descr", judul.replace("*", ""))
    c = tulis(baru("CG"), judul, 10)
    c.paragraph_format.space_before, c.paragraph_format.space_after = Pt(3), Pt(8)


def tabel(judul, lebar, baris, rata):
    c = tulis(baru("CT"), judul, 10)
    c.paragraph_format.keep_with_next = True
    t = d.add_table(rows=0, cols=len(lebar))
    t.autofit = False
    pr = t._tbl.tblPr
    pr.append(parse_xml(f'<w:tblBorders {nsdecls("w")}><w:top w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
                        f'<w:bottom w:val="single" w:sz="4" w:space="0" w:color="000000"/></w:tblBorders>'))
    pr.append(parse_xml(f'<w:tblCellMar {nsdecls("w")}><w:left w:w="57" w:type="dxa"/>'
                        f'<w:right w:w="57" w:type="dxa"/></w:tblCellMar>'))
    for kol, l in zip(t._tbl.tblGrid.findall(qn("w:gridCol")), lebar):
        kol.set(qn("w:w"), str(int(Cm(l).twips)))
    for n, isi in enumerate(baris):
        row = t.add_row()
        trpr = row._tr.get_or_add_trPr()
        trpr.append(OxmlElement("w:cantSplit"))
        if n == 0:
            trpr.append(OxmlElement("w:tblHeader"))
        sel = row.cells
        for s, l in zip(sel, lebar):
            s.width = Cm(l)
        if isi[0].startswith("#"):
            sel[0].merge(sel[-1])
            isi, sel = [isi[0][1:]], [row.cells[0]]
            tebal = True
        else:
            tebal = n == 0 or isi[0] == "Jumlah"
        for k, (s, teks) in enumerate(zip(sel, isi)):
            p = s.paragraphs[0]
            p.alignment = 1 if rata[k] == "c" else 0
            p.paragraph_format.space_before = p.paragraph_format.space_after = Pt(1.5)
            p.paragraph_format.keep_with_next = n < len(baris) - 1
            tulis(p, teks, 9, tebal=tebal)
        garis = ["bottom"] if n == 0 else []
        for s in row.cells:
            if garis:
                tcpr = s._tc.get_or_add_tcPr()
                if tcpr.find(qn("w:tcBorders")) is None:
                    xml = "".join(f'<w:{g} w:val="single" w:sz="4" w:space="0" w:color="000000"/>' for g in garis)
                    tcpr.append(parse_xml(f'<w:tcBorders {nsdecls("w")}>{xml}</w:tcBorders>'))
    sela = d.add_paragraph()
    sela.paragraph_format.line_spacing = Pt(8)
    sela.paragraph_format.space_before = sela.paragraph_format.space_after = Pt(0)


def persamaan():
    p = d.add_paragraph()
    pf = p.paragraph_format
    pf.left_indent, pf.space_before, pf.space_after = Cm(0.6), Pt(6), Pt(6)
    pf.tab_stops.add_tab_stop(Cm(7.5), 2)
    r = lambda t: f"<m:r><w:rPr><w:rFonts w:ascii='Cambria Math' w:hAnsi='Cambria Math'/></w:rPr><m:t xml:space='preserve'>{t}</m:t></m:r>"
    p._p.append(parse_xml(
        f'<m:oMath {nsdecls("w")} xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math">'
        f'{r("U = ")}<m:f><m:num>{r("n")}</m:num><m:den>{r("N")}</m:den></m:f>{r(" × 100%")}</m:oMath>'))
    tulis(p, "\t(1)", 11)


# Bagian awal satu kolom: isi contoh diganti, format templat dipertahankan.
ganti(ps[0], JUDUL, ukuran=14, tebal=True)
ganti(ps[1], PENULIS, tebal=True)
ganti(ps[3], PRODI)
ganti(ps[4], EMAIL)
ganti(ps[7], ABSTRAK)
ganti(ps[8], "**Kata kunci**: ")
tulis(ps[8], KUNCI, 10, miring=True)
ganti(ps[10], ABSTRACT, miring=True)
ganti(ps[11], "**Keywords**: ")
tulis(ps[11], KEYWORDS, 10, miring=True)

# Isi contoh templat dibuang; batas bagian satu kolom (paragraf 13) tetap.
mulai = list(body).index(ps[13]._p) + 1
for e in list(body)[mulai:]:
    if e.tag != qn("w:sectPr"):
        body.remove(e)

for u in ISI:
    j = u[0]
    if j == "H1":
        p = tulis(baru("H1"), u[1], 11, tebal=True)
        p.paragraph_format.keep_together = True
        p.paragraph_format.keep_with_next = True
        p.paragraph_format.space_before, p.paragraph_format.space_after = Pt(10), Pt(5)
    elif j == "H2":
        p = tulis(baru("H2"), u[1], 11, tebal=True)
        p.paragraph_format.keep_together = True
        p.paragraph_format.keep_with_next = True
        p.paragraph_format.space_before, p.paragraph_format.space_after = Pt(8), Pt(4)
    elif j == "P":
        tulis(baru("P"), u[1])
    elif j == "R":
        tulis(baru("R"), u[1])
    elif j == "GK":
        gambar(*u[1:])
    elif j == "GL":
        batas_bagian(2)
        for g in u[1]:
            gambar(*g)
        batas_bagian(1)
    elif j == "T":
        tabel(*u[1:])
    elif j == "EQ":
        persamaan()

# Gambar contoh templat yang tidak lagi dirujuk dilepas dari berkas.
dipakai = set(body.xpath(".//@r:embed")) | set(body.xpath(".//@r:id"))
for rid, rel in list(d.part.rels.items()):
    if rel.reltype.endswith("/image") and rid not in dipakai:
        del d.part.rels[rid]

cp = d.core_properties
cp.title = re.sub(r"\*", "", JUDUL)
cp.author = "Muhammad Faidz Agustiawan"
cp.last_modified_by = "Muhammad Faidz Agustiawan"
cp.keywords, cp.comments = KUNCI, ""
KELUAR.parent.mkdir(parents=True, exist_ok=True)
d.save(str(KELUAR))
print("abstrak", len(re.sub(r"\*", "", ABSTRAK).split()), "kata; abstract", len(ABSTRACT.split()), "kata")
print(KELUAR)
