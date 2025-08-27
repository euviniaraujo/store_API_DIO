from fastapi import FastAPI
from app.routers import router as products_router
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Store API - TDD Project")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(products_router)

@app.get("/")
def root():
    return {"status": "ok"}
