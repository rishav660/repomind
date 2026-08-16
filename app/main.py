from fastapi import FastAPI

app = FastAPI(
    title="RepoMind",
    description="A FastAPI application for codebase insights.",
    version="0.1.0"
)

@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "message": "API is healthy"
    }
