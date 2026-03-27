from fastapi import FastAPI
from app.database import engine,Base
import app.models.expence
from fastapi.middleware.cors import CORSMiddleware
Base.metadata.create_all(bind=engine)
from app.routers import expence
app = FastAPI(
    title="Expence Management ",

)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(expence.router)

@app.get("/", tags=["ExPENCE"])
def root():
    return {"message": "Expence Management API is running 🚀", "docs": "/docs"}
