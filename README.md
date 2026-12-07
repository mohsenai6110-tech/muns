# muns

Muns is a multilingual, open-source desktop AI studio for Persian and English users.

## MVP goals

- Chat with local Ollama models
- Support Persian and English interfaces
- Create and edit local project files
- Track weekly and monthly usage limits
- Run locally with no API key or cloud dependency
- Provide a modular foundation for music, video, Office documents, and file editing

## Technology direction

- Desktop shell: Tauri
- Backend: Python + FastAPI
- Local model runtime: Ollama
- UI: React + TypeScript
- Media tools: FFmpeg and open-source editors
- License: MIT

## Local development

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r backend/requirements.txt
python -m uvicorn app.main:app --reload --app-dir backend
```

Open `http://127.0.0.1:8000/docs` for the API documentation.
