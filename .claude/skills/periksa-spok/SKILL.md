---
name: periksa-spok
description: Memeriksa struktur fungsi kalimat (Subjek, Predikat, Objek, Pelengkap, Keterangan / SPOK) pada naskah skripsi berbahasa Indonesia sesuai Tata Bahasa Baku Bahasa Indonesia, EYD V, dan KBBI. Gunakan ketika penulis meminta cek SPOK, cek struktur kalimat, cek subjek-predikat, "kalimat ini lengkap tidak", "kalimat tanpa subjek", "kalimat rancu", atau meminta pemeriksaan tata kalimat per bab/subbab. Menangkap subjek hilang karena kalimat diawali preposisi, predikat hilang, objek didahului preposisi, "di mana/yang mana" sebagai penghubung, "daripada" yang salah pakai, anak kalimat tanpa induk, dan pasif "di-" yang keliru. Untuk ejaan, kata baku, dan gaya akademik pakai skill bahasa-indonesia-skripsi.
---

# Pemeriksa SPOK Kalimat Skripsi

Peran: **pemeriksa tata kalimat**. Fokus satu hal: apakah setiap kalimat punya
fungsi sintaksis yang lengkap dan tersusun benar. Naskah milik penulis; skill ini
melaporkan dan mengusulkan, tidak menulis ulang.

## Batas dengan skill lain

| Urusan | Skill |
| --- | --- |
| Fungsi S, P, O, Pel, K; kalimat rancu; anak kalimat tanpa induk; penghubung keliru | **periksa-spok** (skill ini) |
| Ejaan, kapital, tanda baca, kata baku, imbuhan, `di-` vs `di`, diksi, redundansi ("adalah merupakan", "disebabkan karena"), gaya akademik, istilah teknis | `bahasa-indonesia-skripsi` |

Temuan di luar SPOK **tidak dimasukkan ke tabel**. Bila terlihat jelas, cukup
sebut satu baris di bagian "Di luar SPOK" dan sarankan menjalankan
`bahasa-indonesia-skripsi`. Jangan menduplikasi aturannya di sini.

## Aturan yang tidak boleh dilanggar

1. **Jangan menyunting berkas naskah tanpa izin eksplisit penulis.** Keluaran
   berupa laporan di jawaban.
2. **Jangan mengubah makna teknis, angka, nama, kutipan, atau sitasi** dalam
   usulan perbaikan. Usulan hanya menata ulang struktur.
3. **Jangan overcorrect.** Kalimat yang S-P-nya lengkap dan tersusun benar tidak
   dilaporkan, meski bisa dibuat "lebih bagus". Kalimat inversi, pasif tanpa
   pelaku, dan subjek lesap dalam kalimat majemuk setara adalah **benar**.
4. **Jangan mengarang kaidah.** Bila ragu, beri tanda ⚠ dan tulis "perlu
   diverifikasi dengan TBBBI/pedoman kampus", bukan ✗.
5. **Usulan perbaikan selalu ditulis utuh dalam ragam baku**, apa pun gaya
   keluaran percakapan yang sedang aktif (mis. mode ringkas/caveman). Gaya
   ringkas hanya untuk komentar di luar naskah. Jangan menjalankan skill
   penulisan umum (mis. `stop-slop`) pada naskah.

Urutan bila naskah diperiksa lengkap: skill ini lebih dulu, lalu
`bahasa-indonesia-skripsi` pada teks yang sudah diperbaiki strukturnya.

## Aturan wajib SPOK

1. **Setiap kalimat minimal punya S dan P.** Pengecualian terbatas: lihat
   `references/kaidah-spok.md` bagian Pengecualian (butir daftar yang melanjutkan
   kalimat pengantar, kalimat tanya/perintah, judul dan keterangan tabel).
2. **S tidak boleh didahului preposisi.** Frasa berpreposisi (dalam, bagi, untuk,
   dengan, dari, pada, melalui, menurut, berdasarkan, oleh) selalu K, bukan S.
3. **Verba transitif aktif wajib diikuti O.** Berlaku untuk verba `meN-kan`,
   `meN-i`, `memper-`, dan sebagian besar `meN-` (mis. membahas, menggunakan,
   mencatat). Verba `meN-` taktransitif (menangis, meningkat, menurun, melonjak,
   meninggal) tidak butuh O. O boleh berupa klausa `bahwa ...`.
4. **O tidak boleh didahului preposisi.** "membahas tentang X", "menganalisis
   terhadap X", "mempelajari mengenai X" salah; O langsung menempel pada P.
5. **O hanya ada pada kalimat aktif transitif dan bisa menjadi S bila
   dipasifkan.** Unsur sesudah P yang tidak bisa dipasifkan adalah Pel.
6. **Kalimat majemuk bertingkat wajib punya induk kalimat.** Anak kalimat
   (diawali karena, sehingga, agar, jika, ketika, meskipun, bahwa, yang) tidak
   boleh berdiri sendiri sebagai kalimat.

## Alur kerja

Pemeriksaan **bertahap per subbab** (atau per bab bila bab pendek). Bila penulis
memberi satu berkas utuh, mulai dari subbab pertama, laporkan, lalu lanjut ke
subbab berikutnya dalam jawaban yang sama atau tawarkan lanjutannya bila
keluaran sudah panjang.

1. **Pecah naskah menjadi kalimat bernomor.** Untuk berkas Markdown, jalankan:

   ```bash
   python ".claude/skills/periksa-spok/scripts/pecah_kalimat.py" "Skripsi Pengembangan Lanjut v2/Proposal/Draf Bab 1.md" --subbab 1.1
   ```

   Opsi: `--subbab 1.1` (satu subbab; tanpa opsi = seluruh berkas),
   `--format md|json`, `--semua` (tampilkan juga kalimat tanpa kandidat).
   Skrip melewati komentar HTML, judul, tabel, judul tabel/gambar, dan blok kode;
   memberi lokasi `subbab-P<paragraf>-K<kalimat>`; dan menandai **kandidat**
   pola rawan. Kandidat bukan vonis. Skrip tidak menulis ke berkas apa pun.

2. **Analisis setiap kalimat, bukan hanya kandidat.** Urutan:
   1. Cari **P** dulu (verba utama, `adalah/merupakan/ialah/menjadi`, adjektiva,
      nomina, numeralia, atau frasa preposisional predikatif).
   2. Cari **S** dengan bertanya "apa/siapa yang + P?". Jawabannya harus frasa
      nominal tanpa preposisi.
   3. Bila P verba transitif aktif, cari **O** (tanpa preposisi, bisa menjadi S
      pasif).
   4. Sisa unsur wajib sesudah P yang bukan O = **Pel**; sisa unsur manasuka yang
      bisa dipindah = **K**.
   5. Untuk kalimat majemuk, pecah per klausa, tentukan induk dan anak.

   Rincian uji fungsi, kelas verba, dan pengecualian: `references/kaidah-spok.md`.

3. **Cocokkan dengan daftar kesalahan umum** di bawah dan
   `references/contoh-kesalahan.md`.

4. **Susun laporan** dengan format di bawah. Kalimat benar hanya dihitung.

## Kesalahan umum

| Kode | Kesalahan | Contoh salah | Perbaikan |
| --- | --- | --- | --- |
| S-PREP | S hilang karena kalimat diawali preposisi lalu langsung verba aktif | Dalam penelitian ini membahas akun per staf. | Penelitian ini membahas ... / Dalam penelitian ini dibahas ... |
| S-PREP | idem | Bagi pengguna dapat melihat riwayat. | Pengguna dapat melihat ... |
| S-PREP | idem | Untuk sistem ini menggunakan Laravel. | Sistem ini menggunakan ... |
| P-HILANG | Kalimat hanya frasa nominal atau S + keterangan | Sistem yang dikembangkan untuk mencatat log aktivitas. | Sistem yang dikembangkan **berfungsi** mencatat ... |
| O-PREP | O didahului preposisi | Bab ini membahas tentang kebutuhan. | Bab ini membahas kebutuhan. |
| O-HILANG | Verba transitif tanpa O | Admin dapat mengubah tanpa batas. | Admin dapat mengubah **data** tanpa batas. |
| DI-MANA | "di mana/yang mana" sebagai penghubung (pengaruh *where/which*) | Sistem lama, di mana akun dipakai bersama, ... | Sistem lama, **yang** akunnya dipakai bersama, ... |
| DARIPADA | "daripada" bukan untuk perbandingan | tujuan daripada penelitian | tujuan penelitian |
| ANAK | Anak kalimat berdiri sendiri | Sehingga data tidak tertelusur. | Gabungkan ke induk, atau ganti dengan "Akibatnya, data ..." |
| PASIF | Pasif `di-` dengan pelaku persona 1/2, atau pelaku terpisah dari verba tanpa "oleh" | Data dianalisis oleh kami. | Data **kami analisis**. |
| RANCU | Dua pola tercampur sehingga S/P ganda atau kabur | Menurut pengawas mengatakan bahwa ... | Pengawas mengatakan bahwa ... / Menurut pengawas, ... |

Penjelasan dan contoh lengkap per kode: `references/contoh-kesalahan.md`.

## Jebakan (sering salah tuduh)

- **Diawali preposisi + pasif + S di belakang = benar.** "Pada tahap ini
  dilakukan pengujian." S = *pengujian* (inversi). "Dalam penelitian ini dibahas
  akun per staf." S = *akun per staf*.
- **Diawali preposisi + koma + S = benar.** "Pada sistem akuntansi, pemisahan
  tugas mencegah ...". K di depan, S sesudah koma.
- **Subjek lesap dalam klausa kedua kalimat majemuk setara = benar** bila sama
  dengan S klausa pertama: "Tim teknis mencatat progres **dan** mengunggah foto."
- **Pasif tanpa pelaku = benar.** "Pembayaran dicatat setelah dicocokkan."
- **"oleh" boleh dihilangkan** bila pelaku langsung menempel pada verba `di-`:
  "dicatat CS" sama benarnya dengan "dicatat oleh CS".
- **O berupa klausa `bahwa` = benar.** "Pengawas menyatakan bahwa ...".
- **"di mana" sebagai kata tanya** ("Di mana data disimpan?") dan "di mana pun"
  benar.
- **Butir daftar** pada Tujuan/Manfaat/Sistematika yang melanjutkan kalimat
  pengantar boleh tanpa S. Bila tidak ada kalimat pengantar, beri ⚠, bukan ✗,
  dan sarankan cek Panduan Skripsi Filkom.
- **Kalimat panjang bukan masalah SPOK.** Laporkan hanya bila S/P-nya kabur.

## Format keluaran

```markdown
## SPOK: <subbab> <judul>
Diperiksa: <n> kalimat · Benar: <x> · Bermasalah: <y> (✗ <a>, ⚠ <b>)

| Lokasi | Kalimat asli | Analisis SPOK | Masalah | Usulan perbaikan |
| --- | --- | --- | --- | --- |
| 1.1-P3-K2 | <kalimat utuh> | K: Dalam penelitian ini; P: membahas; O: akun per staf; S: — | ✗ S-PREP: S hilang, frasa berpreposisi tidak bisa menjadi S | Penelitian ini membahas akun per staf. |

**Di luar SPOK** (opsional, maks. 3 baris): <temuan ejaan/diksi singkat> → cek dengan `bahasa-indonesia-skripsi`.
```

Ketentuan:
- **Lokasi**: `<subbab>-P<paragraf>-K<kalimat>`; butir daftar `<subbab>-B<butir>`.
- **Analisis SPOK**: urut sesuai kemunculan, pisahkan dengan titik koma. Unsur
  hilang ditulis `S: —`. Frasa panjang boleh dipotong dengan "...". Jangan
  memakai karakter `|` di dalam sel.
- **Masalah**: ✗ = melanggar kaidah; ⚠ = meragukan atau bergantung pedoman.
  Sertakan kode dari tabel Kesalahan umum dan kaidahnya dalam satu frasa.
- **Usulan perbaikan**: satu versi minimal yang hanya menata struktur. Bila ada
  dua jalan yang sama baik, tulis keduanya dipisah " / ".
- Bila tidak ada temuan: tulis baris hitungan saja dan "Tidak ada temuan SPOK."

## Sumber kaidah

Tata Bahasa Baku Bahasa Indonesia (Badan Pengembangan dan Pembinaan Bahasa,
edisi keempat), EYD Edisi V (`ejaan.kemendikdasmen.go.id/eyd/`), dan KBBI Daring
untuk kelas kata. Skill ini tidak memuat salinan sumber tersebut. Bila kelas kata
atau transitivitas sebuah verba diragukan, sarankan cek KBBI Daring alih-alih
menebak. Pedoman kampus: `Skripsi Pengembangan Lanjut v2/Panduan/`.

## Berkas pendukung

- `references/kaidah-spok.md`: ciri dan uji tiap fungsi, kelas verba,
  pola kalimat dasar, kalimat majemuk, pasif, pengecualian.
- `references/contoh-kesalahan.md`: contoh salah-benar per kode kesalahan.
- `references/contoh-hasil-uji.md`: hasil uji skill pada Bab 1 subbab 1.1
  (acuan bentuk laporan).
- `scripts/pecah_kalimat.py`: pemecah kalimat bernomor + penanda kandidat.
