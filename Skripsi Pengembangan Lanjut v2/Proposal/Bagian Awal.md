# BAGIAN AWAL SKRIPSI

<!--
Draf 1, 19 Desember 2026. Dirakit oleh Alat/rakit_skripsi.py di antara sampul dan Daftar Isi. Halaman Persetujuan dipakai untuk
pendaftaran seminar hasil dan ujian; sesudah lulus diganti Pengesahan (Panduan 3.3.3). Nama dan NIP/NIK pembimbing dari
Dokumen/Form Persetujuan Dospem - Pengambilan Data.pdf. Penanda [SESUAIKAN ...] hanya dapat diisi penulis.
-->

## PRAKATA

Puji syukur penulis panjatkan ke hadirat Tuhan Yang Maha Esa karena atas rahmat-Nya skripsi yang berjudul "Pengembangan Lanjut Modul Pengelolaan Aktivitas Pengguna pada Sistem Informasi Progres Konstruksi PT PodoRukun Menggunakan Model *Incremental*" dapat diselesaikan. Skripsi ini disusun untuk memenuhi sebagian persyaratan memperoleh gelar Sarjana Komputer pada Program Studi Sistem Informasi, Fakultas Ilmu Komputer, Universitas Brawijaya.

Penyusunan skripsi ini tidak terlepas dari bantuan berbagai pihak. Oleh karena itu, penulis menyampaikan terima kasih kepada pihak-pihak berikut.

1. Dr. Mahrus Ali, S.Kom., M.Kom. selaku Dosen Pembimbing 1 yang telah memberikan bimbingan dan arahan selama penelitian.
2. Faizatul Amalia, S.Pd., M.Pd. selaku Dosen Pembimbing 2 yang telah memberikan bimbingan dan masukan terhadap penulisan skripsi ini.
3. [SESUAIKAN: nama dan gelar] selaku Ketua Departemen Sistem Informasi, Fakultas Ilmu Komputer, Universitas Brawijaya.
4. Pengawas beserta staf tim teknis dan CS PT PodoRukun yang telah meluangkan waktu untuk wawancara, evaluasi inkremen, dan uji penerimaan.
5. Keluarga penulis yang senantiasa memberikan doa dan dukungan.
6. [SESUAIKAN: pihak lain yang ingin disebutkan, atau hapus butir ini].

Penulis menyadari bahwa skripsi ini memiliki keterbatasan. Kritik dan saran yang membangun penulis harapkan untuk pengembangan penelitian selanjutnya.

## ABSTRAK

PodoRukun Track adalah sistem informasi progres konstruksi yang dipakai tiga anak perusahaan PT PodoRukun. Pengelolaan aktivitas pengguna pada sistem tersebut lemah. Satu akun admin dipakai bersama oleh beberapa staf, sedangkan perubahan dan penghapusan data tidak dapat ditelusuri maupun dipulihkan. Penelitian ini bertujuan mengidentifikasi faktor penyebab kelemahan tersebut, mengembangkan modul pengelolaan aktivitas pengguna, dan mengukur efektivitasnya. Data dikumpulkan melalui wawancara dengan pengawas serta penelaahan basis data dan kode sistem, lalu dianalisis secara tematik. Modul dikembangkan dengan model *incremental* dalam dua inkremen. Inkremen pertama menghasilkan akun per staf dan matriks hak akses, sedangkan inkremen kedua menghasilkan *log* aktivitas, penghapusan sementara, dan pemulihan data. Evaluasi dilakukan dengan pengujian *white box* dan *black box*, uji penerimaan, serta perbandingan sistem sebelum dan sesudah pengembangan di lingkungan uji. Analisis menemukan lima faktor penyebab yang berasal dari sistem, prosedur, dan organisasi. Seluruh 598 kasus uji lulus sesudah cacat yang ditemukan diperbaiki. Uji penerimaan dengan 33 skenario menghasilkan tingkat penerimaan 72,7% pada pelaksanaan pertama dan 100% sesudah sembilan skenario diuji ulang. Pada perbandingan, keterlacakan tindakan ke orang, penolakan aksi di luar hak, cakupan *log* aktivitas, dan pemulihan penghapusan mencapai 100%, sedangkan nilai sistem lama berada pada rentang 0% sampai 10,3%. Nilai rendah tersebut berasal dari struktur sistem lama, dan penelitian ini belum mengukur penurunan kesalahan operasional. Hasil tersebut menunjukkan bahwa modul efektif mengatasi faktor penyebab yang berjenis sistem dan faktor prosedur yang dapat ditopang sistem pada skenario yang diuji. Faktor prosedur yang bergantung pada keputusan atasan dan faktor organisasi memerlukan tindak lanjut perusahaan, terutama kewajiban satu akun untuk satu staf dan pemeriksaan *log* aktivitas secara berkala.

Kata kunci: kendali akses berbasis peran, *log* aktivitas, pemulihan data, pengembangan lanjut sistem informasi, model *incremental*, uji penerimaan

## ABSTRACT

*PodoRukun Track is a construction progress information system used by three subsidiaries of PT PodoRukun. User activity management in the system was weak. Several staff members shared one admin account, while data changes and deletions could be neither traced nor recovered. This study aimed to identify the causes of this weakness, develop a user activity management module, and measure its effectiveness. Data were collected through interviews with the company supervisor and an examination of the database and source code, and were then analyzed thematically. The module was developed using the incremental model in two increments. The first increment produced individual staff accounts and an access rights matrix, while the second produced activity logs, temporary deletion, and data recovery. The evaluation consisted of white box and black box testing, user acceptance testing, and a comparison of the system before and after development in a test environment. The analysis found five causes originating from the system, procedures, and the organization. All 598 test cases passed after the defects found had been fixed. Acceptance testing with 33 scenarios yielded an acceptance rate of 72.7% in the first run and 100% after nine scenarios were retested. In the comparison, the traceability of actions to individuals, the rejection of unauthorized actions, activity log coverage, and deletion recovery all reached 100%, whereas the old system scored between 0% and 10.3%. These low scores stemmed from the structure of the old system, and this study has not measured any reduction in operational errors. These results show that the module effectively addressed the system causes and the procedural cause that the system can support within the tested scenarios. The procedural cause that depends on management decisions and the organizational cause require follow-up by the company, particularly a one-account-per-staff rule and periodic reviews of the activity log.*

*Keywords: role-based access control, activity log, data recovery, information system enhancement, incremental model, user acceptance testing*
