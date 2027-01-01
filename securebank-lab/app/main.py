from app.auth import router as auth_router
from contextlib import asynccontextmanager
from app.auth import router as auth_router
from app.accounts import router as accounts_router
from fastapi import FastAPI

from app.database import Base, engine
from app import models


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create database tables during local development.
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="SecureBank Lab",
    description="A controlled banking API for authorised security testing.",
    version="0.2.0",
    lifespan=lifespan,
)

app.include_router(auth_router)
app.include_router(accounts_router)

@app.get("/")
def root():
    return {
        "application": "SecureBank Lab",
        "message": "Banking API is running.",
        "version": "0.2.0",
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "SecureBank Lab",
    }
