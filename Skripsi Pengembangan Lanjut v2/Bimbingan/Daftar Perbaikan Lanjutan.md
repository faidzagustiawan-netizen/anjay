# Daftar Perbaikan Lanjutan (setelah proposal v3, 29 Oktober 2026)

Status: selesai dikerjakan 29 Oktober 2026 (Draf Bab 2 dan 3 versi Draf 4, Gambar 3.1 baru, perakit mendukung Heading 3-4).

## 1. Gambar 3.1 Alur penelitian
- Label tahap dibuat umum, satu kolom, satu putaran inkremen:
  Mulai, Identifikasi Masalah, Studi Literatur, Pengumpulan Data (penelaahan sistem dan wawancara), Analisis Kebutuhan,
  [Perancangan, Implementasi, Pengujian, Evaluasi Inkremen, belah ketupat "Inkremen terakhir?" (Belum: kembali ke Perancangan)],
  Uji Terima, Analisis Perbandingan, Penarikan Kesimpulan, Selesai.
- Hapus kotak "Perbaikan" dan cabang "Seluruh kasus uji lulus?"; perbaikan ditulis di subbab Pengujian.
- Hapus rincian dalam kurung; rincian pindah ke subbab.
- Subbab Bab 3 disusun ulang satu subbab per kotak.

## 2. Struktur Bab 2
- 2.1 Penelitian Terdahulu; 2.2 Landasan Teori dengan subbab 2.2.x.
- Judul subbab menyebut nama teori secara eksplisit (RBAC, *Audit Trail*, SDLC, *Interview-Based Discovery*, BPMN, UML, *White Box Testing*, *Black Box Testing*, UAT).
- Tabel 2.1 tanpa kolom "Pemulihan data terhapus".
- Judul teori cukup kendali akses berbasis peran dan jejak audit; penghapusan sementara dibahas di dalam subbab jejak audit (fitur dan ukuran pemulihan tetap ada).
- Tambah 2.2.1 tentang objek penelitian: profil perusahaan (disamarkan) dan PodoRukun Track sebagai sistem berjalan.
- Pemisahan tugas digabung ke subbab RBAC.
- Teori sistem informasi umum tidak ditambahkan (menunggu keputusan).
- Subbab NIST SP 800-53A dihapus; isinya dilebur ke subbab RBAC (identitas unik, hak akses minimum, pemisahan tugas)
  dan subbab jejak audit (isi catatan audit, perlindungan catatan). Tabel 3.2 dan 3.3 merujuk kedua subbab itu.
- Judul subbab jejak audit: "Jejak Audit (*Audit Trail*)".
- UML dipecah ke level 4: 2.2.9.1 *Use Case Diagram*, 2.2.9.2 *Use Case Scenario*, 2.2.9.3 *Class Diagram*,
  2.2.9.4 *Sequence Diagram* (Panduan mengizinkan judul level 4, 12 pt).
- Perakit (rakit_proposal.py) baru menangani Heading 1-2; tambah Heading 3 (`###`) dan Heading 4 (`####`).

## Susunan akhir Bab 2
2.1 Penelitian Terdahulu
2.2 Landasan Teori
- 2.2.1 Profil Perusahaan dan PodoRukun Track
- 2.2.2 Pengembangan Lanjut Sistem Informasi
- 2.2.3 *Role-Based Access Control* (RBAC)
- 2.2.4 Jejak Audit (*Audit Trail*)
- 2.2.5 *Software Development Life Cycle* (SDLC)
- 2.2.6 Model *Incremental*
- 2.2.7 *Interview-Based Discovery*
- 2.2.8 *Business Process Model and Notation* (BPMN)
- 2.2.9 *Unified Modeling Language* (UML), dengan 2.2.9.1 sampai 2.2.9.4
- 2.2.10 *White Box Testing*
- 2.2.11 *Black Box Testing*
- 2.2.12 *User Acceptance Testing* (UAT)

## 3. Struktur Bab 3 (selaras Gambar 3.1 baru)
- 3.1 Tipe dan Strategi Penelitian
- 3.2 Alur Penelitian
- 3.3 Subjek, Lokasi, dan Lingkungan Penelitian
- 3.4 Identifikasi Masalah (baru: penelaahan awal salinan basis data dan kode, hasil Lampiran B)
- 3.5 Studi Literatur
- 3.6 Pengumpulan Data (draf BPMN *as-is*, matriks hak akses saat ini, wawancara kunjungan 1, Tabel 3.1)
- 3.7 Analisis Kebutuhan
- 3.8 Pengembangan Inkremen (pengantar: dua inkremen sesuai Tabel 1.1)
  - 3.8.1 Perancangan
  - 3.8.2 Implementasi
  - 3.8.3 Pengujian (*white box*, *black box*, perbaikan bila kasus uji gagal)
  - 3.8.4 Evaluasi Inkremen
- 3.9 Uji Terima
- 3.10 Analisis Perbandingan
- 3.11 Penarikan Kesimpulan
- 3.12 Peralatan Penelitian
- 3.13 Jadwal Penelitian
- Etika dan perlindungan data (3.12 lama) dilebur ke 3.6 Pengumpulan Data.
- Teks 3.2 disesuaikan: jumlah tahap dan rujukan subbab 2.2.6.
- Rujukan subbab di Bab 3 diganti ke penomoran Bab 2 baru (2.8 jadi 2.2.7, 2.13 jadi 2.2.12, 2.4/2.5 jadi 2.2.3/2.2.4).
- Kolom dasar Tabel 3.3 tetap menyebut kode NIST/OWASP, tetapi merujuk subbab 2.2.3 dan 2.2.4.
