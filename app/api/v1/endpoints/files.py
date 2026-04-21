from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
import os, uuid, aiofiles
from app.core.config import settings
from app.core.deps import get_current_user
from app.models.user import User

router = APIRouter(prefix="/files", tags=["Files"])
ALLOWED_TYPES = {"image/jpeg","image/png","image/webp","application/pdf","text/csv"}
os.makedirs(settings.UPLOAD_DIR, exist_ok=True)

@router.post("/upload")
async def upload_file(file: UploadFile = File(...), _: User = Depends(get_current_user)):
    if file.content_type not in ALLOWED_TYPES:
        raise HTTPException(status_code=400, detail="File type not allowed")
    content = await file.read()
    if len(content) > settings.MAX_FILE_SIZE_MB * 1024 * 1024:
        raise HTTPException(status_code=413, detail="File too large")
    ext = file.filename.rsplit(".",1)[-1] if "." in file.filename else "bin"
    filename = uuid.uuid4().hex + "." + ext
    async with aiofiles.open(os.path.join(settings.UPLOAD_DIR, filename), "wb") as f:
        await f.write(content)
    return {"filename": filename, "url": "/api/v1/files/" + filename, "size": len(content)}
