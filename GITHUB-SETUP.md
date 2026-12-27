# GitHub setup

1. Create a **private** repository named `nexus-ai-skills`.
2. Extract this project locally.
3. In PowerShell, open the extracted folder and run:

```powershell
git init
git add .
git commit -m "Initial NEXUS AI Skills library"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/nexus-ai-skills.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username.

Do not commit credentials, API keys, client data, or private research documents. Use `.gitignore` to exclude local secrets and temporary files.
