# Konteks Skripsi — Baca Ini Dulu

File ini adalah sumber kebenaran (source of truth) status pengerjaan skripsi, dipakai supaya kerja di device manapun (dan sesi Claude manapun) selalu punya konteks yang sama. Folder ini adalah git repo lokal.

**Remote GitHub**: https://github.com/faidzagustiawan-netizen/anjay.git (branch `main`, sudah tersambung & ter-push per 2026-08-11).

**Kebiasaan wajib setiap mulai/selesai kerja di folder ini:**
1. Sebelum mulai: `git status` dan `git pull` — pastikan tidak ada perubahan dari device lain yang belum ditarik.
2. Setelah selesai: `git add -A && git commit -m "..."` lalu `git push` — supaya device lain bisa `git pull` dan dapat versi terbaru.
3. Kalau ada konflik/keraguan file mana yang terbaru, cek riwayat commit (`git log --oneline`) sebagai acuan, bukan tanggal modifikasi file.

---

## Status per 2026-08-11: tahap Praproposal (SA2-01A), belum diajukan resmi.

## Keputusan final (sudah dikonfirmasi user)

**Judul**: "Penerapan Metode Prototype untuk Pengembangan Fitur Admin pada Sistem Informasi Pembangunan Properti dan Layanan Pelanggan (Studi Kasus: PodoRukunTrack)" — hasil elaborasi dari arahan dosen pembimbing ("Prototype untuk pengembangan fitur admin pada sistem informasi pembangunan properti").

**Tipe penelitian**: Implementatif-Pengembangan, bidang PSI (Pengembangan Sistem Informasi), Prodi Sistem Informasi.

**Metode SDLC**: Prototyping (Pressman, 2010, Ch. 2, hlm. 43-45), direkonstruksi dari riwayat commit backend & frontend PodoRukunTrack (Mei-Agustus 2026).

**Metode evaluasi/pengujian (revisi setelah masukan dosen)**:
- Dosen pembimbing menolak Black Box Testing + UAT kuesioner sebagai metode utama: "Jangan menggunakan blackbox Krn itu masih subyektif peneliti dan kurang kuat", dan minta metode kualitatif dengan sampel kecil ("kok kayaknya kualitatif Krn bukan kuisioner").
- Metode evaluasi dampak utama yang dipakai: **Retrospective Pretest-Posttest Design** (konsep dari Howard, G.S., 1980, dikutip via Sibthorp, J., Paisley, K., Gookin, J. dan Ward, P., 2007, 'Addressing Response-Shift Bias: Retrospective Pretests in Recreation Research and Evaluation', *Journal of Leisure Research*, 39(2), pp. 295-315) — cocok karena penggunaan aplikasi efektif baru mulai Agustus 2026, jadi baseline "sebelum" tidak bisa diambil prospektif. Datanya diambil lewat satu sesi wawancara semi-terstruktur/open-ended (Pressman, 2010, hlm. 343-344), dilakukan oleh pengguna asli (Pressman, 2010, hlm. 342, 540-541) — bukan peneliti — membandingkan proses manual berbasis WhatsApp (sebelum Agustus 2026, tanpa SOP baku, reaktif atas permintaan customer) vs proses pakai PodoRukunTrack (sekarang).
- **Black Box Testing tetap disertakan**, tapi diposisikan sebagai verifikasi fungsional ringan di **Bab Implementasi** (bukan sebagai metode evaluasi utama) — ini untuk memenuhi syarat tertulis panduan Filkom, Lampiran B.1.1.1 (Bidang PSI: Implementatif-Pengembangan), kriteria "Penerapan Metode" poin 6, **hlm. 132**: *"Pengujian blackbox: sesuai dengan kebutuhan fungsi yang didefinisikan."* Kata "blackbox" disebut eksplisit sebagai indikator kecukupan resmi, jadi tidak bisa dihilangkan total tanpa berisiko dianggap tidak memenuhi syarat kecukupan bidang PSI.
- **BELUM dikonfirmasi ke dosen** apakah penempatan blackbox sebagai verifikasi fungsional ringan (bukan metode evaluasi utama) ini sudah sesuai dengan maksud beliau. Sebaiknya disinggung di bimbingan berikutnya.

**Sampel evaluasi**: 6 pengguna panel admin PodoRukunTrack (3 admin/Tim Lapangan + 3 customer service, masing-masing 1 dari 3 perusahaan terdaftar), teknik sampling jenuh (seluruh populasi).

## Belum diisi / pending
- Nama Mahasiswa & NIM masih placeholder di form Praproposal.
- Konfirmasi ke dosen soal penempatan blackbox (lihat di atas).

## Lokasi file
- **Draf Praproposal PALING BARU (per 2026-08-11)**: `Pra-proposal/Praproposal Skripsi - PodoRukunTrack (v3, judul & metode revisi dosen).docx` — sudah pakai judul final, metode retrospective pretest-posttest + blackbox di bab implementasi, rumusan masalah & daftar pustaka terupdate. File-file lain di folder `Pra-proposal/` (revisi, final, final v2) adalah draf lama, disimpan sebagai riwayat saja, bukan dihapus (keterbatasan platform: file di folder ini tidak bisa dihapus/rename tanpa izin eksplisit) — jangan pakai draf lama sebagai acuan.
- Referensi lengkap (PDF) ada di `Referensi/Daftar Pustaka/Pra proposal/`.
- Panduan resmi Filkom ada di `Panduan/`.

## Memori Claude terkait (kalau butuh detail lebih dalam dari yang ada di file ini)
Ada memori project tersimpan di sistem memori Claude (bukan di folder ini) dengan detail lebih lengkap: `skripsi_topik_podorukuntrack.md`, `skripsi_referensi_daftar_pustaka.md`, `skripsi_struktur_dokumen.md`, dll. Memori itu terikat ke akun/space Claude, bukan ke folder ini — kalau device lain pakai akun Claude yang sama, seharusnya bisa diakses juga, tapi belum diverifikasi 100%. File CONTEXT.md ini dibuat justru supaya konteks penting tidak hilang meski ada keraguan soal sinkronisasi memori tsb.
