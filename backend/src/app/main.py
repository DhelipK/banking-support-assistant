from fastapi import FastAPI

app = FastAPI(
    title="Banking Support Assistant - Backend",
    version="0.1.0",
)


@app.get("/health", tags=["health"])
def health_check():
    return {
        "status": "ok",
        "service": "banking-support-backend",
        "message": "Backend skeleton is running",
    }
