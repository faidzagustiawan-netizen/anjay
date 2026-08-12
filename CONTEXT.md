# Konteks Skripsi — Baca Ini Dulu

File ini adalah sumber kebenaran (source of truth) status pengerjaan skripsi, dipakai supaya kerja di device manapun (dan sesi Claude manapun) selalu punya konteks yang sama. Folder ini adalah git repo lokal.

**Remote GitHub**: https://github.com/faidzagustiawan-netizen/anjay.git (branch `main`, sudah tersambung & ter-push per 2026-08-11).

**Kebiasaan wajib setiap mulai/selesai kerja di folder ini:**
1. Sebelum mulai: `git status` dan `git pull` — pastikan tidak ada perubahan dari device lain yang belum ditarik.
2. Setelah selesai: `git add -A && git commit -m "..."` lalu `git push` — supaya device lain bisa `git pull` dan dapat versi terbaru.
3. Kalau ada konflik/keraguan file mana yang terbaru, cek riwayat commit (`git log --oneline`) sebagai acuan, bukan tanggal modifikasi file.

---

## Status per 2026-08-12: tahap Praproposal (SA2-01A), belum diajukan resmi.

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
- Konfirmasi ke dosen soal penempatan blackbox (lihat di atas).
- **PDF v3 sudah basi terhadap .docx-nya**: `Praproposal ... (v3 ...).pdf` masih memuat placeholder Nama/NIM karena di-render sebelum identitas diisi (2026-08-12). Perlu export ulang dari Word. Acuan yang sahih adalah file **.docx**, bukan .pdf.

## Identitas mahasiswa (sudah terisi di draf v3 per 2026-08-12)
- Nama: Muhammad Faidz Agustiawan — NIM: 235150400111013.

## Lokasi file
- **Draf Praproposal PALING BARU**: `Pra-proposal/Praproposal Skripsi - PodoRukunTrack (v3, judul & metode revisi dosen).docx` — judul final, metode retrospective pretest-posttest + blackbox di bab implementasi, rumusan masalah & daftar pustaka terupdate, Nama/NIM sudah terisi.
- Referensi lengkap (PDF) ada di `Referensi/Daftar Pustaka/Pra proposal/`.
- Panduan resmi Filkom ada di `Panduan/`.

## Pembersihan file redundan (2026-08-12)
Draf-draf lama praproposal (`PodoRukunTrack.docx` di root & di `Pra-proposal/`, `revisi sitasi diperbaiki`, `final sumber terverifikasi` .docx+.pdf, `final v2 sampel UAT`) **sudah dihapus dari folder kerja** atas persetujuan user. Empat di antaranya masih memakai judul lama pra-revisi dosen. Semuanya masih tersimpan di riwayat git commit `56bacd5` — kalau suatu saat perlu, pulihkan dengan `git show 56bacd5:"<path file>" > "<nama file>"`, jangan dianggap hilang.

Juga dihapus: `Referensi/Daftar Pustaka/Pra proposal/admin,+11+455-461+Herdiansah.pdf` — file ini **byte-identical** (md5 sama) dengan `SISTEM_INFORMASI_PROYEK_MONITORING_PEMBANGUNAN_UNI.pdf`; keduanya artikel yang sama (JIKA Vol 9 No 4, Okt 2025, pp. 455-461 = sitasi Herdiansah dkk. 2025). Yang dipertahankan adalah versi bernama deskriptif. Jadi sumber Herdiansah **tetap ada**, cuma tidak lagi dobel.

## Memori Claude terkait (kalau butuh detail lebih dalam dari yang ada di file ini)
Ada memori project tersimpan di sistem memori Claude (bukan di folder ini) dengan detail lebih lengkap: `skripsi_topik_podorukuntrack.md`, `skripsi_referensi_daftar_pustaka.md`, `skripsi_struktur_dokumen.md`, dll. Memori itu terikat ke akun/space Claude, bukan ke folder ini — kalau device lain pakai akun Claude yang sama, seharusnya bisa diakses juga, tapi belum diverifikasi 100%. File CONTEXT.md ini dibuat justru supaya konteks penting tidak hilang meski ada keraguan soal sinkronisasi memori tsb.
