# Contoh Hasil Uji: Draf Bab 1, Subbab 1.1

Uji skill `periksa-spok` pada `Skripsi Pengembangan Lanjut v2/Proposal/Draf Bab 1.md`
(Draf 5, 30 Oktober 2026), subbab 1.1 Latar Belakang. Naskah tidak diubah.

Langkah:
1. `python .agents/skills/periksa-spok/scripts/pecah_kalimat.py "Skripsi Pengembangan Lanjut v2/Proposal/Draf Bab 1.md" --subbab 1.1 --semua`
   menghasilkan 39 kalimat, 0 kandidat (setelah "Karena itu," dikecualikan dari pola ANAK).
2. Ke-39 kalimat dianalisis manual. Empat temuan di bawah tidak tertangkap skrip,
   karena itu langkah baca manual wajib.

---

## SPOK: 1.1 Latar Belakang
Diperiksa: 39 kalimat · Benar: 35 · Bermasalah: 4 (✗ 1, ⚠ 3)

| Lokasi | Kalimat asli | Analisis SPOK | Masalah | Usulan perbaikan |
| --- | --- | --- | --- | --- |
| 1.1-P4-K4 | Menurut pengawas, setiap anak perusahaan memakai satu akun admin secara bersamaan oleh empat orang, yaitu satu CS dan tiga anggota tim teknis, karena atasan tidak mewajibkan akun per orang. | K: Menurut pengawas; S: setiap anak perusahaan; P: memakai; O: satu akun admin; K: secara bersamaan; ?: oleh empat orang ...; K: karena atasan ... | ✗ PASIF: "oleh + pelaku" menempel pada verba aktif *memakai*; pelaku ganda (anak perusahaan vs empat orang) | Menurut pengawas, di setiap anak perusahaan satu akun admin dipakai bersamaan oleh empat orang, yaitu satu CS dan tiga anggota tim teknis, karena atasan tidak mewajibkan akun per orang. |
| 1.1-P1-K3 | Kerangka pengendalian keamanan sistem informasi juga mensyaratkan setiap pengguna teridentifikasi secara unik dan membatasi akun bersama karena akun semacam itu menghilangkan akuntabilitas. | S: Kerangka ...; P1: mensyaratkan; O: setiap pengguna teridentifikasi secara unik; P2: membatasi; O: akun bersama; K: karena ... | ⚠ RANCU: P2 *membatasi* bisa terbaca milik S induk (kerangka) atau milik "setiap pengguna" di dalam O | Kerangka pengendalian keamanan sistem informasi juga mensyaratkan identifikasi unik setiap pengguna dan pembatasan akun bersama karena akun semacam itu menghilangkan akuntabilitas. |
| 1.1-P4-K5 | Pengawas juga menyatakan bahwa pengisi data yang keliru tidak dapat diketahui, bahkan data dapat diisi oleh staf yang bukan bidangnya. | S: Pengawas; P: menyatakan; O: bahwa [S: pengisi data yang keliru; P: tidak dapat diketahui], bahkan [S: data; P: dapat diisi; pelaku: oleh staf ...] | ⚠ RANCU: "yang keliru" dapat mengacu ke *pengisi* atau *data* | Pengawas juga menyatakan bahwa orang yang mengisi data secara keliru tidak dapat diketahui, bahkan data dapat diisi oleh staf yang bukan bidangnya. |
| 1.1-P5-K5 | Perubahan pembayaran dicatat tanpa nilai lama, dan 74 penghapusan pembayaran berlangsung permanen tanpa mencatat nominal yang dihapus. | S1: Perubahan pembayaran; P1: dicatat; K: tanpa nilai lama; S2: 74 penghapusan pembayaran; P2: berlangsung; Pel: permanen; K: tanpa mencatat nominal ... | ⚠ S lesap tidak cocok: pelaku *mencatat* mengikuti S2 (*penghapusan*), padahal penghapusan tidak mencatat | Perubahan pembayaran dicatat tanpa nilai lama, dan 74 penghapusan pembayaran berlangsung permanen tanpa pencatatan nominal yang dihapus. |

**Di luar SPOK** → cek dengan `bahasa-indonesia-skripsi`:
- 1.1-P7-K1 "penelitian ini melakukan pengembangan": personifikasi; gaya akademik.
- 1.1-P6-K3 "tidak menjelaskan ... maupun ...": pasangan konjungsi; diksi.

### Kalimat benar yang sengaja tidak dilaporkan (contoh jebakan)

| Lokasi | Mengapa benar |
| --- | --- |
| 1.1-P1-K2 | "Pada sistem akuntansi," = K + koma; S = *pemisahan tugas*. |
| 1.1-P2-K2 | "Melalui panel admin," = K; dua klausa setara dengan "sedangkan" di dalam satu kalimat. |
| 1.1-P5-K4 | "Karena itu," konjungsi antarkalimat, bukan anak kalimat. |
| 1.1-P5-K6 | "Dari 37 penghapusan ...," = K + koma; S = *31*. |
| 1.1-P7-K1 | "Berdasarkan kedua masalah," = K + koma; S = *penelitian ini*. |
| 1.1-P4-K3 | O berupa klausa *bahwa ...*. |
