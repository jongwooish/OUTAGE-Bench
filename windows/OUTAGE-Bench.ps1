<#
OUTAGE-Bench for Windows.

Sets up everything inside WSL 2 (Windows Subsystem for Linux) and opens the web screen
in your browser. Run it again any time: it only does what is still missing, then starts.

  1. WSL 2               (needs administrator rights and one restart, the first time only)
  2. Debian for WSL      (no user questions: the lab runs as root inside WSL)
  3. systemd in WSL      (Docker needs it)
  4. OUTAGE-Bench        (git clone / git pull into /root/OUTAGE-Bench)
  5. Docker + containerlab (lab/01-host-setup/setup-host.sh)
  6. the web screen      (http://localhost:8765/?token=...)

Options:
  -NoBrowser   do not open the browser
  -Shell       open a Linux shell in OUTAGE-Bench instead of the web screen
#>
param(
    [switch]$NoBrowser,
    [switch]$Shell
)

$ErrorActionPreference = 'Stop'
$Distro = 'Debian'
$Repo = 'https://github.com/jongwooish/OUTAGE-Bench.git'
$Home2 = '/root/OUTAGE-Bench'
$Port = 8765

function Say([string]$text) { Write-Host "[OUTAGE-Bench] $text" -ForegroundColor Cyan }
function Fail([string]$text) {
    Write-Host "[OUTAGE-Bench] $text" -ForegroundColor Red
    Read-Host 'Press Enter to close'
    exit 1
}
function Test-Admin {
    $id = [Security.Principal.WindowsIdentity]::GetCurrent()
    return ([Security.Principal.WindowsPrincipal]$id).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)
}

# Run a bash command as root inside the distribution; stop on failure.
function In-Linux([string]$cmd) {
    & wsl.exe -d $Distro -u root -- bash -lc $cmd
    if ($LASTEXITCODE -ne 0) { Fail "This step failed inside Linux: $cmd" }
}

# wsl.exe prints UTF-16 text; remove the zero bytes before matching.
function Get-Distros {
    $raw = & wsl.exe -l -q 2>$null
    if ($LASTEXITCODE -ne 0 -or -not $raw) { return @() }
    return @($raw | ForEach-Object { ($_ -replace "`0", '').Trim() } | Where-Object { $_ })
}

Say 'Checking your PC ...'

# 1. WSL itself
& wsl.exe --status *> $null
if ($LASTEXITCODE -ne 0) {
    if (-not (Test-Admin)) {
        Fail 'WSL is not installed yet. Close this window, right-click OUTAGE-Bench and choose "Run as administrator" (only needed once).'
    }
    Say 'Installing WSL 2. Windows asks for a restart when it is done.'
    & wsl.exe --install --no-distribution
    Say 'Restart Windows, then start OUTAGE-Bench again.'
    Read-Host 'Press Enter to close'
    exit 0
}
& wsl.exe --set-default-version 2 *> $null

# 2. Debian
if ((Get-Distros) -notcontains $Distro) {
    Say 'Installing Debian for WSL (a few minutes) ...'
    & wsl.exe --install -d $Distro --no-launch
    if ($LASTEXITCODE -ne 0) { Fail 'Could not install Debian. Is virtualization turned on in the BIOS (Task Manager > Performance > CPU)?' }
    # Older Debian packages have a launcher that would ask for a user name: register as root instead.
    $launcher = Get-Command debian.exe -ErrorAction SilentlyContinue
    if ($launcher) { & $launcher.Source install --root }
    if ((Get-Distros) -notcontains $Distro) { Fail 'Debian did not appear in "wsl -l". Restart Windows and try again.' }
}

# 3. systemd (Docker runs as a service)
& wsl.exe -d $Distro -u root -- bash -lc "grep -q '^systemd=true' /etc/wsl.conf 2>/dev/null"
if ($LASTEXITCODE -ne 0) {
    Say 'Turning on systemd inside WSL ...'
    In-Linux "printf '[boot]\nsystemd=true\n' >> /etc/wsl.conf"
    & wsl.exe --terminate $Distro *> $null
    Start-Sleep -Seconds 3
}

# 4. OUTAGE-Bench
Say 'Getting the newest OUTAGE-Bench ...'
In-Linux "command -v git >/dev/null || { apt-get update -qq && apt-get install -y -qq git ca-certificates; }"
In-Linux "if [ -d $Home2/.git ]; then git -C $Home2 pull -q --ff-only || true; else git clone -q $Repo $Home2; fi"

# 5. Docker + containerlab
& wsl.exe -d $Distro -u root -- bash -lc "command -v containerlab >/dev/null && docker info >/dev/null 2>&1"
if ($LASTEXITCODE -ne 0) {
    Say 'Installing Docker and containerlab (5-10 minutes the first time) ...'
    In-Linux "cd $Home2 && bash lab/01-host-setup/setup-host.sh"
}

if ($Shell) {
    Say "Opening a Linux shell in $Home2. Try: ./outage lab up garage-labs"
    & wsl.exe -d $Distro -u root --cd $Home2
    exit 0
}

# 6. The web screen, with a token we choose so the browser can open it directly.
$alphabet = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789'.ToCharArray()
$token = -join (1..10 | ForEach-Object { $alphabet | Get-Random })
$url = "http://localhost:$Port/?token=$token"
Say "Starting the web screen: $url"
Say 'Keep this window open while you play. Close it (or press Ctrl+C) to stop.'
if (-not $NoBrowser) {
    Start-Process -WindowStyle Hidden powershell.exe -ArgumentList '-NoProfile', '-Command', "Start-Sleep -Seconds 5; Start-Process '$url'"
}
& wsl.exe -d $Distro -u root -- env "OUTAGE_WEB_TOKEN=$token" bash -lc "cd $Home2 && ./outage web --host 0.0.0.0 --port $Port"
