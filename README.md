# Big_Project

## Algolia configuration

Set `ALGOLIA_APPLICATION_ID` and `ALGOLIA_API_KEY` in the environment before
running Django. The API key must have permission to write to the configured
Algolia index. In PowerShell, set them in the same terminal session used to
start Django:

```powershell
$env:ALGOLIA_APPLICATION_ID = "<your-application-id>"
$env:ALGOLIA_API_KEY = "<your-write-enabled-api-key>"
Set-Location .\backend
..\venv\Scripts\python.exe manage.py runserver
```

Do not commit API keys to the repository. If a key has been exposed, revoke it
and create a replacement in Algolia.
