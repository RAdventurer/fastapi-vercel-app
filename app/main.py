from fastapi import FastAPI
from app.api.routers.items import router as items_router

app = FastAPI(title="Branch API", version="1.0.0")

@app.get("/")
def root():
    return {"message": "Welcome to the BRANCH root route!"}

@app.get("/healthz")
def healthz():
    return {"status": "ok"}

app.include_router(items_router, prefix="/items", tags=["items"])
