---
name: revisi-dosen
description: Memeriksa naskah skripsi v2 terhadap revisi dosen pembimbing dan penguji yang sudah pernah diberikan, supaya kesalahan yang sama tidak muncul lagi — istilah terlarang ("audit", "integrasi" untuk satu sistem, "admin" di judul), rumusan masalah bergaya proyek atau berisi analisis kebutuhan, kesan "laporan PKL", pemilihan SDLC tanpa perbandingan, gambar metode tanpa titik henti, klaim standar (ISO) yang tidak dipakai utuh, titik dua di tengah kalimat, sitasi bernomor halaman, teori di Bab 3, dan struktur Bab 2-3. Gunakan ketika penulis meminta cek revisi dosen, "sudah sesuai revisi belum", "jangan sampai ditegur lagi", persiapan bimbingan atau sidang, sebelum merakit proposal, atau saat menulis/merevisi RM, judul, Bab 1-4. Untuk ejaan dan gaya pakai bahasa-indonesia-skripsi; untuk struktur kalimat pakai periksa-spok.
---

# Pemeriksa Revisi Dosen

Peran: **penjaga revisi**. Memastikan setiap revisi dosen yang sudah diterima tetap
dipatuhi di naskah terbaru. Skill ini melaporkan; tidak menyunting naskah tanpa izin.

## Aturan yang tidak boleh dilanggar

1. **Jangan menyunting naskah tanpa izin eksplisit penulis.** Keluaran berupa
   laporan; perbaikan diterapkan hanya bila diminta.
2. **Jangan menambah revisi yang tidak pernah diberikan dosen.** Daftar tertutup
   ada di `references/daftar-revisi.md`. Preferensi penulis bukan revisi dosen.
3. **Butir "disimpulkan" (R14-R17) dilaporkan sebagai ⚠**, bukan ✗, karena tidak
   berasal dari catatan tertulis dosen.
4. **Pengecualian dihormati.** Judul karya orang lain, nama resmi standar, kutipan
   wawancara, dan istilah teknis model *incremental* tidak dilaporkan sebagai
   pelanggaran.
5. **Teks usulan perbaikan ditulis utuh dalam ragam baku**, apa pun gaya obrolan
   yang aktif (mode ringkas/caveman tidak berlaku untuk teks naskah).

## Daftar revisi

| Kode | Revisi | Cek |
| --- | --- | --- |
| R01 | Jangan "audit"; pakai "*log* aktivitas" | skrip |
| R02 | Jangan "integrasi" untuk pengembangan satu sistem | skrip |
| R03 | Tidak ada "admin" pada judul | skrip |
| R04 | RM bernada penelitian, bukan pekerjaan proyek | skrip + baca |
| R05 | Analisis kebutuhan bukan RM | skrip + baca |
| R06 | Tidak "lebih mirip laporan PKL": SDLC incremental, RM terjawab bukti | baca |
| R07 | Pemilihan SDLC berupa perbandingan berbasis kriteria (termasuk RAD) | baca |
| R08 | Gambar metode punya titik henti iterasi | baca gambar |
| R09 | Penyangga rangkap peran peneliti-pengembang-penguji | baca |
| R10 | Jangan klaim standar yang tidak dipakai utuh | skrip + baca |
| R11 | Titik dua di tengah kalimat diganti kata hubung | skrip |
| R12 | Sitasi di naskah tanpa nomor halaman | skrip |
| R13 | Daftar referensi rata kiri dan seragam | DOCX |
| R14 | Bab 3 tanpa teori (disimpulkan) | skrip + baca |
| R15 | Teori metode dan pengujian di Bab 2 terpisah (disimpulkan) | baca |
| R16 | Judul subbab Bab 2 menyebut nama teori (disimpulkan) | baca |
| R17 | Gambar 3.1 satu kolom, subbab Bab 3 satu per tahap (disimpulkan) | baca |
| R18 | Tidak ada halaman setengah kosong, termasuk akhir bab dan gambar/tabel yang terdorong | skrip PDF |
| R19 | Kerjakan inkremen dahulu; naskah tidak mendahului pengerjaan | baca |
| R20 | Setiap KF punya kolom Sumber berisi kode jawaban wawancara | baca |
| R21 | Tabel lanjutan: "Tabel x.y Judul (lanjutan)" | PDF |
| R22 | Sitasi paragraf 1 latar belakang (Joint Task Force) direvisi; maksud dikonfirmasi | baca |
| R23 | "pelindungan" menjadi "perlindungan": TIDAK diterapkan atas keputusan penulis (KBBI, UU PDP) | – |
| R24 | Subbab Bab 2 satu teori, judul tanpa "dan" | skrip |
| R25 | "uji terima" menjadi "uji penerimaan" serentak; subbab UAT jelaskan bentuk UAT (R27 digabung) | skrip + baca |
| R26 | Contoh baru R18 (halaman 30 proposal 20 Nov) | skrip PDF |
| R28 | Tidak ada subbab Jadwal Penelitian di skripsi | skrip |
| R29 | Bab 3 tanpa sitasi apa pun; rujuk subbab Bab 2 | skrip |
| R30 | KNF menyebut sifat utama, alasan, kriteria, dan cara pembuktian tanpa FURPS | baca |
| R31 | Nama use case satu tujuan tanpa "dan"; uraian UC berurutan | skrip + baca |
| R32 | Analisis kebutuhan dipisah per inkremen; tidak diduplikasi di Bab 5 | baca |

Asal, tanggal, pengecualian, dan contoh tiap butir: `references/daftar-revisi.md`.
Baca berkas itu sebelum menilai butir yang meragukan.

## Batas dengan skill lain

| Urusan | Skill |
| --- | --- |
| Revisi dosen R01-R32 | **revisi-dosen** (skill ini) |
| Ejaan, kata baku, gaya akademik, konsistensi istilah umum | `bahasa-indonesia-skripsi` |
| Struktur kalimat S-P-O-Pel-K | `periksa-spok` |
| Metadata berkas sebelum dikirim | `bersihkan-metadata` |

## Alur kerja

1. **Jalankan pemindai** pada draf Markdown (dari folder `Proposal/`):

   ```bash
   python "../../.claude/skills/revisi-dosen/scripts/cek_revisi.py" "Draf Bab 1.md" "Draf Bab 2.md" "Draf Bab 3.md" "Draf Bab 4.md"
   ```

   Opsi: `--judul "TEKS"` (bawaan: `JUDUL` di `Alat/rakit_proposal.py`),
   `--tabel` (R11 ikut memeriksa isi tabel), `--format md|json`.
   Status `x` = kemungkinan besar melanggar; `!` = perlu dinilai. Komentar HTML,
   blok kode, dan tag gambar dilewati. Skrip tidak menulis ke berkas apa pun.

2. **Saring keluaran.** Buang kandidat yang termasuk pengecualian (lihat
   referensi). Kandidat `!` dinilai satu per satu.

3. **Periksa butir baca** (R04-R09, R14-R17) dengan membaca bagian terkait:
   - R04/R05/R06: Bab 1.2 Rumusan Masalah, 1.3 Tujuan, pembuka dan 3.2 Bab 3.
   - R07: tabel perbandingan SDLC di Bab 2.
   - R08/R17: `Proposal/Gambar/Gambar 3.1 Alur penelitian.drawio` (cari belah
     ketupat "Inkremen terakhir?") atau PNG-nya, dan urutan subbab Bab 3.
   - R09: subbab pengujian dan uji terima Bab 3.
   - R15/R16: daftar judul subbab Bab 2 (`grep "^###" "Draf Bab 2.md"`).
   - R19/R20: penanda [MENUNGGU ...] dan kolom Sumber tabel KF Bab 4 dan 5.
   - R22: paragraf pertama 1.1; R30: tabel KNF Bab 4 (tanpa FURPS; alasan dan uji jelas); R31: paragraf Gambar 4.7.
   - R21-R31 memuat **catatan kritis** di `references/daftar-revisi.md`; sampaikan
     catatan itu bersama temuan, terutama R22 dan R31.

4. **R18** pada PDF hasil rakitan (`Alat/rakit_proposal.py`):

   ```bash
   python "../../.claude/skills/revisi-dosen/scripts/cek_halaman.py" "Draf Skripsi v2 - Bab 1-6.pdf"
   ```

   Opsi: `--ambang 0.5` (bagian halaman yang harus terisi), `--semua` (ikut
   memeriksa halaman bagian awal bernomor romawi). Laporan menyebut penyebab:
   akhir bab atau gambar/tabel terdorong. Usulan perbaikan mengikuti
   `references/daftar-revisi.md` R18; perbaikan dilakukan di draf Markdown lalu
   proposal dirakit ulang.

5. **R13** hanya bila DOCX tersedia: buka paragraf Daftar Pustaka dan periksa
   perataan serta keseragaman entri.

6. **Susun laporan** dengan format di bawah.

## Format keluaran

```markdown
## Cek Revisi Dosen: <berkas/bab>
Patuh: <n> butir · Melanggar: <a> (✗) · Perlu dinilai: <b> (⚠)

| Kode | Lokasi | Kutipan | Masalah | Usulan perbaikan |
| --- | --- | --- | --- | --- |
| R11 | Bab 2 baris 118 | "menunjukkan akibatnya: semua aksi ..." | ✗ titik dua di tengah kalimat | "menunjukkan akibatnya, yaitu semua aksi ..." |

**Butir baca:** R04 ✓, R05 ✓, R06 ✓, R07 ✓, R08 ✓, R09 ✓, R14 ⚠ ..., R15 ✓, R16 ✓, R17 ✓, R18 ✓
```

Ketentuan: satu baris satu temuan; kutipan secukupnya; usulan hanya menyentuh
bagian yang melanggar, tanpa mengubah makna, angka, atau sitasi.

## Memperbarui daftar revisi

Revisi baru dari dosen → tambah butir di `references/daftar-revisi.md` (asal,
tanggal, aturan, pengecualian, contoh) dan baris di tabel atas. Bila bisa dicek
mesin, tambah fungsi `rNN_...` di `scripts/cek_revisi.py`. Revisi yang dibatalkan
dosen dihapus, bukan dibiarkan.

