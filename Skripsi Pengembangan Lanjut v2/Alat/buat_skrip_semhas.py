"""Membuat skrip presentasi seminar hasil (Word) dari PPT baru.

Jalankan dari folder "Skripsi Pengembangan Lanjut v2":
    python Alat/buat_skrip_semhas.py
Judul dan waktu sasaran slide dibaca dari PPT, sehingga nomor slide selalu sama dengan tayangan.
Penanda teks: *miring*, **tebal**.
"""
import re
from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
from pptx import Presentation

PPT = "Seminar Hasil/Seminar Hasil - Muhammad Faidz Agustiawan (Baru).pptx"
OUT = "Seminar Hasil/Skrip Presentasi - Muhammad Faidz Agustiawan.docx"
KATA_PER_MENIT = 130  # laju bicara yang tenang untuk ragam baku

NAVY, JINGGA, ABU = RGBColor(0x12, 0x20, 0x5A), RGBColor(0xC9, 0x4A, 0x10), RGBColor(0x5D, 0x66, 0x79)

# ---------------------------------------------------------------- isi skrip
# u = kalimat yang diucapkan (satu butir = satu paragraf), l = isyarat di layar, j = peralihan, t = antisipasi pertanyaan
S = {}
S[1] = dict(
    u=["Assalamualaikum warahmatullahi wabarakatuh. Selamat pagi, Bapak dan Ibu. Saya Muhammad Faidz Agustiawan dari Program Studi Sistem Informasi.",
       "Pada seminar hasil ini, saya menyampaikan hasil skripsi dengan judul yang tampil di layar, di bawah bimbingan Bapak Dr. Mahrus Ali dan Ibu Faizatul Amalia."],
    l="Tatap penguji. Sesuaikan salam dengan waktu pelaksanaan.",
    j="Saya mulai dari latar belakang masalahnya.")
S[2] = dict(
    u=["Penelitian ini berangkat dari PodoRukun Track, sistem informasi progres konstruksi yang dipakai tiga anak perusahaan PT PodoRukun. Tim teknis mencatat progres dan foto, sedangkan CS mencatat pembayaran dan penjualan unit. Progres yang tersimpan langsung tampil kepada pembeli.",
       "Penelaahan basis data per 12 Oktober 2026 dan wawancara dengan pengawas menunjukkan dua masalah. Masalah pertama, satu akun admin dipakai bersama oleh empat orang di setiap perusahaan, sehingga 99 persen catatan log aktivitas hanya menunjuk akun admin, bukan orangnya.",
       "Masalah kedua, perubahan dan penghapusan data tidak dapat ditelusuri maupun dipulihkan. Sebanyak 236 dari 410 progres pernah diubah tanpa catatan, dan 74 pembayaran dihapus secara permanen."],
    l="Tunjuk deretan empat ikon di atas, lalu kartu M1 dan kartu M2. Tekankan angka 99% dan 58%.",
    j="Dari dua masalah ini, saya merumuskan tiga pertanyaan penelitian.",
    t=[("Apakah angka itu jumlah kesalahan?",
        "Bukan. Angka tersebut menunjukkan kejadian yang tidak dapat ditelusuri. Jumlah empat orang per akun berasal dari keterangan pengawas, bukan dari data sistem.")])
S[3] = dict(
    u=["Penelitian ini memiliki tiga rumusan masalah. Pertama, bagaimana kondisi dan faktor penyebab lemahnya pengelolaan aktivitas pengguna. Kedua, bagaimana modul dikembangkan berdasarkan faktor penyebab itu agar kompatibel dengan data dan fungsi yang sudah ada. Ketiga, seberapa efektif modul tersebut berdasarkan hasil pengujian dan perbandingan sebelum dan sesudah pengembangan.",
       "Setiap rumusan dijawab oleh satu tujuan, dan jawabannya berada pada Bab 4, Bab 5, dan Bab 6."],
    l="Tunjuk nomor 1, 2, dan 3. Pada setiap baris, tunjuk tulisan jingga \"Dijawab pada Bab ...\".",
    j="Sebelum masuk ke metode, saya jelaskan batas penelitiannya.")
S[4] = dict(
    u=["Agar hasilnya terukur, lingkup penelitian dibatasi. Pengembangan mencakup panel admin dan layanan backend, sedangkan aplikasi bergerak untuk pembeli tidak diubah. Seluruh pengembangan dan pengujian berjalan di lingkungan uji dengan salinan basis data yang sudah dianonimkan.",
       "Karena itu, efektivitas diukur pada skenario yang diuji. Penelitian ini belum mengukur penurunan kesalahan operasional perusahaan, dan tidak memuat pengujian kinerja maupun uji penetrasi."],
    l="Tunjuk kolom kiri (termasuk lingkup), lalu kolom kanan (di luar lingkup). Berhenti sejenak pada \"Efektivitas pada skenario yang diuji\".",
    j="Berikutnya, posisi penelitian ini terhadap penelitian terdahulu.")
S[5] = dict(
    u=["Pada objek yang sama, yaitu sistem pembangunan perumahan, terdapat empat penelitian terdahulu, dan keempatnya membangun sistem baru. Yang paling dekat adalah Majid, Santoso, dan Siswanto tahun 2026. Penelitian itu sudah menerapkan kendali akses berbasis peran dan riwayat laporan, tetapi tidak menjelaskan pencatatan nilai lama dan nilai baru maupun pemulihan data terhapus.",
       "Penelitian ini mengisi celah tersebut dengan tiga pengendalian pada sistem yang sudah berjalan, yaitu akun per staf dengan hak menurut peran, log aktivitas dengan nilai lama dan nilai baru, serta pemulihan data terhapus. Ketiganya diterapkan bersama, lalu diukur."],
    l="Tunjuk baris terakhir tabel (Majid, Santoso, dan Siswanto), lalu tiga kotak putih di dasar slide.",
    j="Selanjutnya, teori yang saya pakai dan keluarannya.",
    t=[("Bagaimana dengan penelitian yang sudah memadukan beberapa kendali?",
        "Ayala-Rivera, Portillo-Dominguez, dan Pasquale (2024) sudah menyisipkan kendali pencatatan, kendali akses berbasis peran, dan kebijakan masa simpan ke rancangan sistem yang sudah ada. Studi kasusnya adalah aplikasi akademik, bukan sistem perusahaan pengembang perumahan. Penelitian pendukung setiap keputusan rancangan ada pada slide 38.")])
S[6] = dict(
    u=["Setiap landasan teori saya kaitkan dengan keluarannya. Model incremental mengatur urutan pengembangan. Kendali akses berbasis peran dan log aktivitas menjadi dasar matriks hak akses dan isi catatan. Wawancara dan analisis tematik menghasilkan kondisi dan faktor penyebab, sedangkan BPMN dan UML menghasilkan rancangan proses dan kebutuhan.",
       "Kebutuhan nonfungsional menetapkan sifat yang harus dijaga, yaitu keamanan, keandalan, dan kompatibilitas. Terakhir, teknik pengujian menghasilkan bukti kelulusan fungsi dan penerimaan pengguna."],
    l="Telusuri satu baris dari kiri ke kanan sebagai contoh, lalu sebutkan sisanya secara ringkas.",
    j="Dari teori, kita beralih ke metodologi.",
    t=[("Apakah penelitian ini memenuhi standar NIST atau OWASP?",
        "NIST dan OWASP ASVS dipakai sebagai sumber tujuan kontrol tertentu, misalnya hak minimum (AC-6), pemisahan tugas (AC-5), dan isi catatan log (AU-3), bukan sebagai standar yang dinilai pemenuhannya secara utuh. Ukuran perbandingan dan batas 100 persen adalah operasionalisasi peneliti, bukan angka baku NIST (Tabel 3.6).")])
S[7] = dict(
    u=["Penelitian ini bertipe implementatif dengan pendekatan pengembangan lanjut, mengikuti model incremental, dan terdiri atas sebelas tahap. Tiga tahap pertama, yaitu identifikasi masalah, studi literatur, serta pengumpulan data dan analisis awal, dikerjakan satu kali dan menjawab rumusan masalah pertama. Lima tahap berikutnya, yaitu analisis kebutuhan, perancangan, implementasi, pengujian, dan evaluasi inkremen, diulang pada setiap inkremen.",
       "Siklus ini memiliki dua keputusan. Bila inkremen belum diterima pengawas, panah jingga kembali ke awal siklus dan perbaikan dimulai dari tahap yang terdampak. Bila inkremen belum yang terakhir, panah biru kembali ke analisis kebutuhan untuk inkremen berikutnya. Setelah inkremen terakhir diterima, penelitian berlanjut ke uji penerimaan, analisis perbandingan, dan penarikan kesimpulan."],
    l="Telusuri diagram dari atas: tiga kotak, kotak putus-putus, dua belah ketupat, lalu baris terakhir. Tunjuk panah jingga, lalu panah biru.",
    j="Berikutnya, bagaimana data dikumpulkan.",
    t=[("Apa yang terjadi pada jalur perbaikan?",
        "Pada pelaksanaannya, kedua inkremen diterima pengawas tanpa perubahan kebutuhan, sehingga jalur perbaikan sesudah evaluasi tidak terpakai."),
       ("Mengapa model incremental?",
        "Model dipilih setelah dibandingkan dengan waterfall, prototyping, RAD, spiral, serta Scrum atau XP (slide 24). Alasan utamanya, pengembangan dikerjakan satu orang dengan tenggat tetap, dan log aktivitas membutuhkan akun perorangan lebih dahulu.")])
S[8] = dict(
    u=["Data dikumpulkan dari dua jalur. Jalur pertama adalah bukti sistem, yaitu salinan basis data per 12 Oktober 2026 beserta kode sumber. Jalur kedua adalah wawancara dengan pengawas yang mewakili ketiga perusahaan.",
       "Keterangan pengawas saya cocokkan dengan bukti sistem. Tema yang didukung bukti sistem diberi status fakta, sedangkan tema yang hanya berasal dari keterangan diberi status indikasi. Cara ini mengikuti anjuran untuk memadukan metode penemuan proses, dan ketergantungan pada satu narasumber tetap diakui sebagai keterbatasan."],
    l="Tunjuk tiga kartu, lalu telusuri garis waktu dari 12 Oktober sampai 19 Desember.",
    j="Sekarang hasil untuk rumusan masalah pertama.",
    t=[("Kapan kebutuhan inkremen kedua ditetapkan?",
        "Pada 15 Desember 2026, sesudah inkremen pertama dievaluasi. Evaluasi inkremen kedua, uji penerimaan, dan analisis perbandingan dilaksanakan pada 19 Desember 2026.")])
S[9] = dict(
    u=["Slide ini menjawab rumusan masalah pertama. Analisis tematik menemukan empat kondisi dan lima faktor penyebab yang membentuk dua masalah.",
       "Pada masalah pertama, tindakan tidak dapat dikaitkan dengan orang dan pembagian tugas tidak ditegakkan. Penyebabnya adalah F1, yaitu atasan tidak mewajibkan akun per orang, dan F2, yaitu hanya ada satu peran operasional. Pada masalah kedua, riwayat dan data yang terhapus hilang. Penyebabnya adalah F3, yaitu log aktivitas belum lengkap dan penghapusan bersifat permanen, serta F4, yaitu progres diperbarui pada catatan yang sama.",
       "Faktor F5 menjelaskan mengapa kelemahan ini bertahan. Faktor F2, F3, dan F4 terbukti dari basis data dan kode, sehingga menjadi dasar rancangan modul. Faktor F1 dan F5 hanya berupa indikasi dan dijawab dengan rekomendasi kebijakan."],
    l="Telusuri dari F1 dan F2 ke T1 dan T2, lalu kotak M1 di kanan. Ulangi untuk F3 dan F4 sampai M2. Tunjuk bingkai putus-putus pada F1 dan F5 sebagai indikasi.",
    j="Dari faktor penyebab, kita lihat perubahan prosesnya.",
    t=[("Mengapa hanya satu narasumber?",
        "Pengawas mewakili ketiga anak perusahaan. Keterangannya saya cocokkan dengan basis data dan kode, dan yang tidak dapat dicocokkan diberi tanda indikasi. Rancangan modul hanya bertumpu pada faktor berstatus fakta, yaitu F2, F3, dan F4. Ketergantungan pada satu narasumber diakui sebagai keterbatasan pada naskah.")])
S[10] = dict(
    u=["Slide ini membandingkan proses sebelum dan sesudah pengembangan. Pada proses lama, siapa pun yang memakai akun bersama dapat mengubah atau menghapus data, dan nilai lamanya hilang. Pada proses usulan, staf masuk dengan akun perorangan. Sistem memeriksa hak peran, mencatat perubahan beserta nilai lama dan nilai baru, dan menahan data yang dihapus selama masa simpan.",
       "Perusahaan tidak menghendaki pemeriksaan oleh orang kedua. Karena itu, kendali tambahan dijalankan oleh sistem, dan urutan kerja staf tidak berubah. Progres tetap langsung terbit kepada pembeli."],
    l="Baca baris as-is dari kiri ke kanan, lalu baris to-be. Akhiri pada kotak hijau \"Yang tidak berubah\".",
    j="Beralih ke rumusan masalah kedua, yaitu pengembangan modul.",
    t=[("Mengapa staf boleh mengubah atau menghapus data staf lain?",
        "Menurut keputusan perusahaan, staf tetap leluasa mengubah dan menghapus data dalam bidangnya, termasuk data staf lain (A7.12). Karena itu, modul menekankan pencatatan dan pemulihan, bukan pembatasan ketat di dalam bidang yang sama. Perbandingan setiap proses ada pada slide 39 dan diagram BPMN pada slide 25 sampai 30.")])
S[11] = dict(
    u=["Slide ini dan empat slide berikutnya menjawab rumusan masalah kedua. Sepuluh kebutuhan fungsional dibagi menjadi dua inkremen. Inkremen pertama menangani masalah pertama melalui akun per staf dan matriks hak akses. Inkremen kedua menangani masalah kedua melalui log aktivitas, penghapusan sementara, pemulihan, dan pemusnahan data.",
       "Inkremen pertama dikerjakan lebih dahulu karena catatan log harus menunjuk orang, bukan akun bersama. Selain itu, terdapat enam kebutuhan nonfungsional yang buktinya tersedia pada slide cadangan."],
    l="Tunjuk panah jingga di antara kedua kartu dan kalimat di bawah kartu kiri.",
    j="Mari mulai dari inkremen pertama.")
S[12] = dict(
    u=["Hasil utama inkremen pertama adalah akun per staf dan menu Hak Akses. Peran admin dipecah menjadi tim teknis dan CS. Pada penanda 1, tim teknis memegang hak penuh atas progres dan foto, sedangkan CS hanya melihat. Penanda 2 menunjukkan kebalikannya untuk kepemilikan unit dan pembayaran.",
       "Seluruhnya terdapat 13 fitur dengan 45 sakelar untuk setiap peran, dan setiap sakelar ditegakkan di sisi peladen, bukan hanya dengan menyembunyikan tombol. Hak membaca log aktivitas, memulihkan data, dan mengelola akun staf hanya dimiliki pengawas."],
    l="Tunjuk bingkai 1, lalu bingkai 2. Sebut \"13 fitur, 45 sakelar\" sambil menunjuk angka di bawah. Bila diminta demo, buka menu Hak Akses (slide 40) lalu coba aksi di luar hak sebagai tim teknis.",
    j="Selanjutnya, hasil inkremen kedua.")
S[13] = dict(
    u=["Hasil pertama inkremen kedua adalah log aktivitas. Tangkapan layar ini menunjukkan pencarian catatan pada satu unit. Penanda 1 adalah pelaku beserta perannya, sehingga tindakan menunjuk orang. Penanda 2 adalah aksi dan jenis data, dan penanda 3 adalah ringkasan. Bila baris dibuka, jendela rincian menampilkan kolom yang berubah beserta nilai lama dan nilai barunya.",
       "Pencatatan dijalankan oleh trigger di basis data dalam satu transaksi, sehingga bila pencatatan gagal, perubahan data ikut dibatalkan. Catatan tidak dapat diubah atau dihapus pengguna, termasuk pengawas, dan disimpan selama 30 hari."],
    l="Tunjuk bingkai 1, 2, dan 3 berurutan, lalu kartu terakhir \"Satu transaksi\".",
    j="Hasil kedua inkremen ini adalah pemulihan data.",
    t=[("Mengapa masa simpan log hanya 30 hari?",
        "Angka 30 hari ditetapkan pengawas (B2.8). Ini keterbatasan kedua, karena catatan yang lebih dari 30 hari dihapus otomatis sehingga pelaku dan nilai lama tidak dapat ditelusuri lagi. Saran saya, jadwal pemeriksaan log dibuat lebih pendek daripada masa simpan, dan masa simpan untuk data pembayaran dipertimbangkan kembali.")])
S[14] = dict(
    u=["Hasil kedua inkremen kedua adalah penghapusan sementara dan pemulihan. Data yang dihapus dipindahkan ke tabel arsip, sehingga kueri lama dan aplikasi pembeli tidak lagi melihatnya tanpa perlu diubah. Penanda 1 menunjukkan pelaku penghapusan, dan penanda 2 menunjukkan sisa masa simpan.",
       "Data yang terhapus dalam satu aksi membentuk satu kelompok, misalnya progres dipulihkan bersama fotonya. Masa simpan bawaannya 30 hari dan dapat diubah pengawas antara 1 dan 365 hari. Pengawas juga dapat memusnahkan data lebih awal."],
    l="Tunjuk bingkai 1 dan 2, lalu telusuri empat kotak alur dari kiri ke kanan.",
    j="Pertanyaan berikutnya, apakah data dan fungsi lama tetap aman.",
    t=[("Bagaimana dengan data pribadi pembeli saat dimusnahkan?",
        "Pada pemusnahan data pembayaran atau kepemilikan unit, nilai lama dan nilai baru pada log dikosongkan, sedangkan pelaku, waktu, dan aksinya tetap tersimpan (KF-10). Keterbatasannya, tabel log sistem lama belum ikut dikosongkan, sehingga saya usulkan hal itu pada saran.")])
S[15] = dict(
    u=["Bagian ini membuktikan kompatibilitas. Basis data dibandingkan sebelum dan sesudah migrasi kedua inkremen. Jumlah dan isi 13.478 baris pada 18 tabel tetap sama, tidak ada baris yang kehilangan induk pada 28 relasi, dan total pembayaran pada 309 kepemilikan unit tidak berubah. Migrasi hanya menambah empat tabel baru beserta fungsi dan trigger.",
       "Kedua inkremen juga dievaluasi pengawas. Seluruh 16 skenario demo inkremen pertama dan 14 skenario demo inkremen kedua dinilai sesuai, dan keduanya diterima tanpa perubahan."],
    l="Sebut tiga angka besar berurutan, lalu tunjuk tabel evaluasi pengawas.",
    j="Sekarang rumusan masalah ketiga, yaitu efektivitas modul.",
    t=[("Apakah sistem sudah dipakai di perusahaan?",
        "Belum. Penerapan pada sistem produksi di luar lingkup. Pembuatan 12 akun perorangan dan penonaktifan lima akun admin bersama menunggu penerapan. Di lingkungan uji, peran tim teknis dan CS diwakili akun uji karena nama dan surel staf belum diperoleh, dan langkah penonaktifan akun lama didemonstrasikan kepada pengawas pada evaluasi inkremen.")])
S[16] = dict(
    u=["Slide ini dan empat slide berikutnya menjawab rumusan masalah ketiga. Seluruh kasus uji dijalankan otomatis dengan Vitest, sehingga status lulus tidak bergantung pada penilaian saya. Pengujian akhir menghasilkan 598 kasus uji yang seluruhnya lulus. Sebanyak 509 kasus berasal dari inkremen pertama dan dijalankan ulang sebagai regresi sesudah inkremen kedua.",
       "Pengujian juga menemukan lima cacat, yaitu dua pada inkremen pertama dan tiga pada inkremen kedua. Semuanya diperbaiki sebelum pengujian akhir. Rinciannya tersedia pada slide cadangan."],
    l="Tunjuk angka 598, batang 509 dan 89, lalu kotak \"Cacat ditemukan\".",
    j="Setelah pengujian otomatis, kita lihat pengujian oleh pengguna.",
    t=[("Teknik pengujian apa yang dipakai?",
        "White box memakai teknik jalur dasar pada sepuluh fungsi (slide 35). Black box memakai equivalence partitioning dan boundary value analysis."),
       ("Apa saja cacat yang ditemukan?",
        "Slide 36 memuat kelimanya. Dua cacat sistem lama yang ditemukan sengaja tidak diperbaiki agar perilaku fungsi lama tidak berubah.")])
S[17] = dict(
    u=["Uji penerimaan dilaksanakan secara luring di kantor perusahaan pada 19 Desember 2026. Pesertanya satu staf tim teknis dan satu staf CS dari Perusahaan A, serta pengawas. Setiap peserta menjalankan sendiri skenario perannya. Seluruh 33 skenario lulus, yaitu 8 dari 8, 9 dari 9, dan 16 dari 16 untuk ketiga peran.",
       "Angka ini adalah status akhir, setelah temuan pada pelaksanaan pertama diperbaiki dan skenario terkait diuji ulang pada hari yang sama. Pengawas juga menilai bahwa kondisi dan faktor penyebab sudah teratasi. Penilaian itu hanya melengkapi bukti, karena pengawas sekaligus menjadi narasumber dan penilai setiap inkremen."],
    l="Tunjuk tiga kartu peran, lalu kalimat status akhir di bawahnya, lalu dua kotak. Jangan menguraikan pelaksanaan pertama kecuali ditanya.",
    j="Berikutnya, perbandingan sistem lama dan sistem baru.",
    t=[("Berapa skenario yang lulus pada pelaksanaan pertama?",
        "Jawab apa adanya. Pada pelaksanaan pertama, 24 dari 33 skenario lulus (tim teknis 6 dari 8, CS 8 dari 9, pengawas 10 dari 16). Sembilan skenario sisanya terdiri atas 6 yang terlaksana sebagian, 2 yang belum teruji, dan 1 yang tidak sesuai. Semuanya diperbaiki dan diuji ulang pada hari yang sama, lalu lulus. Lembar uji semula menandai seluruh skenario lulus, tetapi status dicocokkan dengan log aktivitas dan rekaman layar. Subbab 3.6 menyatakan bahwa hasil uji ulang dilaporkan terpisah dan tidak menggantikan hasil pelaksanaan pertama, sedangkan angka pelaksanaan pertama hanya ada pada Draf Bab 6 (Tabel 6.32 pada draf) dan Pengujian/Hasil Uji Penerimaan.md, bukan pada naskah Word."),
       ("Mengapa hanya Perusahaan A dan satu orang per peran?",
        "Itu keterbatasan uji penerimaan. Hasilnya tidak menggambarkan penerimaan seluruh staf ketiga perusahaan, dan peneliti mendampingi peserta. Status setiap skenario dicocokkan dengan log aktivitas dan rekaman layar. Saran saya, uji diperluas kepada staf Perusahaan B dan C.")])
S[18] = dict(
    u=["Analisis perbandingan menjalankan skenario dengan tujuan yang sama pada sistem lama dan sistem baru, dengan salinan data dan skrip yang sama. Keterlacakan tindakan ke orang meningkat dari 0 menjadi 100 persen. Penolakan aksi di luar hak meningkat dari 4,7 menjadi 100 persen. Cakupan log aktivitas meningkat dari 10,3 menjadi 100 persen. Pemulihan penghapusan meningkat dari 0 menjadi 100 persen.",
       "Nilai rendah pada sistem lama sudah dapat diperkirakan dari strukturnya. Karena itu, perbandingan ini membuktikan bahwa kendali yang dirancang benar-benar bekerja, bukan bahwa jumlah kesalahan di perusahaan menurun. Sebagai pengimbang, 55 kombinasi aksi yang diizinkan juga diuji dan seluruhnya diterima, sehingga sistem baru tidak menolak secara berlebihan."],
    l="Pada satu ukuran, tunjuk batang abu (lama) lalu batang biru tua (baru) sambil menyebut pembilang per penyebut. Akhiri pada kotak \"Batas pemaknaan\".",
    j="Angka-angka ini dapat dilihat dalam empat skenario kesalahan.",
    t=[("Mengapa penolakan 100 persen, padahal ada angka 43 dari 45?",
        "Nilai 100 persen dihitung terhadap matriks pada Tabel 4.7. Bila pengaturan awal Tabel 5.1 dipakai sebagai acuan, aksi terlarang menjadi 45 dan sistem baru menolak 43, yaitu 95,6 persen, karena CS masih dapat menambah dan menghapus foto sesudah perbaikan melalui hak ubah keluhan. Sistem lama menolak 2 dari 45, yaitu 4,4 persen. Kesimpulan perbandingan tidak berubah (slide 37)."),
       ("Mengapa cakupan sistem lama hanya 10,3 persen, dan apakah penilaiannya adil?",
        "Penilaian sistem lama dibuat longgar, karena akun admin bersama tetap dihitung sebagai pelaku. Karena itu, 10,3 persen adalah batas atas. Sembilan dari 39 pasangan adalah operasi pulihkan yang tidak tersedia pada sistem lama. Tanpa kesembilan operasi itu, cakupannya 4 dari 30, yaitu 13,3 persen (slide 42)."),
       ("Apakah 100 persen tidak terlalu sempurna?",
        "Kriteria 100 persen adalah operasionalisasi peneliti, bukan angka baku NIST. Setiap ukuran diturunkan dari tujuan kontrol (slide 37). Jumlah aksi yang diamati juga kecil pada dua ukuran, yaitu sembilan aksi pada keterlacakan dan dua penghapusan pada pemulihan di sistem baru, sehingga 100 persen hanya berlaku bagi aksi yang diuji.")])
S[19] = dict(
    u=["Keempat skenario kesalahan menunjukkan dua cara kerja pengendalian. Pada skenario kedua, staf mencoba mengubah dan menghapus data di luar bidangnya. Sistem baru menolak keempat aksi sebelum data berubah, sedangkan sistem lama meloloskan semuanya.",
       "Pada tiga skenario lain, kesalahan terjadi di dalam bidang staf sendiri sehingga aksinya memang diizinkan, dan kesalahan tetap sampai kepada pembeli pada kedua sistem. Perbedaannya, sistem baru mencatat pelaku dan nilai lama sehingga data dapat dikembalikan. Contohnya, nominal pembayaran yang keliru menjadi 39,5 juta rupiah dapat dikembalikan menjadi 395 juta rupiah berdasarkan nilai lama pada log aktivitas."],
    l="Tunjuk baris 2 pada tabel, lalu baris 3. Akhiri pada dua kotak di dasar slide.",
    j="Dari semua bukti ini, kita tarik penilaian untuk setiap faktor penyebab.",
    t=[("Jadi kesalahan dalam bidang tetap sampai ke pembeli?",
        "Ya, dan itu sesuai pilihan perusahaan. Hak akses mencegah aksi di luar bidang, sedangkan log dan pemulihan menangani kesalahan di dalam bidang. Karena kesalahan masih dapat dilihat pembeli sebelum disadari, pemeriksaan log berkala diperlukan dalam masa simpan 30 hari.")])
S[20] = dict(
    u=["Efektivitas dinilai dengan menelusuri setiap faktor penyebab sampai ke bukti pengujiannya. Modul dinyatakan efektif bila kebutuhannya lulus pengujian, skenario penerimaannya diterima, dan ukuran perbandingannya memenuhi kriteria. Faktor F2, F3, dan F4 memenuhi ketiga syarat itu pada skenario yang diuji.",
       "Faktor F1 dan F5 tidak saya nyatakan teratasi oleh modul walaupun pengawas menilainya demikian, karena keduanya bergantung pada kebijakan dan sikap organisasi.",
       "Hasil ini memiliki empat keterbatasan. Pertama, pemisahan tugas baru berlaku pada tingkat bidang, dan pengawas masih merangkap pengelola akun serta pemeriksa log. Kedua, log hanya disimpan 30 hari. Ketiga, CS masih dapat mengubah foto sesudah perbaikan. Keempat, pemusnahan data pribadi belum mencakup log sistem lama."],
    l="Tunjuk tiga baris hijau (Teratasi), dua baris jingga (Rekomendasi kebijakan), lalu daftar keterbatasan di kanan. Sebut keempat keterbatasan dengan jelas.",
    j="Dengan demikian, kesimpulannya sebagai berikut.",
    t=[("Bukankah pengawas yang menangani akun juga memeriksa log, sehingga bertentangan dengan pemisahan tugas?",
        "Benar, itu keterbatasan pertama. Kontrol AC-5 menganjurkan kedua fungsi dipegang orang yang berbeda, tetapi di perusahaan pemegang akun super_admin dan orang yang memantau ketiga anak perusahaan adalah orang yang sama (A7.3). Risikonya dikurangi karena perubahan akun dan hak peran, serta pemusnahan data dan pengubahan masa simpan oleh pengawas, juga tercatat, dan pengawas tidak dapat mengubah atau menghapus catatan log. Modul juga menolak rangkap peran pengawas dengan peran operasional (KF-02). Saya menyarankan pemisahan bila tersedia lebih dari satu pengawas."),
       ("Bagaimana bila staf tetap meminjamkan akun?",
        "Modul menyediakan akun perorangan, tetapi tidak dapat memastikan staf tidak meminjamkan akunnya. Hal ini dijawab dengan rekomendasi kebijakan, yaitu mewajibkan akun perorangan dan melarang peminjaman akun. Pengawas menyampaikan bahwa kewajiban itu akan diterapkan bulan berikutnya, tetapi belum berjalan saat penelitian dilakukan."),
       ("Mengapa penilaian pengawas tidak dihitung sebagai bukti?",
        "Pengawas juga menjadi narasumber wawancara dan penilai setiap inkremen, dan pertanyaan penilaian menyebut kemampuan sistem yang sudah dibuat sehingga dapat mengarahkan jawaban. Penilaian itu hanya melengkapi bukti pengujian (slide 41).")])
S[21] = dict(
    u=["Kesimpulan penelitian ini sebagai berikut. Pertama, pengelolaan aktivitas pengguna lemah pada empat kondisi yang disebabkan lima faktor, yaitu dua faktor sistem, dua faktor prosedur, dan satu faktor organisasi.",
       "Kedua, modul dikembangkan dalam dua inkremen dan kompatibel dengan data serta fungsi lama. Data lama tetap utuh sesudah migrasi, dan kasus uji fungsi lama tetap lulus.",
       "Ketiga, modul efektif mengatasi faktor sistem dan faktor prosedur yang dapat ditopang sistem pada skenario yang diuji. Faktor yang bergantung pada keputusan atasan dan faktor organisasi memerlukan tindak lanjut perusahaan."],
    l="Tunjuk kartu 1, 2, dan 3 secara berurutan, dengan jeda singkat di antaranya.",
    j="Dari kesimpulan itu, saya mengajukan beberapa saran.")
S[22] = dict(
    u=["Bagi PT PodoRukun, saran terpenting adalah mewajibkan akun perorangan, melarang peminjaman akun, dan menonaktifkan akun admin bersama. Tanpa kebijakan ini, log aktivitas hanya menunjukkan akun, bukan orangnya. Jadwal pemeriksaan log juga perlu lebih pendek daripada masa simpan 30 hari.",
       "Untuk penyempurnaan sistem, akun pengawas terakhir perlu dilindungi, dan pembatasan foto sesudah perbaikan perlu dipisahkan dari hak ubah keluhan. Bagi penelitian selanjutnya, efektivitas operasional perlu dinilai sesudah penerapan, dan uji penerimaan perlu melibatkan lebih banyak staf dari ketiga perusahaan."],
    l="Tunjuk tiga kolom dari kiri ke kanan. Cukup sebut butir terpenting; sisanya ada pada slide.",
    j="Demikian paparan saya.")
S[23] = dict(
    u=["Demikian hasil penelitian yang dapat saya sampaikan. Terima kasih atas perhatian Bapak dan Ibu. Saya mengharapkan pertanyaan dan masukan untuk penyempurnaan skripsi ini. Wassalamualaikum warahmatullahi wabarakatuh."],
    l="Biarkan slide ini tetap tampil selama tanya jawab. Untuk membuka slide cadangan, ketik nomor slide lalu tekan Enter.")

# bank pertanyaan umum: (tema, pertanyaan, jawaban, slide pendukung)
BANK = [
    ("Metode", "Mengapa model incremental dan bukan waterfall?",
     "Waterfall adalah pembanding terdekat karena kebutuhan sebagian besar sudah jelas. Model itu tidak dipilih karena kebutuhan rinci fitur kedua baru ditetapkan setelah fitur pertama dievaluasi. Incremental sesuai dengan satu pengembang bertenggat tetap dan fitur yang saling bergantung, yaitu log aktivitas membutuhkan akun perorangan lebih dahulu.", "24"),
    ("Metode", "Mengapa dua inkremen, dan mengapa berurutan?",
     "Inkremen kedua bergantung pada hasil inkremen pertama, yaitu identitas perorangan. Kebutuhan rinci inkremen kedua ditetapkan pada 15 Desember 2026 sesudah inkremen pertama dievaluasi, sehingga pengawas dapat menilai akun dan hak akses lebih dahulu. Seluruh pekerjaan dilakukan satu pengembang.", "7, 11"),
    ("Metode", "Bagaimana menjamin objektivitas bila peneliti juga pengembang dan penguji?",
     "Pengujian dijalankan otomatis dengan Vitest, dan pelaksanaan uji penerimaan direkam. Status setiap skenario dicocokkan dengan log aktivitas dan rekaman layar, sehingga skenario yang langkahnya belum terlaksana penuh tidak dihitung lulus. Setiap peran dijalankan oleh penggunanya sendiri. Keterbatasannya, peneliti mendampingi peserta.", "17, 41"),
    ("Metode", "Mengapa pengujian white box hanya pada sepuluh fungsi?",
     "Pengujian white box dibatasi pada tiga hal, yaitu pemeriksaan hak akses, pencatatan log aktivitas, dan pemulihan data. Teknik jalur dasar dipakai pada sepuluh fungsi dengan 65 kasus uji. Sebagai contoh, fungsi authorizeFeature memiliki 8 simpul dan 10 sisi sehingga V(G) = 4, dengan 4 kasus uji.", "35"),
    ("Kebaruan", "Apa kebaruan penelitian ini?",
     "Penelitian terdahulu pada sistem perumahan membangun sistem baru. Penelitian terdekat sudah menerapkan kendali akses berbasis peran dan riwayat laporan, tetapi tidak menjelaskan nilai lama dan nilai baru maupun pemulihan data terhapus. Penelitian ini menerapkan tiga pengendalian bersama pada sistem yang sudah berjalan, lalu mengukurnya dengan pengujian dan perbandingan sebelum dan sesudah.", "5, 38"),
    ("Hasil", "Apakah penelitian ini membuktikan kesalahan operasional berkurang?",
     "Tidak. Hasil menunjukkan kemampuan sistem pada skenario yang diuji. Efektivitas operasional perlu dinilai sesudah penerapan, misalnya melalui jumlah koreksi data, waktu penelusuran kesalahan, dan jumlah pemulihan data selama beberapa bulan.", "18, 20"),
    ("Hasil", "Mengapa hasil perbandingan 100 persen, dan apa batasnya?",
     "Ukuran dan kriteria 100 persen adalah operasionalisasi peneliti yang diturunkan dari tujuan kontrol NIST dan OWASP ASVS, bukan angka baku. Nilai rendah sistem lama dapat diperkirakan dari strukturnya. Jumlah aksi yang diamati kecil pada dua ukuran, sehingga 100 persen hanya berlaku bagi aksi yang diuji. Sebagai pengimbang, 55 kombinasi aksi yang diizinkan juga diterima.", "18, 37"),
    ("Hasil", "Apa yang membedakan faktor yang teratasi dan yang tidak?",
     "F2, F3, dan F4 berstatus fakta dan dapat ditangani sistem, sehingga ditelusuri sampai bukti pengujian. F1, yaitu atasan tidak mewajibkan akun per orang, dan F5, yaitu perusahaan mengutamakan fleksibilitas kerja, berstatus indikasi dan bergantung pada keputusan atasan serta sikap organisasi, sehingga dijawab dengan rekomendasi kebijakan.", "9, 20"),
    ("Keputusan rancangan", "Mengapa tidak ada pemeriksaan orang kedua?",
     "Pengawas menyampaikan bahwa progres tidak diperiksa sebelum tampil kepada pembeli, dan perusahaan tidak menghendaki pemeriksaan tersebut (A2.2, A5.5). Karena itu, kendali tambahan dijalankan oleh sistem dan urutan kerja lapangan tidak berubah.", "10, 25-30"),
    ("Keputusan rancangan", "Mengapa pembatasan hak per bidang dan bukan per proyek?",
     "Satu staf dapat memegang banyak proyek, sehingga hak staf dibatasi menurut fitur, bukan menurut proyek. Pembatasan data per perusahaan yang sudah ada pada sistem lama tetap berlaku.", "4, 32"),
    ("Keputusan rancangan", "Bagaimana catatan log dijaga agar tidak berubah dan tidak ada perubahan tanpa catatan?",
     "Perubahan data dan catatan log disimpan dalam satu transaksi oleh trigger di basis data. Bila pemeriksaan hak atau pencatatan gagal, aksi dibatalkan (KNF-02, KU-64). Catatan tidak dapat diubah atau dihapus pengguna, termasuk pengawas (KF-06). Pengecualian hanya dijalankan sistem, yaitu penghapusan catatan yang melewati masa simpan dan pengosongan nilai pada KF-10.", "13, 33, 34"),
    ("Keputusan rancangan", "Bagaimana kaitannya dengan Undang-Undang Pelindungan Data Pribadi?",
     "Undang-Undang Nomor 27 Tahun 2022 dirujuk hanya untuk pencatatan (Pasal 31) serta penghapusan dan pemusnahan data pribadi pembeli (Pasal 43 dan 44), bukan untuk menilai kepatuhan perusahaan secara menyeluruh. Pada pemusnahan data pembayaran atau kepemilikan unit, nilai lama dan nilai baru pada log dikosongkan, sedangkan pelaku, waktu, dan aksi tetap tersimpan.", "14"),
    ("Kompatibilitas", "Bagaimana memastikan aplikasi pembeli dan fungsi lama tidak terganggu?",
     "Aplikasi pembeli tidak diubah. Data terhapus keluar dari tabel yang dibaca aplikasi pembeli, dan antarmuka yang dibacanya diuji (KU-15, KU-39, KU-40, dan KU-56). Fungsi lama diuji melalui regresi 509 kasus uji inkremen pertama. Basis data dibandingkan sebelum dan sesudah migrasi, dan hasilnya sama.", "15, 34"),
    ("Keterbatasan", "Apa keterbatasan utama penelitian ini?",
     "Pertama, pemisahan tugas baru berlaku pada tingkat bidang, dan pengawas merangkap pengelola akun serta pemeriksa log. Kedua, log hanya disimpan 30 hari. Ketiga, CS masih dapat mengubah foto sesudah perbaikan. Keempat, pemusnahan data pribadi belum mencakup log sistem lama. Selain itu, uji penerimaan hanya melibatkan satu orang per peran dari Perusahaan A.", "17, 20"),
    ("Keterbatasan", "Apa yang diperlukan sebelum modul dipakai di perusahaan?",
     "Penerapan pada sistem produksi di luar lingkup penelitian. Perusahaan perlu membuat 12 akun perorangan dan menonaktifkan lima akun admin bersama, mewajibkan akun perorangan, mencadangkan basis data, dan mengarahkan staf sebelum penerapan.", "15, 22"),
]

# ---------------------------------------------------------------- pembantu dokumen
doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Cm(21), Cm(29.7)
sec.left_margin = sec.right_margin = Cm(2.5)
sec.top_margin, sec.bottom_margin = Cm(2.2), Cm(2.2)

st = doc.styles["Normal"]
st.font.name, st.font.size = "Calibri", Pt(12)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
st.paragraph_format.space_after = Pt(6)
for nama, ukuran, warna in (("Heading 1", 18, NAVY), ("Heading 2", 14, NAVY)):
    h = doc.styles[nama]
    h.font.name, h.font.size, h.font.bold, h.font.color.rgb = "Calibri", Pt(ukuran), True, warna
    h.element.rPr.rFonts.set(qn("w:ascii"), "Calibri")
    h.element.rPr.rFonts.set(qn("w:hAnsi"), "Calibri")
    h.paragraph_format.space_before, h.paragraph_format.space_after = Pt(14), Pt(6)
    h.paragraph_format.keep_with_next = True


def isi_run(par, teks, ukuran=None, warna=None, miring=False, tebal=False):
    for t in re.split(r"(\*\*.+?\*\*|\*.+?\*)", teks):
        if not t:
            continue
        r = par.add_run()
        if t.startswith("**"):
            t, r.bold = t[2:-2], True
        elif t.startswith("*") and len(t) > 1:
            t, r.italic = t[1:-1], True
        r.text = t
        if tebal:
            r.bold = True
        if miring:
            r.italic = True
        if ukuran:
            r.font.size = Pt(ukuran)
        if warna is not None:
            r.font.color.rgb = warna


def para(teks="", ukuran=None, warna=None, miring=False, tebal=False, rata=None, sesudah=None, sebelum=None,
         kiri=None, baris=None, jaga=False):
    p = doc.add_paragraph()
    isi_run(p, teks, ukuran, warna, miring, tebal)
    f = p.paragraph_format
    if rata is not None:
        p.alignment = rata
    if sesudah is not None:
        f.space_after = Pt(sesudah)
    if sebelum is not None:
        f.space_before = Pt(sebelum)
    if kiri is not None:
        f.left_indent = Cm(kiri)
    if baris:
        f.line_spacing = baris
    if jaga:
        f.keep_with_next = True
    return p


def isi_sel(sel, hex_):
    tcPr = sel._tc.get_or_add_tcPr()
    sd = OxmlElement("w:shd")
    sd.set(qn("w:val"), "clear")
    sd.set(qn("w:color"), "auto")
    sd.set(qn("w:fill"), hex_)
    tcPr.append(sd)


def tulis_sel(sel, teks, ukuran=11, tebal=False, warna=None, rata=None):
    p = sel.paragraphs[0]
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.space_before = Pt(2)
    if rata is not None:
        p.alignment = rata
    isi_run(p, teks, ukuran, warna, tebal=tebal)


def tabel(kepala, baris, lebar, rata=None, ukuran=10.5):
    t = doc.add_table(rows=1, cols=len(kepala))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for j, k in enumerate(kepala):
        tulis_sel(t.rows[0].cells[j], k, ukuran, True, RGBColor(255, 255, 255), rata[j] if rata else None)
        isi_sel(t.rows[0].cells[j], "12205A")
    for b in baris:
        cs = t.add_row().cells
        for j, v in enumerate(b):
            tulis_sel(cs[j], str(v), ukuran, False, None, rata[j] if rata else None)
    for r in t.rows:
        for j, w in enumerate(lebar):
            r.cells[j].width = Cm(w)
    # baris judul tabel diulang pada halaman berikutnya
    trPr = t.rows[0]._tr.get_or_add_trPr()
    th = OxmlElement("w:tblHeader")
    th.set(qn("w:val"), "true")
    trPr.append(th)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t


def kepala_slide(nomor, judul, detik, kata):
    t = doc.add_table(rows=1, cols=2)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    a, b = t.rows[0].cells
    a.width, b.width = Cm(12.6), Cm(3.4)
    tulis_sel(a, f"Slide {nomor}. {judul}", 12.5, True, RGBColor(255, 255, 255))
    tulis_sel(b, f"{detik} detik · {kata} kata" if detik else f"{kata} kata", 10, False, RGBColor(255, 255, 255), WD_ALIGN_PARAGRAPH.RIGHT)
    for c in (a, b):
        isi_sel(c, "12205A")
        c.vertical_alignment = 1
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.keep_with_next = True
    # jaga baris judul tetap bersama isi
    for c in (a, b):
        for q in c.paragraphs:
            q.paragraph_format.keep_with_next = True


def tambah_nomor_halaman(par):
    for tipe, teks in (("begin", None), (None, "PAGE"), ("end", None)):
        r = par.add_run()
        r.font.size = Pt(9)
        if tipe:
            e = OxmlElement("w:fldChar")
            e.set(qn("w:fldCharType"), tipe)
        else:
            e = OxmlElement("w:instrText")
            e.set(qn("xml:space"), "preserve")
            e.text = teks
        r._r.append(e)


# ---------------------------------------------------------------- data dari PPT
prs = Presentation(PPT)
JUDUL, DETIK = {}, {}
for i, s in enumerate(prs.slides, 1):
    JUDUL[i] = s.shapes.title.text_frame.text.replace("Cadangan: ", "")
    m = re.match(r"\[Waktu sasaran (\d+) detik\]", s.notes_slide.notes_text_frame.text)
    DETIK[i] = int(m.group(1)) if m else 0
UTAMA = max(S)
assert UTAMA == 23 and all(i in S for i in range(1, 24)), "skrip harus mencakup slide 1-23"
kata = {i: sum(len(p.split()) for p in S[i]["u"]) for i in S}
total_kata, total_detik = sum(kata.values()), sum(DETIK[i] for i in range(1, 24))
menit_baca = total_kata / KATA_PER_MENIT

# ---------------------------------------------------------------- halaman awal
para("SKRIP PRESENTASI SEMINAR HASIL", 12, JINGGA, tebal=True, sesudah=2)
para("Pengembangan Lanjut Modul Pengelolaan Aktivitas Pengguna pada Sistem Informasi Progres Konstruksi PT PodoRukun Menggunakan Model *Incremental*",
     20, NAVY, tebal=True, sesudah=6, baris=1.1)
para("Muhammad Faidz Agustiawan  |  NIM 235150400111013", 12, ABU, sesudah=1)
para("Program Studi Sistem Informasi, Fakultas Ilmu Komputer, Universitas Brawijaya", 11, ABU, sesudah=10)

doc.add_heading("Cara memakai skrip", level=1)
for t in (
    f"Skrip ini mengikuti 23 slide utama pada berkas PPT \"Seminar Hasil - Muhammad Faidz Agustiawan (Baru)\". Nomor dan judul slide sama dengan tayangan. Slide 24 sampai 42 adalah slide cadangan untuk tanya jawab.",
    f"Teks yang diucapkan berjumlah {total_kata} kata. Pada laju {KATA_PER_MENIT} kata per menit, pembacaan memerlukan sekitar {menit_baca:.0f} menit {int(round((menit_baca % 1) * 60))} detik, sedangkan jumlah waktu sasaran pada PPT adalah {total_detik // 60} menit {total_detik % 60} detik. Bila waktu yang diberikan lebih singkat, persingkat paragraf terpanjang pada slide 2, 7, 9, 18, dan 20 dengan menyebut angka kuncinya saja. Latih sekali dengan pengatur waktu, karena laju bicara setiap orang berbeda.",
    "Jangan membaca isi slide kata demi kata. Layar memuat angka dan struktur, sedangkan skrip ini memuat penjelasannya. Isyarat \"Di layar\" menunjukkan bagian yang perlu ditunjuk, dan \"Peralihan\" adalah kalimat penghubung ke slide berikutnya.",
    "Blok \"Bila ditanya\" tidak dibacakan. Blok itu disiapkan agar jawaban singkat dan konsisten dengan naskah. Pertanyaan umum yang tidak terikat pada satu slide ada pada bagian akhir.",
    "Untuk membuka slide cadangan saat tayangan berjalan, ketik nomor slide lalu tekan Enter. Untuk kembali, ketik nomor slide semula lalu tekan Enter.",
):
    p = para(t, 11.5, sesudah=5, kiri=0.4)
    p.paragraph_format.first_line_indent = Cm(-0.4)
    p.runs[0].text = "• " + p.runs[0].text

doc.add_heading("Peta waktu", level=1)
bagian_slide = (("Pendahuluan", 1, 4), ("Landasan kepustakaan", 5, 6), ("Metodologi", 7, 8), ("Hasil RM 1", 9, 10),
                ("Hasil RM 2", 11, 15), ("Hasil RM 3", 16, 20), ("Penutup", 21, 23))
baris, kum = [], 0
for nama, a, b in bagian_slide:
    d = sum(DETIK[i] for i in range(a, b + 1))
    k = sum(kata[i] for i in range(a, b + 1))
    kum += d
    baris.append([nama, f"{a}" if a == b else f"{a}-{b}", f"{d}", f"{k}", f"{round(k / KATA_PER_MENIT * 60)}", f"{kum // 60}:{kum % 60:02d}"])
baris.append(["**Jumlah**", "1-23", f"**{total_detik}**", f"**{total_kata}**", f"**{round(menit_baca * 60)}**", f"**{total_detik // 60}:{total_detik % 60:02d}**"])
C, L, R = WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.RIGHT
tabel(["Bagian", "Slide", "Sasaran PPT (detik)", "Kata", "Perkiraan baca (detik)", "Kumulatif (menit:detik)"], baris,
      [4.2, 1.8, 2.5, 1.5, 3.0, 3.0], [L, C, R, R, R, R])

doc.add_heading("Angka kunci", level=1)
para("Hafalkan angka berikut. Seluruhnya bersumber dari naskah skripsi.", 11.5, sesudah=4)
tabel(["Hal", "Angka", "Sumber"], [
    ["Catatan log atas nama akun admin", "99% (988 dari 1.001)", "Tabel 4.3"],
    ["Pemakai satu akun per perusahaan", "4 orang (1 CS, 3 tim teknis)", "Tabel 4.3"],
    ["Progres pernah diubah tanpa catatan log", "58% (236 dari 410)", "Tabel 4.3"],
    ["Penghapusan pembayaran permanen", "74 kali", "Tabel 4.3"],
    ["Tahap penelitian", "11 (3 awal, 5 per inkremen, 3 akhir)", "Gambar 3.1"],
    ["Kebutuhan fungsional", "10 (KF-01 sampai KF-04 inkremen 1; KF-05 sampai KF-10 inkremen 2)", "Tabel 4.8, 4.13"],
    ["Kebutuhan nonfungsional", "6 (KNF-01 sampai KNF-06)", "Tabel 4.23"],
    ["Hak akses inkremen 1", "13 fitur, 45 sakelar per peran", "Tabel 5.1"],
    ["Cakupan log aktivitas", "39 pasangan, 11 entitas, 4 operasi", "Tabel 4.14"],
    ["Masa simpan", "30 hari (data terhapus dapat diubah 1 sampai 365 hari)", "Subbab 5.2.2"],
    ["Kompatibilitas data", "13.478 baris, 18 tabel, 28 relasi, 309 kepemilikan unit", "Tabel 5.4, 5.9"],
    ["Evaluasi pengawas", "16 dari 16 (15 Des 2026); 14 dari 14 (19 Des 2026)", "Tabel 5.10"],
    ["Kasus uji", "598 lulus = 509 inkremen 1 + 89 inkremen 2", "Tabel 6.1, 6.9"],
    ["Cacat ditemukan", "5 (2 inkremen 1, 3 inkremen 2)", "Subbab 6.1.4, 6.2.4"],
    ["Uji penerimaan", "33 skenario lulus = 8 tim teknis + 9 CS + 16 pengawas (19 Des 2026)", "Tabel 6.14"],
    ["Keterlacakan", "0/9 menjadi 9/9", "Tabel 6.16"],
    ["Penolakan aksi di luar hak", "2/43 (4,7%) menjadi 43/43; 55 aksi diizinkan diterima", "Tabel 6.16"],
    ["Cakupan log aktivitas", "4/39 (10,3%) menjadi 39/39", "Tabel 6.16"],
    ["Pemulihan penghapusan", "0/4 menjadi 2/2", "Tabel 6.16"],
    ["Skenario kesalahan 3", "Nominal Rp395.000.000 keliru menjadi Rp39.500.000; sistem baru mencatat nilai lama dan mengembalikannya", "Tabel 6.17"],
    ["Skenario kesalahan 4", "Pembayaran dihapus sehingga total Rp651.400.000 menjadi Rp256.400.000 pada sistem lama, dan sistem baru memulihkannya", "Tabel 6.17"],
], [5.6, 8.0, 2.8], [L, L, L])

# ---------------------------------------------------------------- isi per slide
for k, (nama, a, b) in enumerate(bagian_slide):
    p = doc.add_heading(nama, level=1)
    p.paragraph_format.page_break_before = (k == 0)  # bagian berikutnya mengalir agar tidak ada halaman hampir kosong
    for n in range(a, b + 1):
        d = S[n]
        kepala_slide(n, JUDUL[n], DETIK[n], kata[n])
        for k, u in enumerate(d["u"]):
            para(u, 13, sesudah=7, baris=1.3)
        para("**Di layar.** " + d["l"], 10.5, ABU, sesudah=3, sebelum=2)
        if d.get("j"):
            para("**Peralihan.** *" + d["j"] + "*", 11, ABU, sesudah=3)
        for q, a_ in d.get("t", []):
            para("**Bila ditanya:** " + q, 10.5, NAVY, sesudah=1, sebelum=3, kiri=0.4, jaga=True)
            para(a_, 10.5, sesudah=4, kiri=0.4).paragraph_format.keep_together = True
        para("", sesudah=4)

# ---------------------------------------------------------------- slide cadangan dan bank pertanyaan
h = doc.add_heading("Slide cadangan", level=1)
h.paragraph_format.page_break_before = True
para("Buka slide berikut hanya bila pertanyaan menyentuh topiknya. Nomor mengikuti tayangan.", 11.5, sesudah=4)
cad = {24: "Pemilihan model proses", 25: "Proses pelaporan progres lama", 26: "Proses pelaporan progres usulan", 27: "Proses pencatatan pembayaran lama",
       28: "Proses pencatatan pembayaran usulan", 29: "Proses koreksi dan penghapusan lama", 30: "Proses koreksi dan penghapusan usulan",
       31: "Siapa melakukan apa (aktor dan use case)", 32: "Siapa boleh apa (hak akses per peran)", 33: "Cara kerja teknis satu aksi, penolakan 403, dan pembatalan transaksi",
       34: "Bukti kebutuhan nonfungsional", 35: "Pengujian white box dan V(G)", 36: "Cacat yang ditemukan dan perbaikannya", 37: "Cara menghitung empat ukuran dan angka 43/45",
       38: "Dasar penelitian terdahulu untuk setiap keputusan rancangan", 39: "Rincian as-is dan to-be setiap proses", 40: "Tampilan menu Hak Akses utuh (demo)",
       41: "Penilaian pengawas atas T1 sampai F5", 42: "Rincian cakupan log sistem lama (10,3%)"}
assert len(prs.slides) == 42
tabel(["Slide", "Judul", "Buka bila ditanya tentang"], [[str(n), JUDUL[n], cad[n]] for n in range(24, 43)], [1.4, 7.0, 8.0], [C, L, L])

h = doc.add_heading("Bank pertanyaan umum", level=1)
h.paragraph_format.page_break_before = True
para("Pertanyaan yang tidak terikat pada satu slide. Jawaban ditulis ringkas agar dapat diucapkan dalam satu sampai dua menit. Kolom akhir menunjuk slide yang dapat dibuka.", 11.5, sesudah=6)
tema_lalu = None
for k, (tema, q, a_, sl) in enumerate(BANK, 1):
    if tema != tema_lalu:
        doc.add_heading(tema, level=2)
        tema_lalu = tema
    para(f"**{k}. {q}**", 12, NAVY, sesudah=2, jaga=True)
    para(a_, 11.5, sesudah=2, kiri=0.5)
    para(f"Slide pendukung: {sl}", 10, ABU, miring=True, sesudah=8, kiri=0.5)

# ---------------------------------------------------------------- pengaturan akhir
ft = sec.footer.paragraphs[0]
ft.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = ft.add_run("Skrip Presentasi Seminar Hasil  |  Muhammad Faidz Agustiawan  |  hlm. ")
r.font.size = Pt(9)
r.font.color.rgb = ABU
tambah_nomor_halaman(ft)
cp = doc.core_properties
cp.title, cp.author = "Skrip Presentasi Seminar Hasil", "Muhammad Faidz Agustiawan"
cp.last_modified_by = cp.comments = cp.keywords = cp.subject = ""
doc.save(OUT)
print(f"{total_kata} kata; perkiraan baca {menit_baca:.1f} menit; sasaran PPT {total_detik / 60:.1f} menit")
for n in range(1, 24):
    print(n, kata[n], "kata", round(kata[n] / KATA_PER_MENIT * 60), "dtk vs sasaran", DETIK[n])
