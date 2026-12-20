from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
import edge_tts
import uuid

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class TTSRequest(BaseModel):
    text: str
    voice: str = "id-ID-ArdiNeural"
    rate: str = "+0%"
    pitch: str = "+0Hz"

@app.get("/")
def home():
    return {"status": "Backend Edge TTS Online Aktif!"}

@app.post("/tts")
async def generate_tts(req: TTSRequest):
    if not req.text.strip():
        raise HTTPException(status_code=400, detail="Teks tidak boleh kosong")
    
    filename = f"/tmp/{uuid.uuid4().hex}.mp3"
    try:
        communicate = edge_tts.Communicate(
            text=req.text,
            voice=req.voice,
            rate=req.rate,
            pitch=req.pitch
        )
        await communicate.save(filename)
        return FileResponse(filename, media_type="audio/mpeg", filename="indovoice.mp3")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
