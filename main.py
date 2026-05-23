from fastapi import FastAPI
import os

app = FastAPI()

@app.get("/")
def home():
    return {"message": "This is home page"}

@app.get("/health")
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    port = int(os.getenv("PORT",8000))
    import uvicorn
    uvicorn.run(app,host="0.0.0.0",port=port)

