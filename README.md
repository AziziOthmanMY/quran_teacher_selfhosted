# Quran Teacher — Self-hosted Starter Scaffold

Self-hosted starter scaffold for a Quran learning system focused on **self-learners**.
Includes a minimal React frontend, FastAPI backend, an ML demo script (Whisper alignment demo stub),
sample data (a few ayahs), and Dockerfiles/docker-compose for local development.

**DISCLAIMER:** This is a starter scaffold for educational purposes. The scoring is a simple prototype
(win/loss edit-distance style) and not a substitute for qualified tajwid instruction.

## Quick start (development, local)

Requirements: Python 3.10+, Node 18+, Docker (optional)

### Run backend (FastAPI)
```
cd backend
python -m venv .venv
source .venv/bin/activate   # on Windows use .\.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Run frontend (React + Vite)
```
cd frontend
npm install
npm run dev
# open http://localhost:5173
```

### Run with Docker Compose (optional)
```
docker-compose up --build
# Frontend: http://localhost:5173
# Backend:  http://localhost:8000
```

## Project structure
```
quran_teacher_selfhosted/
  frontend/        # React + Vite app (minimal)
  backend/         # FastAPI app (endpoints: /lessons, /upload, /score)
  ml/              # scripts/notebooks demo for local ASR + simple scoring
  data/            # sample ayahs + small placeholder audio
  docker-compose.yml
  README.md
  LICENSE (MIT)
```

## Notes
- Add real recitation audio files to `data/audio/` and update lesson JSON in `data/lessons.json`.
- The ML scoring pipeline uses a simple transcription alignment demo; to use Whisper locally, see the `ml/whisper_demo.py` file.
- For production/self-hosting: secure the server, enable HTTPS, and consider persistent DB (Postgres) instead of SQLite.

