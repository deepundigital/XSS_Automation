from fastapi import FastAPI

app = FastAPI(
    title="XSS Automation",
    version="0.1.0"
)

@app.get("/")
async def root():
    return {
        "message": "Authenticated XSS Scanner API"
    }

@app.get("/health")
async def health():
    return {
        "status": "healthy"
    }