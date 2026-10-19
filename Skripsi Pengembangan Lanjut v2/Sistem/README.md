# PodoRukun Track — salinan lokal untuk skripsi v2

Duplikat sistem existing untuk implementasi, pengujian, uji terima, dan analisis perbandingan. **Bukan produksi.** Semua kerja pengembangan lanjut (F1–F5) dilakukan di sini.

## Isi

| Bagian | Asal | Keterangan |
|---|---|---|
| `backend/` | `D:\PodoRukun\Podorukuntrack\backend`, cabang `main` (0364c27, 9 Agustus 2026) | Fastify 5 + Drizzle. Cabang kerja `skripsi-v2`. |
| `frontend/` | `D:\PodoRukun\Podorukuntrack\frontend`, cabang `main` (b11e4ad, 9 Agustus 2026) | React 19 + Vite. Cabang kerja `skripsi-v2`. |
| Basis data | `../Analisis/database-backups_podorukuntrack_backup_20261012_032452.sql` (SHA-256 `0980eac0…0abf0d`) | Dump PostgreSQL 16, 12 Oktober 2026. |

Tag `baseline-existing` di kedua repo menandai kode sistem existing; pakai untuk analisis perbandingan (`git diff baseline-existing`).

`main` adalah kode produksi per 12 Oktober (commit terakhir 9 Agustus). Cabang `codex/*` di repo asal (sinkronisasi PRSI/staging, 5 Oktober) tidak ikut karena belum di produksi.

## Lingkungan

| Layanan | Alamat | Cara jalan |
|---|---|---|
| PostgreSQL 18 (bawaan Windows) | `127.0.0.1:5433`, user `postgres`, tanpa password | cluster `Sistem/.local/pgdata` |
| Redis 7 | `127.0.0.1:6380` (password di `backend/.env`) | Docker (`docker-compose.yml`) |
| Backend | `http://localhost:3000` (Swagger: `/docs`) | `npm run dev` di `backend/` |
| Frontend | `http://localhost:5173` | `npm run dev` di `frontend/` |

Dua basis data:
- `podorukuntrack_20261012` — snapshot murni hasil pemulihan dump. **Jangan diubah.**
- `podorukuntrack_dev` — dipakai aplikasi. Bisa dikembalikan ke kondisi 12 Oktober kapan saja dengan `.\lokal.ps1 reset`.

Hasil verifikasi pemulihan (sama dengan `Analisis/Temuan Basis Data.md`): users 619, progres 410, foto 2.324, pembayaran 1.488, audit_logs 1.001 (4 Agustus–12 Oktober 2026).

## Menjalankan

```powershell
.\lokal.ps1 start          # Postgres + Redis (Docker Desktop harus sudah jalan)
cd backend;  npm run dev   # terminal 1
cd frontend; npm run dev   # terminal 2
```

Lainnya: `.\lokal.ps1 status | stop | reset`. Di mesin baru: `npm ci` di kedua folder, salin `.env`, lalu `.\lokal.ps1 init`.

Login: akun uji `uji.lokal@skripsi.test` (super_admin, hanya ada di `podorukuntrack_dev`). Password acak tersimpan di `.local/akun-uji.txt`; buat ulang dengan `node akun-uji.mjs` (otomatis setelah `reset`). Akun admin asli dari salinan juga ada, dengan password produksi per 12 Oktober. Akun uji ini menambah 1 baris `users` di basis data kerja, jadi hitung data untuk naskah tetap diambil dari snapshot `podorukuntrack_20261012`.

Di aplikasi Claude desktop, server bisa dijalankan dari `.claude/launch.json` (`prtrack-backend`, `prtrack-frontend`).

Teruji 19 Oktober 2026: backend tersambung ke Postgres dan Redis, login UI berhasil, dashboard menampilkan data salinan.

## Pengaman data pelanggan

Salinan memuat data pelanggan asli (nama, nomor telepon, surel, 218 token FCM). Konfigurasi lokal mematikan semua jalur keluar:

- **WhatsApp**: `OPENWA_API_KEY` kosong, pengiriman gagal sebelum ada koneksi keluar; tercatat `failed` di `whatsapp_logs` lokal (termasuk dari cron pengingat KPR dan serah terima).
- **Push (FCM)**: tidak ada `service-account.json`, notifikasi hanya dicetak ke log (`[MOCK NOTIFICATION]`).
- **Email (SMTP)**: kredensial kosong, pengiriman di-mock.
- **Unggah berkas (R2)**: kredensial kosong, unggah foto/dokumen akan gagal. Foto lama tetap tampil karena URL-nya publik.

Jangan menyalin `.env` produksi, `service-account.json`, atau kredensial R2 ke folder ini. Data di sini belum dianonimkan; untuk lampiran naskah tetap pakai penyamaran Perusahaan A, B, C.

Tidak di-commit ke repo skripsi: `backend/`, `frontend/` (repo git tersendiri), `.local/` (data Postgres), semua `.env`.
