"""Pecah naskah Markdown skripsi menjadi kalimat bernomor dan tandai kandidat masalah SPOK.

Keluaran hanya daftar kandidat; penilaian akhir tetap dibaca manual.
Skrip tidak menulis ke berkas apa pun.

Contoh:
    python pecah_kalimat.py "Draf Bab 1.md" --subbab 1.1
    python pecah_kalimat.py "Draf Bab 1.md" --format json --semua
"""
import argparse
import json
import re
import sys

# Singkatan yang titiknya bukan akhir kalimat.
SINGKATAN = ["et al.", "dkk.", "hlm.", "No.", "no.", "Tbk.", "dll.", "dsb.", "dst.",
             "mis.", "yth.", "Bpk.", "Ibu.", "Dr.", "Ir.", "S.Kom.", "M.Kom.", "vs.", "Rev.", "Vol.", "Ed."]

PREPOSISI_AWAL = r"(Dalam|Bagi|Untuk|Dengan|Dari|Pada|Di|Kepada|Melalui|Menurut|Berdasarkan|Oleh|Terhadap|Mengenai|Tentang)"
SUBORDINATOR_AWAL = r"(Sehingga|Karena|Sebab|Agar|Supaya|Meskipun|Walaupun|Jika|Apabila|Kalau|Ketika|Sedangkan|Yang|Dan|Serta|Tetapi|Bahwa)"
PERSONA_12 = r"(saya|aku|kami|kita|engkau|kamu|anda|Anda)"
PENANDA_P = re.compile(
    r"\b(bagaimana|apa|apakah|mengapa|siapa|berapa|adalah|merupakan|ialah|menjadi|ada|terdapat|me\w{3,}|mem\w+|ber\w{3,}|di[a-z]\w{2,}|ter\w{3,}|dapat|tidak|bukan)\b")
# Kata ber-/di-/ter- yang bukan verba dan sering muncul.
BUKAN_VERBA = {"berbagai", "beberapa", "bersama", "berikut", "diri", "dirinya", "terhadap",
               "tersebut", "terakhir", "terutama", "terlalu", "bersangkutan", "berbasis", "dimana"}

POLA = [
    ("S-PREP?", re.compile(rf"^{PREPOSISI_AWAL}\s+[^,]{{1,80}}?\s+(dapat\s+|akan\s+|telah\s+|sudah\s+)?me\w+", re.U),
     "diawali preposisi lalu verba aktif tanpa koma: cek S"),
    ("ANAK?", re.compile(rf"^{SUBORDINATOR_AWAL}\b(?!\s+(itu|demikian)\b)"), "diawali subordinator/penghubung intrakalimat: cek induk kalimat"),
    ("DI-MANA", re.compile(r"(?<!^)\b(di mana|dimana|yang mana)\b(?!\s+pun)", re.I), "'di mana/yang mana' di tengah kalimat"),
    ("DARIPADA?", re.compile(r"\bdaripada\b", re.I), "cek 'daripada' hanya untuk perbandingan"),
    ("O-PREP?", re.compile(r"\b(me\w+|mem\w+)\s+(tentang|mengenai|terhadap|akan|daripada)\b"), "verba aktif + preposisi: cek O"),
    ("PASIF?", re.compile(rf"\bdi\w+\s+oleh\s+{PERSONA_12}\b"), "pasif di- dengan pelaku persona 1/2"),
    ("PASIF?", re.compile(rf"\b{PERSONA_12}\s+(akan|sudah|telah|sedang|dapat|harus)\s+\w+"), "aspek/modal di antara pronomina dan verba"),
    ("RANCU?", re.compile(r"^Menurut\s+[^,]+?\s+(mengatakan|menyatakan|menjelaskan)\b"), "'Menurut X' + 'X mengatakan'"),
]


def bersihkan(teks):
    teks = re.sub(r"\*\*?([^*]+)\*\*?", r"\1", teks)  # cetak tebal/miring
    teks = re.sub(r"`([^`]+)`", r"\1", teks)
    teks = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", teks)  # tautan
    return re.sub(r"\s+", " ", teks).strip()


def pecah(paragraf):
    lindung = paragraf
    for i, s in enumerate(SINGKATAN):
        lindung = lindung.replace(s, s.replace(".", f"\x00{i}\x00"))
    bagian = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"'(])", lindung)
    hasil = []
    for b in bagian:
        b = re.sub(r"\x00\d+\x00", ".", b).strip()
        if b:
            hasil.append(b)
    return hasil


def tandai(kalimat):
    temuan = []
    for kode, pola, ket in POLA:
        if pola.search(kalimat):
            temuan.append(f"{kode} {ket}")
    kata = [k.lower() for k in re.findall(r"[A-Za-z]+", kalimat)]
    ada_p = any(PENANDA_P.fullmatch(k) and k not in BUKAN_VERBA for k in kata)
    if not ada_p:
        temuan.append("P-HILANG? tidak ada penanda predikat verbal/kopula: cek P")
    return temuan


def baca_unit(path):
    """Kembalikan daftar (subbab, jenis, nomor, teks). jenis: 'P' paragraf, 'B' butir daftar."""
    with open(path, encoding="utf-8") as f:
        isi = f.read()
    isi = re.sub(r"<!--.*?-->", "", isi, flags=re.S)
    isi = re.sub(r"```.*?```", "", isi, flags=re.S)
    unit, subbab, np, nb = [], "0", 0, 0
    paragraf = []

    def tutup():
        nonlocal np, paragraf
        if paragraf:
            np += 1
            unit.append((subbab, "P", np, bersihkan(" ".join(paragraf))))
            paragraf = []

    for baris in isi.splitlines():
        s = baris.strip()
        m = re.match(r"^#{1,6}\s+(\d+(?:\.\d+)*)?", s)
        if s.startswith("#"):
            tutup()
            if m and m.group(1):
                subbab, np, nb = m.group(1), 0, 0
            continue
        # Bukan kalimat: tabel, judul tabel/gambar, gambar, sumber, rumus dan keterangannya.
        if (not s or s.startswith(("|", "![", "$", "<", "¹", "²", "³", "*¹")) or re.match(r"^\**\s*(Tabel|Gambar)\s+\d", s)
                or re.match(r"^\**\s*(Sumber|Keterangan)\s*:", s)):
            tutup()
            continue
        mb = re.match(r"^(\d+\.|[-*+])\s+(.*)", s)
        if mb:
            tutup()
            nb += 1
            unit.append((subbab, "B", nb, bersihkan(mb.group(2))))
            continue
        paragraf.append(s)
    tutup()
    return unit


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("berkas")
    ap.add_argument("--subbab", help="mis. 1.1; mencakup sub-subbabnya (1.1.x)")
    ap.add_argument("--format", choices=["md", "json"], default="md")
    ap.add_argument("--semua", action="store_true", help="tampilkan juga kalimat tanpa kandidat")
    a = ap.parse_args()

    baris = []
    for subbab, jenis, no, teks in baca_unit(a.berkas):
        if a.subbab and not (subbab == a.subbab or subbab.startswith(a.subbab + ".")):
            continue
        kalimat = pecah(teks)
        for i, k in enumerate(kalimat, 1):
            lokasi = f"{subbab}-B{no}" if jenis == "B" else f"{subbab}-P{no}-K{i}"
            if jenis == "B" and len(kalimat) > 1:
                lokasi += f"-K{i}"
            baris.append({"lokasi": lokasi, "butir": jenis == "B", "kalimat": k, "kandidat": tandai(k)})

    if a.format == "json":
        print(json.dumps(baris, ensure_ascii=False, indent=2))
        return
    n = len(baris)
    nk = sum(1 for b in baris if b["kandidat"])
    print(f"Kalimat: {n} · Berkandidat: {nk} · Butir daftar: {sum(b['butir'] for b in baris)}\n")
    print("| Lokasi | Kalimat | Kandidat |\n| --- | --- | --- |")
    for b in baris:
        if b["kandidat"] or a.semua:
            print(f"| {b['lokasi']} | {b['kalimat'].replace('|', '/')} | {'; '.join(b['kandidat']) or '-'} |")


if __name__ == "__main__":
    main()
