from fastapi import FastAPI

from .routes.chat import router as chat_router
from .routes.files import router as files_router

app = FastAPI(
    title="Muns API",
    description="Local-first multilingual AI desktop studio",
    version="0.1.0",
)

app.include_router(chat_router, prefix="/api")
app.include_router(files_router, prefix="/api")


@app.get("/api/health")
def health():
    return {"status": "ok", "name": "muns", "ollama_url": "http://127.0.0.1:11434"}
