# Windows installation notes

## Codex local skills
The common user-level skills directory is:

```powershell
$env:USERPROFILE\.agents\skills
```

Create it if needed:

```powershell
New-Item -ItemType Directory -Force "$env:USERPROFILE\.agents\skills"
```

Copy one skill folder:

```powershell
Copy-Item -Recurse ".\skills\iot-engineer" "$env:USERPROFILE\.agents\skills\"
```

Or create a directory symbolic link (Google Drive for Desktop must be available and the target folder must be locally accessible):

```powershell
New-Item -ItemType Directory -Force "$env:USERPROFILE\.agents\skills"
New-Item -ItemType SymbolicLink `
  -Path "$env:USERPROFILE\.agents\skills\iot-engineer" `
  -Target "G:\My Drive\NEXUS-AI-SKILLS\skills\iot-engineer"
```

Replace `G:` and the Drive path with the actual local Google Drive mount path. Windows may require Developer Mode or elevated permission for symbolic links. If linking fails, copy the folder instead.

## Google Drive
Store the master repository in Google Drive for backup and multi-device access. For reliable Git operations, it is usually safer to clone the GitHub repository to a normal local working directory and let Google Drive sync a separate backup copy. Avoid simultaneous Git writes from multiple computers into the same synced working tree.

## ChatGPT
A Drive folder is storage, not automatic Skill installation. If Skills is available in the ChatGPT account/client, follow the in-product installation flow. Otherwise attach the relevant `SKILL.md` to a chat or include it in a Project's instructions/files. This makes it available as context, not globally installed.
