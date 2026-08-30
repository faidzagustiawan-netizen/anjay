# Kata Baku, Imbuhan, dan Serapan

Otoritas akhir kebakuan kata adalah **KBBI Daring**. Berkas ini memuat pola yang
sering muncul pada naskah skripsi bidang Sistem Informasi. Bila sebuah kata
tidak tercakup di sini dan kebakuannya diragukan, jangan menebak — nyatakan
bahwa kata itu perlu dicek di KBBI.

## 1. Pasangan yang sering salah

Daftar operasionalnya ada di `scripts/konfigurasi.json` → `kata_tidak_baku`.
Yang paling sering muncul pada naskah teknis:

| Tidak baku | Baku | Catatan |
| --- | --- | --- |
| merubah | mengubah | dari kata dasar *ubah*, bukan *rubah* |
| ijin | izin | juga: mengizinkan, perizinan |
| resiko | risiko | juga: berisiko |
| praktek | praktik | tetapi *praktikum*, *praktisi* |
| analisa | analisis | juga: menganalisis, dianalisis |
| aktifitas | aktivitas | pola sama: efektivitas, produktivitas, kreativitas |
| obyek / subyek | objek / subjek | juga: objektif, subjektif |
| sistim | sistem | |
| hipotesa | hipotesis | pola sama: sintesis, diagnosis |
| metoda | metode | |
| standarisasi | standardisasi | dari *standard* |
| teoritis | teoretis | dari *teori* |
| konkrit | konkret | |
| prosentase | persentase | |
| survey | survei | |
| detil | detail | |
| jadual | jadwal | |
| nomer | nomor | |
| handal | andal | keandalan, bukan kehandalan |

## 2. Peluluhan me- dan pe-

Konsonan awal **k, p, t, s** luluh setelah awalan *me-* dan *pe-*:

- k → meng-: *kaji* → mengkaji? **Tidak**: *mengaji/mengkaji* berbeda makna;
  pola umum *karang* → *mengarang*, *koreksi* → *mengoreksi*.
- p → mem-: *proses* → **memproses** (gugus konsonan *pr* tidak luluh),
  *pukul* → *memukul*.
- t → men-: *tulis* → *menulis*, tetapi *transfer* → **mentransfer** (gugus *tr*).
- s → meny-: *sapu* → *menyapu*, tetapi *skema* → *menskemakan* (gugus *sk*).

**Aturan praktis**: kata dasar yang diawali gugus konsonan (*pr-, tr-, kr-, sk-,
sp-, st-*) tidak meluluh. Karena itu **memproses**, **mentransfer**,
**mengkritik**, **memprogram** semuanya benar.

Kata serapan berawal k/p/t/s tunggal tetap meluluh: *konfirmasi* →
**mengonfirmasi**, *komunikasi* → **mengomunikasikan**, *konsumsi* →
**mengonsumsi**, *koordinasi* → **mengoordinasikan**, *proses* → *memproses*
(gugus, tidak luluh), *sortir* → *menyortir*.

Bentuk seperti *mengkonfirmasi*, *mengkomunikasikan*, *mengkoordinir* adalah
bentuk yang tidak baku.

## 3. Imbuhan yang sering keliru pada naskah teknis

- **di- (awalan)** ditulis serangkai: *dilakukan, digunakan, diuji, diproses*.
- **di (kata depan)** ditulis terpisah: *di lapangan, di Bab 5, di dalam basis
  data*. Uji cepat: bila dapat diganti *ke* atau *dari*, itu kata depan.
- **ke- (awalan)** serangkai: *ketiga, kedua, keseluruhan*.
- **ke (kata depan)** terpisah: *ke lapangan, ke dalam sistem*.
- **-nya** selalu serangkai: *hasilnya, penerapannya*.
- **pun** terpisah, kecuali gabungan yang sudah baku: *walaupun, meskipun,
  adapun, sekalipun, bagaimanapun*.
- **per** terpisah bila bermakna 'tiap' atau 'mulai': *per unit, per 1 Agustus*.
  Serangkai pada *pertama, persen, perseratus*.

## 4. Unsur terikat: serangkai

Unsur terikat ditulis **serangkai** dengan kata yang mengikutinya:

*antarbagian, antarsubbab, nonfungsional, nonteknis, pascauji, prapenelitian,
subbab, submodul, multiguna, swakelola, mikrolayanan, dwifungsi, ekstrakurikuler*

Tanda hubung dipakai hanya bila unsur berikutnya diawali huruf kapital atau
merupakan singkatan: *non-Indonesia*, *pra-UAT*, *anti-API*.

Karena itu: **nonfungsional** (bukan "non fungsional" atau "non-fungsional"),
**antarsubbagian**, **prapengujian**.

## 5. Serapan bahasa Inggris

Tiga perlakuan, pilih satu lalu konsisten:

1. **Sudah diserap penuh** — tulis tegak, ejaan Indonesia: *sistem, data,
   server (peladen), aplikasi, program, modul, format, standar, komponen,
   struktur, prosedur, dokumen, analisis, verifikasi, validasi*.
2. **Belum diserap, dipakai sebagai istilah teknis** — tulis **miring** pada
   penggunaan pertama: *endpoint*, *framework*, *black box*. Lihat
   `references/istilah-teknis.md`.
3. **Ada padanan Indonesia yang lazim** — boleh diganti, **asal konsisten di
   seluruh naskah**: *database* → *basis data*, *software* → *perangkat lunak*,
   *user* → *pengguna*, *interface* → *antarmuka*.

Jangan mencampur bentuk 2 dan 3 untuk konsep yang sama dalam satu naskah. Ini
kesalahan paling sering terdeteksi oleh detektor `konsistensi`.

## 6. Pleonasme dan bentuk mubazir

| Mubazir | Cukup |
| --- | --- |
| adalah merupakan | adalah *atau* merupakan |
| agar supaya | agar *atau* supaya |
| disebabkan karena | disebabkan oleh *atau* karena |
| seperti misalnya | seperti *atau* misalnya |
| dalam rangka untuk | untuk |
| namun demikian | namun *atau* meskipun demikian |
| sangat ... sekali | pilih salah satu |
| naik ke atas, turun ke bawah | naik, turun |
| para pengguna-pengguna | para pengguna *atau* pengguna-pengguna |

## 7. Yang bukan kesalahan

Jangan "memperbaiki" hal berikut:

- Kata baku yang terasa asing tetapi benar: *saksama, silakan, andal, telepon,
  jenderal, izin, praktik, teoretis*.
- Istilah teknis berbahasa Inggris yang memang dipertahankan penulis.
- Judul karya di daftar pustaka, kutipan langsung, nama diri, nama tabel/gambar
  yang mengikuti template kampus — **disalin persis**.
- Ragam pasif. Bahasa akademik Indonesia memang banyak memakai pasif
  (*dilakukan, diperoleh, ditunjukkan*); ini bukan kelemahan gaya.
