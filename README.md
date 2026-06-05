# FastAPI Backend

A minimal FastAPI backend providing a small demo API with home, health, and version routes.

## Requirements
- Python 3.10+
- `pip`
- Install dependencies from `requirements.txt`

## Setup
1. Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1    # PowerShell
# or .\.venv\Scripts\activate   # cmd
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

## Run

### Run directly with Python

```powershell
$env:PORT = 8000
python main.py
```

### Run with Uvicorn (recommended for development)

```powershell
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

## API Endpoints
- `GET /` — returns a welcome message and a link to the API docs.
- `GET /health` — returns service status and a UTC timestamp.
- `GET /version` — returns the app name and version.

## Environment
- `PORT` — port to bind the server (default: `8000`).

## Project Files
- `main.py` — FastAPI application and entrypoint.
- `requirements.txt` — project dependencies.

## License
MIT
