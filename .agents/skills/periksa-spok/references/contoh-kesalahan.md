# Contoh Kesalahan SPOK per Kode

Contoh memakai konteks skripsi Sistem Informasi. Kolom "Analisis" menunjukkan
cara menemukan masalahnya.

## S-PREP — Subjek hilang karena kalimat diawali preposisi

Frasa berpreposisi selalu K. Bila sesudahnya langsung verba **aktif**, kalimat
tidak punya S.

| Salah | Analisis | Benar |
| --- | --- | --- |
| Dalam penelitian ini membahas akun per staf. | K: Dalam penelitian ini; P: membahas; O: akun per staf; S: — | Penelitian ini membahas akun per staf. / Dalam penelitian ini dibahas akun per staf. |
| Bagi pengguna dapat melihat riwayat perubahan. | K: Bagi pengguna; P: dapat melihat; O: riwayat perubahan; S: — | Pengguna dapat melihat riwayat perubahan. |
| Untuk sistem ini menggunakan basis data MySQL. | K: Untuk sistem ini; P: menggunakan; O: basis data MySQL; S: — | Sistem ini menggunakan basis data MySQL. |
| Dari hasil pengujian menunjukkan bahwa semua kasus lolos. | K: Dari hasil pengujian; P: menunjukkan; O: bahwa ...; S: — | Hasil pengujian menunjukkan bahwa ... |
| Dengan adanya log aktivitas dapat menelusuri pelaku. | K: Dengan adanya log aktivitas; P: dapat menelusuri; O: pelaku; S: — | Log aktivitas memungkinkan pelaku ditelusuri. / Dengan adanya log aktivitas, pengawas dapat menelusuri pelaku. |
| Pada tabel 4.2 menjelaskan hak akses. | K: Pada tabel 4.2; P: menjelaskan; S: — | Tabel 4.2 menjelaskan hak akses. / Pada Tabel 4.2 dijelaskan hak akses. |

Bukan kesalahan: "Pada tahap ini dilakukan pengujian." (pasif inversi, S =
pengujian). "Bagi pengawas, catatan log aktivitas menjadi bukti." (K + koma + S).

## P-HILANG — Predikat hilang

Biasanya S panjang dengan klausa "yang ..." lalu langsung K, atau kalimat hanya
berupa frasa.

| Salah | Analisis | Benar |
| --- | --- | --- |
| Sistem yang dikembangkan untuk mencatat log aktivitas. | S: Sistem yang dikembangkan; K: untuk mencatat ...; P: — | Sistem yang dikembangkan berfungsi mencatat log aktivitas. / Sistem dikembangkan untuk mencatat log aktivitas. |
| Pengujian black box pada setiap kebutuhan fungsional. | Frasa nominal; P: — | Pengujian black box dilakukan pada setiap kebutuhan fungsional. |
| Data progres yang tidak tercatat perubahannya sejak Agustus. | S: Data progres yang ...; P: — | Perubahan data progres tidak tercatat sejak Agustus. |
| Akun admin yang dipakai bersama oleh empat orang. | S tanpa P | Akun admin dipakai bersama oleh empat orang. |

## O-PREP / O-HILANG — Objek bermasalah

| Salah | Analisis | Benar |
| --- | --- | --- |
| Bab ini membahas tentang kebutuhan sistem. | P transitif; "tentang kebutuhan" berpreposisi, bukan O | Bab ini membahas kebutuhan sistem. / Bab ini berisi uraian tentang kebutuhan sistem. |
| Peneliti menganalisis terhadap proses bisnis. | idem | Peneliti menganalisis proses bisnis. |
| Pengawas mempelajari mengenai catatan log aktivitas. | idem | Pengawas mempelajari catatan log aktivitas. |
| Admin dapat menghapus tanpa jejak. | P transitif tanpa O | Admin dapat menghapus data tanpa jejak. |
| Sistem lama tidak membedakan. | P `meN-kan` tanpa O | Sistem lama tidak membedakan hak setiap bidang. |

## DI-MANA — "di mana/yang mana" sebagai penghubung

| Salah | Benar |
| --- | --- |
| PodoRukun Track adalah sistem di mana progres dicatat oleh tim teknis. | PodoRukun Track adalah sistem **tempat** tim teknis mencatat progres. / ... sistem **yang** dipakai tim teknis untuk mencatat progres. |
| Akun dipakai empat orang, di mana pelaku tidak dapat diketahui. | Akun dipakai empat orang **sehingga** pelaku tidak dapat diketahui. |
| Terdapat 74 penghapusan, yang mana semuanya permanen. | Terdapat 74 penghapusan **yang** semuanya permanen. / ... penghapusan. **Semuanya** permanen. |
| Pada Agustus 2026, di mana pencatatan log aktivitas dimulai, ... | Pada Agustus 2026, **saat** pencatatan log aktivitas dimulai, ... |

## DARIPADA — Salah pakai

| Salah | Benar |
| --- | --- |
| Tujuan daripada penelitian ini adalah ... | Tujuan penelitian ini adalah ... |
| Data berasal daripada salinan basis data. | Data berasal dari salinan basis data. |
| Hak CS berbeda daripada hak tim teknis. | Hak CS berbeda dengan/dari hak tim teknis. |
| Pencatatan baru lebih lengkap dari pencatatan lama. (⚠) | ... lebih lengkap daripada pencatatan lama. |

Benar: "Pemulihan lebih aman **daripada** penghapusan permanen."

## ANAK — Kalimat majemuk tanpa induk

| Salah | Analisis | Benar |
| --- | --- | --- |
| Akun admin dipakai bersama. Sehingga pelaku tidak dapat diketahui. | Kalimat kedua = anak kalimat akibat tanpa induk | Akun admin dipakai bersama sehingga pelaku tidak dapat diketahui. / ... bersama. Akibatnya, pelaku ... |
| Karena atasan tidak mewajibkan akun per orang. | Anak kalimat sebab saja | Akun dipakai bersama karena atasan tidak mewajibkan akun per orang. |
| Agar setiap tindakan dapat ditelusuri ke pelakunya. | Anak kalimat tujuan saja | Akun per staf diterapkan agar ... |
| Sedangkan CS mencatat pembayaran. | "Sedangkan" penghubung intrakalimat | Tim teknis mencatat progres, sedangkan CS mencatat pembayaran. / Sementara itu, CS mencatat pembayaran. |
| Yang menjadi masalah utama dalam sistem lama. | Klausa "yang" tanpa P | Yang menjadi masalah utama adalah akun bersama. |
| Ketika data dihapus oleh admin tanpa catatan nominal. | Anak kalimat waktu saja | Ketika admin menghapus data, nominalnya tidak tercatat. |

## PASIF — Pasif `di-` keliru

| Salah | Analisis | Benar |
| --- | --- | --- |
| Data tersebut dianalisis oleh kami. | Pelaku persona 1 dengan `di-` | Data tersebut kami analisis. |
| Wawancara dilakukan oleh saya pada 26 Oktober. | idem | Wawancara saya lakukan pada 26 Oktober. / Wawancara dilakukan oleh penulis pada 26 Oktober. |
| Kebutuhan ini kami akan uji pada inkremen 2. | Modal di antara pronomina dan verba | Kebutuhan ini akan kami uji pada inkremen 2. |
| Pembayaran dicatat setelah verifikasi CS. | "CS" bisa terbaca sebagai pemilik "verifikasi", bukan pelaku | Pembayaran dicatat oleh CS setelah verifikasi. |
| Oleh tim teknis mencatat progres setiap pekan. | "oleh" + verba aktif; S: — | Tim teknis mencatat progres setiap pekan. / Progres dicatat oleh tim teknis setiap pekan. |

## RANCU — Dua pola tercampur

| Salah | Analisis | Benar |
| --- | --- | --- |
| Menurut pengawas mengatakan bahwa akun dipakai bersama. | "Menurut X" (K) + "X mengatakan" (S-P) | Menurut pengawas, akun dipakai bersama. / Pengawas mengatakan bahwa akun dipakai bersama. |
| Penelitian ini bertujuan untuk mengembangkan ... adalah ... | P ganda | Pilih satu: "Penelitian ini bertujuan mengembangkan ..." |
| Masalah ini disebabkan karena akun dipakai bersama. | Pola "disebabkan oleh" + "karena" (juga redundansi → `bahasa-indonesia-skripsi`) | Masalah ini disebabkan oleh akun yang dipakai bersama. / Masalah ini terjadi karena ... |
