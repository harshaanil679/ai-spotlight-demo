from fastapi import FastAPI
from backend.app.routers import items

app = FastAPI(title="Demo API")

app.include_router(items.router)


@app.get("/health")
def health():
    return {"status": "ok"}
