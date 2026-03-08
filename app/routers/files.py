from pathlib import Path
from typing import List

from fastapi import APIRouter, File, UploadFile

router = APIRouter(tags=["files"])

UPLOADS_DIR = Path("uploads")
LIST_DIR = Path("list")

UPLOADS_DIR.mkdir(parents=True, exist_ok=True)
LIST_DIR.mkdir(parents=True, exist_ok=True)


@router.post("/upload")
async def create_upload_file(file: UploadFile = File(...)) -> dict[str, str]:
    return {"filename": file.filename}


@router.post("/savefile")
async def save_upload_file(file: UploadFile = File(...)) -> dict[str, str]:
    destination = UPLOADS_DIR / file.filename
    destination.write_bytes(await file.read())
    return {"message": f"File '{file.filename}' saved successfully"}


@router.post("/uploadfiles")
async def upload_files(files: List[UploadFile] = File(...)) -> dict[str, list[str]]:
    saved_files: list[str] = []
    for file in files:
        destination = LIST_DIR / file.filename
        destination.write_bytes(await file.read())
        saved_files.append(file.filename)
    return {"filenames": saved_files}

