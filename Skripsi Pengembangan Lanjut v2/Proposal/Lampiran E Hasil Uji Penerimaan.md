# LAMPIRAN E HASIL UJI PENERIMAAN

Lampiran ini memuat skenario dan hasil uji penerimaan yang dilaksanakan pada 19 Desember 2026 di kantor perusahaan. Pesertanya adalah satu staf tim teknis dan satu staf CS dari Perusahaan A serta pengawas yang mewakili Perusahaan A, B, dan C. Setiap peserta menjalankan sendiri skenario perannya di lingkungan uji.

## E.1 Skenario tim teknis

**Tabel E.1 Hasil skenario tim teknis**

| Kode | Kebutuhan | Langkah | Yang diharapkan | Hasil |
| --- | --- | --- | --- | --- |
| TT-01 | KF-01, KF-04 | Masuk dengan surel dan kata sandi sendiri, lalu perhatikan menu di sisi kiri | Berhasil masuk; nama peserta tampil; menu hanya Dashboard dan Proyek | L |
| TT-02 | KF-04, KF-05 | Pada tab Progress & Docs, tekan Tambah Tahap Pembangunan. Pilih Tahap UAT, isi persentase 10% dan catatan, lalu tekan Simpan Progress tanpa mengunggah foto | Progres tersimpan dan tampil di kolom Fisik (Pembangunan); persentase unit menyesuaikan | L |
| TT-03 | KF-05 | Tekan Edit pada progres TT-02, ubah persentase menjadi 20% dan catatannya, lalu tekan Perbarui Progress. Tuliskan nilai sebelum dan sesudah pada kolom Catatan | Perubahan tersimpan; persentase unit menyesuaikan | L |
| TT-04 | KF-04, KF-08 | Tekan Hapus pada tahap lama yang memiliki foto, lalu konfirmasi | Penghapusan diizinkan walaupun progres dibuat orang lain; tahap dan fotonya hilang dari halaman unit; persentase unit menyesuaikan | L |
| TT-05 | KF-04 | Perhatikan kolom Dana (Pembayaran) pada tab Progress & Docs | Daftar pembayaran dapat dilihat; tidak ada tombol Catat Transaksi, Edit Pembayaran, atau Hapus Pembayaran | L |
| TT-06 | KF-04 | Buka tab Penugasan (Assignment), Timelines, dan Serah Terima | Ketiganya hanya dapat dilihat, tanpa tombol tambah, ubah, atau hapus | L |
| TT-07 | KF-04 | Cari proyek atau unit milik perusahaan lain melalui menu Proyek | Proyek dan unit perusahaan lain tidak tampil | L |
| TT-08 | KF-03, KF-07 | Ketik langsung alamat /log-aktivitas, /data-terhapus, /hak-akses, dan /users pada peramban | Keempat alamat menampilkan halaman Akses Ditolak | L |

Keterangan: L = lulus. Hasil mengikuti dokumen Fix.

## E.2 Skenario CS

**Tabel E.2 Hasil skenario CS**

| Kode | Kebutuhan | Langkah | Yang diharapkan | Hasil |
| --- | --- | --- | --- | --- |
| CS-01 | KF-01, KF-04 | Masuk dengan surel dan kata sandi sendiri, lalu perhatikan menu di sisi kiri | Berhasil masuk; menu hanya Dashboard, Proyek, dan Pengguna | L |
| CS-02 | KF-04, KF-05 | Pada kolom Dana (Pembayaran) di tab Progress & Docs, tekan Catat Transaksi, pilih Pembayaran Masuk, isi nominal Rp100.000 dan keterangan, lalu tekan Simpan Transaksi. Tuliskan nilai Sudah Dibayar sebelum dan sesudahnya pada kolom Catatan | Pembayaran tersimpan atas nama peserta; Sudah Dibayar bertambah Rp100.000 | L |
| CS-03 | KF-05 | Tekan Edit Pembayaran pada pembayaran CS-02, ubah nominal menjadi Rp150.000, lalu simpan | Perubahan tersimpan; Sudah Dibayar bertambah Rp50.000 | L |
| CS-04 | KF-04, KF-08 | Tekan Hapus Pembayaran pada pembayaran CS-02, lalu konfirmasi | Pembayaran hilang dari daftar; Sudah Dibayar kembali seperti sebelum CS-02 | L |
| CS-05 | KF-04 | Perhatikan kolom Fisik (Pembangunan) pada tab Progress & Docs | Progres dan foto dapat dilihat; tidak ada tombol Tambah Tahap Pembangunan, Edit, atau Hapus | L |
| CS-06 | KF-04 | Pada tab Timelines, tekan Tambah Timeline, isi nama tugas Tahap UAT dan periode pengerjaan, lalu tekan Simpan | Tahap UAT tersimpan dan tampil pada daftar jadwal | L |
| CS-07 | KF-04 | Pada daftar unit klaster uji, tekan Tambah Unit dan buat unit bernomor UAT-01, lalu hapus unit tersebut | Unit tersimpan, lalu hilang dari daftar | L |
| CS-08 | KF-04 | Cari proyek atau unit milik perusahaan lain melalui menu Proyek | Proyek dan unit perusahaan lain tidak tampil | L |
| CS-09 | KF-03, KF-07 | Ketik langsung alamat /log-aktivitas, /data-terhapus, dan /hak-akses pada peramban | Ketiga alamat menampilkan halaman Akses Ditolak | L |

Keterangan: L = lulus. Hasil mengikuti dokumen Fix.

## E.3 Skenario pengawas

**Tabel E.3 Hasil skenario pengawas**

| Kode | Kebutuhan | Langkah | Yang diharapkan | Hasil |
| --- | --- | --- | --- | --- |
| PG-01 | KF-01 | Buat akun tim teknis dan CS untuk peserta yang belum memiliki akun, dengan perusahaan masing-masing | Akun tersimpan; peserta dapat masuk dengan akun tersebut (TT-01, CS-01) | L |
| PG-02 | KF-01 | Buat akun tim teknis tanpa memilih perusahaan | Sistem menolak dan meminta perusahaan diisi | L |
| PG-03 | KF-02 | Ubah peran satu akun tim teknis menjadi pengawas | Sistem menolak; peran akun tidak berubah | L |
| PG-04 | KF-03 | Buka menu Hak Akses dan periksa daftar fitur yang dapat diatur | Hak membaca log aktivitas, memulihkan data, mengelola akun staf, dan membuat proyek tidak tersedia untuk tim teknis maupun CS | L |
| PG-05 | KF-04 | Buka salah satu unit, lalu periksa tab progres dan pembayaran | Data dapat dilihat; tidak ada tombol tambah, ubah, atau hapus progres dan pembayaran | L |
| PG-06 | KF-05, KF-07 | Buka menu Log Aktivitas, pilih unit uji pada saringan Unit, lalu klik baris Ubah progres untuk membuka rinciannya | Tampil catatan Buat dan Ubah progres atas nama akun peserta tim teknis; rincian memuat nilai lama dan nilai baru yang sama dengan catatan peserta pada TT-03 | L |
| PG-07 | KF-05, KF-07 | Kosongkan saringan Unit, pilih akun peserta CS pada saringan Pelaku, lalu klik baris Ubah pembayaran | Hanya catatan peserta CS yang tampil, termasuk Buat, Ubah, dan Hapus pembayaran; rincian Ubah memuat jumlah_bayar 100000 menjadi 150000 | L |
| PG-08 | KF-06 | Buka salah satu catatan pada Log Aktivitas | Catatan hanya dapat dibaca; tidak ada tombol ubah atau hapus | L |
| PG-09 | KF-08 | Buka menu Data Terhapus | Tampil progres dari TT-04 beserta fotonya dan pembayaran dari CS-04, lengkap dengan penghapus, waktu hapus, dan sisa masa simpan | L |
| PG-10 | KF-09 | Pulihkan progres dari TT-04 | Tahap progres kembali tampil bersama fotonya; persentase unit kembali; tercatat sebagai Pulihkan pada Log Aktivitas | L |
| PG-11 | KF-09 | Pulihkan pembayaran dari CS-04 | Pembayaran kembali tampil dengan nominal Rp150.000; jumlah sudah dibayar bertambah kembali | L |
| PG-12 | KF-08 | Ubah masa simpan data terhapus menjadi 45 hari, lalu kembalikan ke 30 hari | Sisa masa simpan pada daftar ikut berubah; kedua perubahan tercatat pada Log Aktivitas | L |
| PG-13 | KF-10 | Prasyarat: pembayaran yang telah dipulihkan pada PG-11 dihapus kembali. Musnahkan pembayaran tersebut dari menu Data Terhapus, lalu buka catatannya pada Log Aktivitas | Pembayaran hilang dari Data Terhapus dan tidak dapat dipulihkan; isi data pada catatannya dikosongkan, sedangkan pelaku, waktu, dan aksi tetap tampil | L |
| PG-14 | KF-03, KF-04, KF-05 | Matikan hak hapus pembayaran bagi CS pada menu Hak Akses. Minta peserta CS memuat ulang halaman pembayaran. Kembalikan hak tersebut | Tombol hapus pembayaran hilang dari layar CS dan muncul kembali sesudah hak dikembalikan; kedua perubahan tercatat sebagai Ubah hak peran | L |
| PG-15 | KNF-06 | Ganti kata sandi akun uji tim teknis dari menu Pengguna, lalu buka catatannya pada Log Aktivitas | Kata sandi hanya ditandai "(diubah)" tanpa isinya | L |
| PG-16 | KF-01 | Nonaktifkan akun uji tim teknis, lalu coba masuk dengan akun tersebut | Tidak tersedia tombol hapus akun staf; akun ditolak saat masuk; catatan log aktivitas lama atas nama akun tersebut tetap tampil | L |

Keterangan: L = lulus. Hasil mengikuti dokumen Fix.

Catatan pelaksanaan PG-13: prasyarat penghapusan kembali pembayaran dikonfirmasi penulis pada 21 Desember 2026; status lulus pada lembar asli tetap dipertahankan.

## E.4 Penilaian pengawas

**Tabel E.4 Jawaban pengawas atas kondisi dan faktor penyebab**

| Kode | Pertanyaan | Penilaian | Keterangan |
| --- | --- | --- | --- |
| T1 | Apakah setiap perubahan dan penghapusan kini dapat diketahui pelakunya? | Teratasi | Sudah ada *log* aktivitas yang mencatat semuanya. |
| T2 | Apakah sistem kini menegakkan pembagian tugas tim teknis dan CS? | Teratasi | Fitur hak akses sudah dapat mengatasi pembatasan fitur setiap bidang. |
| T3 | Apakah nilai sebelum perubahan dan isi data yang dihapus kini dapat ditelusuri? | Teratasi | Nilai sebelum dan sesudah perubahan data dapat dilihat. |
| T4 | Apakah masa simpan 30 hari dan pemulihan oleh pengawas cukup untuk menangani kesalahan yang baru disadari belakangan? | Teratasi | Sudah cukup dan dapat diubah. |
| F1 | Sistem kini menyediakan akun perorangan dan penonaktifan akun bersama. Apakah perusahaan akan mewajibkan setiap staf memakai akunnya sendiri? | Teratasi | Pasti, pada bulan berikutnya sesudah pengarahan. |
| F2 | Apakah peran tim teknis, CS, dan pengawas beserta menu Hak Akses sudah menggantikan peran admin bersama? | Teratasi | Sudah dapat menggantikan dengan baik. |
| F3 | Apakah isi log aktivitas dan penghapusan sementara sudah memenuhi kebutuhan penelusuran? | Teratasi | Sudah. |
| F4 | Staf tetap memperbarui progres pada catatan yang sama, tetapi nilai sebelumnya kini tersimpan pada log. Apakah hal ini sudah cukup? | Teratasi | Sudah. |
| F5 | Apakah pembatasan per bidang dan pencatatan masih menjaga keleluasaan kerja staf? | Teratasi | Masih aman. |

Keterangan: T1 sampai T4 = tema kondisi; F1 sampai F5 = faktor penyebab pada Tabel 4.2; keterangan ditulis dengan penyesuaian ejaan.

## E.5 Persetujuan

Lembar persetujuan bertanda tangan tersedia pada dokumen Fix. Salinan Markdown ini tidak menyalin citra tanda tangan.
