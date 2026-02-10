import whisper
from deep_translator import GoogleTranslator

# Load speech model
model = whisper.load_model("base")

# Audio → Text
result = model.transcribe("audio.mp3")
original_text = result["text"]

print("Original:", original_text)

# Translate to Hindi example
translated = GoogleTranslator(source='auto', target='hi').translate(original_text)

print("Translated:", translated)

from gtts import gTTS

tts = gTTS(translated, lang='hi')
tts.save("dubbed_audio.mp3")

print("Dubbed audio saved!")

