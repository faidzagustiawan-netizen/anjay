"""Bangkitkan draf BPMN to-be (BPMN 2.0 + DI, dapat dibuka di Camunda Modeler).

Pemakaian (dari folder "Skripsi Pengembangan Lanjut v2"):
    python Alat/buat_bpmn_tobe.py
    python Alat/render_bpmn_png.py TO-BE-1-Pelaporan-Progres TO-BE-2-Pencatatan-Pembayaran TO-BE-3-Koreksi-Penghapusan
Keluaran: Proposal/Gambar/BPMN/TO-BE-*.bpmn

Isi mengikuti Draf Bab 4 dan matriks hak akses usulan: tanpa pemeriksa progres (A2.2, A5.5),
pembayaran dicatat CS setelah dicocokkan keuangan (A1.5), staf boleh mengubah dan menghapus data
staf lain dalam bidang dan proyek yang sama (A7.12), pemulihan hanya oleh pengawas yang memegang
super admin dengan masa simpan 30 hari (A7.9, A7.10).
"""
from buat_bpmn import build


def main():
    # -------------------------------------------------------- 1. Pelaporan progres
    build(
        "TO-BE-1-Pelaporan-Progres", "Pelaporan progres pembangunan (to-be)",
        pools=[
            ("P_Peng", "Perusahaan pengembang", [
                ("L_Tek", "Tim teknis (akun perorangan, proyek yang ditugaskan)", 200),
                ("L_Sys", "PodoRukun Track", 260),
            ]),
            ("P_Beli", "Pembeli", [("L_Beli", "Pembeli")]),
        ],
        nodes=[
            ("S1", "start", "Pekerjaan tahap di lapangan berjalan", "L_Tek", 0, -20),
            ("T1", "task", "Memeriksa lapangan dan memotret", "L_Tek", 1, -20),
            ("T2", "task", "Masuk dengan akun perorangan", "L_Tek", 2, -20),
            ("T3", "task", "Mengisi atau memperbarui progres dan mengunggah foto", "L_Tek", 3, -20),
            ("Y1", "task", "Memeriksa hak peran dan penugasan proyek", "L_Sys", 4, -50),
            ("G1", "xor", "Berhak?", "L_Sys", 5, -50),
            ("Y2", "task", "Menyimpan progres beserta catatan audit", "L_Sys", 6, -50),
            ("Y3", "task", "Mengirim notifikasi ke pembeli unit", "L_Sys", 7, -50),
            ("E1", "end", "Progres dan foto tampil di aplikasi pembeli", "L_Sys", 8, -50),
            ("E2", "end", "Aksi ditolak dan dicatat", "L_Sys", 5, 75),
            ("B1", "task", "Menerima notifikasi dan melihat progres", "L_Beli", 7),
        ],
        flows=[("S1", "T1", ""), ("T1", "T2", ""), ("T2", "T3", ""), ("T3", "Y1", ""), ("Y1", "G1", ""),
               ("G1", "Y2", "ya"), ("G1", "E2", "tidak"), ("Y2", "Y3", ""), ("Y3", "E1", "")],
        msgs=[("Y3", "B1", "notifikasi progres")],
        notes=[
            ("N1", "Catatan audit memuat pelaku, waktu, nilai lama, dan nilai baru; nilai sebelum pembaruan tidak hilang", "Y2", "below"),
            ("N2", "Tanpa pemeriksaan orang kedua; progres tetap langsung terbit", "T3", "right"),
        ],
    )

    # -------------------------------------------------------- 2. Pencatatan pembayaran
    build(
        "TO-BE-2-Pencatatan-Pembayaran", "Pencatatan pembayaran (to-be)",
        pools=[
            ("P_Beli", "Pembeli", [("L_Beli", "Pembeli")]),
            ("P_Peng", "Perusahaan pengembang", [
                ("L_CS", "CS (akun perorangan, proyek yang ditugaskan)", 200),
                ("L_Keu", "Keuangan (di luar sistem)", 150),
                ("L_Sys", "PodoRukun Track", 260),
            ]),
        ],
        nodes=[
            ("B1", "task", "Membayar dan mengirim bukti pembayaran", "L_Beli", 0),
            ("B2", "task", "Melihat riwayat pembayaran", "L_Beli", 8),
            ("S1", "start", "Bukti pembayaran diterima", "L_CS", 0, -30),
            ("T1", "task", "Meneruskan bukti ke keuangan", "L_CS", 1, -30),
            ("K1", "task", "Mencocokkan bukti dengan rekening", "L_Keu", 2),
            ("T2", "task", "Masuk dengan akun perorangan", "L_CS", 3, -30),
            ("T3", "task", "Mencatat nominal, tanggal, catatan, dan bukti", "L_CS", 4, -30),
            ("Y1", "task", "Memeriksa hak peran dan penugasan proyek", "L_Sys", 5, -50),
            ("G1", "xor", "Berhak?", "L_Sys", 6, -50),
            ("Y2", "task", "Menyimpan pembayaran beserta catatan audit", "L_Sys", 7, -50),
            ("Y3", "task", "Menghitung ulang total dibayar", "L_Sys", 8, -50),
            ("E1", "end", "Pembayaran tercatat atas nama staf", "L_Sys", 9, -50),
            ("E2", "end", "Aksi ditolak dan dicatat", "L_Sys", 6, 75),
        ],
        flows=[("S1", "T1", ""), ("T1", "K1", ""), ("K1", "T2", "cocok"), ("T2", "T3", ""), ("T3", "Y1", ""),
               ("Y1", "G1", ""), ("G1", "Y2", "ya"), ("G1", "E2", "tidak"), ("Y2", "Y3", ""), ("Y3", "E1", "")],
        msgs=[("B1", "S1", "bukti pembayaran"), ("Y3", "B2", "riwayat pembayaran")],
        notes=[
            ("N1", "Perubahan pembayaran mencatat nilai lama dan nilai baru; penghapusan melalui alur koreksi", "Y3", "below"),
        ],
    )

    # -------------------------------------------------------- 3. Koreksi dan penghapusan data
    build(
        "TO-BE-3-Koreksi-Penghapusan", "Koreksi dan penghapusan data (to-be)",
        pools=[
            ("P_Peng", "Perusahaan pengembang", [
                ("L_Staf", "Staf (tim teknis atau CS, proyek yang ditugaskan)", 260),
                ("L_Sys", "PodoRukun Track", 460),
                ("L_Pgw", "Pengawas (super admin)", 180),
            ]),
        ],
        nodes=[
            ("S1", "start", "Kesalahan data diketahui", "L_Staf", 0),
            ("G1", "xor", "Jenis koreksi?", "L_Staf", 1),
            ("T2", "task", "Menghapus progres, foto, atau pembayaran", "L_Staf", 2),
            ("T1", "task", "Mengubah data sesuai bidangnya", "L_Staf", 3, 70),
            ("Y1", "task", "Memeriksa hak peran dan penugasan proyek", "L_Sys", 4, -150),
            ("G4", "xor", "Berhak?", "L_Sys", 5, -150),
            ("Y2", "task", "Menyimpan perubahan beserta catatan audit nilai lama dan nilai baru", "L_Sys", 6, -150),
            ("E1", "end", "Perubahan tertelusur", "L_Sys", 7, -150),
            ("E6", "end", "Perubahan ditolak dan dicatat", "L_Sys", 6, -50),
            ("G2", "xor", "Sesuai bidang dan proyek yang ditugaskan?", "L_Sys", 4, 60),
            ("Y3", "task", "Menghapus sementara dan mencatat audit beserta nilai lama", "L_Sys", 5, 60),
            ("E3", "end", "Data terhapus sementara", "L_Sys", 6, 60),
            ("E2", "end", "Penghapusan ditolak dan dicatat", "L_Sys", 5, 150),
            ("S2", "start", "Kekeliruan penghapusan diketahui", "L_Pgw", 7),
            ("R1", "task", "Memilih data terhapus dan memulihkannya", "L_Pgw", 8),
            ("G3", "xor", "Masih dalam masa simpan?", "L_Sys", 9, 60),
            ("Y4", "task", "Mengembalikan data beserta relasinya dan mencatat audit", "L_Sys", 10, 60),
            ("E4", "end", "Data pulih", "L_Sys", 11, 60),
            ("E5", "end", "Data tidak dapat dipulihkan", "L_Sys", 10, 150),
        ],
        flows=[("S1", "G1", ""), ("G1", "T1", "ubah"), ("G1", "T2", "hapus"), ("T1", "Y1", ""), ("Y1", "G4", ""), ("G4", "Y2", "ya"), ("G4", "E6", "tidak"),
               ("Y2", "E1", ""), ("T2", "G2", ""), ("G2", "Y3", "ya"), ("G2", "E2", "tidak"), ("Y3", "E3", ""),
               ("S2", "R1", ""), ("R1", "G3", ""), ("G3", "Y4", "ya"), ("G3", "E5", "tidak"), ("Y4", "E4", "")],
        notes=[
            ("N1", "Data tidak tampil dan tidak dihitung, tetapi tetap tersimpan selama masa simpan", "E3", "right"),
            ("N2", "Masa simpan 30 hari; hanya pengawas yang dapat memulihkan", "R1", "right"),
        ],
    )


if __name__ == "__main__":
    main()
