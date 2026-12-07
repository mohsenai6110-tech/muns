from pathlib import Path

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from ..config import DATA_ROOT

router = APIRouter(tags=["files"])


class ProjectFile(BaseModel):
    path: str
    content: str


@router.post("/files")
def write_file(payload: ProjectFile):
    target = (DATA_ROOT / payload.path).resolve()
    if DATA_ROOT.resolve() not in target.parents:
        raise HTTPException(status_code=400, detail="Invalid project path")

    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(payload.content, encoding="utf-8")
    return {"path": payload.path}


@router.get("/files")
def list_files():
    return [
        str(path.relative_to(DATA_ROOT)).replace("\\", "/")
        for path in DATA_ROOT.rglob("*")
        if path.is_file()
    ]


@router.get("/files/{project_path:path}")
def read_file(project_path: str):
    target = (DATA_ROOT / project_path).resolve()
    if DATA_ROOT.resolve() not in target.parents:
        raise HTTPException(status_code=400, detail="Invalid project path")
    if not target.is_file():
        raise HTTPException(status_code=404, detail="File not found")
    return {"path": project_path, "content": target.read_text(encoding="utf-8")}
