"""Pembandingan basis data sebelum dan sesudah migrasi (KNF-05, Tabel 4.11, subbab 3.6.3).

Langkah:
  1. Salin snapshot 12 Oktober (podorukuntrack_20261012) ke basis data sementara.
  2. Terapkan migrasi yang diminta (bawaan: 0004 dan 0005 = inkremen 1).
  3. Bandingkan snapshot dan salinan termigrasi:
     a. jumlah baris dan sidik isi (md5 seluruh baris) setiap tabel yang ada di snapshot;
     b. relasi: jumlah baris yatim untuk setiap foreign key;
     c. total pembayaran per kepemilikan (total_dibayar dan jumlah payment_history).
  4. Hapus basis data sementara.

Snapshot dan podorukuntrack_dev tidak diubah.

Pemakaian (dari folder "Skripsi Pengembangan Lanjut v2", PostgreSQL lokal port 5433 menyala):
    python Alat/bandingkan_migrasi.py                 # migrasi 0004, 0005
    python Alat/bandingkan_migrasi.py 0004 0005 0006  # sampai inkremen 2
"""
import hashlib
import os
import subprocess
import sys

PG = r'C:\Program Files\PostgreSQL\18\bin'
SNAP = 'podorukuntrack_20261012'
TEMP = 'uji_bandingkan_migrasi'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DRIZZLE = os.path.join(ROOT, 'Sistem', 'backend', 'drizzle')
CONN = ['-h', '127.0.0.1', '-p', '5433', '-U', 'postgres']


def run(exe, *args):
    r = subprocess.run([os.path.join(PG, exe), *CONN, *args], capture_output=True, text=True, encoding='utf-8')
    if r.returncode != 0:
        raise SystemExit(f'{exe} {" ".join(args)} gagal:\n{r.stderr}')
    return r.stdout


def q(db, sql):
    return [line.split('\t') for line in run('psql', '-d', db, '-AtF', '\t', '-c', sql).splitlines() if line]


def tabel(db):
    return [r[0] for r in q(db, """
        SELECT table_name FROM information_schema.tables
         WHERE table_schema = 'public' AND table_type = 'BASE TABLE' ORDER BY 1""")]


def sidik(db, t):
    rows = q(db, f'SELECT md5(to_jsonb(x)::text) FROM public."{t}" x')
    h = hashlib.md5()
    for (r,) in sorted(rows):
        h.update(r.encode())
    return len(rows), h.hexdigest()


def yatim(db):
    fks = q(db, """
        SELECT c.conname, c.conrelid::regclass::text, c.confrelid::regclass::text,
               (SELECT string_agg(quote_ident(a.attname), ',' ORDER BY k.n)
                  FROM unnest(c.conkey) WITH ORDINALITY k(attnum, n)
                  JOIN pg_attribute a ON a.attrelid = c.conrelid AND a.attnum = k.attnum),
               (SELECT string_agg(quote_ident(a.attname), ',' ORDER BY k.n)
                  FROM unnest(c.confkey) WITH ORDINALITY k(attnum, n)
                  JOIN pg_attribute a ON a.attrelid = c.confrelid AND a.attnum = k.attnum)
          FROM pg_constraint c JOIN pg_namespace s ON s.oid = c.connamespace
         WHERE c.contype = 'f' AND s.nspname = 'public' ORDER BY 1""")
    hasil = {}
    for nama, anak, induk, ka, ki in fks:
        cond = ' AND '.join(f'i.{p} = a.{c}' for c, p in zip(ka.split(','), ki.split(',')))
        notnull = ' AND '.join(f'a.{c} IS NOT NULL' for c in ka.split(','))
        (n,), = q(db, f'SELECT COUNT(*) FROM {anak} a WHERE {notnull} AND NOT EXISTS (SELECT 1 FROM {induk} i WHERE {cond})')
        hasil[nama] = int(n)
    return hasil


def bayar(db):
    rows = q(db, """
        SELECT a.id, a.total_dibayar, COALESCE((SELECT SUM(h.jumlah_bayar) FROM payment_history h WHERE h.assignment_id = a.id), 0)
          FROM property_assignments a ORDER BY a.id""")
    return {r[0]: (r[1], r[2]) for r in rows}


def main(migrasi):
    run('dropdb', '--if-exists', '--force', TEMP)
    run('createdb', '-T', SNAP, TEMP)
    try:
        for kode in migrasi:
            [berkas] = [f for f in sorted(os.listdir(DRIZZLE)) if f.startswith(kode)]
            run('psql', '-d', TEMP, '-v', 'ON_ERROR_STOP=1', '-q', '-f', os.path.join(DRIZZLE, berkas))
            print(f'Migrasi {berkas} diterapkan pada salinan.')

        print('\n== Jumlah baris dan isi per tabel (tabel snapshot) ==')
        beda = 0
        baru = sorted(set(tabel(TEMP)) - set(tabel(SNAP)))
        total_baris = 0
        for t in tabel(SNAP):
            a, b = sidik(SNAP, t), sidik(TEMP, t)
            total_baris += a[0]
            status = 'sama' if a == b else 'BERBEDA'
            beda += a != b
            print(f'{t:32s} {a[0]:>7} -> {b[0]:>7}  isi {status}')
        print(f'Tabel snapshot: {len(tabel(SNAP))}, total baris {total_baris}, tabel berbeda: {beda}')
        print(f'Tabel baru dari migrasi: {", ".join(baru) or "-"}')

        print('\n== Relasi (baris yatim per foreign key) ==')
        ys, yt = yatim(SNAP), yatim(TEMP)
        for k in sorted(ys):
            print(f'{k:55s} {ys[k]:>4} -> {yt.get(k, "hilang")}')
        print(f'FK snapshot: {len(ys)}, FK tetap ada: {sum(k in yt for k in ys)}, '
              f'baris yatim sebelum {sum(ys.values())}, sesudah {sum(yt.get(k, 0) for k in ys)}')

        print('\n== Total pembayaran per kepemilikan ==')
        ps, pt = bayar(SNAP), bayar(TEMP)
        sama = sum(ps[k] == pt.get(k) for k in ps)
        print(f'Kepemilikan: {len(ps)} -> {len(pt)}, total_dibayar dan jumlah pembayaran sama: {sama} dari {len(ps)}')
    finally:
        run('dropdb', '--if-exists', '--force', TEMP)


if __name__ == '__main__':
    main(sys.argv[1:] or ['0004', '0005'])
