from fastapi import FastAPI

app = FastAPI(title="Qenani App")

@app.get("/health")
def health():
    # lightweight health endpoint (no DB, no heavy work)
    return {"status": "ok"}

@app.get("/")
def root():
    return {"ok": True, "msg": "Heroku app running"}
