# Pengelola lingkungan lokal PodoRukun Track (skripsi v2).
#   .\lokal.ps1 start   - nyalakan Postgres (5433) dan Redis (6380)
#   .\lokal.ps1 stop    - matikan keduanya
#   .\lokal.ps1 status  - cek keduanya
#   .\lokal.ps1 reset   - buang podorukuntrack_dev, salin ulang dari snapshot 12 Oktober, anonimkan
#   .\lokal.ps1 init    - buat cluster, pulihkan dump 12 Oktober, anonimkan (sekali, mesin baru)
#   .\lokal.ps1 migrasi - terapkan migrasi 0004+ pada podorukuntrack_dev
#   .\lokal.ps1 anonim  - anonimkan snapshot dan podorukuntrack_dev, lalu tampilkan hasil cek
param([ValidateSet('start','stop','status','reset','init','anonim','migrasi')][string]$Aksi = 'status')

$ErrorActionPreference = 'Continue'
$Root   = $PSScriptRoot
$PgBin  = 'C:\Program Files\PostgreSQL\18\bin'
$PgData = Join-Path $Root '.local\pgdata'
$PgLog  = Join-Path $Root '.local\postgres.log'
$Port   = 5433
$Snap   = 'podorukuntrack_20261012'   # snapshot 12 Oktober teranonimkan, jangan diubah selain lewat anonimisasi.sql
$Dev    = 'podorukuntrack_dev'        # dipakai aplikasi
$Dump   = Join-Path $Root '..\Analisis\database-backups_podorukuntrack_backup_20261012_032452.sql\database-backups_podorukuntrack_backup_20261012_032452.sql'
$EnvFile =  Join-Path $Root 'backend\.env'
$Anonim = Join-Path $Root 'anonimisasi.sql'
$Cek    = Join-Path $Root 'cek-anonim.sql'

function Pg([string]$exe) { Join-Path $PgBin $exe }
function PgUp { & (Pg 'pg_ctl') -D $PgData status *> $null; return $LASTEXITCODE -eq 0 }
function StartPg {
  if (PgUp) { "Postgres sudah jalan (port $Port)"; return }
  & (Pg 'pg_ctl') -D $PgData -o "-p $Port -c listen_addresses=127.0.0.1" -l $PgLog -w start
}
function Anonimkan([string]$db) {
  & (Pg 'psql') -h 127.0.0.1 -p $Port -U postgres -d $db -v ON_ERROR_STOP=1 -q -f $Anonim
  if ($LASTEXITCODE -ne 0) { throw "Anonimisasi $db gagal." }
  "$db teranonimkan."
}
# Migrasi pengembangan lanjut (0004 dan sesudahnya) tidak ada di dump 12 Oktober,
# jadi dijalankan ulang setiap kali basis data kerja dibuat. Semua berkas idempoten.
function Migrasi([string]$db) {
  Get-ChildItem (Join-Path $Root 'backend\drizzle') -Filter '0*.sql' |
    Where-Object { [int]($_.Name.Substring(0,4)) -ge 4 } | Sort-Object Name | ForEach-Object {
      & (Pg 'psql') -h 127.0.0.1 -p $Port -U postgres -d $db -v ON_ERROR_STOP=1 -q -f $_.FullName
      if ($LASTEXITCODE -ne 0) { throw "Migrasi $($_.Name) pada $db gagal." }
      "Migrasi $($_.Name) diterapkan pada $db."
    }
}
function CekAnonim([string]$db) { & (Pg 'psql') -h 127.0.0.1 -p $Port -U postgres -d $db -At -f $Cek }
function StartRedis {
  docker info *> $null
  if ($LASTEXITCODE -ne 0) { Write-Warning 'Docker belum jalan. Buka Docker Desktop, lalu ulangi start.'; return }
  docker compose -f (Join-Path $Root 'docker-compose.yml') --env-file $EnvFile up -d
}

switch ($Aksi) {
  'init' {
    if (Test-Path $PgData) { throw "Cluster sudah ada di $PgData" }
    & (Pg 'initdb') -D $PgData -U postgres --auth=trust -E UTF8 --locale=C
    StartPg
    & (Pg 'createdb') -h 127.0.0.1 -p $Port -U postgres $Snap
    & (Pg 'psql') -h 127.0.0.1 -p $Port -U postgres -d $Snap -v ON_ERROR_STOP=1 -q -f $Dump
    Anonimkan $Snap
    & (Pg 'createdb') -h 127.0.0.1 -p $Port -U postgres -T $Snap $Dev
    Migrasi $Dev
    node (Join-Path $Root 'akun-uji.mjs')
    "Selesai: $Snap (snapshot) dan $Dev (kerja)."
  }
  'anonim' {
    if (-not (PgUp)) { StartPg }
    Anonimkan $Snap; Anonimkan $Dev
    CekAnonim $Dev
  }
  'migrasi' { if (-not (PgUp)) { StartPg }; Migrasi $Dev }
  'start'  { StartPg; StartRedis }
  'stop'   {
    if (PgUp) { & (Pg 'pg_ctl') -D $PgData -m fast stop }
    docker info *> $null
    if ($LASTEXITCODE -eq 0) { docker compose -f (Join-Path $Root 'docker-compose.yml') --env-file $EnvFile stop }
  }
  'status' {
    "Postgres : " + $(if (PgUp) { "jalan (127.0.0.1:$Port)" } else { 'mati' })
    docker info *> $null
    "Redis    : " + $(if ($LASTEXITCODE -eq 0) { (docker ps --filter name=prtrack_skripsi_redis --format '{{.Status}}') } else { 'Docker mati' })
  }
  'reset' {
    if (-not (PgUp)) { StartPg }
    & (Pg 'dropdb') -h 127.0.0.1 -p $Port -U postgres --if-exists --force $Dev
    & (Pg 'createdb') -h 127.0.0.1 -p $Port -U postgres -T $Snap $Dev
    "$Dev disalin ulang dari $Snap."
    Anonimkan $Dev   # pengaman bila snapshot dipulihkan ulang tanpa anonimisasi
    Migrasi $Dev
    node (Join-Path $Root 'akun-uji.mjs')
  }
}
