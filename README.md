# FastAPI Backend

A minimal FastAPI backend with two simple routes: a home page and a health check.

## Requirements
- Python 3.10+
- `pip`
- See `requirements.txt` for pinned dependencies (install with `pip install -r requirements.txt`).

## Setup (Windows)
1. Create and activate a virtual environment:

```powershell
python -m venv .venv
.\\.venv\\Scripts\\Activate.ps1    # PowerShell
# or .\\.venv\\Scripts\\activate   # cmd
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
# or: pip install fastapi uvicorn
```

## Run

You can run the app directly (the project uses `PORT` env var, default 8000):

```powershell
\$env:PORT = 8000
python main.py
```

Or run with Uvicorn for development:

```powershell
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

## Endpoints
- `GET /` — returns a welcome message: `{ "message": "This is home page" }`
- `GET /health` — returns service status: `{ "status": "ok" }`

## Environment
- `PORT` — port to bind the server (default: `8000`).

## Notes
- The application entrypoint is `main.py` which calls Uvicorn when run as `__main__`.
- Adjust `requirements.txt` to pin versions for deployment.
 - I created this project intending to deploy it to a server, but unfortunately I couldn't find any free hosting providers.

## Contributing
Feel free to open issues or submit pull requests.

## License
MIT
