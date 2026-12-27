param(
    [string]$SkillRoot = (Join-Path $PSScriptRoot "..\skills"),
    [string]$CodexSkillsDir = (Join-Path $HOME ".agents\skills")
)

$SkillRoot = (Resolve-Path $SkillRoot).Path
New-Item -ItemType Directory -Force -Path $CodexSkillsDir | Out-Null

Get-ChildItem -Path $SkillRoot -Directory | ForEach-Object {
    $source = $_.FullName
    $target = Join-Path $CodexSkillsDir $_.Name
    if (Test-Path (Join-Path $source "SKILL.md")) {
        if (Test-Path $target) {
            Write-Host "Skipping existing skill: $($_.Name)"
        } else {
            Copy-Item -Recurse $source $target
            Write-Host "Installed: $($_.Name)"
        }
    }
}
Write-Host "Done. Restart or refresh Codex if the skills are not detected."
