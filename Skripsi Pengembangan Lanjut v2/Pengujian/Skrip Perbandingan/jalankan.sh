#!/usr/bin/env bash
# Pemakaian: jalankan.sh <folder salinan kode lama> <folder salinan kode baru> <folder hasil>
# Folder salinan berisi kode dan node_modules; .env lingkungan uji ada di dalamnya.
# Basis data sementara dibuat ulang dari salinan 12 Oktober 2026 untuk setiap bagian.
set -u
PG="-h 127.0.0.1 -p 5433 -U postgres"; SINI="$(cd "$(dirname "$0")" && pwd)"
export HASIL="$3" PGCLIENTENCODING=UTF8; DB=banding_tmp
for v in lama baru; do
  [ $v = lama ] && D="$1" || D="$2"
  mkdir -p "$D/tests"; cp "$SINI/perbandingan.test.js" "$D/tests/"
  R=$(grep '^REDIS_URL=' "$D/.env" | cut -d= -f2- | tr -d '\r')
  for b in S1 S2 S3 S4 PA CA; do
    dropdb $PG --if-exists $DB 2>/dev/null; createdb $PG -T podorukuntrack_20261012 $DB
    if [ $v = baru ]; then
      for m in "$D"/drizzle/000[4-7]*.sql; do psql $PG -d $DB -q -v ON_ERROR_STOP=1 -f "$m" >/dev/null 2>&1 || echo "MIGRASI GAGAL $m"; done
      psql $PG -d $DB -q -c "INSERT INTO users (nama,email,password_hash,role,status,company_id,wa_notifications_enabled)
        SELECT x.n,x.e,'x',x.r::user_role,'active',CASE WHEN x.r='super_admin' THEN NULL ELSE (SELECT id FROM companies WHERE nama_pt='Perusahaan A' ORDER BY created_at LIMIT 1) END,false
        FROM (VALUES ('Pengawas','uji.lokal@skripsi.test','super_admin'),('Tim teknis','uji.teknis@skripsi.test','tim_teknis'),('CS','uji.cs@skripsi.test','cs')) x(n,e,r)"
    fi
    F=tests/perbandingan.test.js; [ $v = baru ] && [ $b = CA ] && F=tests/inkremen2-cakupan.test.js
    echo "##### VERSI $v BAGIAN $b ($(date '+%d-%m-%Y %H.%M'))"
    (cd "$D" && VERSI=$v BAGIAN=$b DATABASE_URL="postgres://postgres@127.0.0.1:5433/$DB" REDIS_URL="${R%/}/6" NO_COLOR=1 npx vitest run $F 2>&1 | grep -E "^\[(lama|baru) |^\[Cakupan|Tests  |FAIL|AssertionError|TIDAK SESUAI")
  done
done
dropdb $PG --if-exists $DB
