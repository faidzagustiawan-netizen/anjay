# Istilah Teknis Sistem Informasi

Aturan induk: **jangan menggeser makna terminologi metodologi atau rekayasa
perangkat lunak demi gaya bahasa.** Bila menduga ada masalah konseptual,
laporkan di Catatan Substantif; jangan diam-diam mengoreksi.

## 1. Pasangan yang tidak boleh dipertukarkan

| Istilah | Makna | Jangan diganti dengan |
| --- | --- | --- |
| **verifikasi** | apakah sistem dibangun sesuai spesifikasi ("dibangun dengan benar") | validasi |
| **validasi** | apakah sistem menjawab kebutuhan nyata pengguna ("membangun hal yang benar") | verifikasi |
| **kebutuhan fungsional** | apa yang harus dilakukan sistem | fitur, kebutuhan sistem |
| **kebutuhan nonfungsional** | kualitas: kinerja, keamanan, keterpakaian | kebutuhan tambahan |
| **black box** | pengujian tanpa melihat struktur internal | pengujian fungsional (bukan sinonim penuh) |
| **white box** | pengujian berbasis struktur internal | pengujian kode |
| **unit testing** | pengujian unit terkecil kode | pengujian modul |
| **User Acceptance Testing (UAT)** | pengujian penerimaan oleh pengguna | uji coba pengguna, User Acceptance Test |
| **pengujian** | prosedur pemeriksaan | evaluasi (evaluasi lebih luas) |
| **evaluasi** | penilaian dampak/nilai | pengujian |
| **prototipe** | artefak hasil | prototyping (itu metodenya) |
| **prototyping** | metode pengembangan | prototipe |
| **waktu tanggap** | waktu sistem merespons | waktu proses, waktu penyelesaian |
| **efisiensi** | perbandingan keluaran-masukan | efektivitas |
| **efektivitas** | tercapainya tujuan | efisiensi |
| **reliabilitas** | keandalan/konsistensi | validitas |
| **validitas** | ketepatan mengukur yang dimaksud | reliabilitas |

Kesalahan berikut mengubah metodologi, bukan gaya:

- ✗ Asli: *Pengujian dilakukan menggunakan metode black box untuk memverifikasi
  kesesuaian fungsi sistem terhadap kebutuhan fungsional.*
  Diubah menjadi: *Pengujian dilakukan untuk memvalidasi sistem.*
  → verifikasi berubah jadi validasi, dan metode pengujiannya hilang.

## 2. Istilah yang dipertahankan apa adanya

Daftar operasional: `scripts/konfigurasi.json` → `istilah_dipertahankan`.

*API, REST API, endpoint, framework, library, backend, frontend, black box,
white box, unit testing, User Acceptance Testing, commit, repository, query,
log, cache, token, deploy, dashboard, prototyping, stakeholder, usability.*

Ditulis miring pada penggunaan pertama bila belum diserap. Tidak diterjemahkan
otomatis, tidak diganti sinonim, tidak "di-Indonesia-kan" agar tampak formal.

## 3. Padanan yang boleh dipakai — asal konsisten

| Inggris | Padanan | Catatan |
| --- | --- | --- |
| database | basis data | keduanya lazim; pilih satu |
| software | perangkat lunak | |
| hardware | perangkat keras | |
| user | pengguna | |
| interface | antarmuka | |
| server | peladen | *server* jauh lebih lazim di naskah teknis |
| feature | fitur | sudah diserap |
| response time | waktu tanggap | |
| requirement | kebutuhan | |
| testing | pengujian | |
| maintenance | pemeliharaan | |

**Aturan konsistensi**: bila penulis sudah mendefinisikan sebuah istilah
(misalnya menetapkan memakai *database* sebagai istilah teknis), jangan
menggantinya di tengah naskah. Konsistensi mengalahkan preferensi padanan.

Bila naskah memakai dua bentuk untuk konsep yang sama, laporkan sebagai temuan
konsistensi dan biarkan penulis memilih — jangan memilihkan tanpa memberitahu.

## 4. Konsistensi yang harus dijaga sepanjang dokumen

- **Nama sistem**: satu bentuk persis (*PodoRukunTrack*), termasuk kapitalisasi.
- **Nama fitur/modul**: *modul progres*, *panel admin* — jangan berganti-ganti
  antara *modul progres*, *fitur progres*, dan *menu progres* tanpa alasan.
- **Nama metode**: *retrospective pretest-posttest design* — bila disingkat,
  singkat secara konsisten.
- **Nama peran pengguna**: *admin*, *Tim Lapangan*, *customer service* — satu
  bentuk, satu kapitalisasi.
- **Singkatan**: didefinisikan sekali, dipakai sama seterusnya.
- **Nama tabel/gambar**: penomoran dan penulisan mengikuti bab.
- **Bahasa istilah**: jangan campur *black box* dan *kotak hitam* dalam satu
  naskah.

Detektor `konsistensi` pada `scripts/periksa.py` memeriksa ini secara otomatis;
kelompok istilahnya dapat ditambah di `konfigurasi.json`.

## 5. Istilah metodologi penelitian

Perlakukan sebagai **istilah beku**. Jangan menyederhanakan, menerjemahkan
sebagian, atau mengganti dengan istilah yang terdengar mirip:

*retrospective pretest-posttest design, response-shift bias, wawancara
semi-terstruktur, sampling jenuh, triangulasi, rancangan gabungan konvergen,
studi kasus, populasi, sampel, unit amatan, data operasional, ukuran nonreaktif,
statistik deskriptif.*

Dua kesalahan yang sering muncul dan berakibat serius:

- **"sampel" vs "populasi"** — pada sampling jenuh seluruh populasi dijadikan
  sampel; menyebutnya "sebagian sampel" mengubah klaim metodologis.
- **"unit amatan" vs "responden"** — bila unit amatannya catatan kegiatan,
  jumlah amatan tidak sama dengan jumlah orang.

Bila menemukan kemungkinan kekeliruan konseptual (misalnya desain retrospektif
dipakai untuk mengklaim pengukuran perilaku aktual, bukan persepsi), tulis di
**Catatan Substantif** sebagai pertanyaan kepada penulis — bukan sebagai
koreksi otomatis.

## 6. Nama teknologi

Tulis persis sesuai ejaan resmi produknya: *PostgreSQL* (bukan *Postgresql*),
*JavaScript*, *Node.js*, *React*, *Laravel*, *MySQL*, *GitHub*, *WhatsApp*.
Tidak dicetak miring, tidak diterjemahkan, kapitalisasinya tidak diubah agar
"konsisten" dengan kalimat.
