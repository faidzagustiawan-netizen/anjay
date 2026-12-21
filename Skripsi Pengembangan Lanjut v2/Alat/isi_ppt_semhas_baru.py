# Isi slide seminar hasil (versi baru). Dijalankan oleh buat_ppt_semhas_baru.py (memakai fungsi di sana).
# Angka dan rujukan mengikuti naskah "Skripsi v2 - Revisi Struktur dan Lampiran.docx".

# ================= PENDAHULUAN =================
bagian("Pendahuluan")
s = slide("judul", "Pengembangan Lanjut Modul Pengelolaan Aktivitas Pengguna pada Sistem Informasi Progres Konstruksi PT PodoRukun Menggunakan Model *Incremental*", """
Assalamualaikum warahmatullahi wabarakatuh. Selamat pagi, Bapak dan Ibu. Saya Muhammad Faidz Agustiawan dari Program Studi Sistem Informasi.

Pada seminar hasil ini saya menyampaikan hasil skripsi dengan judul yang tampil di layar, di bawah bimbingan Bapak Dr. Mahrus Ali dan Ibu Faizatul Amalia.

(Sesuaikan salam dengan waktu pelaksanaan.)
""", 20)
kotak(s, .7, 2.3, 2.75, .4, "SEMINAR HASIL SKRIPSI", isi=JINGGA, color=PUTIH, size=14, bold=True, align=C, r=.2, pad=.05)
teks(s, 3.7, 2.3, 8.6, .4, "Program Studi Sistem Informasi  |  Fakultas Ilmu Komputer  |  Universitas Brawijaya", size=15, color=ABU, anchor=AN.MIDDLE)
kotak(s, .7, 5.05, 11.93, 1.7, isi=NAVY)
for i, (j, a, b) in enumerate((("PENULIS", "Muhammad Faidz Agustiawan", "NIM 235150400111013"),
                               ("PEMBIMBING 1", "Dr. Mahrus Ali, S.Kom., M.Kom.", ""),
                               ("PEMBIMBING 2", "Faizatul Amalia, S.Pd., M.Pd.", ""))):
    teks(s, 1.05 + i * 3.85, 5.25, 3.75, 1.3, [(j, dict(size=12, bold=True, color=TINT)), (a, dict(size=17, bold=True, color=PUTIH)),
                                               (b, dict(size=15, color=PUTIH))], anchor=AN.MIDDLE, gap=3)
teks(s, .7, 6.92, 4, .3, "Malang, 2026", size=14, color=ABU)

s = slide("isi", "Akun bersama dan jejak perubahan data yang hilang", """
PodoRukun Track adalah sistem informasi progres konstruksi yang dipakai tiga anak perusahaan PT PodoRukun. Tim teknis mencatat progres dan foto, sedangkan CS mencatat pembayaran dan penjualan unit. Progres yang disimpan langsung tampil kepada pembeli.

Penelaahan basis data per 12 Oktober 2026 dan wawancara dengan pengawas menunjukkan dua masalah.

Masalah pertama, satu akun admin dipakai bersama oleh empat orang di setiap perusahaan. Akibatnya, 99 persen catatan log aktivitas hanya menunjuk akun admin, bukan orangnya.

Masalah kedua, perubahan dan penghapusan data tidak dapat ditelusuri maupun dipulihkan. Sebanyak 236 dari 410 progres pernah diubah tanpa catatan log aktivitas, dan 74 penghapusan pembayaran bersifat permanen.

ANTISIPASI PERTANYAAN (tidak perlu dibacakan)
Angka tersebut menunjukkan kejadian yang tidak dapat ditelusuri, bukan jumlah kesalahan. Jumlah empat orang per akun berasal dari keterangan pengawas.
""", 50, ["Tabel 4.3"])
for i, (ik, t) in enumerate((("home", "Tiga anak perusahaan memakai satu sistem"), ("tool", "Tim teknis mencatat progres dan foto"),
                             ("creditcard", "CS mencatat pembayaran dan unit"), ("eye", "Progres langsung tampil kepada pembeli"))):
    x = .6 + i * 3.07
    kotak(s, x, 1.45, 2.93, .8, isi=TINT)
    lingkar(s, x + .12, 1.57, .56, ik)
    teks(s, x + .8, 1.45, 2.05, .8, t, size=14, anchor=AN.MIDDLE)
for x, k, j, st, bl in (
    (.6, "M1", "Akun admin dipakai bersama", [("99%", "catatan *log* aktivitas atas nama akun admin (988 dari 1.001)"), ("4 orang", "memakai satu akun di setiap perusahaan, yaitu 1 CS dan 3 tim teknis")],
     "Pembagian tugas tidak ditegakkan sistem dan pelaku tindakan tidak diketahui."),
    (6.82, "M2", "Perubahan dan penghapusan tidak tertelusur", [("58%", "progres pernah diubah tanpa catatan *log* aktivitas (236 dari 410)"), ("74 kali", "pembayaran dihapus permanen tanpa catatan nominalnya")],
     "Nilai lama hilang dan data yang terhapus tidak dapat dikembalikan.")):
    kotak(s, x, 2.55, 5.91, 4.2, isi=PUTIH, garis=ABU)
    kode(s, x + .3, 2.82, k)
    teks(s, x + 1.08, 2.7, 4.65, .64, j, size=16, bold=True, color=NAVY, anchor=AN.MIDDLE)
    for i, (a, b) in enumerate(st):
        teks(s, x + .3, 3.5 + i * 1.12, 2.1, .9, a, size=38, bold=True, color=JINGGA, anchor=AN.MIDDLE)
        teks(s, x + 2.5, 3.5 + i * 1.12, 3.15, .9, b, size=16, anchor=AN.MIDDLE)
    kotak(s, x + .3, 5.85, 5.31, .7, bl, isi=TINT, color=NAVY, bold=True, size=15, pad=.18)

s = slide("isi", "Tiga rumusan masalah dijawab oleh tiga tujuan", """
Berdasarkan kedua masalah tersebut, penelitian ini memiliki tiga rumusan masalah.

Rumusan masalah pertama menanyakan kondisi dan faktor penyebab lemahnya pengelolaan aktivitas pengguna. Rumusan masalah kedua menanyakan pengembangan modul berdasarkan faktor penyebab tersebut agar kompatibel dengan sistem yang sudah berjalan. Rumusan masalah ketiga menanyakan efektivitas modul berdasarkan hasil pengujian dan perbandingan sebelum dan sesudah pengembangan.

Setiap tujuan menjawab satu rumusan masalah, dan jawabannya berada pada Bab 4, Bab 5, dan Bab 6.
""", 35, ["Subbab 1.2", "Subbab 1.3"])
teks(s, 1.85, 1.4, 6.9, .35, "Rumusan masalah", size=16, bold=True, color=ABU)
teks(s, 9.2, 1.4, 3.5, .35, "Tujuan", size=16, bold=True, color=ABU)
for i, (a, b, c) in enumerate((
    ("Bagaimana kondisi dan faktor penyebab lemahnya pengelolaan aktivitas pengguna pada Sistem Informasi Progres Konstruksi PT PodoRukun yang sedang berjalan?", "Mengidentifikasi kondisi dan faktor penyebab", "Dijawab pada Bab 4"),
    ("Bagaimana modul pengelolaan aktivitas pengguna dikembangkan berdasarkan faktor penyebab yang ditemukan agar kompatibel dengan data dan fungsi yang sudah ada pada Sistem Informasi Progres Konstruksi PT PodoRukun?", "Mengembangkan modul yang kompatibel dengan sistem berjalan", "Dijawab pada Bab 5"),
    ("Bagaimana efektivitas modul pengelolaan aktivitas pengguna dalam mengatasi lemahnya pengelolaan aktivitas pengguna pada Sistem Informasi Progres Konstruksi PT PodoRukun berdasarkan hasil pengujian dan perbandingan sebelum dan sesudah pengembangan?", "Mengukur efektivitas modul melalui pengujian dan perbandingan", "Dijawab pada Bab 6"))):
    y = 1.85 + i * 1.68
    kotak(s, .6, y, 12.13, 1.5, isi=TINT)
    kotak(s, .85, y + .35, .8, .8, str(i + 1), isi=NAVY, color=PUTIH, shape=SH.OVAL, size=28, bold=True, align=C, pad=0)
    teks(s, 1.9, y, 6.9, 1.5, a, size=16, anchor=AN.MIDDLE)
    teks(s, 9.2, y, 3.35, 1.5, [(b, dict(bold=True, color=NAVY, size=16)), (c, dict(color=JINGGA, size=14, bold=True))], anchor=AN.MIDDLE)

s = slide("isi", "Lingkup dibatasi pada panel admin di lingkungan uji", """
Ruang lingkup penelitian dibatasi sebagai berikut. Pengembangan mencakup panel admin dan layanan backend, sedangkan aplikasi pembeli tidak diubah. Seluruh pengembangan dan pengujian berjalan di lingkungan uji dengan salinan basis data yang sudah dianonimkan.

Efektivitas diukur pada skenario yang diuji. Penelitian ini belum mengukur penurunan kesalahan operasional perusahaan dan tidak memuat pengujian kinerja maupun uji penetrasi.
""", 30, ["Subbab 1.5"])
for x, j, c, ik, hx, b, jarak in (
    (.6, "Termasuk lingkup", HIJAU, "check", "1B7F50", ["Panel admin berbasis *website* dan layanan *backend*", "Peran tim teknis, CS, dan pengawas pada tiga anak perusahaan", "Lingkungan uji dengan salinan basis data per 12 Oktober 2026 yang dianonimkan", "*Log* aktivitas dan pemulihan untuk entitas serta operasi hasil analisis kebutuhan", "Efektivitas pada skenario yang diuji"], .85),
    (6.82, "Di luar lingkup", JINGGA, "x", "C94A10", ["Aplikasi bergerak untuk pembeli", "Penerapan pada sistem produksi", "Pembatasan hak menurut proyek", "Rekonstruksi data sebelum pengembangan", "Pengujian kinerja dan uji penetrasi", "Kepatuhan staf untuk tidak memakai akun secara bersama"], .72)):
    kotak(s, x, 1.45, 5.91, 5.3, isi=TINT)
    teks(s, x + .35, 1.65, 5.2, .45, j, size=22, bold=True, color=c)
    for i, t in enumerate(b):
        y = 2.35 + i * jarak
        ikon(s, ik, x + .35, y + (jarak - .1 - .3) / 2, .3, hx)
        teks(s, x + .85, y, 4.75, jarak - .1, t, size=16, anchor=AN.MIDDLE)

# ================= KEPUSTAKAAN =================
bagian("Landasan kepustakaan")
s = slide("isi", "Celah pada penelitian sistem perumahan terdahulu", """
Pada objek yang sama, yaitu sistem pembangunan perumahan, terdapat empat penelitian terdahulu. Keempatnya membangun sistem baru.

Penelitian yang paling dekat adalah Majid, Santoso, dan Siswanto tahun 2026. Penelitian tersebut sudah menerapkan kendali akses berbasis peran dan riwayat laporan, tetapi tidak menjelaskan pencatatan nilai lama dan nilai baru maupun pemulihan data terhapus.

Penelitian ini mengisi celah tersebut dengan tiga pengendalian, yaitu akun per staf dengan hak menurut peran, log aktivitas dengan nilai lama dan nilai baru, dan pemulihan data terhapus. Ketiganya diterapkan bersama pada sistem yang sudah berjalan, kemudian diukur.

ANTISIPASI PERTANYAAN (tidak perlu dibacakan)
Ayala-Rivera, Portillo-Dominguez, dan Pasquale tahun 2024 sudah menyisipkan kendali logging, kendali akses berbasis peran, dan kebijakan masa simpan ke rancangan sistem yang sudah ada, tetapi studi kasusnya adalah aplikasi akademik, bukan sistem perusahaan pengembang perumahan. Penelitian pendukung setiap keputusan rancangan tersedia pada slide cadangan.
""", 40, ["Tabel 2.2"])
tabel(s, .6, 1.45, [3.3, 4.1, 4.73], [
    ["Penelitian", "Sistem yang dihasilkan", "Celah"],
    ["Wanita, et al. (2023)", "Sistem baru untuk laporan dan progres", "Pencatatan perubahan dan pemulihan data tidak dibahas"],
    ["Herdiansah, et al. (2025)", "Sistem baru untuk penjadwalan dan laporan", "Akun bersama dan pencatatan perubahan data tidak dibahas"],
    ["Suharso dan Rahman (2026)", "Dasbor baru penjualan dan konstruksi", "Pencatatan perubahan dan pemulihan data tidak dibahas"],
    ["Majid, Santoso dan Siswanto (2026)", "Sistem baru dengan akses berbasis peran dan riwayat laporan", "Nilai lama dan nilai baru serta pemulihan data tidak dijelaskan"]],
    size=16, kepala=16, tinggi=[.45] + [.66] * 4, tebal_kolom=(0,))
kotak(s, .6, 4.8, 12.13, 1.95, isi=NAVY)
teks(s, .9, 4.93, 11.5, .45, "Penelitian ini mengisi celah dengan tiga pengendalian pada sistem berjalan, lalu mengukurnya", size=17, bold=True, color=PUTIH, anchor=AN.MIDDLE)
for i, (ik, t) in enumerate((("users", "Akun per staf dengan hak menurut peran"), ("filetext", "*Log* aktivitas dengan nilai lama dan nilai baru"), ("rotateccw", "Pemulihan data terhapus"))):
    x = .9 + i * 3.94
    kotak(s, x, 5.5, 3.65, 1.0, isi=PUTIH)
    ikon(s, ik, x + .2, 5.85, .3, "12205A")
    teks(s, x + .7, 5.5, 2.85, 1.0, t, size=16, bold=True, color=NAVY, anchor=AN.MIDDLE)

s = slide("isi", "Setiap teori menghasilkan keluaran tertentu", """
Setiap landasan teori saya kaitkan dengan penerapan dan keluarannya.

Model incremental mengatur urutan pengembangan. Kendali akses berbasis peran dan log aktivitas menjadi dasar matriks hak akses dan isi catatan. Wawancara dan analisis tematik menghasilkan kondisi dan faktor penyebab. BPMN dan UML menghasilkan rancangan proses dan kebutuhan.

Kebutuhan nonfungsional menetapkan sifat yang harus dijaga, yaitu keamanan, keandalan, dan kompatibilitas. Terakhir, teknik pengujian menghasilkan bukti kelulusan fungsi dan penerimaan pengguna.

ANTISIPASI PERTANYAAN (tidak perlu dibacakan)
Kontrol NIST dan OWASP ASVS dipakai sebagai sumber kontrol tertentu, bukan sebagai klaim pemenuhan standar secara utuh.
""", 35, ["Subbab 2.2"])
for x, w, t in ((.6, 4.6, "Landasan teori"), (5.6, 3.3, "Penerapan"), (9.3, 3.43, "Keluaran penelitian")):
    teks(s, x, 1.35, w, .35, t, size=16, bold=True, color=ABU)
for i, (j, r, p, k) in enumerate((
    ("Pengembangan lanjut dan model *incremental*", "Pressman (2010)", "Urutan pengembangan", "Dua inkremen yang saling bergantung"),
    ("RBAC dan *log* aktivitas", "NIST (2020); OWASP Foundation (2021)", "Perancangan pengendalian", "Matriks hak akses dan isi catatan"),
    ("Wawancara dan analisis tematik", "Dumas, et al. (2018); Braun dan Clarke (2006)", "Pengumpulan dan pengelompokan data", "Empat kondisi dan lima faktor penyebab"),
    ("BPMN dan UML", "OMG (2013, 2017); Dumas, et al. (2018)", "Pemodelan proses dan kebutuhan", "Proses *as-is* dan *to-be*, diagram *use case*"),
    ("Kebutuhan nonfungsional", "NIST (2020); OWASP Foundation (2021)", "Sifat yang harus dijaga", "Keamanan, keandalan, dan kompatibilitas"),
    ("*White box*, *black box*, uji penerimaan", "Pressman (2010); ISTQB (2019)", "Verifikasi dan validasi", "598 kasus uji dan 33 skenario pengguna"))):
    y = 1.78 + i * .84
    kotak(s, .6, y, 4.6, .72, [(j, dict(bold=True, color=NAVY, size=15)), (r, dict(size=13, color=ABU))], pad=.18, gap=0)
    kotak(s, 5.6, y, 3.3, .72, p, size=15, pad=.15)
    kotak(s, 9.3, y, 3.43, .72, k, isi=NAVY, color=PUTIH, size=14, bold=True, pad=.15)
    panah(s, 5.2, y + .36, 5.6, y + .36)
    panah(s, 8.9, y + .36, 9.3, y + .36)

# ================= METODOLOGI =================
bagian("Metodologi")
s = slide("isi", "Sebelas tahap, inkremen diulang sampai diterima", """
Penelitian ini bertipe implementatif dengan pendekatan pengembangan lanjut, mengikuti model incremental, dan terdiri atas sebelas tahap.

Tiga tahap pertama, yaitu identifikasi masalah, studi literatur, serta pengumpulan data dan analisis awal, dikerjakan satu kali. Hasilnya adalah kondisi dan faktor penyebab yang menjadi dasar pembagian dua inkremen. Lima tahap berikutnya, yaitu analisis kebutuhan, perancangan, implementasi, pengujian, dan evaluasi inkremen, diulang pada setiap inkremen.

Siklus tersebut memiliki dua titik keputusan. Pertama, apakah inkremen diterima pengawas. Bila belum, panah jingga kembali ke awal siklus dan perbaikan dimulai dari tahap yang terdampak. Kedua, apakah inkremen tersebut merupakan inkremen terakhir. Bila belum, panah biru kembali ke analisis kebutuhan untuk inkremen berikutnya. Setelah inkremen terakhir diterima, penelitian berlanjut ke uji penerimaan, analisis perbandingan, dan penarikan kesimpulan.

ANTISIPASI PERTANYAAN (tidak perlu dibacakan)
Pada pelaksanaannya, kedua inkremen diterima pengawas tanpa perubahan kebutuhan sehingga jalur perbaikan sesudah evaluasi tidak terpakai.

Model incremental dipilih setelah dibandingkan dengan waterfall, prototyping, RAD, spiral, dan Scrum atau XP. Alasan utamanya, pengembangan dikerjakan satu orang dengan tenggat tetap dan log aktivitas membutuhkan akun perorangan lebih dahulu. Perbandingannya tersedia pada slide cadangan.
""", 45, ["Gambar 3.1"])


def rantai(y, daftar, x0, w, g=.28, h=.8):
    for i, t in enumerate(daftar):
        x = x0 + i * (w + g)
        kotak(s, x, y, w, h, t, isi=NAVY, color=PUTIH, size=15, bold=True, align=C, pad=.06)
        if i:
            panah(s, x - g, y + h / 2, x, y + h / 2)


def label_tahap(y, h, j, sub):
    teks(s, .6, y, 1.65, h, [(j, dict(bold=True, color=NAVY, size=16)), (sub, dict(size=14, color=ABU))], anchor=AN.MIDDLE)


label_tahap(1.45, .7, "Satu kali", "Menjawab RM 1")
rantai(1.45, ["Identifikasi masalah", "Studi literatur", "Pengumpulan data dan analisis awal"], 2.6, 3.19, h=.7)
kotak(s, 2.4, 2.5, 10.33, 3.1, isi=PUTIH, garis=NAVY, putus=True)
label_tahap(2.5, 3.1, "Diulang setiap inkremen", "Menjawab RM 2")
rantai(3.25, ["Analisis kebutuhan", "Perancangan", "Implementasi", "Pengujian", "Evaluasi inkremen"], 2.6, 1.66, h=.75)
jalur(s, [(11.135, 2.15), (11.135, 2.33), (3.0, 2.33), (3.0, 3.25)])
for x, u in ((10.2, "Diterima?"), (7.5, "Terakhir?")):
    kotak(s, x, 4.3, 1.98, .95, u, isi=PUTIH, garis=NAVY, shape=SH.DIAMOND, size=15, bold=True, align=C, pad=0)
panah(s, 11.19, 4.0, 11.19, 4.3)
panah(s, 10.2, 4.775, 9.48, 4.775)
# belum diterima: kembali ke awal siklus yang sama
jalur(s, [(12.18, 4.775), (12.42, 4.775), (12.42, 2.95), (3.8, 2.95), (3.8, 3.25)], c=JINGGA, w=2.75)
teks(s, 4.1, 2.59, 7.9, .32, "Belum diterima, diperbaiki dari tahap yang terdampak", size=16, bold=True, color=JINGGA, align=C, anchor=AN.MIDDLE)
# belum inkremen terakhir: lanjut ke inkremen berikutnya
jalur(s, [(7.5, 4.775), (3.43, 4.775), (3.43, 4.0)], c=BIRU, w=2.75)
teks(s, 3.6, 4.38, 3.85, .34, "Belum terakhir, inkremen berikutnya", size=15, bold=True, color=BIRU, align=C, anchor=AN.MIDDLE)
teks(s, 9.6, 4.46, .5, .26, "Ya", size=14, bold=True, color=ABU, align=C)
jalur(s, [(8.49, 5.25), (8.49, 5.83), (4.195, 5.83), (4.195, 6.05)])
teks(s, 8.6, 5.28, .5, .26, "Ya", size=14, bold=True, color=ABU)
label_tahap(6.05, .75, "Setelah inkremen terakhir", "Menjawab RM 3")
rantai(6.05, ["Uji penerimaan", "Analisis perbandingan", "Penarikan kesimpulan"], 2.6, 3.19, h=.75)

s = slide("isi", "Wawancara dicocokkan dengan basis data dan kode", """
Data dikumpulkan dari dua jalur. Jalur pertama adalah bukti sistem, yaitu salinan basis data per 12 Oktober 2026 dan kode sumber. Jalur kedua adalah wawancara dengan pengawas yang mewakili ketiga perusahaan.

Keterangan pengawas dicocokkan dengan bukti sistem. Tema yang didukung bukti sistem diberi status fakta, sedangkan tema yang hanya berasal dari keterangan diberi status indikasi. Cara ini dipakai karena narasumbernya hanya satu orang.

ANTISIPASI PERTANYAAN (tidak perlu dibacakan)
Kebutuhan inkremen kedua baru ditetapkan pada 15 Desember, sesudah inkremen pertama dievaluasi. Evaluasi inkremen kedua, uji penerimaan, dan analisis perbandingan dilaksanakan pada 19 Desember.
""", 35, ["Subbab 3.4"])
for x, j, ik, b in ((.6, "Bukti sistem", "database", ["Salinan basis data per 12 Oktober 2026", "Kode sumber dan dokumen sistem", "Data pribadi dianonimkan sebelum dipakai"]),
                    (4.71, "Wawancara", "users", ["Pengawas sebagai wakil tiga perusahaan", "Konfirmasi BPMN *as-is* dan hak akses", "Dianalisis secara tematik"]),
                    (8.82, "Hasil pencocokan", "checkcircle", ["**Fakta** bila didukung bukti sistem", "**Indikasi** bila hanya dari keterangan", "Rancangan bertumpu pada fakta"])):
    ak = x > 8
    kotak(s, x, 1.45, 3.91, 2.6, isi=NAVY if ak else TINT)
    ikon(s, ik, x + .25, 1.67, .38, "FFFFFF" if ak else "12205A")
    teks(s, x + .8, 1.62, 2.9, .45, j, size=20, bold=True, color=PUTIH if ak else NAVY, anchor=AN.MIDDLE)
    teks(s, x + .25, 2.35, 3.45, 1.6, [(t, dict(bullet=True)) for t in b], size=16, color=PUTIH if ak else TEKS, gap=5)
teks(s, .6, 4.3, 6, .35, "Pelaksanaan pada tahun 2026", size=14, bold=True, color=ABU)
l = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, I(.7), I(4.95), I(12.7), I(4.95))
warna(l.line.color, ABU)
l.line.width = Pt(2)
for i, (t, d) in enumerate((("12 Oktober", "Salinan basis data diambil"), ("21 Oktober", "Kunjungan pertama dan wawancara"), ("26 Oktober", "Wawancara lanjutan dan penetapan kebutuhan inkremen 1"), ("15 Desember", "Evaluasi inkremen 1 dan kebutuhan inkremen 2"), ("19 Desember", "Evaluasi inkremen 2, uji penerimaan, dan analisis perbandingan"))):
    x = .6 + i * 2.46
    kotak(s, x, 4.85, .2, .2, isi=JINGGA, shape=SH.OVAL)
    teks(s, x, 5.2, 2.25, 1.55, [(t, dict(bold=True, color=NAVY, size=17)), (d, dict(size=15))])

# ================= HASIL RM 1 =================
bagian("Hasil RM 1: kondisi dan faktor penyebab")
s = slide("isi", "Tiga faktor terbukti menjadi dasar rancangan modul", """
Slide ini menjawab rumusan masalah pertama. Analisis tematik menemukan empat kondisi dan lima faktor penyebab yang membentuk dua masalah.

Pada masalah pertama, tindakan tidak dapat dikaitkan dengan orang dan pembagian tugas tidak ditegakkan. Penyebabnya adalah F1, yaitu atasan tidak mewajibkan akun per orang, dan F2, yaitu hanya ada satu peran operasional.

Pada masalah kedua, riwayat dan data yang terhapus hilang. Penyebabnya adalah F3, yaitu log aktivitas belum lengkap dan penghapusan bersifat permanen, serta F4, yaitu progres diperbarui pada catatan yang sama.

Faktor F5 menjelaskan mengapa kelemahan ini bertahan. Faktor F2, F3, dan F4 terbukti dari basis data dan kode sehingga menjadi dasar rancangan. Faktor F1 dan F5 hanya berupa indikasi dan dijawab dengan rekomendasi kebijakan.
""", 50, ["Tabel 4.2"])
for x, w, t in ((.6, 5.4, "Faktor penyebab"), (6.5, 3.9, "Kondisi yang terjadi"), (10.9, 1.83, "Masalah")):
    teks(s, x, 1.35, w, .35, t, size=16, bold=True, color=ABU)


def faktor(y, k, t, asal, fakta, w=5.4):
    kotak(s, .6, y, w, .85, isi=NAVY if fakta else PUTIH, garis=None if fakta else KUNING, putus=not fakta)
    teks(s, .75, y, .55, .85, k, size=20, bold=True, color=PUTIH if fakta else KUNING, anchor=AN.MIDDLE)
    teks(s, 1.35, y, w - .9, .85, [(t, dict(size=15, bold=True, color=PUTIH if fakta else TEKS)), (asal, dict(size=13, color=PUTIH if fakta else ABU))], anchor=AN.MIDDLE, gap=0)


for y, m, j, fs, ts in (
    (1.78, "M1", "Akun admin dipakai bersama", (("F1", "Atasan tidak mewajibkan akun per orang", "Prosedur, dari wawancara", False), ("F2", "Hanya ada satu peran operasional", "Sistem, dari kode sistem", True)),
     (("T1", "Tindakan tidak dapat dikaitkan dengan orang"), ("T2", "Pembagian tugas antarbidang tidak ditegakkan sistem"))),
    (3.83, "M2", "Perubahan dan penghapusan tidak tertelusur", (("F3", "*Log* belum lengkap, penghapusan permanen", "Sistem, dari basis data dan kode", True), ("F4", "Progres diperbarui pada catatan yang sama", "Prosedur, dari basis data", True)),
     (("T3", "Riwayat perubahan dan penghapusan data hilang"), ("T4", "Kesalahan baru disadari belakangan; data terhapus tidak dapat dikembalikan")))):
    for i in (0, 1):
        faktor(y + i * .95, *fs[i])
        kotak(s, 6.5, y + i * .95, 3.9, .85)
        kode(s, 6.65, y + i * .95 + .255, ts[i][0], w=.55, isi=ABU)
        teks(s, 7.35, y + i * .95, 2.95, .85, ts[i][1], size=14, anchor=AN.MIDDLE)
    panah(s, 6.0, y + .9, 6.5, y + .9, w=2.5)
    panah(s, 10.4, y + .9, 10.9, y + .9, w=2.5)
    kotak(s, 10.9, y, 1.83, 1.8, [(m, dict(size=24, bold=True)), (j, dict(size=14))], isi=JINGGA, color=PUTIH, align=C, pad=.08)
faktor(5.88, "F5", "Perusahaan mengutamakan fleksibilitas kerja", "Organisasi, dari wawancara; menjelaskan mengapa kelemahan bertahan", False, w=7.0)
for y, f, t in ((5.96, True, "Fakta, menjadi dasar rancangan modul"), (6.4, False, "Indikasi, dijawab rekomendasi kebijakan")):
    kotak(s, 8.0, y, .4, .28, isi=NAVY if f else PUTIH, garis=None if f else KUNING, putus=not f)
    teks(s, 8.55, y - .03, 4.2, .34, t, size=15, bold=True, color=NAVY if f else KUNING, anchor=AN.MIDDLE)

s = slide("isi", "Sistem menjalankan kendali tanpa langkah kerja baru", """
Slide ini membandingkan proses perubahan dan penghapusan data sebelum dan sesudah pengembangan.

Pada proses lama, siapa pun yang memakai akun bersama dapat mengubah atau menghapus data, dan nilai lamanya hilang. Pada proses usulan, staf masuk dengan akun perorangan. Sistem memeriksa hak peran, mencatat perubahan beserta nilai lama dan nilai baru, serta menahan data yang dihapus selama masa simpan.

Perusahaan tidak menghendaki pemeriksaan oleh orang kedua. Oleh karena itu, kendali tambahan dijalankan oleh sistem dan urutan kerja staf tidak berubah. Progres tetap langsung terbit kepada pembeli.

ANTISIPASI PERTANYAAN (tidak perlu dibacakan)
Staf tetap boleh mengubah atau menghapus data staf lain selama masih dalam bidangnya, sesuai keputusan perusahaan. Kesalahan di dalam bidang ditangani dengan log aktivitas dan pemulihan. Perbandingan setiap proses dan diagram BPMN lengkap tersedia pada slide cadangan.
""", 35, ["Tabel 4.15"])
for y, j, sub, isi, c, lang in (
    (1.45, "*As-is*", "Proses lama", TINT, TEKS, ("Masuk dengan akun admin bersama", "Staf bidang mana pun mengubah atau menghapus data", "Nilai lama hilang dan penghapusan permanen", "Pelaku tidak diketahui, data tidak dapat kembali")),
    (3.25, "*To-be*", "Proses usulan", NAVY, PUTIH, ("Masuk dengan akun perorangan", "Sistem memeriksa hak dan menolak aksi di luar hak peran", "Sistem mencatat pelaku, nilai lama, dan nilai baru", "Pengawas dapat memulihkan data dalam 30 hari"))):
    teks(s, .6, y, 1.5, 1.4, [(j, dict(size=22, bold=True, color=JINGGA if isi == TINT else NAVY)), (sub, dict(size=14, color=ABU))], anchor=AN.MIDDLE, gap=0)
    for i, t in enumerate(lang):
        x = 2.2 + i * 2.7
        kotak(s, x, y, 2.43, 1.4, t, isi=isi, color=c, size=16, bold=isi == NAVY, align=C, pad=.12)
        if i:
            panah(s, x - .27, y + .7, x, y + .7, w=2)
for x, k, ik, j, t in ((.6, "M1", "users", "Pemisahan tugas", "Peran admin dipecah menjadi tim teknis dan CS dengan akun perorangan."), (4.71, "M2", "rotateccw", "Pencatatan dan pemulihan", "Sistem mencatat perubahan dan menahan data terhapus.")):
    kode(s, x, 5.17, k)
    teks(s, x + .8, 5.1, 3.0, .48, j, size=18, bold=True, color=NAVY, anchor=AN.MIDDLE)
    teks(s, x + .8, 5.62, 2.95, 1.1, t, size=16)
kotak(s, 8.82, 5.05, 3.91, 1.65, [("Yang tidak berubah", dict(bold=True, size=18, color=HIJAU)), "Urutan kerja staf tetap, dan progres tetap langsung terbit tanpa pemeriksaan orang kedua."], size=16, pad=.22)

# ================= HASIL RM 2 =================
bagian("Hasil RM 2: pengembangan modul")
s = slide("isi", "Sepuluh kebutuhan fungsional dalam dua inkremen", """
Slide ini dan empat slide berikutnya menjawab rumusan masalah kedua.

Sepuluh kebutuhan fungsional dibagi menjadi dua inkremen. Inkremen pertama menangani masalah pertama melalui akun per staf dan matriks hak akses. Inkremen kedua menangani masalah kedua melalui log aktivitas, penghapusan sementara, pemulihan, dan pemusnahan data.

Inkremen pertama dikerjakan lebih dahulu karena catatan log aktivitas harus menunjuk orang, bukan akun bersama. Selain itu, terdapat enam kebutuhan nonfungsional yang buktinya tersedia pada slide cadangan.
""", 35, ["Tabel 4.8", "Tabel 4.13"])
for x, j, ik, sub, kf in (
    (.6, "Inkremen 1", "users", "Akun per staf dan matriks hak akses", [("KF-01", "Mengelola akun staf perorangan"), ("KF-02", "Menolak rangkap peran pengawas"), ("KF-03", "Mengatur hak peran melalui menu"), ("KF-04", "Memeriksa hak pada setiap aksi")]),
    (7.02, "Inkremen 2", "filetext", "*Log* aktivitas dan pemulihan data", [("KF-05", "Mencatat 39 pasangan entitas dan operasi"), ("KF-06", "Mengunci catatan *log* aktivitas"), ("KF-07", "Membaca *log* aktivitas dan mencari per unit"), ("KF-08", "Menghapus sementara selama 30 hari"), ("KF-09", "Memulihkan data beserta relasinya"), ("KF-10", "Memusnahkan data terhapus")])):
    kotak(s, x, 1.45, 5.71, 5.3, isi=TINT)
    lingkar(s, x + .3, 1.7, .66, ik)
    teks(s, x + 1.15, 1.65, 4.3, .85, [(j, dict(size=22, bold=True, color=NAVY)), (sub, dict(size=16, color=ABU))], anchor=AN.MIDDLE, gap=0)
    for i, (k, t) in enumerate(kf):
        y = 2.85 + i * .62
        kode(s, x + .3, y, k, w=.85)
        teks(s, x + 1.3, y - .05, 4.3, .44, t, size=16, anchor=AN.MIDDLE)
panah(s, 6.31, 4.05, 7.02, 4.05, c=JINGGA, w=3)
teks(s, .9, 5.65, 5.1, .95, "Identitas perorangan dari inkremen 1 menjadi prasyarat pencatatan pada inkremen 2.", size=16, bold=True, color=JINGGA, anchor=AN.MIDDLE)

s = slide("isi", "Inkremen 1: hak peran diatur pengawas tanpa mengubah kode", """
Hasil utama inkremen pertama adalah akun per staf dan menu Hak Akses. Peran admin dipecah menjadi tim teknis dan CS.

Penanda 1 menunjukkan bahwa tim teknis memegang hak penuh atas progres dan foto, sedangkan CS hanya melihat. Penanda 2 menunjukkan kebalikannya untuk kepemilikan unit dan pembayaran.

Seluruhnya terdapat 13 fitur dengan 45 sakelar untuk setiap peran. Setiap sakelar ditegakkan di sisi peladen, bukan hanya dengan menyembunyikan tombol. Hak membaca log aktivitas, memulihkan data, dan mengelola akun staf hanya dimiliki pengawas.

(Tangkapan layar utuh tersedia pada slide cadangan. Bila diminta demo, tunjukkan menu Hak Akses, lalu coba aksi di luar hak sebagai tim teknis.)
""", 40, ["Tabel 5.1", "Gambar 5.5"])
kr = (22, 217, 2050, 983)
g = gambar(s, "Layar/Gambar 5.5", .6, 1.45, 12.13, 3.85, "Potongan menu Hak Akses, kelompok Pembangunan dan Penjualan", crop=kr)
sorot(s, g, kr, (655, 425, 1345, 628), "1")
sorot(s, g, kr, (1352, 778, 2046, 980), "2")
for i, (a, t) in enumerate((("13 fitur", "dengan 45 sakelar untuk setiap peran operasional"), ("2 peran", "tim teknis dan CS menggantikan peran admin"), ("Peladen", "memeriksa hak pada setiap aksi"))):
    x = .6 + i * 2.75
    teks(s, x, 5.5, 2.55, .5, a, size=26, bold=True, color=JINGGA, anchor=AN.MIDDLE)
    teks(s, x, 6.02, 2.5, .75, t, size=16)
kotak(s, 8.85, 5.5, 3.88, 1.3, [("Hak khusus pengawas", dict(bold=True, size=16)), "Membaca *log* aktivitas, memulihkan data, dan mengelola akun staf"], isi=NAVY, color=PUTIH, size=15, pad=.2)

s = slide("isi", "Inkremen 2: log aktivitas mencatat pelaku dan nilai", """
Hasil pertama inkremen kedua adalah log aktivitas. Tangkapan layar ini menunjukkan pencarian catatan pada satu unit.

Penanda 1 adalah pelaku beserta perannya sehingga tindakan menunjuk orang. Penanda 2 adalah aksi dan jenis data. Penanda 3 adalah ringkasan. Bila baris dibuka, jendela rincian menampilkan kolom yang berubah beserta nilai lama dan nilai barunya.

Pencatatan dijalankan oleh trigger di basis data dalam satu transaksi. Bila pencatatan gagal, perubahan data ikut dibatalkan. Catatan tidak dapat diubah atau dihapus pengguna, termasuk pengawas, dan disimpan selama 30 hari.
""", 45, ["Tabel 5.6", "Gambar 5.10"])
kr = (644, 567, 2667, 1178)
g = gambar(s, "Layar/Gambar 5.10", .6, 1.65, 12.13, 3.4, "Potongan menu Log Aktivitas dengan pelaku, aksi, jenis data, unit, dan ringkasan", crop=kr)
sorot(s, g, kr, (1052, 580, 1280, 1174), "1")
sorot(s, g, kr, (1288, 580, 1765, 1174), "2")
sorot(s, g, kr, (2108, 580, 2640, 1174), "3")
for i, (n, j, t) in enumerate((("1", "Pelaku perorangan", "Nama dan peran, bukan akun bersama"), ("2", "Cakupan", "39 pasangan dari 11 entitas dan empat operasi"), ("3", "Isi perubahan", "Rincian memuat nilai lama dan nilai baru"), ("", "Satu transaksi", "Batal bersama bila gagal; catatan terkunci dan tidak dapat diubah pengguna"))):
    x = .6 + i * 3.08
    kotak(s, x, 5.25, 2.89, 1.5, isi=TINT if n else NAVY)
    if n:
        kotak(s, x + .15, 5.4, .36, .36, n, isi=JINGGA, color=PUTIH, shape=SH.OVAL, size=14, bold=True, align=C, pad=0)
    else:
        lingkar(s, x + .15, 5.38, .4, "lock", isi=JINGGA)
    teks(s, x + .65, 5.38, 2.15, .4, j, size=16, bold=True, color=NAVY if n else PUTIH, anchor=AN.MIDDLE)
    teks(s, x + .15, 5.87, 2.65, .8, t, size=15, color=TEKS if n else PUTIH)

s = slide("isi", "Inkremen 2: data terhapus dapat dipulihkan", """
Hasil kedua inkremen kedua adalah penghapusan sementara dan pemulihan.

Data yang dihapus dipindahkan ke tabel arsip. Dengan cara ini, kueri lama dan aplikasi pembeli tidak lagi melihat data tersebut tanpa perlu diubah. Penanda 1 menunjukkan pelaku penghapusan, sedangkan penanda 2 menunjukkan sisa masa simpannya.

Data yang terhapus dalam satu aksi membentuk satu kelompok. Misalnya, progres dipulihkan bersama fotonya.

Masa simpan bawaan adalah 30 hari dan dapat diubah pengawas antara 1 dan 365 hari. Pengawas juga dapat memusnahkan data lebih awal.

ANTISIPASI PERTANYAAN (tidak perlu dibacakan)
Pada pemusnahan data pembayaran atau kepemilikan unit, nilai pada log aktivitas dikosongkan, sedangkan pelaku, waktu, dan aksinya tetap tersimpan (KF-10).
""", 40, ["Subbab 5.2.2.2", "Gambar 5.11"])
kr = (692, 700, 2622, 1160)
g = gambar(s, "Layar/Gambar 5.11", .6, 1.6, 12.13, 2.65, "Potongan menu Data Terhapus dengan pelaku, waktu hapus, dan sisa masa simpan", crop=kr)
sorot(s, g, kr, (1785, 708, 2005, 1155), "1")
sorot(s, g, kr, (2322, 708, 2612, 1155), "2")
for i, t in enumerate(("Staf menghapus data", "Data masuk arsip dan tercatat", "Pengawas memeriksa rincian", "Pulihkan atau musnahkan")):
    x = .6 + i * 3.11
    kotak(s, x, 4.5, 2.8, .8, t, isi=NAVY, color=PUTIH, bold=True, size=16, align=C)
    if i:
        panah(s, x - .31, 4.9, x, 4.9, w=2)
for i, (a, t) in enumerate((("Arsip", "Data keluar dari tabel asal sehingga kueri lama tidak perlu diubah"), ("Satu kelompok", "Progres kembali beserta fotonya"), ("30 hari", "Masa simpan bawaan, dapat diubah antara 1 dan 365 hari"))):
    x = .6 + i * 4.11
    teks(s, x, 5.55, 3.9, .48, a, size=24, bold=True, color=JINGGA, anchor=AN.MIDDLE)
    teks(s, x, 6.07, 3.7, .7, t, size=16)

s = slide("isi", "Data dan fungsi lama tetap utuh", """
Bagian ini membuktikan kompatibilitas yang ditanyakan pada rumusan masalah kedua.

Basis data dibandingkan sebelum dan sesudah migrasi kedua inkremen. Jumlah dan isi 13.478 baris pada 18 tabel tetap sama, tidak ada baris yang kehilangan induk pada 28 relasi, dan total pembayaran pada 309 kepemilikan unit tidak berubah. Migrasi hanya menambah empat tabel baru beserta fungsi dan trigger.

Kedua inkremen juga dievaluasi pengawas. Seluruh 16 skenario demo inkremen pertama dan 14 skenario demo inkremen kedua dinilai sesuai, dan keduanya diterima tanpa perubahan.

ANTISIPASI PERTANYAAN (tidak perlu dibacakan)
Sebagai catatan, pembuatan 12 akun perorangan dan penonaktifan lima akun admin bersama menunggu penerapan di perusahaan. Di lingkungan uji, peran tim teknis dan CS diwakili akun uji karena nama dan surel staf belum diperoleh.
""", 40, ["Tabel 5.4", "Tabel 5.5", "Tabel 5.9", "Tabel 5.10"])
for i, (a, t, ik) in enumerate((("13.478", "baris pada 18 tabel tetap sama, termasuk isinya", "database"), ("0", "baris kehilangan induk pada 28 relasi antartabel", "gitbranch"), ("309", "kepemilikan unit dengan total pembayaran yang sama", "creditcard"))):
    x = .6 + i * 4.11
    kotak(s, x, 1.45, 3.91, 2.4, isi=TINT)
    ikon(s, ik, x + 3.91 - .6, 1.65, .35, "12205A")
    teks(s, x + .25, 1.6, 3.2, 1.05, a, size=54, bold=True, color=NAVY, anchor=AN.MIDDLE)
    teks(s, x + .25, 2.8, 3.4, .85, t, size=16)
tabel(s, .6, 4.2, [2.8, 3.0, 2.3, 4.03], [["Evaluasi pengawas", "Tanggal", "Skenario sesuai", "Kesimpulan"], ["Inkremen 1", "15 Desember 2026", "16 dari 16", "Diterima tanpa perubahan"], ["Inkremen 2", "19 Desember 2026", "14 dari 14", "Diterima tanpa perubahan"]], size=16, kepala=16, tinggi=.5, tebal_kolom=(0,))
teks(s, .6, 5.95, 12.1, .75, "Migrasi hanya menambah tabel, nilai peran, fungsi, dan *trigger*. Penggantian akun lama dengan 12 akun perorangan menunggu penerapan di perusahaan.", size=16, anchor=AN.MIDDLE)

# ================= HASIL RM 3 =================
bagian("Hasil RM 3: efektivitas modul")
s = slide("isi", "Seluruh 598 kasus uji lulus", """
Slide ini dan empat slide berikutnya menjawab rumusan masalah ketiga.

Seluruh kasus uji dijalankan otomatis dengan Vitest sehingga status lulus tidak bergantung pada penilaian saya. Pengujian akhir menghasilkan 598 kasus uji yang seluruhnya lulus. Sebanyak 509 kasus berasal dari inkremen pertama dan dijalankan ulang sebagai regresi sesudah inkremen kedua.

Pengujian juga menemukan cacat, yaitu dua cacat pada inkremen pertama dan tiga cacat pada inkremen kedua. Semuanya diperbaiki sebelum pengujian akhir. Rinciannya tersedia pada slide cadangan.

ANTISIPASI PERTANYAAN (tidak perlu dibacakan)
Pengujian white box memakai teknik jalur dasar pada sepuluh fungsi. Pengujian black box memakai equivalence partitioning dan boundary value analysis.
""", 40, ["Tabel 6.1", "Tabel 6.9"])
teks(s, .6, 1.4, 2.5, 1.1, "598", size=72, bold=True, color=NAVY, anchor=AN.MIDDLE)
teks(s, 3.1, 1.47, 2.3, 1.0, "kasus uji otomatis dengan Vitest, seluruhnya lulus", size=16, anchor=AN.MIDDLE)
kotak(s, 5.6, 1.55, 6.07, .85, "Inkremen 1: 509 kasus", isi=NAVY, color=PUTIH, size=18, bold=True, r=.02)
kotak(s, 11.67, 1.55, 1.06, .85, "89", isi=JINGGA, color=PUTIH, size=18, bold=True, align=C, r=.02, pad=.02)
teks(s, 9.6, 2.45, 3.13, .3, "Inkremen 2: 89 kasus", size=14, bold=True, color=JINGGA, align=Kn)
tabel(s, .6, 2.9, [1.2, 1.35, 5.1, 1.05], [
    ["Inkremen", "Metode", "Cakupan", "Lulus"],
    ["1", "*White box*", "Jalur dasar enam fungsi hak akses", "43/43"],
    ["1", "*Black box*", "Kebutuhan fungsional", "33/33"],
    ["1", "*Black box*", "Sakelar hak, pembatasan per perusahaan, regresi, unggah berkas, dan aturan ketergantungan", "433/433"],
    ["2", "*White box*", "Jalur dasar empat fungsi *log* aktivitas dan pemulihan", "22/22"],
    ["2", "*Black box*", "Kebutuhan, batas masa simpan, dan KNF-02", "26/26"],
    ["2", "*Black box*", "Cakupan *log* aktivitas", "41/41"]], size=15, kepala=15, tinggi=[.45, .5, .5, .62, .6, .5, .5], rata=[C, Kr, Kr, Kn], tebal_kolom=(3,))
kotak(s, 9.6, 2.9, 3.13, 3.85, isi=TINT)
ikon(s, "alerttriangle", 9.85, 3.1, .34, "C94A10")
teks(s, 10.3, 3.07, 2.3, .4, "Cacat ditemukan", size=17, bold=True, color=NAVY, anchor=AN.MIDDLE)
teks(s, 9.85, 3.6, 2.7, .95, "5", size=60, bold=True, color=JINGGA, anchor=AN.MIDDLE)
teks(s, 9.85, 4.7, 2.7, 2.0, ["**2** pada inkremen 1", "**3** pada inkremen 2", "Semuanya diperbaiki sebelum pengujian akhir."], size=16, gap=5)

s = slide("isi", "Seluruh 33 skenario uji penerimaan lulus", """
Uji penerimaan dilaksanakan secara luring di kantor perusahaan pada 19 Desember 2026. Pesertanya satu staf tim teknis dan satu staf CS dari Perusahaan A serta pengawas. Setiap peserta menjalankan sendiri skenario perannya.

Seluruh 33 skenario lulus. Angka ini adalah status akhir sesudah temuan pada pelaksanaan pertama diperbaiki dan skenario terkait diuji ulang pada hari yang sama.

Pengawas juga menilai bahwa kondisi dan faktor penyebab sudah teratasi. Penilaian tersebut hanya melengkapi bukti, karena pengawas sekaligus menjadi narasumber dan penilai setiap inkremen. Penilaian atas faktor F1 dan F5 tidak dihitung sebagai bukti efektivitas modul.

ANTISIPASI PERTANYAAN (tidak perlu dibacakan)
Bila ditanya hasil pelaksanaan pertama, berkas "Pengujian/Hasil Uji Penerimaan.md" memuat 24 dari 33 skenario lulus, 6 terlaksana sebagian, 2 belum teruji, dan 1 tidak sesuai. Sembilan skenario tersebut diuji ulang pada hari yang sama dan lulus. Angka ini tidak tertulis pada naskah, sedangkan subbab 3.6 menyatakan bahwa hasil uji ulang dilaporkan terpisah. Jawab apa adanya.
""", 40, ["Tabel 6.14", "Tabel 6.15"])
for i, (p, n, d, ik) in enumerate((("Tim teknis", "8", "Progres, foto, dan penolakan akses", "tool"), ("CS", "9", "Pembayaran, penjualan, dan penolakan akses", "headphones"), ("Pengawas", "16", "Akun, hak akses, *log* aktivitas, dan pemulihan", "eye"))):
    x = .6 + i * 4.11
    kotak(s, x, 1.45, 3.91, 2.55, isi=TINT)
    lingkar(s, x + .25, 1.63, .6, ik)
    teks(s, x + 1.0, 1.63, 2.7, .6, p, size=20, bold=True, color=NAVY, anchor=AN.MIDDLE)
    teks(s, x + .25, 2.3, 3.4, .75, f"{n} dari {n}", size=42, bold=True, color=HIJAU, anchor=AN.MIDDLE)
    teks(s, x + .25, 3.12, 3.45, .8, d, size=16)
teks(s, .6, 4.15, 12.1, .5, "Status akhir sesudah temuan pelaksanaan pertama diperbaiki dan diuji ulang pada hari yang sama, 19 Desember 2026.", size=16, bold=True, color=ABU, anchor=AN.MIDDLE)
kotak(s, .6, 4.9, 5.91, 1.85, [("Penilaian pengawas", dict(bold=True, color=NAVY, size=17)), "Empat kondisi dan lima faktor penyebab dinilai teratasi, dan hasil pengembangan diterima. Penilaian ini hanya melengkapi bukti pengujian."], size=16, pad=.25, isi=PUTIH, garis=ABU)
kotak(s, 6.82, 4.9, 5.91, 1.85, [("Keterbatasan uji", dict(bold=True, color=JINGGA, size=17)), "Staf hanya berasal dari Perusahaan A dengan satu orang per peran, dan peneliti mendampingi peserta."], size=16, pad=.25, isi=PUTIH, garis=ABU)

s = slide("isi", "Keempat ukuran mencapai 100% pada sistem baru", """
Analisis perbandingan menjalankan skenario dengan tujuan yang sama pada sistem lama dan sistem baru, dengan salinan data dan skrip yang sama.

Keterlacakan tindakan ke orang meningkat dari 0 menjadi 100 persen. Penolakan aksi di luar hak meningkat dari 4,7 menjadi 100 persen. Cakupan log aktivitas meningkat dari 10,3 menjadi 100 persen. Pemulihan penghapusan meningkat dari 0 menjadi 100 persen.

Nilai rendah pada sistem lama sudah dapat diperkirakan dari strukturnya. Karena itu, perbandingan ini membuktikan bahwa kendali yang dirancang benar-benar bekerja, bukan bahwa jumlah kesalahan di perusahaan menurun.

Sebagai pengimbang, 55 kombinasi aksi yang diizinkan juga diuji dan seluruhnya diterima. Artinya, sistem baru tidak menolak secara berlebihan.

ANTISIPASI PERTANYAAN (tidak perlu dibacakan)
Nilai penolakan 100 persen dihitung terhadap Tabel 4.7. Bila memakai pengaturan awal Tabel 5.1, nilainya 43 dari 45 atau 95,6 persen karena CS masih dapat menambah dan menghapus foto sesudah perbaikan. Cakupan sistem lama 10,3 persen adalah batas atas karena akun admin bersama tetap dihitung sebagai pelaku; tanpa sembilan operasi pulihkan, nilainya 4 dari 30 atau 13,3 persen.
""", 55, ["Tabel 6.16"])
cd = CategoryChartData()
cd.categories = ["Keterlacakan tindakan ke orang", "Penolakan aksi di luar hak", "Cakupan log aktivitas", "Pemulihan penghapusan"]
cd.add_series("Sistem lama", (0, 4.7, 10.3, 0))
cd.add_series("Sistem baru", (100, 100, 100, 100))
gf = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, I(.6), I(1.4), I(8.1), I(5.4), cd)
gf.name = "Grafik perbandingan empat ukuran"
gf._element.nvGraphicFramePr.cNvPr.set("descr", "Grafik batang empat ukuran: sistem lama 0%, 4,7%, 10,3%, dan 0%; sistem baru 100% pada semua ukuran")
ch = gf.chart
ch.has_title = False
ch.has_legend = True
ch.legend.position = XL_LEGEND_POSITION.TOP
ch.legend.include_in_layout = False
ch.legend.font.size = Pt(16)
ch.value_axis.visible = False
ch.value_axis.has_major_gridlines = False
ch.value_axis.maximum_scale = 122
ch.value_axis.minimum_scale = 0
ch.category_axis.tick_labels.font.size = Pt(15)
warna(ch.category_axis.format.line.color, ABU)
pl = ch.plots[0]
pl.gap_width = 55
pl.overlap = -5
for se, c, lab in zip(pl.series, (ABU, NAVY), (("0%\n0/9", "4,7%\n2/43", "10,3%\n4/39", "0%\n0/4"), ("100%\n9/9", "100%\n43/43", "100%\n39/39", "100%\n2/2"))):
    se.format.fill.solid()
    warna(se.format.fill.fore_color, c)
    for i, t in enumerate(lab):  # label per titik agar memakai koma desimal
        d = se.points[i].data_label
        d.text_frame.text = t
        d.position = XL_LABEL_POSITION.OUTSIDE_END
        for q, u in zip(d.text_frame.paragraphs, (20, 16)):
            f = q.runs[0].font
            f.size = Pt(u)
            f.bold = u == 20
kotak(s, 9.0, 1.45, 3.73, 1.4, [("55 dari 55", dict(bold=True, size=26, color=HIJAU)), "aksi yang diizinkan tetap diterima sistem baru"], size=16, pad=.2, isi=TINT)
kotak(s, 9.0, 3.05, 3.73, 1.95, [("Penyebut pemulihan", dict(bold=True, size=17, color=NAVY)), "4 penghapusan pada sistem lama, 2 pada sistem baru. Dua lainnya sudah ditolak karena di luar bidang."], size=16, pad=.2, isi=TINT)
kotak(s, 9.0, 5.2, 3.73, 1.55, [("Batas pemaknaan", dict(bold=True, size=17, color=JINGGA)), "Hasil menunjukkan kemampuan sistem, bukan penurunan kesalahan operasional."], size=16, pad=.2, isi=TINT)

s = slide("isi", "Sistem baru mencegah atau mengembalikan kesalahan", """
Keempat skenario kesalahan menunjukkan dua cara kerja pengendalian.

Pada skenario kedua, staf mencoba mengubah dan menghapus data di luar bidangnya. Sistem baru menolak keempat aksi sebelum data berubah, sedangkan sistem lama meloloskan semuanya.

Pada tiga skenario lain, kesalahan terjadi di dalam bidang staf sendiri sehingga aksinya memang diizinkan. Kesalahan tersebut tetap sampai kepada pembeli pada kedua sistem. Perbedaannya, sistem baru mencatat pelaku dan nilai lama sehingga data dapat dikembalikan.

Contohnya, nominal pembayaran yang keliru menjadi 39,5 juta rupiah dapat dikembalikan menjadi 395 juta rupiah berdasarkan nilai lama pada log aktivitas.
""", 45, ["Tabel 6.17"])
tabel(s, .6, 1.45, [3.9, 3.8, 4.43], [
    ["Skenario kesalahan", "Sistem lama", "Sistem baru"],
    ["**1.** Tim teknis mengisi persentase dan foto yang keliru", "Persentase tetap keliru (95%) dan foto hilang permanen", "Persentase kembali menjadi 100% dan foto dipulihkan"],
    ["**2.** Staf mengubah dan menghapus data di luar bidangnya", "0 dari 4 aksi ditolak dan data berubah", "**4 dari 4 aksi ditolak** dan data tidak berubah"],
    ["**3.** CS keliru mengubah nominal Rp395.000.000", "Hanya nilai baru Rp39.500.000 yang tercatat", "Nilai lama tercatat dan nominal dikembalikan"],
    ["**4.** CS keliru menghapus pembayaran", "Hilang permanen tanpa catatan nominal", "Pembayaran dipulihkan dan totalnya kembali"]],
    size=16, kepala=16, tinggi=[.45, .8, .8, .8, .8])
kotak(s, .6, 5.45, 5.91, 1.3, [("Pencegahan", dict(bold=True, size=18)), "Pada skenario 2, aksi di luar bidang ditolak sebelum data berubah."], isi=NAVY, color=PUTIH, size=16, pad=.25)
kotak(s, 6.82, 5.45, 5.91, 1.3, [("Penelusuran dan pemulihan", dict(bold=True, size=18, color=NAVY)), "Kesalahan di dalam bidang masih sampai kepada pembeli, tetapi data dapat dikembalikan."], isi=TINT, size=16, pad=.25)

s = slide("isi", "Modul efektif pada tiga faktor yang dapat ditangani", """
Efektivitas dinilai dengan menelusuri setiap faktor penyebab sampai ke bukti pengujiannya. Modul dinyatakan efektif bila kebutuhannya lulus pengujian, skenario uji penerimaannya diterima, dan ukuran perbandingannya memenuhi kriteria.

Faktor F2, F3, dan F4 memenuhi ketiga syarat tersebut pada skenario yang diuji. Faktor F1 dan F5 tidak saya nyatakan teratasi oleh modul walaupun pengawas menilainya demikian, karena keduanya bergantung pada kebijakan dan sikap organisasi.

Hasil ini memiliki empat keterbatasan. Pertama, pemisahan tugas baru berlaku pada tingkat bidang, dan pengawas masih merangkap pengelola akun serta pemeriksa log aktivitas. Kedua, log aktivitas hanya disimpan 30 hari. Ketiga, CS masih dapat mengubah foto sesudah perbaikan. Keempat, pemusnahan data pribadi belum mencakup log aktivitas sistem lama.
""", 55, ["Tabel 6.19", "Tabel 6.20"])
tabel(s, .6, 1.45, [.7, 3.2, 1.75, 1.85], [
    ["Kode", "Faktor penyebab", "Kebutuhan", "Simpulan"],
    ["F2", "Satu peran operasional", "KF-01 s.d. KF-04", "Teratasi"],
    ["F3", "*Log* belum lengkap dan penghapusan permanen", "KF-05 s.d. KF-10", "Teratasi"],
    ["F4", "Progres diperbarui pada catatan yang sama", "KF-05 dan KF-07", "Teratasi"],
    ["F1", "Atasan tidak mewajibkan akun per orang", "–", "Rekomendasi kebijakan"],
    ["F5", "Perusahaan mengutamakan fleksibilitas kerja", "–", "Rekomendasi kebijakan"]],
    size=15, kepala=15, tinggi=[.45] + [.72] * 5, tebal_kolom=(0,), warna_sel=lambda i, j, v: HIJAU if v == "Teratasi" else KUNING if v.startswith("Rekom") else None)
kotak(s, .6, 5.75, 7.5, 1.0, "Modul dinyatakan efektif bila kebutuhannya lulus pengujian, skenarionya diterima pengguna, dan ukurannya memenuhi kriteria. Simpulan berlaku pada skenario yang diuji.", isi=TINT, color=NAVY, bold=True, size=15, pad=.25)
kotak(s, 8.4, 1.45, 4.33, 5.3, isi=TINT)
teks(s, 8.65, 1.65, 3.85, .4, "Keterbatasan hasil", size=19, bold=True, color=JINGGA)
teks(s, 8.65, 2.2, 3.85, 4.4, [(t, dict(num=True)) for t in ("Pemisahan tugas berlaku per bidang, dan pengawas merangkap pengelola akun serta pemeriksa *log* aktivitas.", "Masa simpan *log* aktivitas hanya 30 hari, lalu catatan dihapus otomatis.", "CS masih dapat mengubah foto sesudah perbaikan.", "Pemusnahan data pribadi belum mencakup *log* aktivitas sistem lama.")], size=16, gap=10)

# ================= PENUTUP =================
bagian("Penutup")
s = slide("isi", "Kesimpulan menjawab ketiga rumusan masalah", """
Kesimpulan penelitian ini adalah sebagai berikut.

Pertama, pengelolaan aktivitas pengguna lemah pada empat kondisi yang disebabkan lima faktor, yaitu dua faktor sistem, dua faktor prosedur, dan satu faktor organisasi.

Kedua, modul dikembangkan dalam dua inkremen dan kompatibel dengan data serta fungsi lama. Data lama tetap utuh sesudah migrasi dan kasus uji fungsi lama tetap lulus.

Ketiga, modul efektif mengatasi faktor penyebab yang berjenis sistem dan faktor prosedur yang dapat ditopang sistem pada skenario yang diuji. Faktor yang bergantung pada keputusan atasan dan faktor organisasi memerlukan tindak lanjut perusahaan.
""", 45, ["Subbab 7.1"])
for i, (j, t) in enumerate((
    ("Kondisi dan faktor penyebab", "Pengelolaan aktivitas pengguna lemah pada empat kondisi. Penyebabnya adalah dua faktor sistem, dua faktor prosedur, dan satu faktor organisasi."),
    ("Pengembangan modul", "Dua inkremen menghasilkan akun per staf, matriks hak akses, *log* aktivitas untuk 39 pasangan entitas dan operasi, serta pemulihan data. Sebanyak 13.478 baris data lama tetap utuh."),
    ("Efektivitas modul", "Modul efektif mengatasi faktor sistem dan faktor prosedur yang dapat ditopang sistem pada skenario yang diuji. Faktor kebijakan dan organisasi memerlukan tindak lanjut perusahaan."))):
    y = 1.45 + i * 1.8
    ak = i == 2
    kotak(s, .6, y, 12.13, 1.65, isi=NAVY if ak else TINT)
    kotak(s, .9, y + .42, .8, .8, str(i + 1), isi=JINGGA, color=PUTIH, shape=SH.OVAL, size=28, bold=True, align=C, pad=0)
    teks(s, 1.95, y, 2.8, 1.65, j, size=20, bold=True, color=PUTIH if ak else NAVY, anchor=AN.MIDDLE)
    teks(s, 4.95, y, 7.5, 1.65, t, size=17, color=PUTIH if ak else TEKS, anchor=AN.MIDDLE)

s = slide("isi", "Saran bagi perusahaan dan penelitian selanjutnya", """
Bagi PT PodoRukun, saran terpenting adalah mewajibkan akun perorangan, melarang peminjaman akun, dan menonaktifkan akun admin bersama. Tanpa kebijakan ini, log aktivitas hanya menunjukkan akun, bukan orangnya. Jadwal pemeriksaan log aktivitas perlu lebih pendek daripada masa simpan 30 hari. Bila tersedia lebih dari satu pengawas, pengelolaan hak akses dan pemeriksaan log sebaiknya dipisahkan.

Untuk penyempurnaan sistem, akun pengawas terakhir perlu dilindungi, menu Hak Akses perlu disederhanakan, pembatasan foto sesudah perbaikan perlu dipisahkan dari hak ubah keluhan, dan dua cacat bawaan sistem lama perlu diperbaiki. Pencatatan aksi yang ditolak juga dapat dipertimbangkan.

Bagi penelitian selanjutnya, pengujian perlu diperluas pada batas masa simpan, kinerja, dan uji penetrasi. Wawancara dan uji penerimaan perlu melibatkan lebih banyak staf dari ketiga perusahaan, dan efektivitas operasional perlu dinilai sesudah penerapan.
""", 35, ["Subbab 7.2"])
for i, (ik, j, b) in enumerate((
    ("shield", "Kebijakan perusahaan", ["Mewajibkan akun perorangan, melarang peminjaman akun, dan menonaktifkan akun bersama", "Memeriksa *log* aktivitas lebih sering daripada masa simpan 30 hari", "Mempertimbangkan masa simpan yang lebih panjang untuk data pembayaran", "Mencadangkan basis data dan mengarahkan staf sebelum penerapan", "Memisahkan pengelolaan hak akses dari pemeriksaan *log* bila ada lebih dari satu pengawas"]),
    ("tool", "Penyempurnaan sistem", ["Melindungi akun pengawas terakhir", "Menyederhanakan menu Hak Akses", "Memisahkan pembatasan foto sesudah perbaikan dari hak ubah keluhan", "Memperbaiki dua cacat bawaan sistem lama", "Menghentikan pencatatan ke tabel *log* lama dan memusnahkan data pribadi pada catatan lama"]),
    ("search", "Penelitian selanjutnya", ["Menguji batas masa simpan 29, 30, dan 31 hari serta penghapusan otomatis *log*", "Menambah pengujian kinerja dan uji penetrasi", "Melibatkan lebih banyak staf dari ketiga perusahaan pada wawancara dan uji penerimaan", "Menilai efektivitas operasional sesudah penerapan, misalnya jumlah koreksi data dan waktu penelusuran kesalahan"]))):
    x = .6 + i * 4.115
    kotak(s, x, 1.45, 3.9, 5.3, isi=TINT)
    lingkar(s, x + .25, 1.65, .6, ik)
    teks(s, x + 1.0, 1.65, 2.8, .6, j, size=19, bold=True, color=NAVY, anchor=AN.MIDDLE)
    teks(s, x + .25, 2.5, 3.45, 4.1, [(t, dict(num=True)) for t in b], size=15, gap=9)

s = slide("pisah", "Terima kasih", """
Demikian hasil penelitian yang dapat saya sampaikan. Terima kasih atas perhatian Bapak dan Ibu. Saya mengharapkan pertanyaan dan masukan untuk penyempurnaan skripsi ini.

SLIDE CADANGAN YANG DAPAT DIBUKA SAAT TANYA JAWAB
@DAFTAR@

Cara membuka cepat: ketik nomor slide, lalu tekan Enter saat tayangan berjalan.
""", 10, sub="Tanya jawab dan masukan")
teks(s, .7, 5.45, 9.0, .8, [("Muhammad Faidz Agustiawan  |  NIM 235150400111013", dict(size=18, bold=True, color=NAVY)),
                            ("Program Studi Sistem Informasi, Fakultas Ilmu Komputer, Universitas Brawijaya", dict(size=15, color=ABU))], gap=4)
penutup = s

# ================= CADANGAN =================
bagian("Slide cadangan")
s = slide("cad", "Cadangan: perbandingan model proses", """
Model incremental dipilih melalui perbandingan prasyarat setiap model dengan keadaan kasus. Waterfall adalah pembanding terdekat karena kebutuhan sebagian besar sudah jelas. Model tersebut tidak dipilih karena kebutuhan rinci fitur kedua baru ditetapkan setelah fitur pertama dievaluasi.
""", sumber=["Tabel 2.3"])
tabel(s, .6, 1.45, [1.7, 4.7, 4.2, 1.53], [
    ["Model", "Prasyarat menurut sumber", "Keadaan kasus", "Putusan"],
    ["*Waterfall*", "Kebutuhan terdefinisi baik dan stabil; pekerjaan linear", "Kebutuhan rinci fitur kedua menunggu evaluasi fitur pertama", "Kurang sesuai"],
    ["*Prototyping*", "Pelanggan hanya menetapkan tujuan umum", "Kebutuhan relatif jelas; pengguna tidak dapat terlibat berulang", "Kurang sesuai"],
    ["RAD", "Dukungan manajemen, tim khusus, metodologi, dan perangkat", "Satu pengembang tanpa tim khusus", "Kurang sesuai"],
    ["Spiral", "Analisis risiko menggerakkan setiap putaran", "Skala dan risiko tidak menuntut analisis formal", "Kurang sesuai"],
    ["Scrum/XP", "*Product backlog*, *sprint*, dan pemrograman berpasangan", "Tanpa tim dan pemilik produk", "Kurang sesuai"],
    ["*Incremental*", "Kebutuhan awal cukup jelas; berguna saat tenaga terbatas sebelum tenggat", "Satu pengembang, tenggat tetap, dan fitur saling bergantung", "Dipilih"]],
    size=15, kepala=15, tinggi=.72, tebal_kolom=(0,), warna_sel=lambda i, j, v: HIJAU if v == "Dipilih" else None)

for f, j, g, n in (
    ("AS-IS-1", "BPMN *as-is* pelaporan progres", "Gambar 4.1", "Tim teknis memakai akun admin bersama. Menyimpan progres sama dengan menerbitkan karena notifikasi langsung dikirim kepada pembeli. Perubahan progres dan foto tidak tercatat."),
    ("TO-BE-1", "BPMN *to-be* pelaporan progres", "Gambar 4.5", "Tim teknis masuk dengan akun perorangan. Sistem memeriksa hak peran, lalu menyimpan progres beserta catatan log aktivitas. Progres tetap langsung terbit dan tidak ada pemeriksaan oleh orang kedua sesuai keterangan pengawas."),
    ("AS-IS-2", "BPMN *as-is* pencatatan pembayaran", "Gambar 4.2", "CS mencatat pembayaran setelah bagian keuangan mencocokkan bukti dengan mutasi rekening. Log aktivitas hanya menunjuk akun admin."),
    ("TO-BE-2", "BPMN *to-be* pencatatan pembayaran", "Gambar 4.6", "Urutan kerja CS dan keuangan tidak berubah. Perbedaannya adalah akun perorangan, pemeriksaan hak peran, dan catatan log aktivitas yang menunjuk CS pencatat beserta nilai lama dan nilai baru."),
    ("AS-IS-3", "BPMN *as-is* koreksi dan penghapusan data", "Gambar 4.3", "Staf dari bidang mana pun dapat mengubah atau menghapus data. Perubahan menimpa nilai lama dan penghapusan bersifat permanen."),
    ("TO-BE-3", "BPMN *to-be* koreksi dan penghapusan data", "Gambar 4.7", "Staf hanya mengubah atau menghapus data dalam bidangnya. Penghapusan bersifat sementara, dan pengawas dapat memulihkannya selama masa simpan 30 hari.")):
    s = slide("cad", "Cadangan: " + j, n, sumber=[g])
    gambar(s, "BPMN/" + f, .5, 1.3, 12.33, 5.6, j.replace("*", ""), bingkai=False)

s = slide("cad", "Cadangan: diagram *use case*", "Diagram memuat tiga aktor dan sembilan use case. Tim teknis dan CS sama-sama dapat menghapus data dalam bidangnya, sedangkan pengelolaan akun, hak peran, pemulihan, dan log aktivitas hanya dimiliki pengawas.", sumber=["Gambar 4.8"])
gambar(s, "UML/Gambar 4.7 Diagram use case", .6, 1.35, 6.2, 5.5, "Diagram use case dengan tiga aktor dan sembilan use case", bingkai=False)
for i, (j, t) in enumerate((("Tim teknis", "Mencatat dan memperbarui progres, serta menghapus data dalam bidangnya"), ("CS", "Mencatat dan mengubah pembayaran, serta menghapus data dalam bidangnya"), ("Pengawas", "Mengelola akun staf dan hak peran, mengelola data terhapus, serta melihat *log* aktivitas"))):
    kotak(s, 7.3, 1.6 + i * 1.7, 5.43, 1.45, [(j, dict(bold=True, color=NAVY, size=19)), t], size=16, pad=.25)

s = slide("cad", "Cadangan: matriks hak akses usulan", "Matriks ini menjadi acuan pengaturan awal hak akses dan acuan ukuran penolakan aksi di luar hak. Pengawas tidak boleh merangkap peran operasional. Hak membaca log aktivitas dicabut dari direksi dan owner karena log hanya dibaca pengawas. Perubahan hak pada inkremen kedua dirangkum pada Tabel 4.12.", sumber=["Tabel 4.7"])
tabel(s, .6, 1.35, [4.2, 2.1, 1.2, 1.5, 1.53, 1.6], [
    ["Modul dan aksi", "Tim teknis", "CS", "Pengawas", "Direksi, *owner*", "Pembeli"],
    ["Progres dan foto dokumentasi", "B, T", "B", "B", "B", "B (unit miliknya)"],
    ["Pembayaran dan kepemilikan unit", "B", "B, T", "B", "B", "B (miliknya)"],
    ["Klaster, unit, jadwal pembangunan, dan ubah data proyek", "B", "B, T", "B", "B", "B (unit miliknya)"],
    ["Serah terima dan retensi", "B; T foto sesudah perbaikan", "B, T", "B", "B", "B (miliknya); keluhan dan tanggapan"],
    ["Proyek baru", "–", "–", "Buat dan hapus", "–", "–"],
    ["Akun pembeli", "–", "T", "T", "–", "–"],
    ["Akun staf dan peran", "–", "–", "T", "–", "–"],
    ["*Log* aktivitas: baca", "–", "–", "B", "–", "–"],
    ["*Log* aktivitas: ubah atau hapus", "–", "–", "–", "–", "–"]],
    size=14, kepala=14, tinggi=[.45, .42, .42, .55, .78, .42, .42, .42, .42, .42], rata=[Kr, C, C, C, C, C], tebal_kolom=(0,))
teks(s, .6, 6.3, 12.1, .5, "B = baca; T = buat, ubah, dan hapus; – = tidak boleh. Pemulihan, pemusnahan, dan pengubahan masa simpan data terhapus hanya dimiliki pengawas (Tabel 4.12).", size=14, color=ABU)

s = slide("cad", "Cadangan: alur satu aksi pengubah data", """
Slide ini meringkas diagram sekuens pada Gambar 5.2 dan Gambar 5.8. Pemeriksaan hak dilakukan sebelum aksi berjalan. Perubahan data dan catatan log aktivitas berada dalam satu transaksi. Trigger pr_catat_aktivitas menulis catatan ke tabel activity_logs dan menyalin baris terhapus ke tabel deleted_records. Bila salah satu langkah gagal, seluruh transaksi dibatalkan.
""", sumber=["Gambar 5.2", "Gambar 5.8"])
for i, (j, t) in enumerate((("Permintaan", "Staf menjalankan aksi dengan akun perorangan"), ("Periksa hak", "*authorizeFeature* memeriksa peran, fitur, dan aksi"), ("Lingkup data", "*getTenantScope* membatasi data per perusahaan"), ("Ubah data", "Rute lama mengubah atau menghapus baris data"), ("Catat", "*Trigger* menulis *log* dan menyalin baris terhapus ke arsip"), ("Simpan", "Data dan catatannya tersimpan bersama"))):
    x = .6 + i * 2.06
    kotak(s, x, 1.7, 1.83, 2.6, [(str(i + 1), dict(size=28, bold=True, color=JINGGA)), (j, dict(size=17, bold=True, color=NAVY)), t], size=14, pad=.13, anchor=AN.TOP)
    if i:
        panah(s, x - .23, 3.0, x, 3.0)
kotak(s, 2.66, 4.95, 3.89, 1.5, [("Tidak berhak", dict(bold=True, size=18, color=JINGGA)), "Sistem menjawab kode 403 dan data tidak berubah"], size=16, pad=.25)
kotak(s, 6.78, 4.95, 5.95, 1.5, [("Salah satu langkah gagal", dict(bold=True, size=18, color=JINGGA)), "Seluruh transaksi dibatalkan sehingga tidak ada perubahan tanpa catatan (KNF-02)"], size=16, pad=.25)
panah(s, 3.575, 4.3, 3.575, 4.95)
panah(s, 9.755, 4.3, 9.755, 4.95)

s = slide("cad", "Cadangan: bukti kebutuhan nonfungsional", "Kebutuhan nonfungsional dikelompokkan menurut sifatnya, yaitu keamanan, keandalan, dan kompatibilitas. Setiap kebutuhan dibuktikan melalui kasus uji, pengukuran perbandingan, atau pembandingan data sebelum dan sesudah migrasi. Pada KNF-05, keutuhan data terpenuhi, sedangkan penggantian akun lama menunggu penerapan di perusahaan.", sumber=["Tabel 4.23", "Tabel 6.20"])
tabel(s, .6, 1.45, [1.1, 1.75, 3.65, 3.3, 2.33], [
    ["Kode", "Sifat", "Kebutuhan", "Bukti", "Hasil"],
    ["KNF-01", "Keamanan", "Keterlacakan: setiap aksi tercatat atas akun perorangan", "Ukuran keterlacakan (Tabel 6.16) dan kasus uji cakupan (Tabel 6.13)", "Terpenuhi pada aksi yang diuji"],
    ["KNF-02", "Keandalan", "Aman saat galat: perubahan dan catatannya satu transaksi", "KU-64", "Terpenuhi"],
    ["KNF-03", "Kompatibilitas", "Tanpa regresi: fungsi lama tetap berjalan", "KU-14, KU-15, KU-39 sampai KU-43, dan regresi 509 kasus uji inkremen 1", "Terpenuhi"],
    ["KNF-04", "Kompatibilitas", "Aplikasi pembeli tetap kompatibel", "KU-15, KU-39, KU-40, dan KU-56", "Terpenuhi"],
    ["KNF-05", "Kompatibilitas", "Data lama tetap utuh", "Tabel 5.4 dan Tabel 5.9", "Keutuhan data terpenuhi; penggantian akun menunggu penerapan"],
    ["KNF-06", "Keamanan", "Isi *log* diminimalkan", "KU-51 dan PG-15", "Terpenuhi"]],
    size=14, kepala=14, tinggi=[.45, .8, .7, .8, .7, .85, .6], tebal_kolom=(0,))

s = slide("cad", "Cadangan: pengujian *white box* jalur dasar", """
Contoh pada fungsi F1, graf alir memiliki 8 simpul, 10 sisi, dan 3 simpul predikat. V(G) = E - N + 2 = 10 - 8 + 2 = 4. Pemeriksaan dengan P + 1 = 3 + 1 = 4 menghasilkan nilai yang sama. Dengan demikian, F1 memiliki 4 jalur independen dan 4 kasus uji.

Kode F1 sampai F10 pada slide ini adalah kode fungsi, bukan kode faktor penyebab.
""", sumber=["Tabel 6.2", "Tabel 6.10"])
gambar(s, "Graf/Gambar 6.1 ", .6, 1.4, 2.9, 4.4, "Graf alir fungsi authorizeFeature", bingkai=False)
teks(s, .6, 5.9, 3.3, .95, [("F1 *authorizeFeature*", dict(bold=True, color=NAVY)), "V(G) = 10 – 8 + 2 = 4", "V(G) = 3 + 1 = 4"], size=15, gap=1)
tabel(s, 4.2, 1.35, [.8, 3.13, .7, .7, .7, .9, .85, .75], [["Kode", "Fungsi", "N", "E", "P", "V(G)", "Kasus", "Lulus"]] + [[a, b] + [str(v) for v in c] for a, b, c in (
    ("F1", "authorizeFeature", (8, 10, 3, 4, 4, 4)), ("F2", "hasPermission", (9, 12, 4, 5, 5, 5)), ("F3", "getTenantScope", (32, 48, 17, 18, 18, 18)),
    ("F4", "normalizeFeature", (6, 7, 2, 3, 3, 3)), ("F5", "applyParentRule", (10, 13, 4, 5, 5, 5)), ("F6", "uploadPermissionPairs", (15, 21, 7, 8, 8, 8)),
    ("F7", "pr_catat_aktivitas", (19, 26, 8, 9, 9, 9)), ("F8", "authorize", (4, 5, 2, 3, 3, 3)), ("F9", "ambilKelompok", (7, 8, 2, 3, 3, 3)),
    ("F10", "pulihkan", (16, 21, 6, 7, 7, 7)))] + [["", "**Jumlah**", "", "", "", "", "**65**", "**65**"]],
    size=14, kepala=14, tinggi=.415, rata=[Kr, Kr, Kn, Kn, Kn, Kn, Kn, Kn], tebal_kolom=(0,))
teks(s, 4.2, 6.5, 8.5, .35, "N = simpul; E = sisi; P = simpul predikat; V(G) = kompleksitas siklomatis.", size=14, color=ABU)

s = slide("cad", "Cadangan: temuan pengujian dan perbaikannya", """
Pada inkremen kedua, penyusunan ulang pr_catat_aktivitas bukan cacat, melainkan perbaikan struktur kode agar setiap jalur dapat diuji.

Dua cacat sistem lama juga ditemukan dan sengaja tidak diperbaiki agar perilaku fungsi lama tidak berubah. Cacat pertama adalah galat 500 saat kepemilikan unit dibuat tanpa tanggal pembelian. Cacat kedua adalah tahap dan persentase progres yang kembali ke nilai bawaan bila hanya sebagian isian dikirim. Panel admin selalu mengirim isian lengkap sehingga cacat kedua tidak terpicu pada pemakaian biasa.
""", sumber=["Subbab 6.1.4", "Subbab 6.2.4"])
tabel(s, .6, 1.35, [1.2, 4.9, 6.03], [
    ["Inkremen", "Temuan", "Perbaikan"],
    ["1", "Daftar unit kosong saat hak lihat pembayaran dimatikan", "Status terjual diambil dari data unit dan bagian layar dimuat terpisah"],
    ["1", "Unggah berkas selalu ditolak", "Skema isian dihapus dan hak diperiksa menurut jenis unggahan"],
    ["2", "Permintaan pengubah data tertahan", "Transaksi disimpan saat penanganan selesai atau respons mulai dikirim"],
    ["2", "Perubahan status jadwal tidak tercatat", "Kolom status jadwal ditambahkan ke pencatatan"],
    ["2", "Ringkasan perubahan pada menu Log Aktivitas tidak bermakna", "Ringkasan diganti dengan daftar kolom yang berubah"]], size=15, kepala=15, tinggi=.55, rata=[C, Kr, Kr])
gambar(s, "Terminal/Eksekusi seluruh", .6, 4.9, 4.8, 1.9, "Hasil eksekusi seluruh kasus uji di terminal, 598 lulus")
kotak(s, 5.65, 4.9, 7.08, 1.9, [("Cacat sistem lama yang tidak diperbaiki", dict(bold=True, color=JINGGA, size=17)), "Galat 500 saat kepemilikan dibuat tanpa tanggal pembelian, serta progres kembali ke nilai bawaan bila isian dikirim sebagian. Keduanya dibiarkan agar perilaku fungsi lama tidak berubah."], size=15, pad=.25, isi=TINT)

s = slide("cad", "Cadangan: rumus empat ukuran perbandingan", """
Ukuran dan kriteria 100 persen merupakan operasionalisasi peneliti, bukan angka baku dari NIST. Setiap ukuran diturunkan dari tujuan kontrol, yaitu IA-2 dan AU-3 untuk keterlacakan, AC-6 untuk penolakan, dan AU-3 untuk cakupan.

Penyebut pemulihan berbeda, yaitu 4 pada sistem lama dan 2 pada sistem baru, karena dua penghapusan di luar bidang ditolak oleh sistem baru sehingga tidak ada data yang perlu dipulihkan.

Bila sembilan operasi pulihkan tidak dihitung, cakupan sistem lama menjadi 4 dari 30 atau 13,3 persen.
""", sumber=["Tabel 3.5", "Tabel 3.6", "Subbab 6.4.3"])
tabel(s, .6, 1.45, [2.4, 5.2, 2.5, 1.0, 1.03], [
    ["Ukuran", "Perhitungan", "Dasar", "Lama", "Baru"],
    ["Keterlacakan tindakan ke orang", "Aksi tercatat atas identitas perorangan ÷ seluruh aksi tulis, hapus, dan pulihkan", "NIST IA-2 dan AU-3", "0/9", "9/9"],
    ["Penolakan aksi di luar hak", "Aksi terlarang yang ditolak ÷ seluruh aksi terlarang menurut matriks", "NIST AC-6; ASVS 4.1.3 dan 4.2.1", "2/43", "43/43"],
    ["Cakupan *log* aktivitas", "Pasangan dengan catatan lengkap ÷ seluruh pasangan entitas dan operasi", "NIST AU-3; ASVS 7.1.4", "4/39", "39/39"],
    ["Pemulihan penghapusan", "Penghapusan yang pulih utuh ÷ seluruh penghapusan dalam masa simpan", "Penghapusan sementara dan kebutuhan pengawas", "0/4", "2/2"]], size=15, kepala=15, tinggi=[.45] + [.75] * 4, rata=[Kr, Kr, Kr, Kn, Kn], tebal_kolom=(0,))
kotak(s, .6, 5.2, 5.91, 1.5, [("Penyebut pemulihan berbeda", dict(bold=True, color=NAVY, size=17)), "Dua penghapusan di luar bidang ditolak sistem baru sehingga tidak ada data yang perlu dipulihkan."], size=15, pad=.25, isi=TINT)
kotak(s, 6.82, 5.2, 5.91, 1.5, [("Acuan penolakan", dict(bold=True, color=NAVY, size=17)), "Nilai 100% dihitung terhadap Tabel 4.7. Dengan pengaturan awal Tabel 5.1, nilainya 43/45 atau 95,6%."], size=15, pad=.25, isi=TINT)

s = slide("cad", "Cadangan: penelitian pendukung keputusan rancangan", "Penelitian terdahulu dipakai sebagai dasar lima keputusan rancangan, yaitu akun per staf, pembatasan fitur per peran, log aktivitas, pemulihan data terhapus, dan pengembangan pada sistem berjalan.", sumber=["Tabel 2.1"])
tabel(s, .6, 1.4, [2.35, 4.4, 5.38], [
    ["Keputusan rancangan", "Penelitian pendukung", "Temuan yang dipakai"],
    ["Akun per staf", "Moh, et al. (2024); Song, et al. (2019)", "Berbagi akun lazim terjadi dan membuat pelaku suatu aksi sulit dipastikan"],
    ["Pembatasan fitur per peran", "Renaud, et al. (2024); Groll, Fuchs dan Pernul (2025); Kim, et al. (2025); Padayachee (2016)", "Pelatihan saja tidak cukup; pemisahan tugas dan hak minimum dinilai efektif"],
    ["*Log* aktivitas", "Ullah, et al. (2024); Adler-Milstein, et al. (2020)", "Tanpa *log*, perubahan dan penghapusan data tidak dapat ditelusuri ke pelakunya"],
    ["Pemulihan data terhapus", "Marco-Pérez, et al. (2026); Song, et al. (2019)", "Penghapusan logis membuat data masih dapat dipulihkan dan dibatalkan"],
    ["Pengembangan pada sistem berjalan", "Ayala-Rivera, et al. (2024)", "Kendali dapat disisipkan ke rancangan sistem yang sudah ada"]],
    size=15, kepala=15, tinggi=[.5, .85, 1.05, .85, .85, .85], tebal_kolom=(0,))

s = slide("cad", "Cadangan: proses *as-is* dan *to-be* setiap proses", "Tabel ini merinci perbandingan pada slide 10 untuk setiap proses. Diagram BPMN lengkapnya tersedia pada slide 25 sampai 30.", sumber=["Tabel 4.15"])
tabel(s, .6, 1.45, [2.1, 3.9, 5.1, 1.03], [
    ["Proses", "*As-is*", "*To-be*", "Masalah"],
    ["Semua proses", "Staf masuk dengan akun admin bersama", "Setiap staf masuk dengan akun perorangan; sistem memeriksa hak peran pada setiap aksi, lalu menolak aksi di luar hak", "M1"],
    ["Pelaporan progres", "Progres diperbarui dengan menimpa catatan yang sama tanpa *log* aktivitas", "Setiap perubahan tercatat dengan nilai lama dan nilai baru pada *log* aktivitas; progres tetap langsung terbit", "M1, M2"],
    ["Pencatatan pembayaran", "Dicatat melalui akun admin bersama; *log* aktivitas atas nama akun tanpa nilai lama", "Dicatat CS setelah dicocokkan keuangan; *log* aktivitas mencatat orang, nilai lama, dan nilai baru", "M1, M2"],
    ["Koreksi dan penghapusan", "Staf mana pun mengubah atau menghapus secara permanen", "Staf mengubah atau menghapus data dalam bidangnya; perubahan tercatat; penghapusan bersifat sementara dan dapat dipulihkan pengawas selama 30 hari", "M1, M2"]],
    size=14, kepala=14, tinggi=[.5, 1.0, 1.1, 1.1, 1.3], rata=[Kr, Kr, Kr, C], tebal_kolom=(0,))

s = slide("cad", "Cadangan: menu Hak Akses secara utuh", "Tangkapan layar utuh memuat 13 fitur dengan pengaturan awal hak tim teknis dan CS.", sumber=["Gambar 5.5"])
gambar(s, "Layar/Gambar 5.5", .6, 1.35, 12.13, 5.5, "Menu Hak Akses secara utuh dengan pengaturan awal hak tim teknis dan CS")

s = slide("cad", "Cadangan: penilaian pengawas atas faktor penyebab", """
Sesudah skenario uji penerimaan dijalankan, pengawas menilai bahwa seluruh kondisi dan faktor penyebab sudah teratasi. Keterangan ditulis ulang dari jawaban pengawas tanpa mengubah maknanya.

Penilaian atas F1 dan F5 tidak dihitung sebagai bukti efektivitas modul. Pada F1, pengawas menyampaikan bahwa perusahaan bersedia mewajibkan akun perorangan, tetapi kewajiban tersebut belum berjalan saat penelitian dilakukan. Penilaian pengawas hanya melengkapi bukti pengujian karena pengawas juga menjadi narasumber wawancara dan penilai setiap inkremen, dan pertanyaan penilaian menyebutkan kemampuan sistem sehingga dapat mengarahkan jawaban.
""", sumber=["Tabel 6.15"])
tabel(s, .6, 1.4, [.7, 4.8, 1.3, 5.33], [
    ["Kode", "Kondisi atau faktor penyebab", "Penilaian", "Keterangan pengawas"],
    ["T1", "Tindakan tidak dapat dikaitkan dengan orang", "Teratasi", "*Log* aktivitas sudah mencatat semuanya"],
    ["T2", "Pembagian tugas antarbidang tidak ditegakkan sistem", "Teratasi", "Fitur hak akses sudah dapat membatasi fitur setiap bidang"],
    ["T3", "Riwayat perubahan dan penghapusan data hilang", "Teratasi", "Nilai sebelum dan sesudah perubahan dapat dilihat"],
    ["T4", "Kesalahan baru disadari beberapa hari kemudian, sedangkan data terhapus tidak dapat dikembalikan", "Teratasi", "Masa simpan sudah cukup dan dapat diubah"],
    ["F1", "Atasan tidak mewajibkan akun per orang", "Teratasi", "Akan diterapkan pada bulan berikutnya sesudah pengarahan kepada staf"],
    ["F2", "Rancangan hak akses hanya mengenal satu peran operasional", "Teratasi", "Peran baru sudah dapat menggantikan peran admin bersama"],
    ["F3", "*Log* aktivitas belum lengkap dan penghapusan bersifat permanen", "Teratasi", "Sudah memenuhi kebutuhan penelusuran"],
    ["F4", "Progres diperbarui dengan mengubah catatan yang sama", "Teratasi", "Penyimpanan nilai sebelumnya pada *log* aktivitas sudah cukup"],
    ["F5", "Perusahaan mengutamakan fleksibilitas kerja dan belum merasakan kerugian", "Teratasi", "Keleluasaan kerja staf masih terjaga"]],
    size=14, kepala=14, tinggi=[.42, .46, .46, .46, .56, .56, .56, .56, .46, .56], rata=[C, Kr, C, Kr], tebal_kolom=(0,),
    warna_sel=lambda i, j, v: HIJAU if v == "Teratasi" else None)
teks(s, .6, 6.6, 12.1, .3, "Penilaian atas F1 dan F5 tidak dihitung sebagai bukti efektivitas modul; keduanya dijawab dengan rekomendasi kebijakan.", size=13, color=ABU, anchor=AN.MIDDLE)

s = slide("cad", "Cadangan: kelengkapan *log* aktivitas sistem lama", """
Dari 39 pasangan entitas dan operasi, sistem lama hanya mencatat 9 pasangan, dan hanya 4 di antaranya yang lengkap. Empat catatan yang lengkap adalah pembuatan kepemilikan unit, pembuatan pembayaran, pembuatan akun staf, dan penonaktifan akun staf.

Lima catatan lain tidak lengkap. Perubahan pembayaran hanya memuat nilai baru, perubahan kepemilikan unit dan akun staf hanya memuat nama kolom, sedangkan penghapusan pembayaran dan kepemilikan unit tidak memuat isi data yang dihapus. Progres, foto, dan jadwal pembangunan tidak tercatat pada operasi apa pun.

Penilaian sistem lama dibuat longgar karena akun admin bersama tetap dihitung sebagai pelaku, sehingga 10,3 persen adalah batas atas. Tanpa sembilan operasi pulihkan, cakupan sistem lama menjadi 4 dari 30 atau 13,3 persen, dan simpulan perbandingan tidak berubah.
""", sumber=["Tabel 6.18"])
tabel(s, .6, 1.45, [2.3, 2.1, 2.6, 2.7, 2.43], [
    ["Operasi", "Jumlah pasangan", "Tercatat di sistem lama", "Lengkap di sistem lama", "Lengkap di sistem baru"],
    ["Buat", "10", "3", "3", "10"],
    ["Ubah", "10", "3", "0", "10"],
    ["Hapus", "10", "3", "1", "10"],
    ["Pulihkan", "9", "0", "0", "9"],
    ["**Jumlah**", "**39**", "**9**", "**4**", "**39**"]],
    size=16, kepala=15, tinggi=[.7, .55, .55, .55, .55, .6], rata=[Kr, C, C, C, C], tebal_kolom=(0,))
kotak(s, .6, 5.35, 5.91, 1.4, [("Empat catatan lengkap", dict(bold=True, color=NAVY, size=17)), "Pembuatan kepemilikan unit, pembayaran, dan akun staf, serta penonaktifan akun staf."], size=15, pad=.25, isi=TINT)
kotak(s, 6.82, 5.35, 5.91, 1.4, [("Batas atas sistem lama", dict(bold=True, color=JINGGA, size=17)), "4/39 = 10,3%. Tanpa sembilan operasi pulihkan, nilainya 4/30 = 13,3%."], size=15, pad=.25, isi=TINT)

# daftar nomor slide cadangan pada catatan slide penutup
daftar = [f"Slide {i}  {x.shapes.title.text_frame.text.replace('Cadangan: ', '')}" for i, x in enumerate(prs.slides, 1) if x.shapes.title.text_frame.text.startswith("Cadangan")]
tf = penutup.notes_slide.notes_text_frame
tf.text = tf.text.replace("@DAFTAR@", "\n".join(daftar))
