param(
    [string]$Skill = "all",
    [string]$Destination = (Join-Path $HOME ".agents\skills")
)
$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent $PSScriptRoot
$SkillsRoot = Join-Path $RepoRoot "skills"
if (-not (Test-Path $SkillsRoot)) { throw "Skills directory not found: $SkillsRoot" }
New-Item -ItemType Directory -Force -Path $Destination | Out-Null
$Available = Get-ChildItem -Path $SkillsRoot -Directory | Select-Object -ExpandProperty Name
if ($Skill -eq "all") { $Selected = $Available } else {
    if ($Skill -notin $Available) { throw "Unknown skill '$Skill'. Available: $($Available -join ', ')" }
    $Selected = @($Skill)
}
foreach ($Name in $Selected) {
    $Source = Join-Path $SkillsRoot $Name
    $Target = Join-Path $Destination $Name
    if (Test-Path $Target) {
        $Backup = "$Target.backup-$(Get-Date -Format yyyyMMddHHmmss)"
        Copy-Item -Recurse $Target $Backup
        Write-Host "Existing skill backed up to $Backup"
    }
    Copy-Item -Recurse -Force $Source $Destination
    Write-Host "Installed $Name -> $Destination"
}
Write-Host "Installation complete. Restart or refresh the target agent to reload skills."
