"""Application entry point for LedgerLens AI."""

from fastapi import FastAPI

app = FastAPI(
    title = "LedgerLens AI",
    description = "AI Powered Invoice and Receipt Processing",
    version = "0.1.0"
)

@app.get("/")
def home ():
    return{
        "message": "Welcome to LedgerLens AI",
        "status": "running"
    }

@app.get("/health")
def health():
    return{"status":"healthy"}