# BAB 5 PERANCANGAN DAN IMPLEMENTASI

<!--
Draf 2, 6 Desember 2026: subbab disamakan dengan tahap 3.6 (5.1.1 Analisis Kebutuhan, 5.1.5 Evaluasi Inkremen).
Draf 1, 5 Desember 2026. Ditulis sesudah konstruksi dan pengujian inkremen 1 selesai (arahan dosen 30 Nov:
kerjakan inkremen dulu, baru tulis). Sumber: Analisis/Rancangan Matriks Hak Akses Rinci.md, kode cabang
skripsi-v2 (Sistem/backend 1f337f0, Sistem/frontend 108236f), Pengujian/Hasil Pengujian Inkremen 1.md,
Bimbingan/Bahan Bimbingan - Urutan Kerja dan Hasil Inkremen 1.md.
Draf 3, 16 Desember 2026: 5.1.5 ditulis dari lembar evaluasi 15 Desember (Kunjungan Perusahaan/Bahan Demo
Inkremen 1.docx): D1-D16 sesuai, diterima tanpa perubahan, masukan E1/E6 menjadi saran Bab 7.
Draf 4, 17 Desember 2026: 5.2.1-5.2.4 ditulis dari Hasil Wawancara Inkremen 2.md (15 Des) dan kode inkremen 2
(backend 1270d78 + 0007 belum di-commit, frontend 6227639). Algoritme 7-10 di 5.2.3; Gambar 5.7-5.9 PlantUML,
Gambar 5.10-5.11 tangkapan layar lingkungan uji 17 Des; Tabel 5.10 dari Pengujian/Pembandingan Migrasi Inkremen 2.txt.
Draf 5, 19 Desember 2026: 5.2.5 ditulis dari Bahan Demo Inkremen 2.docx (19 Des, D1-D14 sesuai, diterima tanpa perubahan); Tabel 5.9,
Gambar 5.10-5.11, Algoritme 10 (baris 289), dan 5.2.4 disesuaikan dengan kode akhir 19 Des (git diff terhadap 1f337f0 dan 108236f).
Penanda inkremen 1 sudah tertutup (16 Des): Gambar 5.4-5.6 dari Gambar/Layar, KNF-05 terverifikasi 16 Des (Pengujian/Pembandingan Migrasi Inkremen 1.txt, Tabel 5.4).
Kode sumber: format Template Skripsi Filkom v3.0 subbab Kode Sumber (tabel dua kolom, judul "Algoritme n: ...",
Courier New 9). Ditulis sebagai **Algoritme n: judul** lalu blok ``` dengan {baris=n} = nomor baris asli. Diambil dari
cabang skripsi-v2 (backend 1f337f0, frontend 108236f); periksa ulang nomor baris bila kode berubah. Empat aspek konstruksi
Panduan FILKOM hlm. 157: data (Algoritme 2), antarmuka (3), arsitektur (4, 5), perilaku (1, 6). Template menganjurkan
kode sesedikit mungkin; tambah hanya bila diminta dosen.
Gambar UML: Gambar/UML/*.puml (PlantUML, java -jar Alat/plantuml.jar -tpng).
-->

Bab ini menguraikan pengembangan modul pengelolaan aktivitas pengguna untuk menjawab rumusan masalah kedua. Pengembangan mengikuti tahap pengembangan inkremen pada subbab 3.6 sehingga setiap inkremen diuraikan menurut tahapnya, yaitu analisis kebutuhan, perancangan, implementasi, dan evaluasi inkremen. Hasil pengujian setiap inkremen disajikan pada Bab 6.

## 5.1 Inkremen 1: Akun per Staf dan Matriks Hak Akses

### 5.1.1 Analisis Kebutuhan

Komunikasi inkremen pertama dilakukan melalui kunjungan pertama pada 21 Oktober 2026 dan wawancara lanjutan pada 26 Oktober 2026. Hasil analisis kebutuhannya disajikan pada Bab 4, yaitu kebutuhan KF-01 sampai KF-04 pada Tabel 4.8, matriks hak akses usulan pada Tabel 4.7, dan skenario UC01 dan UC02 pada Tabel 4.12 dan Tabel 4.13. Inkremen ini menangani faktor penyebab masalah pertama, yaitu satu akun admin yang dipakai bersama dan satu peran yang memegang seluruh hak pengisian data.

Lingkup inkremen pertama ditetapkan sebagai berikut.

1. Peran `admin` dipecah menjadi peran tim teknis dan CS, dan setiap staf memakai akun sendiri (KF-01).
2. Pengawas tidak dapat merangkap peran operasional (KF-02).
3. Pengawas dapat mengatur hak setiap peran operasional melalui menu Hak Akses tanpa mengubah kode (KF-03).
4. Setiap aksi staf diperiksa berdasarkan hak yang berlaku, dan aksi di luar hak perannya ditolak (KF-04).

*Log* aktivitas dengan nilai lama dan nilai baru serta pemulihan data terhapus tidak termasuk lingkup ini dan dikerjakan pada inkremen kedua. Pada inkremen pertama, pencatatan *log* aktivitas yang sudah ada tetap berjalan seperti sistem lama.

### 5.1.2 Perancangan

#### 5.1.2.1 Rancangan Matriks Hak Akses Rinci

Tabel 4.7 membagi hak menjadi enam modul dengan dua aksi, yaitu baca dan tulis. Pembagian ini diimplementasikan lebih dahulu, tetapi uji coba menu Hak Akses oleh peneliti menunjukkan tiga kekurangan. Pertama, mematikan hak baca pembayaran membuat daftar unit tampil kosong karena daftar unit dan data kepemilikan dimuat dalam satu permintaan. Kedua, hak tulis tidak dapat dipecah sehingga pengawas tidak dapat mengizinkan CS mencatat pembayaran tanpa sekaligus mengizinkan penghapusannya, padahal penghapusan pembayaran merupakan kejadian yang paling sering (A3.5). Ketiga, satu modul menggabungkan beberapa jenis data, misalnya modul pembayaran mencakup kepemilikan unit dan transaksi pembayaran.

Oleh karena itu, matriks diperinci tanpa mengubah pembagian bidang pada Tabel 4.7. Perincian ini masih berada dalam lingkup KF-03 dan KF-04. Rancangan rinci mengikuti enam prinsip berikut.

1. Satu fitur mewakili satu jenis data atau satu bagian layar.
2. Setiap fitur memiliki sampai empat aksi, yaitu lihat, tambah, ubah, dan hapus. Aksi yang tidak berlaku pada suatu fitur tidak ditampilkan.
3. Proyek, klaster, unit, dan status unit terjual merupakan data dasar navigasi yang selalu dapat dilihat staf.
4. Mematikan hak lihat suatu fitur hanya menyembunyikan bagian layar fitur tersebut.
5. Setiap sakelar ditegakkan di sisi peladen.
6. Hak membaca *log* aktivitas, memulihkan data, mengelola akun staf, membuat dan menghapus proyek, serta mengatur hak akses hanya dimiliki pengawas dan tidak dapat diberikan kepada peran operasional.

Daftar fitur dan pengaturan awal hasil perincian ditunjukkan pada Tabel 5.1. Pengaturan awal diturunkan dari Tabel 4.7 dan keterangan pengawas.

**Tabel 5.1 Fitur, aksi, dan pengaturan awal hak peran operasional**

| Kelompok | Fitur | Aksi yang dapat diatur | Tim teknis | CS | Dasar |
|---|---|---|---|---|---|
| Pembangunan | Progres pembangunan | L, T, U, H | L, T, U, H | L | A1.2, A7.6 |
| Pembangunan | Foto dokumentasi progres | L, T, U, H | L, T, U, H | L | A1.2 |
| Pembangunan | Jadwal pembangunan | L, T, U, H | L | L, T, U, H | A7.6 |
| Penjualan | Kepemilikan unit | L, T, U, H | L | L, T, U, H | A1.2, A7.6 |
| Penjualan | Pembayaran | L, T, U, H | L | L, T, U, H | A1.2, A1.5, A5.2 |
| Data proyek | Data proyek | U | – | U | A7.6 |
| Data proyek | Klaster | T, U, H | – | T, U, H | A7.6 |
| Data proyek | Unit | T, U, H | – | T, U, H | A7.6 |
| Purnajual | Serah terima | L, T, U, H | L | L, T, U, H | A7.7 |
| Purnajual | Retensi | L, T, U, H | L | L, T, U, H | A7.7 |
| Purnajual | Keluhan retensi | L, T, U, H | L | L, T, U, H | A7.7 |
| Purnajual | Foto sesudah perbaikan | T, H | T, H | –¹ | A7.7 |
| Akun | Akun pembeli | L, T, U, H | – | L, T, U, H | A5.7 |

Keterangan: L lihat, T tambah, U ubah, H hapus, – tidak ada hak; kode A = jawaban wawancara pada Lampiran A, misalnya A7.4 = butir 4 bagian A.7.

¹ Sakelar CS mati pada pengaturan awal, tetapi CS tetap dapat menambah dan menghapus foto sesudah perbaikan melalui hak ubah keluhan retensi.

Tabel 5.1 memuat 13 fitur dengan 45 sakelar untuk setiap peran operasional. Satu-satunya perbedaan dengan Tabel 4.7 adalah foto sesudah perbaikan. Sesuai keterangan A7.7, sakelar foto tersebut pada pengaturan awal hanya menyala bagi tim teknis. Pengawas, direksi, *owner*, dan pembeli memiliki hak tetap yang tidak diatur melalui menu Hak Akses. Pengawas, direksi, dan *owner* melihat seluruh data operasional tanpa mengisi atau mengubahnya. Selain itu, pengawas membuat dan menghapus proyek, mengelola akun, serta mengatur hak akses. Pembeli melihat data unit miliknya, mengajukan keluhan, dan menanggapi serah terima.

Sebagian fitur bergantung pada data fitur lain, misalnya pembayaran melekat pada kepemilikan unit. Karena itu, sistem menerapkan aturan ketergantungan berikut secara otomatis.

1. Hak tambah, ubah, atau hapus menyalakan hak lihat pada fitur yang sama.
2. Mematikan hak lihat mematikan hak tambah, ubah, dan hapus pada fitur yang sama.
3. Foto dokumentasi progres hanya dapat dilihat bila progres pembangunan dapat dilihat.
4. Pembayaran hanya dapat dilihat bila kepemilikan unit dapat dilihat.
5. Keluhan retensi hanya dapat dilihat bila retensi dapat dilihat, dan foto sesudah perbaikan hanya dapat ditambah bila keluhan retensi dapat dilihat.

Sakelar foto sesudah perbaikan hanya menentukan hak peran yang tidak memiliki hak ubah keluhan retensi. Hak ubah keluhan retensi mencakup seluruh isian keluhan, termasuk foto sesudah perbaikan, karena semua isian tersebut disimpan melalui titik akhir yang sama. Akibatnya, pembagian tugas pada keterangan A7.7 belum ditegakkan sepenuhnya bagi CS (subbab 6.5).

#### 5.1.2.2 Rancangan Kelas

Struktur rancangan inkremen pertama ditunjukkan dengan *class diagram* pada Gambar 5.1. Kelas berstereotip «baru» ditambahkan pada inkremen ini, sedangkan kelas berstereotip «diubah» sudah ada pada sistem lama dan disesuaikan. Sistem ditulis dalam JavaScript dengan pola modul, sehingga setiap kelas pada gambar mewakili satu tabel basis data atau satu modul layanan.

Kelas HakPeran menyimpan hak satu peran operasional atas satu fitur dalam empat atribut aksi, sedangkan kelas Fitur menyimpan daftar fitur, aksi yang dapat diatur, penanda data dasar, dan fitur induk untuk aturan ketergantungan. Daftar fitur ditetapkan di dalam kode karena setiap fitur harus dipasangkan dengan titik akhir antarmuka pemrograman. Sebaliknya, nilai hak disimpan di basis data agar dapat diubah pengawas tanpa mengubah kode. Kelas LayananHakAkses memuat, menormalkan, menyimpan, dan memeriksa hak tersebut. Kelas RuteOperasional mewakili rute yang sudah ada, seperti progres dan pembayaran, yang pemeriksaan perannya diganti dengan pemanggilan `authorizeFeature`. Kelas LayananLingkupPerusahaan berasal dari sistem lama dan tetap membatasi data menurut perusahaan pengguna.

**Gambar 5.1 Diagram kelas inkremen 1**

![Diagram kelas inkremen 1](Gambar/UML/Gambar 5.1 Diagram kelas inkremen 1.png){lebar=10.8cm}

#### 5.1.2.3 Rancangan Perilaku

Titik pemeriksaan hak pada alur yang sudah ada ditentukan dengan *sequence diagram*, seperti yang ditunjukkan pada Gambar 5.2. Pemeriksaan hak disisipkan sesudah autentikasi dan sebelum pembatasan per perusahaan. Dengan urutan ini, aksi yang tidak menjadi hak peran ditolak sebelum data operasional diakses, sedangkan aksi yang diizinkan tetap dibatasi pada data perusahaan staf.

**Gambar 5.2 Diagram sekuens pemeriksaan hak aksi**

![Diagram sekuens pemeriksaan hak aksi](Gambar/UML/Gambar 5.2 Diagram sekuens pemeriksaan hak aksi.png){lebar=12.9cm}

Hak peran disimpan sementara di memori selama 10 detik agar setiap permintaan tidak membaca tabel hak. Masa simpan yang singkat membatasi selisih hak bila peladen berjalan pada lebih dari satu proses. Alur pengaturan hak oleh pengawas ditunjukkan pada Gambar 5.3.

**Gambar 5.3 Diagram sekuens pengaturan hak peran**

![Diagram sekuens pengaturan hak peran](Gambar/UML/Gambar 5.3 Diagram sekuens pengaturan hak peran.png)

Aturan ketergantungan dijalankan dua kali, yaitu pada menu Hak Akses agar pengawas langsung melihat akibat perubahannya, dan pada peladen saat hak disimpan dan dimuat. Penegakan di peladen menjadi penentu, sedangkan penegakan pada tampilan hanya membantu pengawas. Seluruh perubahan hak disimpan dalam satu transaksi basis data, lalu dicatat pada *log* aktivitas yang sudah ada beserta hak sebelum dan sesudah perubahan.

#### 5.1.2.4 Rancangan Data

Rancangan data inkremen pertama hanya menambah struktur baru dan tidak mengubah tabel data operasional. Perubahan tersebut ditunjukkan pada Tabel 5.2.

**Tabel 5.2 Perubahan skema basis data inkremen 1**

| Objek | Perubahan | Kebutuhan |
|---|---|---|
| Tipe `user_role` | Ditambah nilai `tim_teknis` dan `cs`; nilai lama tetap ada | KF-01 |
| Tabel `role_permissions` (baru) | Kolom `role`, `fitur`, `lihat`, `tambah`, `ubah`, `hapus`, `updated_by`, `updated_at`; kunci primer (`role`, `fitur`) | KF-03 |
| Batasan `role_permissions_role_check` | Hanya peran `tim_teknis` dan `cs` yang dapat disimpan | KF-03 |
| Batasan `role_permissions_fitur_check` | Hanya 13 fitur pada Tabel 5.1 yang dapat disimpan, sehingga fitur khusus pengawas tidak dapat diberikan melalui basis data | KF-03 |

Keterangan: KF = kebutuhan fungsional pada Tabel 4.8.

Batasan pada tabel `role_permissions` menjadi lapis kedua dari larangan pemberian hak khusus pengawas. Lapis pertama berada pada validasi masukan di peladen. Hak peran tetap, seperti hak pengawas dan pembeli, tidak disimpan di tabel ini karena tidak dapat diatur.

### 5.1.3 Implementasi

#### 5.1.3.1 Bagian Sistem yang Diubah

Implementasi dikerjakan pada cabang kode `skripsi-v2` yang dibuat dari kode sistem yang berjalan per 12 Oktober 2026. Perubahan dibandingkan dengan kode awal yang ditandai `baseline-existing`. Bagian sistem yang diubah ditunjukkan pada Tabel 5.3.

**Tabel 5.3 Bagian sistem yang diubah pada inkremen 1**

| Bagian | Berkas | Perubahan | Kebutuhan |
|---|---|---|---|
| Migrasi | `drizzle/0004_role_permissions.sql`, `0005_role_permissions_rinci.sql` | Nilai peran baru dan tabel hak peran dengan pengaturan awal Tabel 5.1 | KF-01, KF-03 |
| Layanan hak akses | `src/shared/utils/permissions.js` (baru) | Daftar fitur, aturan ketergantungan, pemuatan dan penyimpanan hak, pemeriksaan hak, dan hak unggah berkas | KF-03, KF-04 |
| Rute hak akses | `src/modules/role-permissions/role-permission.routes.js` (baru) | Hak efektif pengguna, pembacaan matriks, dan penyimpanan perubahan oleh pengawas | KF-03 |
| Layanan pengguna | `src/modules/users/user.service.js` dan berkas pendukungnya | Pengelolaan akun staf hanya oleh pengawas, larangan peran admin baru, larangan rangkap pengawas, akun staf wajib terikat perusahaan, dan penonaktifan akun staf | KF-01, KF-02 |
| Rute operasional | 15 berkas rute (progres, dokumentasi, jadwal, kepemilikan, pembayaran, proyek, klaster, unit, serah terima, retensi, dan lainnya) | Pemeriksaan daftar peran diganti `authorizeFeature(fitur, aksi)` | KF-04 |
| Data unit | `src/modules/units/unit.repository.js` | Penanda `terjual` dan `serah_terima_selesai` diambil dari data unit | KF-04 |
| Tampilan | 19 berkas pada panel admin, termasuk `RolePermissionsPage.jsx` (baru) | Menu Hak Akses, menu dan tombol yang menyesuaikan hak, serta pemuatan setiap bagian layar secara terpisah | KF-03, KF-04 |
| Pengujian | `tests/inkremen1-*.test.js` (baru) | Kasus uji *white box* dan *black box* | Bab 6 |

Keterangan: KF = kebutuhan fungsional pada Tabel 4.8.

Secara keseluruhan, peladen berubah pada 34 berkas dengan 1.963 baris tambahan dan 110 baris yang dihapus, sedangkan panel admin berubah pada 19 berkas dengan 522 baris tambahan dan 135 baris yang dihapus. Lebih dari separuh tambahan baris pada peladen merupakan kode pengujian.

#### 5.1.3.2 Pengelolaan Akun Staf

Pengelolaan akun staf memakai menu Pengguna yang sudah ada, dengan aturan baru pada layanan pengguna. Hanya pengawas yang dapat membuat dan mengubah akun staf. Akun tim teknis, CS, dan direksi wajib terikat ke satu perusahaan sehingga pembatasan per perusahaan pada sistem lama tetap berlaku. Peran `admin` tidak dapat diberikan lagi kepada akun baru maupun akun yang diubah perannya. Akun tim teknis dan CS tidak dapat dihapus, melainkan dinonaktifkan, agar catatan *log* aktivitas lama tetap menunjuk akun tersebut. Akun yang dinonaktifkan tidak dapat masuk, dan halaman masuk menampilkan keterangan bahwa akun telah dinonaktifkan.

KF-02 diwujudkan dengan menolak perpindahan akun dari peran pengawas ke peran operasional dan sebaliknya. Satu akun hanya memegang satu peran sehingga rangkap peran hanya dapat terjadi melalui perpindahan tersebut. Dengan penolakan ini, akun yang pernah mengubah data operasional tidak dapat menjadi akun pembaca *log* aktivitas. Perpindahan antara tim teknis dan CS tetap diizinkan karena keduanya merupakan peran operasional.

Penolakan tersebut diterapkan pada fungsi `assertNoSupervisorOperationalMix` yang ditunjukkan pada Algoritme 1. Fungsi ini dipanggil setiap kali pengawas mengubah peran suatu akun. Perubahan ditolak bila peran asal dan peran tujuan melintasi batas antara peran pengawas dan peran operasional, termasuk peran `admin` lama.

**Algoritme 1: Penolakan rangkap peran pengawas dan peran operasional**

```js {baris=64}
  const assertNoSupervisorOperationalMix = (fromRole, toRole) => {
    if (!fromRole || !toRole || fromRole === toRole) return;
    const crosses =
      (fromRole === SUPERVISOR_ROLE && OPERATIONAL_OR_LEGACY.includes(toRole)) ||
      (OPERATIONAL_OR_LEGACY.includes(fromRole) && toRole === SUPERVISOR_ROLE);
    if (crosses) {
      throw new AppError(
        'Peran pengawas tidak dapat dirangkap dengan peran operasional (tim teknis atau CS) pada akun yang sama.',
        400
      );
    }
  };
```

Tampilan pembuatan akun staf ditunjukkan pada Gambar 5.4. Pilihan peran tidak lagi memuat peran `admin` lama, dan isian perusahaan muncul ketika peran tim teknis, CS, atau direksi dipilih.

**Gambar 5.4 Menu Pengguna saat pengawas membuat akun tim teknis**

![Menu Pengguna saat pengawas membuat akun tim teknis](Gambar/Layar/Gambar 5.4 Menu Pengguna saat membuat akun tim teknis.png){lebar=12cm}

#### 5.1.3.3 Menu Hak Akses dan Penegakan Hak

Hak setiap peran disimpan pada tabel `role_permissions` yang dibuat oleh migrasi `0005_role_permissions_rinci.sql`, seperti ditunjukkan pada Algoritme 2. Setiap baris tabel memuat satu pasangan peran dan fitur beserta nilai keempat aksinya. Batasan `CHECK` membatasi peran pada tim teknis dan CS serta membatasi fitur pada 13 fitur Tabel 5.1. Pengaturan awal Tabel 5.1 diisi sesudah tabel dibuat dengan `ON CONFLICT DO NOTHING` sehingga pengaturan yang sudah diubah pengawas tidak tertimpa saat migrasi dijalankan ulang.

**Algoritme 2: Tabel hak peran**

```sql {baris=35}
CREATE TABLE IF NOT EXISTS public.role_permissions (
    role        varchar(50) NOT NULL,
    fitur       varchar(50) NOT NULL,
    lihat       boolean     NOT NULL DEFAULT false,
    tambah      boolean     NOT NULL DEFAULT false,
    ubah        boolean     NOT NULL DEFAULT false,
    hapus       boolean     NOT NULL DEFAULT false,
    updated_by  uuid REFERENCES public.users(id) ON DELETE SET NULL,
    updated_at  timestamp   NOT NULL DEFAULT now(),
    CONSTRAINT role_permissions_pkey PRIMARY KEY (role, fitur),
    CONSTRAINT role_permissions_role_check
        CHECK (role IN ('tim_teknis', 'cs')),
    CONSTRAINT role_permissions_fitur_check
        CHECK (fitur IN ('progres', 'foto_progres', 'jadwal', 'kepemilikan', 'pembayaran',
                         'data_proyek', 'klaster', 'unit',
                         'serah_terima', 'retensi', 'keluhan', 'foto_perbaikan',
                         'akun_pembeli'))
);
```

Menu Hak Akses hanya muncul bagi pengawas. Menu ini menampilkan 13 fitur dalam lima kelompok dengan sakelar lihat, tambah, ubah, dan hapus untuk tim teknis dan CS. Sakelar fitur anak dinonaktifkan bila hak lihat fitur induknya mati, dan aturan ketergantungan ditampilkan sebagai keterangan di bawah tabel. Fitur khusus pengawas ditampilkan terpisah tanpa sakelar.

Penguncian sakelar fitur anak ditunjukkan pada Algoritme 3. Untuk setiap sel, tampilan memeriksa apakah fitur memiliki fitur induk dan apakah hak lihat fitur induk tersebut sedang mati. Bila keduanya terpenuhi, sakelar dinonaktifkan dan diberi keterangan agar pengawas menyalakan hak lihat fitur induk lebih dahulu. Aturan yang sama diterapkan kembali di peladen saat perubahan disimpan sehingga penguncian di tampilan bukan satu-satunya pengaman.

**Algoritme 3: Sakelar hak yang terkunci oleh fitur induk**

```jsx {baris=133}
    const induk = f.induk ? featureByKey[f.induk] : null;
    const lockedByParent = induk && !draft[r.key][induk.key].lihat;
    return (
      <td key={key} className={cls}>
        <input
          type="checkbox"
          aria-label={`${r.label} ${ACTION_LABELS[aksi]} ${f.label}`}
          title={lockedByParent ? `Nyalakan Lihat ${induk.label} lebih dahulu` : undefined}
          className="w-4 h-4 accent-indigo-600 cursor-pointer disabled:cursor-not-allowed disabled:opacity-40"
          checked={value}
          disabled={lockedByParent}
          onChange={() => toggle(r.key, f.key, aksi)}
        />
      </td>
    );
```

Menu Hak Akses menampilkan 13 fitur Tabel 5.1 dalam bentuk tabel centang untuk tim teknis dan CS, seperti ditunjukkan pada Gambar 5.5. Fitur yang bergantung pada fitur lain diberi keterangan di bawah namanya, dan aksi yang tidak berlaku bagi suatu fitur ditandai garis. Sakelar foto sesudah perbaikan bagi CS tampak mati, tetapi hak tersebut tetap diperoleh CS melalui hak ubah keluhan retensi (subbab 5.1.2.1).

Penegakan hak di peladen memakai fungsi `authorizeFeature` pada Algoritme 4. Fungsi ini menerima nama fitur, aksi, dan daftar peran berhak tetap, lalu menghasilkan fungsi *preHandler* yang dijalankan sebelum pengendali rute. Permintaan diteruskan bila peran pengguna termasuk peran berhak tetap atau bila fungsi `hasPermission` menyatakan bahwa peran operasional tersebut memiliki hak atas fitur dan aksi yang diminta. Bila hak tidak ada, peladen membalas kode 403 dengan pesan yang menyebut aksi dan fitur yang ditolak, misalnya "Peran Anda tidak memiliki hak menghapus progres pembangunan."

**Gambar 5.5 Menu Hak Akses dengan pengaturan awal**

![Menu Hak Akses dengan pengaturan awal](Gambar/Layar/Gambar 5.5 Menu Hak Akses dengan pengaturan awal.png){lebar=14cm}

**Algoritme 4: Fungsi authorizeFeature**

```js {baris=199}
export function authorizeFeature(fitur, aksi, ...alsoRoles) {
  assertKnown(fitur, aksi);

  return async (request, reply) => {
    const role = request.user?.role;
    if (!role) return forbidden(reply, 'Forbidden: Insufficient privileges');
    if (alsoRoles.includes(role)) return;
    if (await hasPermission(role, fitur, aksi)) return;
    return forbidden(reply, forbiddenMessage(fitur, aksi));
  };
}
```

Fungsi tersebut dipasang pada setiap rute operasional. Algoritme 5 menunjukkan pemasangannya pada rute progres. Penghapusan progres memakai `authorizeFeature('progres', 'hapus')` sehingga hanya peran yang diberi hak hapus progres yang dapat menghapus. Pembacaan progres menyertakan `super_admin`, `owner`, `direksi`, dan `customer` sebagai peran berhak tetap sehingga hak baca peran tersebut tidak bergantung pada tabel hak.

**Algoritme 5: Pemasangan authorizeFeature pada rute progres**

```js {baris=10}
  const readRoles = authorizeFeature('progres', 'lihat', 'super_admin', 'owner', 'direksi', 'customer');
  const addRoles = authorizeFeature('progres', 'tambah');
  const editRoles = authorizeFeature('progres', 'ubah');
  const deleteRoles = authorizeFeature('progres', 'hapus');
```

Unggah berkas memerlukan perlakuan khusus karena satu titik akhir unggah dipakai untuk bukti pembayaran, foto progres, foto dan dokumen serah terima, foto unit, logo proyek, dan foto keluhan. Pada sistem lama, seluruh unggahan hanya memeriksa peran. Pada implementasi ini, hak unggah diperiksa menurut jenis unggahan, misalnya bukti pembayaran memerlukan hak tambah atau ubah pembayaran, sedangkan foto yang melekat pada progres memerlukan hak tambah foto dokumentasi progres. Pemeriksaan dilakukan sebelum isi berkas dibaca.

Pasangan hak untuk setiap jenis unggahan ditentukan oleh fungsi `uploadPermissionPairs` pada Algoritme 6. Unggahan diizinkan bila peran memiliki salah satu pasangan fitur dan aksi yang dikembalikan fungsi tersebut. Unggahan yang menyertakan nomor progres selalu memerlukan hak tambah foto dokumentasi progres, apa pun jenis unggahannya.

**Algoritme 6: Pasangan hak menurut jenis unggahan**

```js {baris=237}
export const uploadPermissionPairs = (jenis, hasProgressId) => {
  if (hasProgressId) return [['foto_progres', 'tambah']];
  switch (jenis) {
    case 'foto': return [['pembayaran', 'tambah'], ['pembayaran', 'ubah']];
    case 'handover':
    case 'dokumen': return [['serah_terima', 'tambah'], ['serah_terima', 'ubah']];
    case 'unit': return [['unit', 'tambah'], ['unit', 'ubah']];
    case 'logo': return [['data_proyek', 'ubah']];
    case 'retention': return [['keluhan', 'tambah'], ['keluhan', 'ubah'], ['foto_perbaikan', 'tambah']];
    default: return [['foto_progres', 'tambah']];
  }
};
```

Tampilan menyesuaikan hak efektif yang dikirim peladen. Tombol tambah, ubah, dan hapus tidak tampil pada fitur yang tidak menjadi hak peran, tetapi datanya tetap dapat dibaca bila hak lihat ada. Penyesuaian tampilan hanya memudahkan pengguna, sedangkan penentu boleh tidaknya aksi tetap pemeriksaan di peladen. Setiap bagian layar dimuat dengan permintaan terpisah, dan status terjual serta status serah terima diambil dari data unit. Dengan demikian, mematikan hak lihat kepemilikan unit hanya menyembunyikan nama pembeli dan pembayaran, sedangkan daftar unit tetap lengkap.

Gambar 5.6 menunjukkan detail unit yang dibuka oleh CS dengan pengaturan awal. Bagian progres pembangunan hanya dapat dilihat, sedangkan bagian pembayaran memiliki tombol ubah, hapus, dan catat transaksi.

**Gambar 5.6 Detail unit dilihat CS**

![Detail unit dilihat CS](Gambar/Layar/Gambar 5.6 Detail unit dilihat CS.png){lebar=14cm}

#### 5.1.3.4 Kompatibilitas dengan Data dan Fungsi Lama

Kompatibilitas dijaga dengan tiga cara. Pertama, migrasi hanya menambah nilai peran dan tabel baru tanpa mengubah, memindahkan, atau menghapus baris data operasional. Kedua, peran `admin` lama tetap memegang seluruh hak selama masa peralihan sehingga akun lama tetap dapat dipakai sampai akun perorangan dibuat dan akun lama dinonaktifkan sesuai Tabel 4.11. Ketiga, hak peran yang dibaca aplikasi pembeli tidak diubah, sehingga aplikasi pembeli tetap membaca data unitnya, mengajukan keluhan, dan menanggapi serah terima. Ketiga hal ini diuji sebagai regresi pada subbab 6.1.3.

Kompatibilitas data diperiksa dengan membandingkan basis data salinan per 12 Oktober 2026 dengan salinan yang sama sesudah migrasi `0004_role_permissions.sql` dan `0005_role_permissions_rinci.sql` dijalankan. Pembandingan mencakup jumlah dan isi seluruh baris pada 18 tabel, baris yang kehilangan induk pada 28 relasi antartabel, serta total pembayaran setiap kepemilikan unit. Hasilnya ditunjukkan pada Tabel 5.4.

**Tabel 5.4 Basis data sebelum dan sesudah migrasi inkremen 1**

| Aspek | Sebelum migrasi | Sesudah migrasi | Hasil |
|---|---|---|---|
| Jumlah baris pada 18 tabel | 13.478 | 13.478 | Sama, isi setiap baris tidak berubah |
| Baris tanpa induk pada 28 relasi antartabel | 0 | 0 | Sama, seluruh relasi tetap ada |
| Kepemilikan unit dengan total pembayaran sama | 309 | 309 | Sama pada seluruh kepemilikan |

Satu-satunya perbedaan adalah tabel baru `role_permissions` yang berisi hak peran operasional. Dengan demikian, migrasi inkremen pertama memenuhi syarat keutuhan data pada KNF-05, sedangkan penggantian akun lama dilakukan saat modul diterapkan.

Pembuatan 12 akun perorangan dan penonaktifan lima akun `admin` bersama pada Tabel 4.11 baris 1 tidak dilakukan di lingkungan uji karena nama dan surel staf perusahaan belum diperoleh. Di lingkungan uji, peran tim teknis dan CS diwakili akun uji, dan langkah penonaktifan akun lama didemonstrasikan kepada pengawas pada tahap evaluasi inkremen.

### 5.1.4 Perubahan Rancangan selama Inkremen

Selama inkremen pertama terjadi satu perubahan rancangan, yaitu perincian matriks hak akses dari enam modul dengan dua aksi menjadi 13 fitur dengan empat aksi (subbab 5.1.2.1). Perubahan ini dipicu temuan pada uji coba, bukan permintaan perusahaan, dan tidak mengubah pembagian bidang yang sudah dikonfirmasi pengawas. Selain itu, gladi demo menemukan tiga kekurangan yang diperbaiki sebelum pengujian akhir, yaitu hak tim teknis atas isian keluhan retensi, pesan bagi akun nonaktif, dan dialog perubahan peran yang tetap terbuka setelah ditolak. Rincian temuan tersebut disajikan pada subbab 6.1.4.

### 5.1.5 Evaluasi Inkremen

Evaluasi inkremen pertama dilakukan dengan memperagakan 16 skenario demo di lingkungan uji kepada pengawas. Pengawas menilai setiap skenario sebagai sesuai atau tidak sesuai, menjawab sembilan pertanyaan evaluasi tentang pembagian hak, kemudahan menu Hak Akses, dan jumlah akun yang dibutuhkan, lalu memberikan kesimpulan penerimaan. Inkremen pertama dinyatakan selesai bila seluruh skenario dinilai sesuai, seluruh kasus uji lulus, dan pengawas menerima hasilnya.

Evaluasi dilaksanakan secara luring di kantor perusahaan pada 15 Desember 2026. Lingkungan uji memakai salinan data 12 Oktober 2026 yang nama, surel, dan nomor teleponnya sudah disamarkan sehingga sistem yang sedang dipakai perusahaan tidak berubah. Skenario demo disusun dari KF-01 sampai KF-04 dan mencakup pengelolaan akun staf, menu setiap peran, pengaturan hak melalui menu Hak Akses, larangan rangkap peran, serta penonaktifan akun. Hasil penilaian pengawas ditunjukkan pada Tabel 5.5, sedangkan lembar evaluasi yang diisi pengawas, termasuk langkah setiap skenario dan jawaban pertanyaan evaluasi, dimuat pada Lampiran C.

**Tabel 5.5 Hasil skenario demo inkremen 1**

| Kode | Kebutuhan | Skenario | Hasil |
|---|---|---|---|
| D1 | KF-01 | Pengawas membuat akun tim teknis untuk Perusahaan A | Sesuai |
| D2 | KF-01 | Pengawas membuat akun CS untuk Perusahaan A | Sesuai |
| D3 | KF-01 | Pengawas membuat akun tim teknis tanpa memilih perusahaan, lalu sistem menolaknya | Sesuai |
| D4 | KF-04 | Tim teknis hanya melihat menu Dashboard dan Proyek | Sesuai |
| D5 | KF-04 | Tim teknis dapat mengubah dan menghapus progres, tetapi hanya dapat melihat pembayaran | Sesuai |
| D6 | KF-04 | Tim teknis melihat penugasan (kepemilikan unit), jadwal, dan serah terima tanpa tombol tambah, ubah, atau hapus | Sesuai |
| D7 | KF-04 | CS melihat menu Dashboard, Proyek, dan Pengguna untuk akun pembeli | Sesuai |
| D8 | KF-04 | CS mencatat transaksi beserta bukti pembayaran, tetapi hanya dapat melihat progres | Sesuai |
| D9 | KF-03 | Pengawas memberikan hak hapus progres kepada CS melalui menu Hak Akses | Sesuai |
| D10 | KF-03, KF-04 | CS mendapat tombol hapus progres tanpa tombol tambah dan ubah | Sesuai |
| D11 | KF-03, KF-04 | Pengawas mematikan hak lihat pembayaran bagi tim teknis, lalu daftar unit tetap lengkap dan bagian pembayaran tidak tampil | Sesuai |
| D12 | KF-03 | Hak membaca *log*, memulihkan data, mengelola akun staf, dan membuat proyek tidak dapat diberikan kepada tim teknis atau CS | Sesuai |
| D13 | KF-02 | Pengawas mengubah akun tim teknis menjadi pengawas, lalu sistem menolaknya | Sesuai |
| D14 | KF-01 | Pengawas menonaktifkan akun tim teknis tanpa tersedia tombol hapus | Sesuai |
| D15 | KF-01 | Akun yang dinonaktifkan ditolak saat masuk | Sesuai |
| D16 | KF-04 | Tim teknis hanya dapat mengubah foto sesudah perbaikan pada keluhan retensi | Sesuai |

Keterangan: D1 sampai D16 = kode skenario demo; KF = kebutuhan fungsional pada Tabel 4.8.

Seluruh 16 skenario dinilai sesuai oleh pengawas. Pada pertanyaan evaluasi, pengawas menilai pembagian hak sudah sesuai dengan tugas tim teknis dan CS. Data bidang lain cukup dapat dilihat tanpa dapat diubah, dan pembagian isian keluhan retensi antara tim teknis dan CS dinilai tepat. Skenario D16 hanya memeriksa pembatasan pada sisi tim teknis. Kemampuan CS untuk mengubah foto sesudah perbaikan tidak diperagakan sehingga penilaian pengawas tidak mencakup perilaku tersebut. Pembatasan penghapusan proyek pada pengawas serta penutupan *log* aktivitas dan daftar pengguna bagi direksi dan *owner* juga dinilai sesuai. Setiap perusahaan membutuhkan empat akun perorangan, yaitu satu akun CS dan tiga akun tim teknis, sehingga ketiga perusahaan membutuhkan 12 akun. Perusahaan menyetujui penonaktifan akun admin bersama setelah akun perorangan dibuat dan tidak menyampaikan kebutuhan lain terkait akun dan hak akses.

Pengawas menyampaikan satu masukan tentang menu Hak Akses. Empat pilihan hak pada setiap fitur mudah dipahami, tetapi jumlah barisnya terlalu banyak sehingga menu terasa rumit. Pengawas juga menyarankan agar menu tersebut memberi contoh dampak bila suatu hak diubah. Masukan ini tidak mengubah pembagian hak dan tidak menunjukkan ketidaksesuaian sistem dengan kebutuhan sehingga dicatat sebagai saran pengembangan pada Bab 7.

Pengawas menyimpulkan bahwa hasil inkremen pertama diterima tanpa perubahan. Oleh karena itu, tidak ada perubahan sistem sesudah evaluasi. Dengan seluruh skenario dinilai sesuai, seluruh 509 kasus uji lulus (subbab 6.1), dan hasilnya diterima pengawas, inkremen pertama dinyatakan selesai. Pada hari yang sama, penelitian berlanjut ke analisis kebutuhan inkremen kedua melalui wawancara dengan pengawas (subbab 5.2.1).

## 5.2 Inkremen 2: *Log* Aktivitas dan Pemulihan Data

### 5.2.1 Analisis Kebutuhan

Komunikasi inkremen kedua dilakukan melalui wawancara dengan pengawas pada 15 Desember 2026 di kantor perusahaan, sesudah evaluasi inkremen pertama selesai. Wawancara ini mengonfirmasi bahan awal kebutuhan inkremen kedua yang disusun sebelum inkremen pertama. Hasil akhirnya disajikan pada Bab 4, yaitu kebutuhan KF-05 sampai KF-10 pada Tabel 4.8, pasangan entitas dan operasi yang dicatat pada Tabel 4.9, dan skenario UC07 sampai UC09. Inkremen ini menangani faktor penyebab masalah kedua, yaitu perubahan dan penghapusan data yang tidak dapat ditelusuri maupun dipulihkan.

Wawancara mengubah sebagian bahan awal. Perubahan tersebut ditunjukkan pada Tabel 5.6.

**Tabel 5.6 Perubahan kebutuhan inkremen 2 atas bahan awal**

| Bahan awal | Perubahan | Kebutuhan akhir | Sumber |
|---|---|---|---|
| Pencatatan *log* aktivitas pada 10 entitas dan 30 pasangan entitas dan operasi | Diperluas menjadi 11 entitas dan 39 pasangan sesuai daftar yang disetujui pengawas | KF-05, Tabel 4.9 | B2.1, B2.2, B6 |
| Pencatatan aksi yang ditolak | Dihapus karena pengawas menyatakan tidak perlu; penolakan aksi tetap dijalankan oleh KF-04 | – | B2.6 |
| *Log* aktivitas tidak dapat diubah atau dihapus selama data perusahaan masih disimpan | Masa simpan *log* aktivitas ditetapkan 30 hari | KF-06 | B2.7, B2.8 |
| Pembacaan *log* aktivitas dengan saringan entitas, pelaku, dan rentang waktu serta halaman riwayat progres per unit | Kebutuhan utama menjadi pencarian per unit; halaman riwayat progres dihapus | KF-07 | B2.3, B2.4, B2.5 |
| Hapus sementara pada progres, foto, dan pembayaran | Berlaku pada seluruh entitas yang dapat dihapus pada Tabel 4.9 | KF-08 | B3.1, B3.2, B3.3, B3.5 |
| Pemulihan data terhapus beserta relasinya | Relasi mencakup foto progres | KF-09 | B3.3, B3.4 |
| – | Kebutuhan baru berupa pemusnahan data terhapus oleh pengawas sebelum masa simpan berakhir | KF-10 | B3.6, B4.1 |

Keterangan: KF = kebutuhan fungsional pada Tabel 4.8; kode B = jawaban wawancara kebutuhan inkremen kedua, misalnya B2.8 = butir 8 bagian B.2.

Karena pencatatan aksi yang ditolak dihapus, nomor kebutuhan sesudahnya bergeser satu dan pemusnahan data menjadi KF-10. Pengawas juga menyatakan tidak memerlukan pemberitahuan kepada staf saat datanya dipulihkan (B3.7). Lingkup inkremen kedua ditetapkan sebagai berikut.

1. Setiap pembuatan, perubahan, penghapusan, dan pemulihan pada 39 pasangan Tabel 4.9 tercatat beserta pelaku, waktu, nilai lama, dan nilai baru (KF-05).
2. Catatan *log* aktivitas tidak dapat diubah atau dihapus pengguna dan disimpan selama 30 hari, dengan pengecualian yang hanya dijalankan sistem (KF-06).
3. Hanya pengawas yang dapat membaca *log* aktivitas dan mencarinya per unit (KF-07).
4. Penghapusan bersifat sementara dengan masa simpan 30 hari yang dapat diubah pengawas (KF-08).
5. Pengawas dapat memulihkan data terhapus beserta relasinya (KF-09) dan memusnahkannya sebelum masa simpan berakhir (KF-10).

Urutan pengerjaan mengikuti permintaan pengawas, yaitu *log* aktivitas lebih dahulu, kemudian hapus sementara, pemulihan, dan pemusnahan (B5.1).

### 5.2.2 Perancangan

#### 5.2.2.1 Rancangan Isi Catatan dan Hapus Sementara

Pengawas meminta seluruh perubahan dicatat (B2.1) tanpa merinci isi setiap catatan. Isi catatan ditetapkan peneliti menurut definisi catatan lengkap pada subbab 3.8, seperti ditunjukkan pada Tabel 5.7.

**Tabel 5.7 Isi catatan *log* aktivitas**

| Isi | Keterangan | Buat | Ubah | Hapus | Pulihkan |
|---|---|---|---|---|---|
| Pelaku dan perannya | Akun perorangan yang menjalankan aksi; kosong bila aksi dijalankan tugas terjadwal | ✓ | ✓ | ✓ | ✓ |
| Waktu | Waktu basis data saat transaksi berjalan | ✓ | ✓ | ✓ | ✓ |
| Aksi | Buat, ubah, hapus, pulihkan, atau musnahkan | ✓ | ✓ | ✓ | ✓ |
| Data yang dituju | Jenis data, identitas baris, unit, dan perusahaan | ✓ | ✓ | ✓ | ✓ |
| Nilai lama | Kolom yang berubah sebelum diubah, atau isi data yang dihapus | – | ✓ | ✓ | – |
| Nilai baru | Isi data yang dibuat atau dipulihkan, atau kolom yang berubah sesudah diubah | ✓ | ✓ | – | ✓ |

Untuk perubahan, catatan hanya menyimpan kolom yang nilainya berubah agar pengawas langsung melihat apa yang diubah. Perubahan yang hanya menyentuh kolom turunan, seperti waktu pembaruan atau total pembayaran yang dihitung sistem, tidak dicatat karena bukan tindakan pengguna. Sesuai KNF-06, kata sandi dan token tidak disimpan. Perubahan kata sandi hanya ditandai "(diubah)" tanpa nilainya. Unit dan perusahaan disimpan pada setiap catatan agar pencarian per unit (KF-07) tetap dapat dilakukan meskipun unitnya kemudian terhapus.

Peneliti juga menetapkan tiga keputusan perancangan yang tidak berasal langsung dari jawaban pengawas. Pertama, *log* aktivitas dapat disaring menurut jenis data, pelaku, dan rentang waktu sebagai pelengkap pencarian per unit karena saringan tersebut diperlukan pada skenario analisis perbandingan (Tabel 3.5). Kedua, pemusnahan data dan perubahan masa simpan juga dicatat agar aksi pengawas tercatat atas akun perorangan seperti aksi staf (KNF-01). Ketiga, catatan yang berumur lebih dari 30 hari dihapus oleh tugas terjadwal sebagai cara memenuhi masa simpan *log* aktivitas pada KF-06.

Hapus sementara dapat dirancang dengan dua cara. Cara pertama menambahkan kolom penanda waktu hapus pada setiap tabel, lalu menyaring baris bertanda di setiap kueri. Cara ini mengharuskan seluruh kueri sistem lama diubah, termasuk kueri aplikasi pembeli dan perhitungan total pembayaran. Satu kueri yang terlewat akan menampilkan atau menghitung data terhapus. Cara kedua menyalin baris yang dihapus ke tabel arsip, lalu menghapus baris aslinya. Peneliti memilih cara kedua karena baris terhapus benar-benar keluar dari tabelnya sehingga seluruh kueri lama, total pembayaran, dan aplikasi pembeli tidak lagi melihatnya tanpa perlu diubah (KF-08, KNF-04).

Baris yang terhapus dalam satu aksi membentuk satu kelompok penghapusan. Misalnya, penghapusan progres juga menghapus foto dokumentasinya, dan penghapusan kepemilikan unit juga menghapus pembayarannya melalui penghapusan berantai pada basis data. Satu kelompok dipulihkan bersama sehingga progres kembali beserta fotonya (KF-09). Pada sistem lama, penghapusan progres hanya melepas hubungan foto dari progresnya sehingga foto tetap tampil tanpa progres. Pada inkremen ini, foto ikut dihapus bersama progresnya agar keduanya masuk ke kelompok yang sama.

#### 5.2.2.2 Rancangan Kelas

Struktur rancangan inkremen kedua ditunjukkan dengan *class diagram* pada Gambar 5.7. Stereotip «baru» dan «diubah» memiliki arti yang sama dengan Gambar 5.1.

**Gambar 5.7 Diagram kelas inkremen 2**

![Diagram kelas inkremen 2](Gambar/UML/Gambar 5.7 Diagram kelas inkremen 2.png){lebar=11.5cm}

Kelas LogAktivitas, DataTerhapus, dan Pengaturan mewakili tiga tabel baru. LogAktivitas menyimpan isi catatan pada Tabel 5.7. DataTerhapus menyimpan salinan utuh setiap baris terhapus beserta kelompok penghapusannya (`txId`), sedangkan Pengaturan menyimpan masa simpan data terhapus dan masa simpan *log* aktivitas. Kelas PencatatAktivitas mewakili *trigger* basis data yang dipasang pada 14 tabel operasional. Kelas KonteksAktor membungkus setiap permintaan pengubah data dengan satu transaksi yang memuat identitas pelaku. Kelas LayananAktivitas membaca *log* aktivitas serta memulihkan dan memusnahkan data terhapus. Seluruh rute layanan ini hanya dapat diakses pengawas. Kelas TugasMasaSimpan menjalankan pemusnahan otomatis setiap hari.

#### 5.2.2.3 Rancangan Perilaku

Pencatatan ditempatkan pada basis data, bukan pada kode setiap rute. Sistem lama memiliki puluhan rute pengubah data, dan pencatatan di setiap rute berisiko terlewat pada satu rute. Dengan *trigger*, setiap perubahan baris pada tabel yang dicatat selalu menghasilkan catatan, apa pun rute yang mengubahnya. Akan tetapi, basis data tidak mengetahui pengguna aplikasi yang sedang masuk. Karena itu, aplikasi memasang identitas pelaku pada transaksi sebelum pengendali rute dijalankan, lalu *trigger* membaca identitas tersebut. Alur ini ditunjukkan pada Gambar 5.8.

Perubahan data, salinan ke tabel arsip, dan catatan *log* aktivitas berada dalam satu transaksi. Bila salah satu langkah gagal, seluruhnya dibatalkan sehingga tidak ada perubahan tanpa catatan (KNF-02). Hal ini mengubah sifat *log* aktivitas sistem lama, yang kegagalan pencatatannya diabaikan agar operasi tetap berjalan.

**Gambar 5.8 Diagram sekuens perubahan data dan pencatatan *log***

![Diagram sekuens perubahan data dan pencatatan log](Gambar/UML/Gambar 5.8 Diagram sekuens perubahan data dan pencatatan log.png){lebar=11.4cm}

Alur pemulihan data terhapus ditunjukkan pada Gambar 5.9. Pemulihan ditolak bila kelompok tidak ditemukan atau masa simpannya sudah berakhir. Bila masih dalam masa simpan, setiap baris dimasukkan kembali dengan identitas dan isi semula, dimulai dari data induk, sehingga relasi antardata kembali seperti sebelum dihapus. Pemasukan kembali tersebut memicu *trigger* yang sama sehingga pemulihan tercatat sebagai operasi pulihkan.

**Gambar 5.9 Diagram sekuens pemulihan data terhapus**

![Diagram sekuens pemulihan data terhapus](Gambar/UML/Gambar 5.9 Diagram sekuens pemulihan data terhapus.png)

#### 5.2.2.4 Rancangan Data

Rancangan data inkremen kedua menambah tiga tabel dan memasang *trigger* pada tabel yang sudah ada. Kolom tabel data operasional tidak diubah. Perubahan tersebut ditunjukkan pada Tabel 5.8.

**Tabel 5.8 Perubahan skema basis data inkremen 2**

| Objek | Perubahan | Kebutuhan |
|---|---|---|
| Tabel `activity_logs` (baru) | Kolom pelaku, peran, operasi, tabel, identitas baris, unit, perusahaan, nilai lama, nilai baru, waktu, dan kelompok transaksi | KF-05, KF-07 |
| Tabel `deleted_records` (baru) | Salinan utuh baris terhapus beserta kelompok penghapusan, unit, perusahaan, pelaku, dan waktu hapus | KF-08, KF-09 |
| Tabel `app_settings` (baru) | Masa simpan data terhapus dan masa simpan *log* aktivitas, masing-masing 30 hari | KF-06, KF-08 |
| Fungsi `pr_catat_aktivitas` dan *trigger*-nya pada 14 tabel | Mencatat setiap pembuatan, perubahan, dan penghapusan baris; menyalin baris terhapus ke `deleted_records` | KF-05, KF-08 |
| Fungsi `pr_kunci_log` dan *trigger*-nya pada `activity_logs` | Menolak perubahan dan penghapusan catatan *log* kecuali oleh pemeliharaan sistem | KF-06 |

Keterangan: KF = kebutuhan fungsional pada Tabel 4.8.

Empat belas tabel tersebut terdiri atas sebelas tabel data pada Tabel 4.9, yaitu keluhan retensi dicatat terpisah dari retensi, ditambah tabel akun, hak peran, dan pengaturan. Tabel akun, hak peran, dan pengaturan dicatat tanpa salinan arsip. Akun tim teknis dan CS hanya dinonaktifkan, sedangkan hak peran dan pengaturan hanya diubah. Akun pembeli, direksi, *owner*, dan pengawas masih dapat dihapus dan tidak dapat dipulihkan. Celah pada akun pengawas dibahas sebagai saran pada Bab 7. Pengecualian pada `pr_kunci_log` hanya dipakai pemusnahan otomatis sesudah masa simpan dan pengosongan isi catatan saat data pribadi pembeli dimusnahkan (KF-10). Melalui aplikasi, pengecualian tersebut hanya dinyalakan oleh layanan pemusnahan untuk mengosongkan nilai, bukan untuk mengubah atau menghapus catatan secara bebas. Perlindungan ini berlaku terhadap pengguna aplikasi, bukan terhadap pemegang akun basis data.

### 5.2.3 Implementasi

#### 5.2.3.1 Bagian Sistem yang Diubah

Implementasi dikerjakan pada cabang kode yang sama dengan inkremen pertama, dimulai dari kode akhir inkremen pertama. Bagian sistem yang diubah ditunjukkan pada Tabel 5.9.

**Tabel 5.9 Bagian sistem yang diubah pada inkremen 2**

| Bagian | Berkas | Perubahan | Kebutuhan |
|---|---|---|---|
| Migrasi | `drizzle/0006_log_aktivitas.sql`, `0007_log_status_jadwal.sql` | Tabel *log* aktivitas, arsip data terhapus, dan pengaturan; fungsi dan *trigger* pencatat serta pengunci *log* | KF-05, KF-06, KF-08 |
| Konteks pelaku | `src/shared/utils/konteksAktor.js` (baru), `src/config/database.js`, `src/app.js` | Satu transaksi berpelaku untuk setiap permintaan pengubah data | KF-05, KNF-02 |
| Layanan dan rute aktivitas | `src/modules/aktivitas/` (baru) | Pembacaan *log*, daftar data terhapus, pemulihan, pemusnahan, dan pengaturan masa simpan | KF-07 sampai KF-10 |
| Tugas terjadwal | `src/jobs/masa-simpan.cron.js` (baru), `src/server.js` | Pemusnahan harian data dan catatan *log* yang melewati masa simpan | KF-06, KF-08 |
| Progres dan dokumentasi | `progress.repository.js`, `documentation.service.js` | Foto ikut terhapus bersama progresnya; berkas foto baru dihapus dari penyimpanan saat dimusnahkan | KF-08, KF-09 |
| Tampilan | `src/pages/aktivitas/` (baru), menu samping, rute, dan layanan antarmuka pemrograman | Menu Log Aktivitas dan Data Terhapus bagi pengawas beserta pencarian, saringan, dan jendela rinciannya | KF-07 sampai KF-10 |
| Pesan galat unggah | `src/components/ui/index.jsx` dan empat halaman pengunggah | Penjelasan galat unggah berkas tampil sebagai teks | – |
| Penyimpanan berkas uji | `src/shared/utils/localFiles.js` (baru), `storage.js` | Berkas disimpan pada komputer pengembang bila penyimpanan awan tidak aktif; hanya berlaku di lingkungan uji | – |
| Pengujian | `tests/inkremen2-*.test.js` pada peladen dan tiga berkas uji panel admin (baru) | Kasus uji *white box* dan *black box*; pemeriksaan tampilan saringan, rincian *log*, dan pesan galat | Bab 6 |

Keterangan: KF = kebutuhan fungsional pada Tabel 4.8; KNF = kebutuhan nonfungsional pada Tabel 4.10.

Secara keseluruhan, peladen berubah pada 17 berkas dengan 2.025 baris tambahan dan 8 baris yang dihapus, sedangkan panel admin berubah pada 20 berkas dengan 755 baris tambahan dan 6 baris yang dihapus. Sebanyak 1.071 baris tambahan pada peladen dan 81 baris tambahan pada panel admin merupakan kode pengujian. Modul rute operasional dari inkremen pertama tidak diubah, kecuali pada penghapusan progres dan foto, karena pencatatan dan hapus sementara dijalankan oleh basis data.

#### 5.2.3.2 Pencatatan *Log* Aktivitas

Catatan *log* aktivitas disimpan pada tabel `activity_logs` yang dibuat oleh migrasi `0006_log_aktivitas.sql`, seperti ditunjukkan pada Algoritme 7. Kolom `nilai_lama` dan `nilai_baru` bertipe JSON. Dengan demikian, satu tabel dapat menampung catatan dari seluruh jenis data. Kolom `tx_id` berisi nomor transaksi basis data sehingga seluruh catatan dari satu aksi dapat dikenali sebagai satu kelompok. Nomor ini dapat berulang bila data dipindahkan ke peladen basis data baru sehingga perlu diperhatikan saat penerapan. Batasan `CHECK` membatasi operasi pada lima jenis aksi.

**Algoritme 7: Tabel *log* aktivitas**

```sql {baris=27}
CREATE TABLE IF NOT EXISTS public.activity_logs (
    id          bigserial PRIMARY KEY,
    tx_id       bigint NOT NULL DEFAULT txid_current(),
    actor_id    uuid,
    actor_role  text,
    operasi     text NOT NULL CHECK (operasi IN ('buat', 'ubah', 'hapus', 'pulihkan', 'musnahkan')),
    tabel       text NOT NULL,
    row_id      text,
    unit_id     uuid,
    company_id  uuid,
    nilai_lama  jsonb,
    nilai_baru  jsonb,
    created_at  timestamptz NOT NULL DEFAULT now()
);
```

Identitas pelaku dipasang oleh fungsi `pasangTransaksiPermintaan` pada Algoritme 8. Fungsi ini membungkus pengendali setiap rute dengan metode POST, PUT, PATCH, dan DELETE. Sebelum pengendali dijalankan, transaksi dibuka dan identitas serta peran pengguna dipasang sebagai pengaturan transaksi. Objek basis data pada sistem lama diarahkan ke transaksi tersebut selama permintaan berjalan sehingga kode rute lama tidak perlu diubah. Transaksi disimpan ketika pengendali selesai atau ketika respons mulai dikirim, tergantung mana yang terjadi lebih dahulu. Bila penyimpanan transaksi gagal, respons sukses diganti dengan galat agar klien tidak menerima respons sukses untuk perubahan yang batal.

**Algoritme 8: Pembungkus transaksi berpelaku**

```js {baris=65}
    route.handler = function handlerBertransaksi(request, reply) {
      let sinyalKirim;
      const mulaiKirim = new Promise((resolve) => { sinyalKirim = resolve; });
      request.prSinyalKirim = sinyalKirim;

      const store = { tx: null };
      let hasilHandler;
      const selesai = baseDb
        .transaction(async (tx) => {
          await pasangPelaku(tx, request.user);
          store.tx = tx;
          hasilHandler = Promise.resolve(penyimpanan.run(store, () => handlerAsli.call(this, request, reply)));
          await Promise.race([hasilHandler, mulaiKirim]);
        })
        .finally(() => { store.tx = null; });

      request.prTransaksiSelesai = selesai.then(() => null, (err) => err);
      return selesai.then(() => hasilHandler);
    };
```

Pembentukan catatan dilakukan oleh fungsi *trigger* `pr_catat_aktivitas` pada Algoritme 9. Fungsi ini menentukan identitas baris, unit, dan perusahaan, lalu menangani setiap jenis operasi pada cabangnya sendiri. Untuk penyisipan, operasi dicatat sebagai pulihkan bila transaksi sedang menjalankan pemulihan dan sebagai buat bila tidak. Untuk perubahan, catatan dilewati bila hanya kolom turunan yang berubah, kata sandi diganti tanda, dan hanya kolom yang berubah yang disimpan. Untuk penghapusan, baris utuh disalin ke `deleted_records` bila tabel tersebut termasuk data yang dapat dipulihkan. Fungsi ini juga menjadi objek pengujian *white box* F7 pada subbab 6.2.2.

**Algoritme 9: Fungsi *trigger* pr_catat_aktivitas**

```sql {baris=128}
CREATE OR REPLACE FUNCTION public.pr_catat_aktivitas() RETURNS trigger
LANGUAGE plpgsql AS $$
DECLARE
    v_abaikan text[] := COALESCE(TG_ARGV[1:TG_NARGS - 1], '{}');
    v_rahasia text[] := ARRAY['password_hash', 'apple_refresh_token'];
    v_asli    jsonb := COALESCE(to_jsonb(NEW), to_jsonb(OLD));
    v_lama    jsonb;
    v_baru    jsonb;
    v_operasi text;
    v_row_id  text;
    v_unit    uuid;
    v_company uuid;
    v_aktor   uuid := NULLIF(current_setting('pr.actor_id', true), '')::uuid;
    v_peran   text := NULLIF(current_setting('pr.actor_role', true), '');
BEGIN
    -- Identitas baris: hak peran dan pengaturan tidak memiliki kolom id.
    IF TG_TABLE_NAME = 'role_permissions' THEN
        v_row_id := (v_asli->>'role') || ':' || (v_asli->>'fitur');
    ELSIF TG_TABLE_NAME = 'app_settings' THEN
        v_row_id := v_asli->>'kunci';
    ELSE
        v_row_id := v_asli->>'id';
    END IF;
    v_unit := public.pr_unit_id(TG_TABLE_NAME, v_asli);
    v_company := public.pr_company_id(TG_TABLE_NAME, v_asli, v_unit);

    IF TG_OP = 'INSERT' THEN
        v_baru := to_jsonb(NEW) - v_rahasia;
        IF current_setting('pr.operasi', true) = 'pulihkan' THEN
            v_operasi := 'pulihkan';
        ELSE
            v_operasi := 'buat';
        END IF;
    ELSIF TG_OP = 'UPDATE' THEN
        v_lama := to_jsonb(OLD);
        v_baru := to_jsonb(NEW);
        -- Perubahan yang hanya menyentuh kolom turunan (misalnya total_dibayar yang dihitung
        -- trigger lain, atau updated_at) tidak dicatat sebagai tindakan pengguna.
        IF (v_lama - v_abaikan) = (v_baru - v_abaikan) THEN
            RETURN NULL;
        END IF;
        -- Minimasi isi log (KNF-06): perubahan kata sandi hanya ditandai tanpa nilainya.
        IF (v_baru->'password_hash') IS DISTINCT FROM (v_lama->'password_hash') THEN
            v_baru := jsonb_set(v_baru, '{password_hash}', '"(diubah)"');
            v_lama := jsonb_set(v_lama, '{password_hash}', 'null');
        END IF;
        -- Simpan hanya kolom yang berubah beserta nilai lama dan barunya.
        SELECT jsonb_object_agg(b.key, b.value), jsonb_object_agg(b.key, v_lama->b.key)
          INTO v_baru, v_lama
          FROM jsonb_each(v_baru) b
         WHERE NOT (b.key = ANY (v_abaikan || v_rahasia[2:]))
           AND (v_lama->b.key) IS DISTINCT FROM b.value;
        v_operasi := 'ubah';
    ELSE
        v_lama := to_jsonb(OLD) - v_rahasia;
        v_operasi := 'hapus';
        -- Hapus sementara: salin baris utuh ke arsip sebelum dihapus, sehingga baris anak
        -- dalam penghapusan berantai menemukan induknya di arsip.
        IF TG_ARGV[0] = 'arsip' THEN
            INSERT INTO public.deleted_records (tabel, row_id, data, unit_id, company_id, deleted_by, deleted_by_role)
            VALUES (TG_TABLE_NAME, v_row_id, to_jsonb(OLD), v_unit, v_company, v_aktor, v_peran);
        END IF;
    END IF;

    INSERT INTO public.activity_logs
        (actor_id, actor_role, operasi, tabel, row_id, unit_id, company_id, nilai_lama, nilai_baru)
    VALUES (v_aktor, v_peran, v_operasi, TG_TABLE_NAME, v_row_id, v_unit, v_company, v_lama, v_baru);

    -- Trigger BEFORE DELETE harus mengembalikan OLD agar penghapusan berlanjut; nilai
    -- kembali trigger AFTER INSERT/UPDATE diabaikan.
    RETURN OLD;
END $$;
```

Menu Log Aktivitas hanya muncul bagi pengawas. Menu ini menampilkan catatan terbaru lebih dahulu. Pengawas dapat mencari catatan dengan kata kunci atau dengan saringan unit, jenis data, pelaku, dan rentang tanggal. Setiap baris dapat dibuka dalam jendela rincian yang menampilkan kolom yang berubah beserta nilai lama dan nilai barunya. Gambar 5.10 menunjukkan pencarian *log* aktivitas satu unit sesudah tim teknis menghapus suatu progres dan pengawas memulihkannya.

**Gambar 5.10 Menu Log Aktivitas dengan pencarian per unit**

![Menu Log Aktivitas dengan pencarian per unit](Gambar/Layar/Gambar 5.10 Menu Log Aktivitas dengan pencarian per unit.png){lebar=12.8cm}

#### 5.2.3.3 Hapus Sementara, Pemulihan, dan Pemusnahan

Hapus sementara tidak memerlukan perubahan pada rute penghapusan karena penyalinan ke arsip dijalankan oleh *trigger* pada Algoritme 9. Perubahan hanya diperlukan pada dua tempat. Penghapusan progres kini juga menghapus foto dokumentasinya agar keduanya masuk satu kelompok, dan penghapusan foto tidak lagi menghapus berkasnya dari penyimpanan karena berkas tersebut masih diperlukan bila datanya dipulihkan.

Pemulihan dijalankan oleh fungsi `pulihkan` pada Algoritme 10. Fungsi ini mengambil seluruh baris satu kelompok penghapusan dan menolak pemulihan bila salah satu barisnya sudah melewati masa simpan. Baris kemudian diurutkan dari data induk ke data anak dan dimasukkan kembali dengan identitas dan isi semula. Bila basis data menolak suatu baris, pemulihan dibatalkan dengan pesan yang menjelaskan sebabnya, misalnya data induknya juga masih terhapus. Sesudah berhasil, kelompok tersebut dihapus dari arsip dan persentase progres unit dihitung ulang bila yang dipulihkan adalah progres. Total pembayaran kepemilikan unit dihitung ulang dengan sendirinya oleh *trigger* `update_total_dibayar` dari sistem lama. Fungsi ini menjadi objek pengujian *white box* F10 pada subbab 6.2.2.

**Algoritme 10: Fungsi pulihkan**

```js {baris=289}
export const pulihkan = async (id) => {
  const baris = await ambilKelompok(id);
  const { masaSimpanHari } = await ambilMasaSimpan();
  const batas = Date.now() - masaSimpanHari * 86400000;
  if (baris.some((b) => new Date(b.deleted_at).getTime() < batas)) {
    throw new AppError('Masa simpan data ini sudah berakhir sehingga tidak dapat dipulihkan.', 410);
  }

  baris.sort((a, b) => URUTAN_PULIH.indexOf(a.tabel) - URUTAN_PULIH.indexOf(b.tabel) || Number(a.id) - Number(b.id));

  await db.execute(sql`SELECT set_config('pr.operasi', 'pulihkan', true)`);
  try {
    for (const b of baris) {
      await db.execute(sql`
        INSERT INTO ${sql.identifier(b.tabel)}
        SELECT * FROM jsonb_populate_record(NULL::${sql.identifier(b.tabel)}, ${JSON.stringify(b.data)}::jsonb)
      `);
    }
  } catch (err) {
    const kode = err.code ?? err.cause?.code;
    if (kode === '23503') {
      throw new AppError('Data induknya juga terhapus. Pulihkan data induknya lebih dahulu.', 409);
    }
    if (kode === '23505') {
      throw new AppError('Data dengan identitas yang sama sudah ada sehingga tidak dapat dipulihkan.', 409);
    }
    throw err;
  }
  await db.execute(sql`SELECT set_config('pr.operasi', '', true)`);

  await db.execute(sql`DELETE FROM deleted_records WHERE tx_id = ${String(id)}::bigint`);

  const unitProgres = [...new Set(baris.filter((b) => b.tabel === 'progress').map((b) => b.unit_id).filter(Boolean))];
  for (const unitId of unitProgres) await hitungUlangProgresUnit(unitId);

  await clearDashboardCache().catch(() => {});
  return { dipulihkan: baris.length };
};
```

Pemusnahan menghapus kelompok dari arsip sehingga data tersebut tidak dapat dipulihkan lagi, lalu mencatatnya sebagai operasi musnahkan. Bila kelompok tersebut memuat pembayaran atau kepemilikan unit, nilai lama dan nilai baru pada catatan *log* aktivitas data tersebut dikosongkan, sedangkan pelaku, waktu, dan aksinya tetap tersimpan (KF-10). Berkas foto baru dihapus dari penyimpanan sesudah transaksi pemusnahan tersimpan. Pemusnahan yang sama dijalankan tugas terjadwal setiap hari pukul 01.00 untuk data terhapus yang melewati masa simpan, sekaligus menghapus catatan *log* aktivitas yang berumur lebih dari 30 hari.

Menu Data Terhapus menampilkan setiap kelompok penghapusan beserta jenis data, unit, pelaku penghapusan, waktu hapus, dan sisa masa simpan, seperti ditunjukkan pada Gambar 5.11. Daftar tersebut dapat dicari dan disaring dengan cara yang sama seperti menu Log Aktivitas. Setiap kelompok dapat dibuka dalam jendela rincian yang menampilkan isi data yang dihapus, termasuk foto progres, sehingga pengawas dapat memeriksanya sebelum memulihkan atau memusnahkan data. Kedua aksi tersebut meminta konfirmasi lebih dahulu. Masa simpan dapat diubah antara 1 dan 365 hari melalui tombol di bagian kanan atas halaman.

**Gambar 5.11 Menu Data Terhapus**

![Menu Data Terhapus](Gambar/Layar/Gambar 5.11 Menu Data Terhapus.png){lebar=14cm}

#### 5.2.3.4 Kompatibilitas dengan Data dan Fungsi Lama

Kompatibilitas dijaga dengan tiga cara. Pertama, migrasi hanya menambah tabel, fungsi, dan *trigger* tanpa mengubah kolom atau baris data operasional. Kedua, kode sistem lama hampir tidak diubah karena pencatatan dan hapus sementara dijalankan oleh basis data. Perubahan hanya dilakukan pada penghapusan progres dan foto (subbab 5.2.3.3). Ketiga, aplikasi pembeli tidak menerima data terhapus karena membaca tabel yang sama dengan panel admin (KNF-04). Seluruh kasus uji inkremen pertama dijalankan ulang sebagai regresi pada subbab 6.2.

Kompatibilitas data diperiksa dengan cara yang sama seperti inkremen pertama. Basis data salinan per 12 Oktober 2026 dibandingkan dengan salinan yang sama sesudah migrasi inkremen pertama dan kedua, yaitu `0004` sampai `0007`, dijalankan. Hasilnya ditunjukkan pada Tabel 5.10.

**Tabel 5.10 Basis data sebelum dan sesudah migrasi inkremen 2**

| Aspek | Sebelum migrasi | Sesudah migrasi | Hasil |
|---|---|---|---|
| Jumlah baris pada 18 tabel | 13.478 | 13.478 | Sama, isi setiap baris tidak berubah |
| Baris tanpa induk pada 28 relasi antartabel | 0 | 0 | Sama, seluruh relasi tetap ada |
| Kepemilikan unit dengan total pembayaran sama | 309 | 309 | Sama pada seluruh kepemilikan |

Perbedaannya hanya berupa empat tabel baru, yaitu `role_permissions` dari inkremen pertama serta `activity_logs`, `deleted_records`, dan `app_settings` dari inkremen kedua. Sebanyak 1.001 catatan *log* aktivitas lama pada tabel `audit_logs` dipertahankan apa adanya sesuai Tabel 4.11. Dengan demikian, migrasi inkremen kedua memenuhi syarat keutuhan data pada KNF-05.

Pencatatan lama ke tabel `audit_logs` masih berjalan pada modul kepemilikan unit, akun, proyek, klaster, unit, perusahaan, hak peran, dan autentikasi. Catatan pada tabel tersebut dapat memuat data pribadi, seperti nama pembeli dan nominal pembayaran. Pemusnahan pada KF-10 dan masa simpan 30 hari hanya berlaku pada tabel `activity_logs`. Karena itu, data pribadi pada tabel lama tetap tersimpan sesudah datanya dimusnahkan, dan hal ini dicatat sebagai keterbatasan pada subbab 6.5.

### 5.2.4 Perubahan Rancangan selama Inkremen

Selama inkremen kedua terjadi tiga perubahan rancangan. Pertama, Tabel 4.11 baris 5 merencanakan agar *trigger* `update_total_dibayar` mengabaikan pembayaran yang dihapus sementara. Karena hapus sementara diwujudkan dengan tabel arsip (subbab 5.2.2.1), pembayaran terhapus sudah keluar dari tabelnya sehingga *trigger* tersebut menghitung ulang total pembayaran tanpa perlu diubah. Kedua, fungsi `pr_catat_aktivitas` disusun ulang sebelum pengujian *white box* agar setiap jenis operasi ditangani pada cabangnya sendiri. Bentuk pertamanya memeriksa jenis operasi di empat tempat sehingga sebagian jalur tidak dapat ditempuh. Perilaku pencatatannya tidak berubah. Ketiga, perubahan status jadwal pembangunan yang semula dianggap kolom turunan ternyata juga dapat diubah staf secara langsung. Migrasi `0007_log_status_jadwal.sql` menambahkan kolom tersebut ke daftar kolom yang dicatat. Selain itu, pembungkus transaksi pada Algoritme 8 diperbaiki karena permintaan sempat tertahan. Rincian temuan tersebut disajikan pada subbab 6.2.4.

Selain perubahan rancangan, tampilan menu Log Aktivitas dan Data Terhapus disempurnakan sebelum uji penerimaan tanpa mengubah aturan pencatatan dan pemulihan. Saringan dipindahkan ke jendela tersendiri, pencarian dengan kata kunci ditambahkan, dan rincian catatan maupun data terhapus ditampilkan dalam jendela agar daftar tetap ringkas. Sesudah pelaksanaan pertama uji penerimaan, rincian *log* aktivitas diperbaiki agar perubahan kata sandi dan hak peran tampil lengkap, dan foto yang disimpan di lingkungan uji dapat ditampilkan kembali. Temuan yang mendasari perbaikan tersebut disajikan pada subbab 6.3.2.

### 5.2.5 Evaluasi Inkremen

Evaluasi inkremen kedua dilakukan dengan cara yang sama seperti inkremen pertama. Peneliti memperagakan 14 skenario demo di lingkungan uji kepada pengawas, lalu pengawas menilai setiap skenario, menjawab sembilan pertanyaan evaluasi, dan memberikan kesimpulan penerimaan. Syarat selesainya inkremen juga sama, yaitu seluruh skenario dinilai sesuai, seluruh kasus uji lulus, dan pengawas menerima hasilnya.

Evaluasi dilaksanakan pada 19 Desember 2026 di kantor perusahaan, sebelum uji penerimaan pada hari yang sama. Skenario demo disusun dari KF-05 sampai KF-10 dan KNF-06, serta memprioritaskan progres, foto, dan pembayaran sebagai data yang paling sering diubah atau dihapus. Hasil penilaian pengawas ditunjukkan pada Tabel 5.11, sedangkan lembar evaluasinya dimuat pada Lampiran D.

**Tabel 5.11 Hasil skenario demo inkremen 2**

| Kode | Kebutuhan | Skenario | Hasil |
|---|---|---|---|
| D1 | KF-05 | Tim teknis mengubah catatan satu tahap progres | Sesuai |
| D2 | KF-05, KF-07 | Pengawas mencari *log* aktivitas unit tersebut dan melihat pelaku, waktu, serta isi sebelum dan sesudah diubah | Sesuai |
| D3 | KF-05, KF-07 | CS mencatat pembayaran, lalu pengawas menyaring *log* aktivitas menurut pelaku | Sesuai |
| D4 | KF-07 | Menu Log Aktivitas dan Data Terhapus tidak tersedia bagi tim teknis dan CS | Sesuai |
| D5 | KF-06 | Catatan *log* aktivitas hanya dapat dibaca | Sesuai |
| D6 | KF-08 | Tim teknis menghapus satu tahap progres yang memiliki foto | Sesuai |
| D7 | KF-08 | CS menghapus pembayaran dari D3 | Sesuai |
| D8 | KF-08 | Pengawas melihat data dari D6 dan D7 pada menu Data Terhapus beserta penghapus, waktu, dan sisa masa simpan | Sesuai |
| D9 | KF-09 | Pengawas memulihkan progres beserta fotonya | Sesuai |
| D10 | KF-09 | Pengawas memulihkan pembayaran sehingga jumlah yang sudah dibayar kembali | Sesuai |
| D11 | KF-08 | Pengawas mengubah masa simpan menjadi 45 hari, lalu mengembalikannya menjadi 30 hari | Sesuai |
| D12 | KF-10 | Pengawas memusnahkan pembayaran sehingga isi catatannya kosong, sedangkan pelaku dan waktunya tetap | Sesuai |
| D13 | KF-05 | Pengawas mengubah satu hak CS, lalu mengembalikannya, dan kedua perubahan tercatat | Sesuai |
| D14 | KNF-06 | Perubahan kata sandi hanya ditandai tanpa menyimpan isinya | Sesuai |

Keterangan: D1 sampai D14 = kode skenario demo inkremen kedua; KF = kebutuhan fungsional pada Tabel 4.8; KNF = kebutuhan nonfungsional pada Tabel 4.10.

Seluruh 14 skenario dinilai sesuai oleh pengawas. Pada pertanyaan evaluasi, pengawas menilai isi catatan *log* aktivitas, cara pencariannya, dan informasi pada menu Data Terhapus sudah cukup. Hasil pemulihan progres dan pembayaran, pengosongan isi catatan setelah data dimusnahkan, serta akun pembeli yang tercatat tetapi tidak dapat dipulihkan dinilai sudah sesuai. Pengawas juga mengizinkan penonaktifan akun admin bersama karena akun baru sesuai bidang sudah tersedia dan tidak menyampaikan kebutuhan lain. Waktu penerapan kedua inkremen pada sistem yang dipakai perusahaan belum dapat dipastikan, tetapi tidak akan dilakukan pada Desember 2026.

Pengawas menyimpulkan bahwa hasil inkremen kedua diterima tanpa perubahan. Dengan seluruh skenario dinilai sesuai, seluruh 598 kasus uji lulus (subbab 6.2), dan hasilnya diterima pengawas, inkremen kedua dinyatakan selesai. Karena tidak ada inkremen berikutnya, penelitian berlanjut ke uji penerimaan (subbab 6.3).
