from fastapi import FastAPI, File, UploadFile, HTTPException
import os, uuid, shutil
from asr_engine import transcribe
from schemas import TranscribeResponse

app = FastAPI(title="Bangla ASR API")

UPLOAD_DIR = "temp_audio"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.post("/transcribe", response_model=TranscribeResponse)
async def transcribe_endpoint(file: UploadFile = File(...)):
    if not file.filename.lower().endswith((".wav", ".mp3")):
        raise HTTPException(status_code=400, detail="Only .wav or .mp3 files are supported.")
    tmp_path = os.path.join(UPLOAD_DIR, f"{uuid.uuid4().hex}.wav")
    with open(tmp_path, "wb") as out:
        shutil.copyfileobj(file.file, out)

    try:
        text = transcribe(tmp_path)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"ASR failed: {e}")
    finally:
        # ফাইল মুছে দিন
        if os.path.exists(tmp_path):
            os.remove(tmp_path)

    return {"text": text}