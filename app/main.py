from fastapi import FastAPI

app = FastAPI(title ="Paper Reader")

@app.get("/health")
def health():
    return {"status": "ok"}

