from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

import httpx

from ..config import DEFAULT_MODEL, OLLAMA_URL

router = APIRouter(tags=["chat"])


class ChatRequest(BaseModel):
    message: str
    model: str = DEFAULT_MODEL


@router.post("/chat")
async def chat(request: ChatRequest):
    if not request.message.strip():
        raise HTTPException(status_code=400, detail="Message cannot be empty")

    async with httpx.AsyncClient(timeout=120) as client:
        try:
            response = await client.post(
                f"{OLLAMA_URL}/api/chat",
                json={
                    "model": request.model,
                    "messages": [{"role": "user", "content": request.message}],
                    "stream": False,
                },
            )
        except httpx.RequestError as exc:
            raise HTTPException(
                status_code=503,
                detail="Ollama is unavailable. Start Ollama and install a model.",
            ) from exc

    if response.status_code != 200:
        raise HTTPException(status_code=response.status_code, detail=response.text)

    data = response.json()
    return {"message": data["message"]["content"], "model": request.model}
