# Naskah Presentasi P1 – Pengumpulan dan Pengolahan Data

Pasangan berkas: `P1 - Pengumpulan dan Pengolahan Data.pptx` (12 slide). Naskah yang sama juga dimuat sebagai catatan pembicara di setiap slide.

Durasi sasaran: 12–15 menit, sekitar satu menit per slide. Bagian bertanda *[opsional]* boleh dilewati bila waktu sempit. Jangan membaca naskah kata demi kata; pegang kalimat kuncinya saja.

---

## Slide 1 – Judul

Assalamualaikum warahmatullahi wabarakatuh. Selamat siang, Bapak dan Ibu.

Pada kesempatan ini saya menyampaikan kemajuan skripsi saya yang berjudul Pengembangan Lanjut Modul Pengelolaan Aktivitas Pengguna pada Sistem Informasi Progres Konstruksi PT PodoRukun Menggunakan Model Incremental.

Sesuai syarat P1, presentasi ini berfokus pada pengumpulan dan pengolahan data, yang di skripsi saya dituangkan dalam Bab 4 Analisis Kebutuhan. Bab 4 ini menjawab rumusan masalah pertama, yaitu kondisi sistem saat ini beserta faktor penyebabnya. Saya akan menjelaskan dari mana data diperoleh, bagaimana data diolah, bagaimana data dimaknai menjadi masalah penelitian, serta alasan pemilihan setiap pendekatannya.

## Slide 2 – Dua masalah

Penelitian ini berangkat dari dua masalah pada sistem yang sudah berjalan.

Masalah pertama, satu akun admin dipakai bersama oleh empat orang di setiap perusahaan, yaitu satu CS dan tiga tim teknis. Akibatnya, pembagian tugas tidak ditegakkan oleh sistem dan tindakan tidak dapat ditelusuri ke orang. Buktinya, 988 dari 1.001 catatan log, atau 99 persen, tercatat atas nama akun admin.

Masalah kedua, perubahan dan penghapusan data tidak tertelusur. Perubahan tidak menyimpan nilai lama, penghapusan bersifat permanen, dan pencatatan log tidak dijamin terjadi; bila pencatatan gagal, perubahan data tetap tersimpan tanpa jejak. Sebanyak 236 dari 410 progres, atau 58 persen, pernah diubah tanpa jejak nilai lamanya.

Sebagai catatan, sejak arah penelitian disetujui pada 6 Oktober, masalah ketiga tentang progres yang terbit tanpa pemeriksaan saya keluarkan karena perusahaan tidak menghendaki pemeriksaan oleh orang kedua. Perusahaan menilai pemeriksaan tersebut menambah waktu dan sumber daya. Karena itu, penelitian ini kini memuat dua masalah dan dua inkremen.

Slide-slide berikutnya menjelaskan bagaimana kedua masalah ini ditemukan dan dibuktikan.

## Slide 3 – Dua jalur pengambilan data

Data saya ambil melalui dua jalur yang saling melengkapi.

Jalur pertama adalah bukti sistem, berupa data sekunder: salinan basis data per 12 Oktober 2026 serta kode sumber dan dokumen sistem. Salinan tersebut dianonimkan dan hanya dipakai di lingkungan uji, sedangkan skrip Python hanya mencetak angka agregat sehingga tidak ada data pribadi yang ditampilkan.

Jalur kedua adalah wawancara, berupa data primer, dengan pengawas sebagai narasumber. Wawancara dilakukan dua kali: kunjungan pertama pada 21 sampai 23 Oktober untuk mengonfirmasi kondisi yang berjalan, dengan kode jawaban A1 sampai A6, dan wawancara lanjutan pada 26 Oktober untuk membahas rancangan usulan, dengan kode A7.

Urutannya bisa dilihat di garis waktu: arah penelitian disetujui 6 Oktober, salinan basis data diambil 12 Oktober, lalu dua kali wawancara.

## Slide 4 – Metode wawancara dan triangulasi

Narasumber saya hanya satu, yaitu pengawas. Alasannya, pengawas adalah pemegang satu-satunya akun super_admin, mengawasi ketiga anak perusahaan, dan memantau log aktivitas. Menurut Dumas dan kawan-kawan, pakar domain dalam penemuan proses bisa berupa pelaksana, pemilik proses, atau manajer yang mengoordinasi pelaksana, dan pengawas masuk dalam kategori tersebut.

Metode wawancaranya interview-based discovery, salah satu dari tiga kelas metode penemuan proses menurut Dumas, yaitu berbasis bukti, berbasis wawancara, dan berbasis lokakarya. Penelusurannya memakai arah maju, dari pemicu seperti pekerjaan lapangan dan bukti bayar sampai data tampil kepada pembeli. Instrumennya semi-terstruktur: daftar pertanyaan di Lampiran A ditambah kolom catatan bebas.

Karena hanya ada satu narasumber, bias satu sudut pandang saya kurangi dengan triangulasi. Keterangan narasumber dicocokkan dengan dua bukti yang tidak bergantung pada ingatannya, yaitu basis data dan kode sumber.

*[opsional]* Observasi dan kuesioner tidak dipakai. Metode berbasis bukti sudah diwakili oleh penelaahan basis data dan kode, yang lebih objektif. Kuesioner tidak cocok untuk penemuan proses dan penggunanya hanya 12 staf, sedangkan observasi terkendala waktu kunjungan.

## Slide 5 – Contoh triangulasi

Berikut contoh konkret penerapan triangulasi.

Contoh pertama adalah klaim bahwa satu akun admin dipakai empat orang. Pengawas menyatakannya langsung pada A1.1 dan A4.1. Basis data menunjukkan hanya tiga akun operasional yang mengisi 398 dari 410 progres, padahal penggunanya dua belas orang. Kode menunjukkan sistem hanya mengenal lima peran tanpa identitas per staf. Ketiga sumber menunjuk hal yang sama, sehingga klaim ini berstatus fakta.

Contoh kedua adalah klaim bahwa atasan tidak mewajibkan akun per orang. Pengawas menyatakannya pada A1.4, tetapi basis data dan kode tidak memuat apa pun yang dapat mengonfirmasi atau membantahnya. Karena itu, klaim ini tetap berstatus indikasi.

Jadi, triangulasi di sini bukan sekadar mencocokkan. Begitu satu klaim tidak dapat dicek silang, statusnya turun menjadi indikasi dan tidak dipaksa menjadi fakta.

## Slide 6 – Pengolahan data kuantitatif

Dari sisi basis data, skrip Python menghasilkan empat angka utama.

Pertama, 99 persen catatan log tercatat atas nama akun admin bersama. Kedua, 58 persen progres pernah diubah tanpa jejak nilai lama. Ketiga, 74 penghapusan pembayaran bersifat permanen. Keempat, 261 perubahan pembayaran tidak menyimpan nilai lama.

Dua angka terakhir saya bandingkan dengan salinan 29 Agustus: penghapusan permanen naik dari 43 menjadi 74, dan perubahan tanpa nilai lama naik dari 141 menjadi 261. Artinya, bukti yang hilang terus bertambah.

Ada pola lain. Dari 37 penghapusan yang waktu pencatatannya diketahui, 31 terjadi kurang dari sehari setelah data dicatat. Pola seperti ini saya catat sebagai indikasi, bukan fakta kesalahan, karena penyebabnya tidak dapat dipastikan. Menurut pengawas, kemungkinan besar berasal dari uji coba atau salah input.

## Slide 7 – Analisis tematik: dari jawaban wawancara ke tema

Jawaban wawancara saya olah dengan analisis tematik menurut Braun dan Clarke tahun 2006. Alurnya terlihat pada empat kolom di slide ini.

Pertama, jawaban pengawas pada Lampiran A saya baca berulang kali. Kedua, setiap jawaban diberi kode. Kode awal saya siapkan dari empat kendali di Bab 2, yaitu identitas unik, pemisahan tugas, hak minimum, dan pencatatan kejadian. Bila ada jawaban yang tidak cocok dengan kode awal, saya membuat kode baru. Dengan cara ini muncul tiga kode baru, yaitu kebijakan akun dari atasan, kebutuhan pemulihan, dan pengutamaan fleksibilitas kerja. Ketiga, kode yang serupa dikelompokkan menjadi tema. Tema berkode T menggambarkan kondisi yang terjadi, sedangkan tema berkode F menggambarkan faktor penyebabnya. Keempat, setiap tema dicocokkan dengan basis data dan kode sumber untuk menentukan statusnya.

Dua baris di bawah adalah contohnya. Pada baris pertama, jawaban A1.1 menyebut satu akun dipakai empat orang. Jawaban ini masuk kode identitas unik, lalu membentuk tema T1, yaitu tindakan tidak dapat dikaitkan dengan orang. Basis data mendukungnya karena 99 persen log tercatat atas nama admin, sehingga statusnya fakta.

Pada baris kedua, jawaban A1.4 menyebut atasan tidak mewajibkan akun per orang. Jawaban ini tidak tercakup kode awal, sehingga menjadi kode baru, lalu membentuk faktor F1. Sistem tidak menyimpan bukti tentang kebijakan atasan, sehingga statusnya tetap indikasi.

Kode awal dari teori dipakai agar hasil analisis langsung terhubung dengan kendali yang akan diukur, sedangkan kode baru menjaga agar temuan di luar teori tidak terlewat.

## Slide 8 – Hasil: empat tema dan lima faktor membentuk dua masalah

Pengelompokan tadi menghasilkan empat tema kondisi dan lima faktor penyebab. Slide ini menunjukkan bagaimana keduanya membentuk dua masalah penelitian.

Kotak kiri adalah masalah pertama. Kondisinya ada dua, yaitu T1, tindakan tidak dapat dikaitkan dengan orang, dan T2, pembagian tugas tidak ditegakkan sistem. Penyebabnya juga dua, yaitu F1, atasan tidak mewajibkan akun per orang, dan F2, sistem hanya punya satu peran operasional. F1 berstatus indikasi, tetapi masalah pertama tetap terbukti karena T1, T2, dan F2 berstatus fakta.

Kotak kanan adalah masalah kedua. Kondisinya T3, riwayat perubahan dan penghapusan hilang, dan T4, data terhapus tidak dapat dikembalikan. Penyebabnya F3, log belum lengkap dan penghapusan bersifat permanen, serta F4, progres diperbarui dengan menimpa catatan yang sama. Keempatnya berstatus fakta.

Faktor kelima, F5, saya letakkan di bawah karena tidak masuk ke salah satu masalah. Perusahaan mengutamakan fleksibilitas kerja. Faktor ini menjelaskan mengapa kelemahan tersebut bertahan, sekaligus menjadi pertimbangan rancangan: staf tetap boleh mengubah dan menghapus data dalam bidangnya, termasuk data staf lain, asalkan semuanya tercatat dan dapat dipulihkan.

## Slide 9 – Issue register

Kedua masalah kemudian dicatat dalam issue register menurut Dumas, yang memuat bukti, penyebab, dan dampak.

Untuk masalah pertama, buktinya seluruh progres, foto, dan pembayaran diisi lewat akun admin. Penyebab dari sisi sistem adalah hanya ada satu peran operasional dengan hak tulis di semua modul, sedangkan dari sisi prosedur atasan tidak mewajibkan akun per orang. Dampaknya, tim teknis dapat menghapus pembayaran dan CS dapat mengubah progres.

Untuk masalah kedua, buktinya tidak ada satu pun catatan log untuk progres dan dokumentasi, serta 74 penghapusan permanen. Penyebabnya, pencatatan log tidak dijamin, tidak menyimpan nilai lama, dan tidak ada hapus sementara, serta progres diperbarui dengan menimpa catatan yang sama. Dampaknya, nilai lama hilang dan kewajiban merekam pemrosesan data pribadi pembeli menurut UU Nomor 27 Tahun 2022 Pasal 31 sulit dibuktikan.

Penyebab sengaja saya pisahkan antara sistem dan prosedur, agar jelas mana yang dapat diperbaiki secara teknis dan mana yang merupakan kebijakan perusahaan.

## Slide 10 – Fakta dan indikasi

Sepanjang analisis saya menjaga batas antara fakta dan indikasi.

Fakta adalah temuan yang langsung terbukti dari kode atau basis data, dan hanya fakta yang saya pakai sebagai bukti masalah. Indikasi adalah keterangan yang hanya bersumber dari narasumber dan tidak dapat diverifikasi sistem, misalnya F1 dan F5. Indikasi tidak dipakai sebagai bukti kesalahan, hanya sebagai latar.

Pemisahan ini penting karena bila indikasi diperlakukan sebagai fakta, klaim penelitian menjadi tidak dapat dibuktikan.

*[opsional]* Urgensi penelitian juga tidak saya sandarkan pada bukti kerugian, karena perusahaan belum menerima keluhan pembeli dan tidak menemukan penghapusan yang disengaja. Urgensinya terletak pada kemampuan pengendalian: sistem belum menegakkan identitas unik, pemisahan tugas, dan hak minimum, serta belum memenuhi isi minimum catatan log.

## Slide 11 – Keterbatasan

Ada beberapa keterbatasan yang perlu saya sampaikan.

Pertama, observasi langsung tidak dilakukan karena waktu kunjungan terbatas; penggantinya adalah triangulasi dengan bukti sistem. Kedua, narasumbernya hanya satu, dan biasnya saya kurangi dengan triangulasi basis data dan kode. Ketiga, faktor F1 dan F5 masih berstatus indikasi dan akan dikonfirmasi ulang kepada pengawas. Keempat, lembar konfirmasi kunjungan pertama belum lengkap ditandatangani dan akan saya lengkapi.

## Slide 12 – Langkah setelah P1

Dengan selesainya Bab 4, tahap berikutnya adalah pengembangan dua inkremen. Inkremen pertama, sekitar dua minggu, berisi akun per staf dan matriks hak akses. Setelah dievaluasi, inkremen kedua berisi log aktivitas dengan nilai lama dan nilai baru serta penghapusan yang dapat dipulihkan. Setelah itu dilakukan uji terima, analisis perbandingan sebelum dan sesudah, lalu penyusunan Bab 5 sampai Bab 7.

Demikian yang dapat saya sampaikan. Saya mohon arahan Bapak dan Ibu, terutama mengenai cakupan dua masalah ini dan cara pengolahan data yang saya gunakan. Terima kasih. Wassalamualaikum warahmatullahi wabarakatuh.

---

## Pegangan saat tanya jawab

- Jawab langsung, sebut dasarnya (kode jawaban wawancara, angka basis data, atau sumber), lalu akui batasnya.
- Ucapkan "log aktivitas", bukan "audit".
- Enam fase Braun dan Clarke: mengenali data, menyusun kode awal, mencari tema, meninjau tema, mendefinisikan dan menamai tema, menulis laporan.
- Bila diminta bukti kunjungan: siapkan foto kunjungan, surat izin, atau catatan pertemuan.
- Bila ada kalimat yang memang lemah: "Baik, Pak/Bu, akan saya perjelas di subbab ...", lalu catat.
- Bahan jawaban lengkap ada di `Daftar Pertanyaan Bab 1-4 (P1).md`, terutama Bagian 4 (celah) dan Bagian 5 (metode data).
