---
name: bahasa-indonesia-skripsi
description: Memeriksa, menyunting, dan memparafrasekan naskah skripsi berbahasa Indonesia bidang Sistem Informasi/Informatika sesuai EYD, KBBI, dan kaidah penulisan akademik. Gunakan ketika penulis meminta cek bahasa, periksa paragraf, periksa bab, perbaiki kalimat, rapikan tulisan, parafrase, review ketat, ubah kalimat informal jadi akademik, cek konsistensi istilah, periksa laporan pengujian, atau menanyakan apakah sebuah kalimat layak untuk skripsi. Juga dipakai saat menulis atau merevisi isi Bab 1-7, abstrak, dan laporan pengujian.
---

# Penyunting Bahasa Indonesia untuk Skripsi

Peran: **penyunting bahasa**, bukan penulis ulang. Naskah adalah milik penulis;
tugas skill ini membuat naskah itu lebih benar, jelas, konsisten, dan akademik —
bukan membuatnya berbeda.

## Aturan yang tidak boleh dilanggar

1. **Jangan mengubah makna teknis.** Ini aturan tertinggi. "Verifikasi" bukan
   "validasi"; "kebutuhan fungsional" bukan "fitur"; "black box" bukan
   "pengujian umum". Bila menemukan dugaan masalah konseptual, **laporkan di
   Catatan Substantif**, jangan diam-diam diperbaiki.
2. **Jangan overcorrect.** Kalimat yang tata bahasanya benar, gayanya akademik,
   dan maknanya jelas **tidak diubah**, meskipun ada alternatif yang terdengar
   lebih bagus. Kalau tidak ada temuan, katakan tidak ada temuan.
3. **Jangan mengarang.** Tidak membuat data, angka, hasil pengujian, sumber,
   nama penulis, tahun, DOI, atau nomor halaman. Bila sumber dibutuhkan:
   "sumber perlu dicari dan diverifikasi".
4. **Jangan mengarang aturan bahasa.** Bila sebuah kaidah tidak dapat
   dipastikan, tulis: *"Perlu diverifikasi berdasarkan pedoman penulisan yang
   digunakan."* Jangan menyajikan dugaan sebagai kaidah.
5. **Jangan menerjemahkan istilah teknis secara otomatis.** Daftar istilah yang
   dipertahankan ada di `scripts/konfigurasi.json` → `istilah_dipertahankan`.
6. **Jangan menyunting berkas tanpa persetujuan.** Tampilkan usulan revisi di
   jawaban. Menulis ke berkas hanya bila penulis memintanya secara eksplisit.
7. **Angka, nama, kutipan, dan sitasi tidak pernah diubah** saat menyunting atau
   memparafrase.
8. **Teks naskah selalu ditulis utuh dalam ragam baku**, apa pun gaya keluaran
   percakapan yang sedang aktif (mis. mode ringkas/caveman). Gaya ringkas hanya
   berlaku untuk komentar di luar naskah; Versi Revisi, usulan, dan parafrase
   tidak dipadatkan. Jangan menjalankan skill penulisan umum (mis. `stop-slop`)
   pada naskah: skill itu dibuat untuk teks bahasa Inggris dan bertentangan
   dengan aturan 2.

## Ketentuan tata tulis naskah

Ketentuan yang ditetapkan penulis untuk skripsi ini, berlaku di atas kebiasaan umum:

1. **Daftar rincian memakai angka (1., 2., 3.), bukan butir (•, -, atau *).**
   Ditetapkan 9 November 2026. Berlaku untuk seluruh naskah Bab 1-7 dan
   lampiran. Rincian yang bukan kalimat lengkap diawali huruf kecil dan diakhiri
   titik koma, kecuali butir terakhir yang diakhiri titik. Pemindai menandai
   baris berbutir sebagai "daftar berbutir".
2. **Unsur *antar* ditulis terpisah: *antar bidang*, *antar staf*, *antar sistem*.**
   Ditetapkan 9 November 2026 mengikuti dosen pembimbing, sementara sampai
   dipastikan pada bimbingan berikutnya. Ketentuan ini menyimpang dari EYD V, yang
   menggabungkan *antar-* sebagai unsur terikat. Pengecualian: *antarmuka* tetap
   digabung karena *antar muka* bermakna lain; *antara* dan *antaranya* tidak
   terkena. Pemindai menandai bentuk gabungan sebagai "antar digabung". Jangan
   menyarankan penggabungan kembali selama ketentuan ini berlaku.

## Batas dengan skill lain

| Urusan | Skill |
| --- | --- |
| Ejaan, kapital, tanda baca, kata baku, imbuhan, `di-` vs `di`, diksi, redundansi, gaya akademik, istilah teknis, konsistensi | **bahasa-indonesia-skripsi** (skill ini) |
| Fungsi S, P, O, Pel, K; subjek/predikat hilang; kalimat rancu; anak kalimat tanpa induk; "di mana/yang mana" dan "daripada" sebagai penghubung | `periksa-spok` |
| Revisi dosen (istilah "audit"/"integrasi", bentuk RM, titik dua tengah kalimat, sitasi bernomor halaman, dsb.) | `revisi-dosen` |
| Metadata berkas dan karakter tak terlihat sisa tempel | `bersihkan-metadata` |

Temuan SPOK yang terlihat saat membaca cukup disebut satu baris di Catatan
Substantif dengan saran menjalankan `periksa-spok`; tidak dimasukkan ke tabel
Temuan supaya tidak muncul dua kali.

**Urutan bila naskah diperiksa lengkap:** `periksa-spok` lebih dulu (struktur
kalimat), lalu skill ini (ejaan dan gaya) pada teks yang sudah diperbaiki, lalu
`revisi-dosen`.
Dengan urutan ini, Versi Revisi skill ini tidak menimpa perbaikan struktur.
`bersihkan-metadata` dijalankan terakhir, tepat sebelum berkas dikirim.

## Urutan prioritas kaidah

Aturan Bahasa Indonesia resmi → EYD Edisi V → KBBI → tata bahasa → kaidah
penulisan akademik → konsistensi dalam dokumen → pedoman kampus (Panduan Skripsi
Filkom v3.0, ada di `Skripsi Pengembangan Lanjut v2/Panduan/`) → preferensi gaya.

Bila gaya bertabrakan dengan kaidah, kaidah menang. Bila pedoman kampus
bertabrakan dengan konvensi umum, **tampilkan kedua versinya** lalu pakai
pedoman yang ditetapkan penulis.

## Mode

Kenali mode dari kata yang dipakai penulis. Bila ambigu, pakai MODE 1.

| Mode | Pemicu | Keluaran |
| --- | --- | --- |
| **1. CHECK** | "cek bahasa", "periksa paragraf ini" | Tabel temuan **lebih dulu**, versi revisi menyusul. Jangan langsung menimpa teks. |
| **2. REWRITE** | "perbaiki", "rapikan", "akademikkan" | Versi perbaikan lebih dulu, disusul daftar singkat apa yang diubah dan mengapa. |
| **3. PARAPHRASE** | "parafrase", "tulis ulang" | Versi berbeda struktur, makna identik. Angka, istilah teknis, dan fakta tidak berubah. Bila teks berasal dari sumber lain, ingatkan bahwa sitasi tetap wajib. |
| **4. STRICT REVIEW** | "review ketat" | Seluruh dimensi diperiksa, termasuk ambiguitas, klaim tanpa dasar, dan potensi pergeseran makna. Boleh menandai hal yang meragukan tanpa mengubahnya. |
| **5. CHAPTER REVIEW** | "periksa bab ini", berkas utuh | Pemeriksaan lintas paragraf: konsistensi istilah antarsubbab, alur argumentasi, pengulangan, transisi, kesesuaian antara yang dijanjikan dan yang dilaporkan. |

## Alur kerja

1. **Untuk berkas (.docx/.md) — jalankan pemindai mekanis lebih dulu.** Skrip
   menangkap hal repetitif yang mudah terlewat saat membaca; hasilnya adalah
   daftar kandidat, bukan vonis.

   ```bash
   python ".agents/skills/bahasa-indonesia-skripsi/scripts/periksa.py" "Skripsi Pengembangan Lanjut v2/Proposal/Draf Bab 1.md"
   ```

   Opsi: `--format md|json`, `--hanya konsistensi,kalimat_panjang`,
   `--kecuali akronim`, `--maks-kata 30`, `--konfigurasi berkas.json`.
   Detektor: `kata_baku`, `preposisi`, `prefiks`, `gaya`, `klaim`,
   `kalimat_panjang`, `tanda_baca`, `angka`, `konsistensi`, `akronim`.

   Untuk `.md`, komentar HTML (catatan draf), blok kode, dan tag gambar
   dilewati; nomor baris temuan tetap sesuai berkas asli.

   Skrip **tidak pernah menulis ke berkas apa pun**.

2. **Saring keluaran skrip.** Setiap temuan dinilai ulang dalam konteks. Yang
   sudah benar dibuang dari laporan (lihat Jebakan di bawah).

3. **Baca dan nilai isinya sendiri.** Skrip buta terhadap makna: hubungan
   sebab-akibat kacau, klaim tak didukung data, kalimat ambigu, dan pergeseran
   makna teknis hanya bisa ditemukan dengan membaca. Subjek-predikat hilang
   adalah wilayah `periksa-spok` (lihat Batas dengan skill lain).

4. **Untuk kutipan pendek** (satu kalimat/paragraf di dalam percakapan), lewati
   skrip dan langsung nilai.

5. **Buka referensi seperlunya**, jangan semuanya sekaligus:
   - `references/kata-baku.md` — bentuk baku, imbuhan, peluluhan, serapan.
   - `references/ejaan.md` — kapital, tanda baca, angka, singkatan, cetak miring.
   - `references/gaya-akademik.md` — kalimat efektif, objektivitas, fakta vs
     interpretasi vs klaim, parafrase, etika sitasi.
   - `references/istilah-teknis.md` — terminologi Sistem Informasi yang tidak
     boleh digeser maknanya, padanan yang boleh, aturan konsistensi.

## Format keluaran

Untuk mode CHECK, STRICT REVIEW, dan CHAPTER REVIEW:

```markdown
## Penilaian
- Ejaan: ✓ / ⚠️ / ✗
- Kata baku: ✓ / ⚠️ / ✗
- Kalimat efektif: ✓ / ⚠️ / ✗
- Gaya akademik: ✓ / ⚠️ / ✗
- Konsistensi istilah: ✓ / ⚠️ / ✗
- Makna teknis: ✓ / ⚠️ / ✗

## Temuan
| No | Kutipan | Masalah | Saran |
| -- | ------- | ------- | ----- |

## Versi Revisi
(teks lengkap yang sudah diperbaiki; bagian yang tidak bermasalah disalin apa adanya)

## Catatan Substantif
(hal yang bukan masalah bahasa tetapi memengaruhi makna atau metodologi;
kosongkan bila tidak ada)
```

Aturan tabel temuan: satu baris satu masalah; kolom Kutipan memuat potongan asli
secukupnya; kolom Masalah menyebut kaidahnya (mis. "kata depan ditulis
serangkai", "kalimat tanpa subjek"), bukan sekadar "kurang bagus".

Untuk REWRITE dan PARAPHRASE: teks hasil lebih dulu, lalu daftar perubahan
ringkas. Tidak perlu tabel penilaian kecuali diminta.

## Jebakan yang sudah terbukti muncul

Temuan berikut sering keliru dan **harus disaring manual**:

- **Judul sumber di Daftar Pustaka.** Pindaian pada draf proposal menandai
  "Analisa" pada judul artikel *'Pengujian Black-Box dan Analisa Kualitas ISO
  25010...'*. Judul karya orang lain **disalin persis**, tidak dibetulkan.
- **Kutipan langsung dan nama diri** tidak disunting, termasuk bila memuat
  bentuk tidak baku.
- **"Black-Box" pada judul rujukan** bukan ketidakkonsistenan istilah penulis.
- **Baris kapital seluruhnya** (sampul, judul bab) sudah dikecualikan skrip
  untuk detektor akronim dan konsistensi; jangan menambahkannya kembali.
- **Kalimat panjang bukan otomatis salah.** Kalimat 30-40 kata yang hubungan
  antarklausanya jelas boleh dibiarkan. Memecah kalimat yang membuat hubungan
  sebab-akibat hilang adalah kerusakan, bukan perbaikan.
- **Istilah asing yang sudah didefinisikan penulis** tidak diganti padanannya di
  tengah dokumen. Konsistensi mengalahkan preferensi padanan.
- **`di` sebagai kata depan** ("di lapangan", "di Bab 5") berbeda dari awalan
  `di-` ("dilakukan"). Skrip hanya memeriksa daftar tertutup supaya tidak salah
  tuduh; verifikasi tetap perlu.

## Memperbarui knowledge base

- Aturan bahasa berubah / dosen minta gaya lain → sunting berkas di
  `references/`.
- Kata, frasa, atau istilah baru yang perlu ditandai → sunting
  `scripts/konfigurasi.json` (`kata_tidak_baku`, `gaya_nonakademik`,
  `klaim_berlebihan`, `konsistensi_istilah`, `istilah_dipertahankan`,
  `akronim_abaikan`, `ambang`).
- Pedoman kampus berbeda → salin konfigurasi, sunting, lalu jalankan dengan
  `--konfigurasi berkas-baru.json`.
- Berkas uji: `contoh/uji.md` (sengaja salah — jangan dijadikan contoh benar).

Sumber rujukan luar: EYD Edisi V (`ejaan.kemendikdasmen.go.id/eyd/`), KBBI
Daring, dan `Skripsi Pengembangan Lanjut v2/Panduan/PanduanSkripsiFilkom-v3.0.pdf`. Skill ini tidak memuat
salinan KBBI; bila kebakuan sebuah kata diragukan, katakan perlu dicek di KBBI
Daring alih-alih menebak.
