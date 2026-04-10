from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import orders
from app.db.database import Base, engine
from app.db.seed import seed

app = FastAPI(title="Logistics")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
Base.metadata.create_all(bind=engine)

seed()
app.include_router(orders.router, prefix="/orders", tags=["Orders"])


@app.get("/health")
def health():
    return {"status": "ok"}
