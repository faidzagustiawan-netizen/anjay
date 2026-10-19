# Pengelola lingkungan lokal PodoRukun Track (skripsi v2).
#   .\lokal.ps1 start   - nyalakan Postgres (5433) dan Redis (6380)
#   .\lokal.ps1 stop    - matikan keduanya
#   .\lokal.ps1 status  - cek keduanya
#   .\lokal.ps1 reset   - buang podorukuntrack_dev, salin ulang dari snapshot 12 Oktober
#   .\lokal.ps1 init    - buat cluster dan pulihkan dump 12 Oktober (sekali, mesin baru)
param([ValidateSet('start','stop','status','reset','init')][string]$Aksi = 'status')

$ErrorActionPreference = 'Continue'
$Root   = $PSScriptRoot
$PgBin  = 'C:\Program Files\PostgreSQL\18\bin'
$PgData = Join-Path $Root '.local\pgdata'
$PgLog  = Join-Path $Root '.local\postgres.log'
$Port   = 5433
$Snap   = 'podorukuntrack_20261012'   # snapshot murni, jangan diubah
$Dev    = 'podorukuntrack_dev'        # dipakai aplikasi
$Dump   = Join-Path $Root '..\Analisis\database-backups_podorukuntrack_backup_20261012_032452.sql\database-backups_podorukuntrack_backup_20261012_032452.sql'
$EnvFile =  Join-Path $Root 'backend\.env'

function Pg([string]$exe) { Join-Path $PgBin $exe }
function PgUp { & (Pg 'pg_ctl') -D $PgData status *> $null; return $LASTEXITCODE -eq 0 }
function StartPg {
  if (PgUp) { "Postgres sudah jalan (port $Port)"; return }
  & (Pg 'pg_ctl') -D $PgData -o "-p $Port -c listen_addresses=127.0.0.1" -l $PgLog -w start
}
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
    & (Pg 'createdb') -h 127.0.0.1 -p $Port -U postgres -T $Snap $Dev
    node (Join-Path $Root 'akun-uji.mjs')
    "Selesai: $Snap (snapshot) dan $Dev (kerja)."
  }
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
    node (Join-Path $Root 'akun-uji.mjs')
  }
}
