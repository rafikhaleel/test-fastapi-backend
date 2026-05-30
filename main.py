from fastapi import FastAPI
from datetime import datetime
import os

app = FastAPI(
    title="FastAPI Demo",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "This is home page",
        "docs": "/docs"
    }


@app.get("/health")
def health():
    return {
        "status": "ok",
        "timestamp": datetime.utcnow().isoformat()
    }


@app.get("/version")
def version():
    return {
        "app": "FastAPI Demo",
        "version": "1.0.0"
    }


if __name__ == "__main__":
    port = int(os.getenv("PORT", 8000))

    import uvicorn

    uvicorn.run(
        app,
        host="0.0.0.0",
        port=port
    )