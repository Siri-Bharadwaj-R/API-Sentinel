from fastapi import FastAPI

app = FastAPI(
    title="SecureBank Lab",
    description="A controlled banking API for authorised security testing.",
    version="0.1.0",
)


@app.get("/")
def root():
    return {
        "application": "SecureBank Lab",
        "message": "Banking API is running.",
        "version": "0.1.0",
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "SecureBank Lab",
    }