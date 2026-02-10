from fastapi import FastAPI, UploadFile, File
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
import whisper
from deep_translator import GoogleTranslator
from gtts import gTTS
import shutil
import time

app = FastAPI()

# CORS (frontend connect ke liye)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Whisper model load
model = whisper.load_model("base")


@app.post("/dub/")
async def dub_audio(file: UploadFile = File(...)):

    # Save uploaded audio
    with open("input.mp3", "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Speech recognition
    result = model.transcribe("input.mp3")
    text = result["text"]

    # Translation
    translated = GoogleTranslator(source='auto', target='hi').translate(text)

    # Text to speech
    tts = gTTS(translated, lang='hi')
    filename = f"output_{int(time.time())}.mp3"
    tts.save(filename)

    # Return dubbed audio file
    return FileResponse(
        filename,
        media_type="audio/mpeg",
        filename="dubbed_audio.mp3"
    )




