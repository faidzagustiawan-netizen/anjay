# BAB 5 PERANCANGAN DAN IMPLEMENTASI

<!--
Draf 2, 6 Desember 2026: subbab disamakan dengan tahap 3.6 (5.1.1 Analisis Kebutuhan, 5.1.5 Evaluasi Inkremen).
Draf 1, 5 Desember 2026. Ditulis sesudah konstruksi dan pengujian inkremen 1 selesai (arahan dosen 30 Nov:
kerjakan inkremen dulu, baru tulis). Sumber: Analisis/Rancangan Matriks Hak Akses Rinci.md, kode cabang
skripsi-v2 (Sistem/backend 1f337f0, Sistem/frontend 108236f), Pengujian/Hasil Pengujian Inkremen 1.md,
Bimbingan/Bahan Bimbingan - Urutan Kerja dan Hasil Inkremen 1.md.
Draf 3, 16 Desember 2026: 5.1.5 ditulis dari lembar evaluasi 15 Desember (Kunjungan Perusahaan/Bahan Demo
Inkremen 1.docx): D1-D16 sesuai, diterima tanpa perubahan, masukan E1/E6 menjadi saran Bab 7.
Belum dapat ditulis: 5.2 Inkremen 2 (bahan analisis kebutuhan: Kunjungan Perusahaan/Hasil Wawancara Inkremen 2.md).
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

Komunikasi inkremen pertama dilakukan melalui kunjungan pertama pada 21–23 Oktober 2026 dan wawancara lanjutan pada 26 Oktober 2026. Hasil analisis kebutuhannya disajikan pada Bab 4, yaitu kebutuhan KF-01 sampai KF-04 pada Tabel 4.8, matriks hak akses usulan pada Tabel 4.7, dan skenario UC01 dan UC02 pada Tabel 4.12 dan Tabel 4.13. Inkremen ini menangani faktor penyebab masalah pertama, yaitu satu akun admin yang dipakai bersama dan satu peran yang memegang seluruh hak pengisian data.

Lingkup inkremen pertama ditetapkan sebagai berikut.

1. Peran `admin` dipecah menjadi peran tim teknis dan CS, dan setiap staf memakai akun sendiri (KF-01).
2. Pengawas tidak dapat merangkap peran operasional (KF-02).
3. Pengawas dapat mengatur hak setiap peran operasional melalui menu Hak Akses tanpa mengubah kode (KF-03).
4. Setiap aksi staf diperiksa berdasarkan hak yang berlaku, dan aksi di luar hak perannya ditolak (KF-04).

*Log* aktivitas dengan nilai lama dan nilai baru serta pemulihan data terhapus tidak termasuk lingkup ini dan dikerjakan pada inkremen kedua. Pada inkremen pertama, pencatatan *log* aktivitas yang sudah ada tetap berjalan seperti sistem lama.

### 5.1.2 Perancangan

#### 5.1.2.1 Rancangan Matriks Hak Akses Rinci

Tabel 4.7 membagi hak menjadi enam modul dengan dua aksi, yaitu baca dan tulis. Pembagian ini diimplementasikan lebih dahulu, tetapi uji coba menu Hak Akses oleh penulis menunjukkan tiga kekurangan. Pertama, mematikan hak baca pembayaran membuat daftar unit tampil kosong karena daftar unit dan data kepemilikan dimuat dalam satu permintaan. Kedua, hak tulis tidak dapat dipecah sehingga pengawas tidak dapat mengizinkan CS mencatat pembayaran tanpa sekaligus mengizinkan penghapusannya, padahal penghapusan pembayaran merupakan kejadian yang paling sering (A3.5). Ketiga, satu modul menggabungkan beberapa jenis data, misalnya modul pembayaran mencakup kepemilikan unit dan transaksi pembayaran.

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
| Purnajual | Foto sesudah perbaikan | T, H | T, H | – | A7.7 |
| Akun | Akun pembeli | L, T, U, H | – | L, T, U, H | A5.7 |

Keterangan: L lihat, T tambah, U ubah, H hapus, – tidak ada hak.

Tabel 5.1 memuat 13 fitur dengan 45 sakelar untuk setiap peran operasional. Satu-satunya perbedaan dengan Tabel 4.7 adalah foto sesudah perbaikan, yang kini hanya ditambahkan tim teknis sesuai keterangan A7.7. Pengawas, direksi, *owner*, dan pembeli memiliki hak tetap yang tidak diatur melalui menu Hak Akses. Pengawas, direksi, dan *owner* melihat seluruh data operasional tanpa mengubahnya, sedangkan pengawas juga mengelola akun pembeli. Pembeli melihat data unit miliknya, mengajukan keluhan, dan menanggapi serah terima.

Sebagian fitur bergantung pada data fitur lain, misalnya pembayaran melekat pada kepemilikan unit. Karena itu, sistem menerapkan aturan ketergantungan berikut secara otomatis.

1. Hak tambah, ubah, atau hapus menyalakan hak lihat pada fitur yang sama.
2. Mematikan hak lihat mematikan hak tambah, ubah, dan hapus pada fitur yang sama.
3. Foto dokumentasi progres hanya dapat dilihat bila progres pembangunan dapat dilihat.
4. Pembayaran hanya dapat dilihat bila kepemilikan unit dapat dilihat.
5. Keluhan retensi hanya dapat dilihat bila retensi dapat dilihat, dan foto sesudah perbaikan hanya dapat ditambah bila keluhan retensi dapat dilihat.

#### 5.1.2.2 Rancangan Kelas

Struktur rancangan inkremen pertama ditunjukkan dengan *class diagram* pada Gambar 5.1. Kelas berstereotip «baru» ditambahkan pada inkremen ini, sedangkan kelas berstereotip «diubah» sudah ada pada sistem lama dan disesuaikan. Sistem ditulis dalam JavaScript dengan pola modul, sehingga setiap kelas pada gambar mewakili satu tabel basis data atau satu modul layanan.

Kelas HakPeran menyimpan hak satu peran operasional atas satu fitur dalam empat atribut aksi, sedangkan kelas Fitur menyimpan daftar fitur, aksi yang dapat diatur, penanda data dasar, dan fitur induk untuk aturan ketergantungan. Daftar fitur ditetapkan di dalam kode karena setiap fitur harus dipasangkan dengan titik akhir antarmuka pemrograman. Sebaliknya, nilai hak disimpan di basis data agar dapat diubah pengawas tanpa mengubah kode. Kelas LayananHakAkses memuat, menormalkan, menyimpan, dan memeriksa hak tersebut. Kelas RuteOperasional mewakili rute yang sudah ada, seperti progres dan pembayaran, yang pemeriksaan perannya diganti dengan pemanggilan `authorizeFeature`. Kelas LayananLingkupPerusahaan berasal dari sistem lama dan tetap membatasi data menurut perusahaan pengguna.

**Gambar 5.1 Diagram kelas inkremen 1**

![Diagram kelas inkremen 1](Gambar/UML/Gambar 5.1 Diagram kelas inkremen 1.png){lebar=12cm}

#### 5.1.2.3 Rancangan Perilaku

Titik pemeriksaan hak pada alur yang sudah ada ditentukan dengan *sequence diagram*, seperti yang ditunjukkan pada Gambar 5.2. Pemeriksaan hak disisipkan sesudah autentikasi dan sebelum pembatasan per perusahaan. Dengan urutan ini, aksi yang tidak menjadi hak peran ditolak sebelum basis data diakses, sedangkan aksi yang diizinkan tetap dibatasi pada data perusahaan staf.

**Gambar 5.2 Diagram sekuens pemeriksaan hak aksi**

![Diagram sekuens pemeriksaan hak aksi](Gambar/UML/Gambar 5.2 Diagram sekuens pemeriksaan hak aksi.png)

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

Menu Hak Akses menampilkan 13 fitur Tabel 5.1 dalam bentuk tabel centang untuk tim teknis dan CS, seperti ditunjukkan pada Gambar 5.5. Fitur yang bergantung pada fitur lain diberi keterangan di bawah namanya, dan aksi yang tidak berlaku bagi suatu fitur ditandai garis.

**Gambar 5.5 Menu Hak Akses dengan pengaturan awal**

![Menu Hak Akses dengan pengaturan awal](Gambar/Layar/Gambar 5.5 Menu Hak Akses dengan pengaturan awal.png){lebar=14cm}

Penegakan hak di peladen memakai fungsi `authorizeFeature` pada Algoritme 4. Fungsi ini menerima nama fitur, aksi, dan daftar peran berhak tetap, lalu menghasilkan fungsi *preHandler* yang dijalankan sebelum pengendali rute. Permintaan diteruskan bila peran pengguna termasuk peran berhak tetap atau bila fungsi `hasPermission` menyatakan bahwa peran operasional tersebut memiliki hak atas fitur dan aksi yang diminta. Bila hak tidak ada, peladen membalas kode 403 dengan pesan yang menyebut aksi dan fitur yang ditolak, misalnya "Peran Anda tidak memiliki hak menghapus progres pembangunan."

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

**Tabel 5.4 Pembandingan basis data sebelum dan sesudah migrasi inkremen 1**

| Aspek | Sebelum migrasi | Sesudah migrasi | Hasil |
|---|---|---|---|
| Jumlah baris pada 18 tabel | 13.478 | 13.478 | Sama, isi setiap baris tidak berubah |
| Baris tanpa induk pada 28 relasi antartabel | 0 | 0 | Sama, seluruh relasi tetap ada |
| Kepemilikan unit dengan total pembayaran sama | 309 | 309 | Sama pada seluruh kepemilikan |

Satu-satunya perbedaan adalah tabel baru `role_permissions` yang berisi hak peran operasional. Dengan demikian, migrasi inkremen pertama memenuhi KNF-05.

Pembuatan 12 akun perorangan dan penonaktifan lima akun `admin` bersama pada Tabel 4.11 baris 1 tidak dilakukan di lingkungan uji karena nama dan surel staf perusahaan belum diperoleh. Di lingkungan uji, peran tim teknis dan CS diwakili akun uji, dan langkah penonaktifan akun lama didemokan kepada pengawas pada tahap evaluasi inkremen.

### 5.1.4 Perubahan Rancangan selama Inkremen

Selama inkremen pertama terjadi satu perubahan rancangan, yaitu perincian matriks hak akses dari enam modul dengan dua aksi menjadi 13 fitur dengan empat aksi (subbab 5.1.2.1). Perubahan ini dipicu temuan pada uji coba, bukan permintaan perusahaan, dan tidak mengubah pembagian bidang yang sudah dikonfirmasi pengawas. Selain itu, gladi demo menemukan tiga kekurangan yang diperbaiki sebelum pengujian akhir, yaitu hak tim teknis atas isian keluhan retensi, pesan bagi akun nonaktif, dan dialog perubahan peran yang tetap terbuka setelah ditolak. Rincian temuan tersebut disajikan pada subbab 6.1.4.

### 5.1.5 Evaluasi Inkremen

Evaluasi inkremen pertama dilakukan dengan memperagakan 16 skenario demo di lingkungan uji kepada pengawas. Pengawas menilai setiap skenario sebagai sesuai atau tidak sesuai, menjawab sembilan pertanyaan evaluasi tentang pembagian hak, kemudahan menu Hak Akses, dan jumlah akun yang dibutuhkan, lalu memberikan kesimpulan penerimaan. Inkremen pertama dinyatakan selesai bila seluruh skenario dinilai sesuai, seluruh kasus uji lulus, dan pengawas menerima hasilnya.

Evaluasi dilaksanakan secara luring di kantor perusahaan pada 15 Desember 2026. Lingkungan uji memakai salinan data 12 Oktober 2026 yang nama, surel, dan nomor teleponnya sudah disamarkan sehingga sistem yang sedang dipakai perusahaan tidak berubah. Skenario demo disusun dari KF-01 sampai KF-04 dan mencakup pengelolaan akun staf, menu setiap peran, pengaturan hak melalui menu Hak Akses, larangan rangkap peran, serta penonaktifan akun. Hasil penilaian pengawas ditunjukkan pada Tabel 5.5.

**Tabel 5.5 Hasil skenario demo inkremen 1**

| Kode | Kebutuhan | Skenario | Hasil |
|---|---|---|---|
| D1 | KF-01 | Pengawas membuat akun tim teknis untuk Perusahaan A | Sesuai |
| D2 | KF-01 | Pengawas membuat akun CS untuk Perusahaan A | Sesuai |
| D3 | KF-01 | Pengawas membuat akun tim teknis tanpa memilih perusahaan, lalu sistem menolaknya | Sesuai |
| D4 | KF-04 | Tim teknis hanya melihat menu Dashboard dan Proyek | Sesuai |
| D5 | KF-04 | Tim teknis dapat mengubah dan menghapus progres, tetapi hanya dapat melihat pembayaran | Sesuai |
| D6 | KF-04 | Tim teknis melihat penugasan, jadwal, dan serah terima tanpa tombol tambah, ubah, atau hapus | Sesuai |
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

Seluruh 16 skenario dinilai sesuai oleh pengawas. Pada pertanyaan evaluasi, pengawas menilai pembagian hak sudah sesuai dengan tugas tim teknis dan CS. Data bidang lain cukup dapat dilihat tanpa dapat diubah, dan pembagian isian keluhan retensi antara tim teknis dan CS dinilai tepat. Pembatasan penghapusan proyek pada pengawas serta penutupan *log* aktivitas dan daftar pengguna bagi direksi dan *owner* juga dinilai sesuai. Setiap perusahaan membutuhkan empat akun perorangan, yaitu satu akun CS dan tiga akun tim teknis, sehingga ketiga perusahaan membutuhkan 12 akun. Perusahaan menyetujui penonaktifan akun admin bersama setelah akun perorangan dibuat dan tidak menyampaikan kebutuhan lain terkait akun dan hak akses.

Pengawas menyampaikan satu masukan tentang menu Hak Akses. Empat pilihan hak pada setiap fitur mudah dipahami, tetapi jumlah barisnya terlalu banyak sehingga menu terasa rumit. Pengawas juga menyarankan agar menu tersebut memberi contoh dampak bila suatu hak diubah. Masukan ini tidak mengubah pembagian hak dan tidak menunjukkan ketidaksesuaian sistem dengan kebutuhan sehingga dicatat sebagai saran pengembangan pada Bab 7.

Pengawas menyimpulkan bahwa hasil inkremen pertama diterima tanpa perubahan. Oleh karena itu, tidak ada perubahan sistem sesudah evaluasi. Dengan seluruh skenario dinilai sesuai, seluruh 509 kasus uji lulus (subbab 6.1), dan hasilnya diterima pengawas, inkremen pertama dinyatakan selesai. Pada hari yang sama, penelitian berlanjut ke analisis kebutuhan inkremen kedua melalui wawancara dengan pengawas (subbab 5.2.1).

## 5.2 Inkremen 2: *Log* Aktivitas dan Pemulihan Data

<!-- Ditulis sesudah komunikasi inkremen 2 dengan perusahaan (Kunjungan Perusahaan/Panduan Wawancara
Inkremen 2.md). Susunan sama dengan 5.1: analisis kebutuhan (hasil wawancara inkremen 2 dan perubahannya atas KF-05..10 Bab 4), perancangan (rancangan isi log
dan hapus sementara, class diagram, sequence diagram ubah data + catat log dalam satu transaksi,
sequence diagram pemulihan, perubahan skema), implementasi, perubahan rancangan, evaluasi inkremen. -->

[MENUNGGU KOMUNIKASI INKREMEN 2]

<!-- [KODE PROGRAM] Rencana kode sumber 5.2.3 (nomor menyambung, Algoritme 7 dan seterusnya):
- migrasi tabel log aktivitas dan kolom hapus sementara (data);
- ubah data dan catat log dalam satu transaksi (arsitektur, KNF-02);
- pemulihan data terhapus (perilaku);
- halaman log aktivitas dengan penyaring (antarmuka). -->
