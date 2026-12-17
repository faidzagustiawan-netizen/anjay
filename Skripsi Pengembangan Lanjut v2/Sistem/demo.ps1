# Nyalakan seluruh sistem untuk demo inkremen 1 dengan satu perintah.
#   .\demo.ps1            - Docker, Postgres, Redis, backend (3000), frontend (5173), lalu buka peramban
#   .\demo.ps1 -Uji       - sama, tetapi jalankan 509 kasus uji dulu (berhenti bila ada yang gagal)
#   .\demo.ps1 -Reset     - sama, tetapi kembalikan data ke salinan 12 Oktober dulu (akun demo terhapus)
#   .\demo.ps1 stop       - matikan backend, frontend, Postgres, dan Redis
# Backend dan frontend jalan di jendela PowerShell masing-masing agar lognya terlihat.
param(
  [ValidateSet('start','stop')][string]$Aksi = 'start',
  [switch]$Reset,
  [switch]$Uji
)

# 'Continue', bukan 'Stop': di PowerShell 5.1 keluaran stderr perintah native (docker, taskkill, npx)
# dianggap galat dan menghentikan skrip. Kegagalan diperiksa lewat $LASTEXITCODE dan throw.
$ErrorActionPreference = 'Continue'
$Root    = $PSScriptRoot
$Backend  = Join-Path $Root 'backend'
$Frontend = Join-Path $Root 'frontend'
$PidFile  = Join-Path $Root '.local\demo-pid.txt'
$Url      = 'http://localhost:5173'

function PortTerbuka([int]$port) {
  [bool](Get-NetTCPConnection -LocalPort $port -State Listen -ErrorAction SilentlyContinue)
}
function TungguPort([int]$port, [string]$nama, [int]$detik = 90) {
  for ($i = 0; $i -lt $detik; $i++) {
    if (PortTerbuka $port) { "$nama siap (port $port)."; return }
    Start-Sleep -Seconds 1
  }
  throw "$nama belum menyala setelah $detik detik. Periksa jendela $nama."
}
function DockerJalan { cmd /c 'docker info >nul 2>&1'; return $LASTEXITCODE -eq 0 }
function PastikanDocker {
  if (DockerJalan) { 'Docker sudah jalan.'; return }
  $exe = 'C:\Program Files\Docker\Docker\Docker Desktop.exe'
  if (-not (Test-Path $exe)) { throw 'Docker Desktop tidak ditemukan. Nyalakan Docker secara manual.' }
  'Menyalakan Docker Desktop...'
  Start-Process $exe
  for ($i = 0; $i -lt 120; $i++) {
    Start-Sleep -Seconds 2
    if (DockerJalan) { 'Docker siap.'; Start-Sleep -Seconds 5; return }
  }
  throw 'Docker belum siap setelah 4 menit.'
}
function JendelaBaru([string]$judul, [string]$folder, [string]$perintah) {
  $cmd = "`$Host.UI.RawUI.WindowTitle = '$judul'; Set-Location '$folder'; $perintah"
  (Start-Process powershell -ArgumentList '-NoExit', '-Command', $cmd -PassThru).Id
}
function MatikanPort([int]$port) {
  Get-NetTCPConnection -LocalPort $port -State Listen -ErrorAction SilentlyContinue |
    Select-Object -ExpandProperty OwningProcess -Unique |
    ForEach-Object { cmd /c "taskkill /PID $_ /T /F >nul 2>&1" }
}

if ($Aksi -eq 'stop') {
  if (Test-Path $PidFile) {
    Get-Content $PidFile | ForEach-Object { cmd /c "taskkill /PID $_ /T /F >nul 2>&1" }
    Remove-Item $PidFile
  }
  MatikanPort 3000; MatikanPort 5173
  'Backend dan frontend dimatikan.'
  & (Join-Path $Root 'lokal.ps1') stop
  return
}

# 1. Docker, Postgres, Redis
PastikanDocker
& (Join-Path $Root 'lokal.ps1') start
if ($Reset) { & (Join-Path $Root 'lokal.ps1') reset }

# 2. Uji otomatis (opsional)
if ($Uji) {
  Push-Location $Backend
  try {
    npx vitest run --reporter=dot
    if ($LASTEXITCODE -ne 0) { throw 'Ada kasus uji yang gagal. Demo tidak dilanjutkan.' }
  } finally { Pop-Location }
}

# 3. Backend dan frontend
$pids = @()
if (PortTerbuka 3000) { 'Backend sudah jalan (port 3000).' }
else { $pids += JendelaBaru 'PRTrack Backend' $Backend 'npm run start' }
if (PortTerbuka 5173) { 'Frontend sudah jalan (port 5173).' }
else { $pids += JendelaBaru 'PRTrack Frontend' $Frontend 'npm run dev' }
if ($pids) { $pids | Add-Content $PidFile }

TungguPort 3000 'Backend'
TungguPort 5173 'Frontend'

# 4. Buka peramban
Start-Process $Url
''
"Siap demo: $Url"
"Akun uji: $(Join-Path $Root '.local\akun-uji.txt')"
'Selesai demo: .\demo.ps1 stop'
