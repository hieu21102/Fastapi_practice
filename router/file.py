from fastapi import APIRouter, File, UploadFile
import shutil
from fastapi.responses import FileResponse # 1. Import thêm cái này

router = APIRouter(
    prefix='/file',
    tags=['file']
)

# Endpoint 1: Đọc file text
@router.post('/file')
def get_file(file: bytes = File(...)):
    content = file.decode('utf-8')
    lines = content.split('\n')
    return {'lines': lines}

# Endpoint 2: Upload file
@router.post('/uploadfile')
def get_uploadfile(upload_file: UploadFile = File(...)):
    path = f"files/{upload_file.filename}"
    with open(path, 'w+b') as buffer:
        shutil.copyfileobj(upload_file.file, buffer)
    
    return {
        'filename': path,
        'type': upload_file.content_type
    }

# --- Endpoint 3: Download file (Mới thêm) ---

@router.get('/download/{name}', response_class=FileResponse)
def get_file(name: str):
    path = f'files/{name}'
    return path