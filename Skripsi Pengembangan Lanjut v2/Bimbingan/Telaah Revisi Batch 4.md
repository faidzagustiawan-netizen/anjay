# Telaah Revisi Batch 4 (Bab 4)

Status 20 Desember 2026: **sudah diterapkan ke naskah Markdown, Lampiran B, dan Gambar 4.2, 4.6, dan 4.7; Word dan PDF belum dirakit.** Yang tersisa untuk perakitan adalah lebar kolom (B4-17) dan ukuran diagram BPMN (B4-18). Setiap butir dicek ke Draf Bab 4, jawaban wawancara, kode sistem lama dan baru, serta salinan basis data 12 Oktober 2026.

Keputusan: **Terima** = diterapkan; **Ubah** = masalahnya benar, perbaikannya lain; **Tolak** = tidak diterapkan.

## 1. Yang paling penting

| ID | Keputusan | Alasan dan bukti | Rencana perubahan |
|---|---|---|---|
| B4-03 | Terima | Auditor benar. Pada kode lama, direksi dan *owner* dapat membaca *log* aktivitas dan daftar pengguna. Pada sistem baru, keduanya ditutup. Penutupan *log* berasal dari A7.2, dan keduanya dinilai sesuai oleh pengawas pada evaluasi inkremen pertama (5.1.5). Jadi sistemnya benar, yang salah adalah Batasan 4 dan Tabel 4.6. | Batasan 4: "Hak peran direksi dan *owner* atas data operasional tidak diubah, tetapi haknya untuk membaca *log* aktivitas dan daftar akun dicabut sesuai keputusan pengawas. Hak peran pembeli tidak diubah." Tabel 4.6 dan KNF-03 diselaraskan. Sistem tidak diubah. |
| B4-04 | Terima | Pertentangannya hanya pada rumusan. Kode sudah membedakannya: `pr_kunci_log` menolak semua perubahan kecuali dari pemeliharaan sistem, dan 5.2.3 sudah menjelaskan pengecualian itu. | KF-06: "Catatan *log* aktivitas tidak dapat diubah atau dihapus oleh pengguna, termasuk pengawas. Pengecualian hanya dijalankan sistem, yaitu penghapusan catatan yang melewati masa simpan 30 hari dan pengosongan nilai pada KF-10." Rumusan yang sama dipakai di Tabel 1.1, Tabel 4.4, UC09, dan 5.2.1. |
| B4-05 | Terima | Artinya dihapus otomatis oleh tugas terjadwal setiap pukul 01.00 (5.2.3), tetapi 4.6 tidak menjelaskannya. Angka 30 hari berasal dari B2.8. Akibatnya perlu diakui: sesudah 30 hari, pelaku dan nilai lama tidak dapat ditelusuri lagi, sehingga dukungan terhadap Pasal 31 juga terbatas selama masa itu. | 4.6: makna masa simpan dijelaskan. 6.5: ditulis sebagai keterbatasan. 7.2: saran agar perusahaan menimbang masa simpan *log* yang lebih panjang, terutama untuk data pembayaran. |

## 2. Butir lain

| ID | Keputusan | Alasan dan bukti | Rencana perubahan |
|---|---|---|---|
| B4-01 | Terima | Jumlah akun terbaca dari data, sedangkan jumlah pemakainya hanya dari A1.1 dan A4.1. Bab 1 sudah memisahkannya, Tabel 4.2 belum. | Status T1: "Fakta untuk akun dan catatannya; keterangan narasumber untuk jumlah pemakai". Kalimat sesudah tabel yang menyebut T1 seluruhnya fakta ikut disesuaikan. |
| B4-02 | Ubah | 4.5 menyebut pengawas sebagai atasan, sedangkan F1 menyebut "atasan" tanpa penjelasan. Perubahan jawaban dari A3.2 dan A5.6 ke A7.11 dan A7.12 sudah dijelaskan di 4.3, tetapi tidak membuktikan bahwa jawaban dipengaruhi rancangan. Evaluasi rancangan memang bertujuan meminta tanggapan. | "Atasan" dijelaskan sebagai pihak selain pengawas, di 4.2 dan 4.5 (bagian 5). 4.3 ditambah satu kalimat bahwa tanggapan diberikan sesudah pengawas melihat rancangan. |
| B4-06 | Sudah diterapkan sebagian | Keterbatasan ini sudah ada di 6.5 dan saran 7.2. Memberi hak baca *log* kepada direksi atau *owner* ditolak karena bertentangan dengan A7.2. | 6.5: ditambah bahwa pengawas juga memusnahkan data dan mengatur masa simpan, dan kedua aksi itu tercatat. |
| B4-07 | Terima | 4.3 sudah menjelaskan pertukarannya, tetapi kalimat "tidak bertentangan dengan hak minimum" terlalu kuat. | "Dengan pilihan ini, pemisahan tugas dan hak minimum diterapkan pada tingkat bidang, bukan pada tingkat staf." 6.5 diselaraskan. |
| B4-08 | Ubah | Keempatnya sudah memiliki tempat: pemusnahan otomatis pada KF-06 dan KF-08, aturan 13 fitur pada 5.1.2, akun wajib terikat perusahaan pada UC01, dan pencarian pada KF-07. Menambah KF baru akan menggeser seluruh rujukan. | Nomor KF tetap. KF-08 ditambah "lalu dimusnahkan otomatis". KF-01 ditambah "dan satu perusahaan". Rujukan ke 5.1.2 sudah ada. |
| B4-09 | Ubah | Cakupannya tidak mundur untuk akun pembeli: pembuatan, perubahan, dan penghapusannya tetap dicatat *trigger* pada tabel `users`. Akun pembeli tidak masuk 39 pasangan karena tidak ada pada daftar B6, dan tidak dapat dipulihkan (disetujui pada 5.2.5). Data perusahaan dan *banner* tidak dicatat oleh *log* baru. | Satu paragraf sesudah Tabel 4.9 menjelaskan akun pembeli, perusahaan, dan *banner*. Angka 39 tetap. |
| B4-10 | Selesai | 5.2.2 dan 5.2.3 sudah menyediakan saringan jenis data, pelaku, dan rentang tanggal. KF-07 hanya memuat permintaan narasumber (B2.3). | 4.6: satu rujukan ke subbab 5.2.2 bahwa data yang tidak terikat unit dicari dengan saringan lain. |
| B4-11 | Ubah | Batasan 5 sudah menyerahkan lingkup pemulihan pada analisis kebutuhan. Batas masa simpan 1 sampai 365 hari sudah ditulis di 5.2.3 dan diuji pada KU-63 (Bab 6). | 4.6: satu rujukan ke batas tersebut. Tabel 1.1 diperiksa agar menyebut data sesuai Tabel 4.9. |
| B4-12 | Terima | Pembuka Bab 4 hanya menyebut inkremen pertama dan wawancara Oktober, padahal 4.6.1 memuat hasil wawancara 15 Desember. Kebutuhan inkremen kedua tidak dipindah karena susunan bab harus tetap. | Pembuka Bab 4 menyebut kedua inkremen, wawancara 15 Desember 2026, dan letak perubahannya pada 5.2.1. |
| B4-13 | Ubah | Jadwal di A.6 adalah isi pertanyaan wawancara, jadi tidak diubah. A7.13 sudah mencatat bahwa jadwal mundur. Lini masa yang padat dijelaskan oleh bahan awal kebutuhan inkremen kedua, yang disusun sebelum inkremen pertama (5.2.1). Riwayat Git menunjukkan kode inkremen pertama tertanggal 30 November sampai 2 Desember dan kode inkremen kedua 16 Desember, satu hari sesudah wawancara kebutuhannya. | 3.6: satu kalimat bahwa kunjungan kedua dan ketiga mundur menjadi 15 dan 19 Desember 2026 (A7.13). Tabel tanggal beserta buktinya cukup disiapkan untuk ujian, tidak dimuat di naskah. |
| B4-14 | Terima | Angka 43 dan 141 cocok dengan arsip 29 Agustus, tetapi salinan itu tidak diperkenalkan di Bab 3 maupun Lampiran B. Angka yang sama dapat dihitung ulang dari *log* pada salinan 12 Oktober, jadi tidak perlu memperkenalkan salinan kedua. | "Berdasarkan waktu pada catatan *log* aktivitas, penghapusan pembayaran permanen bertambah dari 43 pada 29 Agustus menjadi 74 pada 12 Oktober 2026". "Terus bertambah" diganti "bertambah". Lampiran B ditambah satu baris. |
| B4-15 | Terima | Penyebabnya sudah dipastikan. Pada proyek, klaster, dan unit, kode lama hanya mencatat **penghapusan**; pada perusahaan, pembuatan, perubahan, dan penghapusan. Tidak ada satu pun catatan jenis itu pada salinan. Pembuatan dan perubahan unit, klaster, dan proyek memang tidak pernah dicatat walaupun datanya bertambah. | 4.1.1: cakupan kode dibedakan dari isi data. F3: "isi *log* aktivitas hanya memuat". Tidak ditulis bahwa pencatatan gagal karena tidak terbukti. |
| B4-16 | Sudah diterapkan sebagian | Jumlah kendali sudah disamakan menjadi empat di Bab 3 pada batch lalu. | 4.2: A2.2 dijelaskan tidak dikodekan sebagai masalah, tetapi dipakai sebagai batas rancangan pada 4.3. |
| B4-17 | Terima | Masalah tata letak di Word. | Lebar kolom Tabel 4.2 dan isi kolom Sumber Tabel 4.8 dirapikan saat perakitan. |
| B4-18 | Terima | Tulisan pada Gambar 4.3 dan Gambar 4.6 memang kecil karena diagramnya lebar. Ada juga dua isi yang perlu diganti: `payment.created` pada Gambar 4.2 dan "Perubahan tertelusur" pada Gambar 4.6. | Kedua label diganti. Susunan diagram dirapatkan agar hurufnya lebih besar. Hasil penerapan: Gambar 4.6 dirapatkan sehingga tulisannya sekitar 15% lebih besar, tetapi tetap kecil pada halaman tegak. Keputusan Anda: Gambar 4.1 sampai 4.6 tetap pada halaman tegak. |
| B4-19 | Ubah | UC08 memang memuat pemusnahan dan perubahan masa simpan. Penonaktifan akun sudah ada pada UC01, dan akun pembeli adalah fungsi lama. Memecah UC08 mengubah diagram, skenario, matriks, dan uji yang sudah dinilai. | Nama UC08 menjadi "Kelola data terhapus" dengan pemulihan sebagai alur utama. Kalimat 4.7.1 menjadi "masing-masing dengan satu tujuan utama". Label "super admin" disamakan. Disetujui (bagian 5). |
| B4-20 | Terima | KF-06 dan KF-07 memang tidak diukur Tabel 3.5. KNF-01 baru terpenuhi lengkap pada inkremen kedua. | Keterangan Tabel 4.21 dan 4.22 diperjelas: KF-06 dan KF-07 dibuktikan dengan uji *black box* dan uji penerimaan. |
| B4-21 | Terima | Dua dari lima akun adalah akun penguji (4.1.1). | "5 akun `admin`, yaitu 3 akun operasional yang dipakai bersama dan 2 akun penguji". |
| B4-22 | Ubah | Sudah dihitung: seluruh 74 penghapusan pembayaran dan 236 progres yang diubah berasal dari akun operasional, bukan akun penguji. Dari 261 perubahan pembayaran, hanya 1 dari akun lain. Namun uji coba dengan akun operasional tetap tidak dapat dipisahkan (A3.5). | 4.2 dan Lampiran B memuat rincian tersebut beserta batasnya. Angka utama tidak berubah. |

## 3. Revisi kalimat (bagian B auditor)

| Butir | Keputusan | Catatan |
|---|---|---|
| "antar bidang", "antar staf", "antar tabel" | Selesai | Sudah digabung sesuai keputusan Anda. |
| "dipakai bersamaan" menjadi "dipakai bersama" | Terima | Masih tersisa di 4.1.1. |
| "peladen", "backend", "server" | Ubah | "Peladen" dipakai untuk sisi mesin dan "*backend*" untuk nama layanan yang dikembangkan. Maknanya berbeda, jadi hanya pemakaian yang tertukar yang diganti. |
| Empat kendali | Selesai | Lihat B4-16. |
| "masing-masing dengan satu tujuan" | Terima | Lihat B4-19. |
| KF-06 | Terima | Memakai rumusan pada B4-04. |

## 4. Temuan tambahan saat telaah

| Lokasi | Masalah | Rencana |
|---|---|---|
| Tabel 4.6, baris Pengawas | Tertulis "ditambah hak membaca *log*", padahal `super_admin` sudah dapat membaca *log* (Tabel 4.1). | "ditambah hak memulihkan data dan menjadi satu-satunya pembaca *log*". |
| Tabel 4.10, KNF-01 | "Setiap aksi" lebih luas daripada yang dicatat. | "Setiap aksi pada Tabel 4.9". |

## 5. Jawaban Anda (20 Desember 2026)

1. "Atasan" pada A1.4 adalah orang lain, bukan pengawas. Di naskah, kata "atasan" hanya dipakai untuk orang tersebut. Kalimat 4.5 "Pengawas adalah atasan yang mewakili ketiga perusahaan" diganti menjadi "Pengawas mewakili ketiga perusahaan". Jabatan atasan tidak ditulis karena tidak tercatat pada wawancara. Kutipan jawaban wawancara di Lampiran A tidak diubah.
   - 6.5 juga menyebut pengawas sebagai "atasan yang memantau ketiga anak perusahaan" dan diganti menjadi "orang yang memantau".
   - 6.3.3 dan 6.5 menulis bahwa pengawas bersedia mewajibkan akun perorangan. Karena kebijakan itu berada pada atasan, kalimatnya menjadi "pengawas menyampaikan bahwa perusahaan bersedia mewajibkan akun perorangan", dan kepastiannya tetap bergantung pada atasan.
2. Nama UC08 diganti menjadi "Kelola data terhapus".

## 6. Pengaruh ke bab lain

Bab 1 (Batasan 4 dan Tabel 1.1), Bab 3 (jadwal kunjungan), Bab 5 (KF-06), Bab 6 (6.5), Bab 7 (7.2), serta Lampiran B ikut berubah. Kode sistem dan angka hasil pengujian tidak berubah.
