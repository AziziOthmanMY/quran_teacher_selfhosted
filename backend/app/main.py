from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import shutil, os, json
from pathlib import Path
from . import scoring

app = FastAPI(title="Quran Teacher - Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / 'data'
os.makedirs(DATA_DIR, exist_ok=True)

# Simple in-memory lessons read from data/lessons.json
@app.get('/lessons')
def get_lessons():
    p = BASE_DIR.parent / 'data' / 'lessons.json'
    if p.exists():
        return json.loads(p.read_text(encoding='utf-8'))
    return []

@app.post('/upload_audio')
async def upload_audio(file: UploadFile = File(...)):
    save_dir = BASE_DIR.parent / 'data' / 'uploads'
    os.makedirs(save_dir, exist_ok=True)
    out_path = save_dir / file.filename
    with open(out_path, 'wb') as buffer:
        shutil.copyfileobj(file.file, buffer)
    return {'filename': file.filename, 'path': str(out_path)}

@app.post('/score')
async def score_audio(reference_ayah: str, audio_filename: str):
    # scoring is delegated to scoring.simple_score()
    uploads = BASE_DIR.parent / 'data' / 'uploads' / audio_filename
    if not uploads.exists():
        return {'error': 'audio file not found'}
    result = scoring.simple_score(reference_ayah, uploads)
    return result
