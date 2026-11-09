## Imported Claude Cowork project instructions

## Struktur repo
- `Skripsi Pengembangan Lanjut v2/` — skripsi aktif. Kerjakan di sini secara bawaan.
- `Skripsi Pengembangan SI v1/` — arsip skripsi lama (PodoRukunTrack, proposal v1–v13). Hanya dibaca bila diminta; jangan jadikan acuan keputusan v2 tanpa konfirmasi.
- Pedoman kampus: `Skripsi Pengembangan Lanjut v2/Panduan/`.

## Skill skripsi
- Skill aktif: `.claude/skills/` (Claude) dan salinannya `.agents/skills/` (Codex). Sunting di `.claude/skills/`, lalu salin ke `.agents/skills/` dengan jalur skrip `.agents/skills/...`.
- Urutan pemeriksaan naskah: `periksa-spok` (struktur kalimat) → `bahasa-indonesia-skripsi` (ejaan, gaya) → `revisi-dosen` (revisi dosen yang sudah diterima) → `bersihkan-metadata` (sebelum berkas dikirim).
- Teks naskah (revisi, usulan, parafrase, isi bab) selalu ditulis utuh dalam ragam baku. Gaya obrolan ringkas (caveman) tidak berlaku untuk teks naskah. Jangan pakai `stop-slop` pada naskah berbahasa Indonesia.
