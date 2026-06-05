# 🎙️ EchoVani AI — AI-Powered Dubbing Assistant

<div align="center">

![EchoVani AI](https://img.shields.io/badge/EchoVani-AI%20Dubbing-blue?style=for-the-badge)
![Flutter](https://img.shields.io/badge/Flutter-Mobile%20App-02569B?style=for-the-badge&logo=flutter)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge&logo=fastapi)
![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python)
![Whisper](https://img.shields.io/badge/Whisper-AI-412991?style=for-the-badge)

**Every Voice. Every Story. Everywhere.**

*Dub any audio or video into 24+ languages — with original music preserved, emotion intact, and human-like voice output.*

[📱 Download App](#) · [🌐 Backend API](https://echovani-backend.onrender.com) · [📄 API Docs](https://echovani-backend.onrender.com/docs) · [🐛 Report Bug](#) · [💡 Request Feature](#)

</div>

---

## 📋 Table of Contents

- [About The Project](#-about-the-project)
- [Core Vision](#-core-vision)
- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [AI Pipeline](#-ai-pipeline)
- [App Screens](#-app-screens)
- [Language Support](#-language-support)
- [Getting Started](#-getting-started)
- [API Documentation](#-api-documentation)
- [Business Model](#-business-model)
- [Project Roadmap](#-project-roadmap)
- [Contributing](#-contributing)
- [License](#-license)
- [Developer](#-developer)

---

## 🎯 About The Project

**EchoVani AI** is an original AI-powered mobile application that dubs any audio or video content into the user's chosen language. Unlike basic text-to-speech dubbing tools, EchoVani preserves the original music, maintains emotional tone, and generates completely human-like voice output — so users never feel they are listening to something artificial.

> **The Problem:** Millions of people encounter content in languages they don't understand — movies, songs, podcasts, lectures, interviews. Existing solutions either strip the music, produce robotic voices, or are locked behind expensive platforms.

> **The Solution:** EchoVani AI provides a simple mobile app where anyone can upload any audio or video file and receive a professionally dubbed output in their language — with music preserved and voice that sounds human.

---

## 💡 Core Vision

```
User uploads any audio/video
         ↓
AI separates voice from music
         ↓
Whisper converts voice to text
         ↓
LLM translates naturally (with emotion)
         ↓
Neural TTS generates human-like dubbed voice
         ↓
FFmpeg merges dubbed voice with original music
         ↓
User receives dubbed output in their language
— Same music ✅ Same emotion ✅ Human voice ✅ —
```

---

## ✨ Features

### 🆓 Free Features (Always Free)
- ✅ Upload any audio file (MP3, WAV, M4A)
- ✅ Upload any video file (MP4, MOV, MKV)
- ✅ AI speech detection and transcription
- ✅ Translation into 24+ languages
- ✅ Human-like dubbed voice output
- ✅ Download dubbed output
- ✅ View dubbing history (last 10)
- ✅ Light and Dark theme toggle

### 👑 Premium Features (5 Free Uses, Then Paid)

| Feature | Description | Launch |
|---------|-------------|--------|
| 🎵 Music Preserve Dubbing | Song dubbed with original music intact | Month 1 |
| 🎙️ Voice Clone | Dubbed in user's own recorded voice | Month 2 |
| 🎭 Character Voice Swap | Choose celebrity or character voice | Month 3 |
| 📝 Smart Subtitles | Auto-generate and download subtitles | Month 4 |
| 🎭 Emotion Preserve | Same emotional tone in dubbed output | Month 5 |
| 👥 Multi Speaker | Different voices for different speakers | Month 6 |
| 🔊 HD Quality Output | Crystal clear audio output | Month 7 |
| 📦 Bulk Processing | Upload multiple files at once | Month 8 |

---

## 🛠️ Tech Stack

### Backend
| Tool | Purpose |
|------|---------|
| **Python 3.10+** | Core backend language |
| **FastAPI** | REST API framework |
| **Whisper AI (OpenAI)** | Speech-to-Text — 99 languages |
| **deep-translator** | Text translation — 100+ languages |
| **edge-tts (Microsoft)** | Human-like Neural Text-to-Speech |
| **Demucs (Meta)** | Voice and music separation |
| **RVC Model** | Voice cloning technology |
| **FFmpeg** | Audio/video processing and mixing |
| **LangChain** | Agentic AI pipeline management |
| **Supabase** | Authentication and PostgreSQL database |
| **Render.com** | Cloud hosting |

### Frontend
| Tool | Purpose |
|------|---------|
| **Flutter (Dart)** | Cross-platform mobile app |
| **just_audio** | Audio playback (mobile + desktop) |
| **file_picker** | Upload audio and video files |
| **http** | REST API communication |
| **Supabase Flutter** | Auth and database integration |
| **google_fonts** | Custom typography |

---

## 🤖 AI Pipeline

### Speech & Podcast Dubbing
```
1. User uploads MP3/MP4/WAV
2. Whisper AI → Speech-to-Text + Language Detection
3. deep-translator + LLM → Natural Translation
4. Microsoft edge-tts → Human Neural Voice
5. FastAPI → Returns dubbed audio to Flutter app
```

### Song & Music Dubbing (Phase 2)
```
1. User uploads song MP3/MP4
2. Demucs (Meta) → Separates vocals and music
3. Whisper AI → Lyrics to text
4. LLM → Natural lyrics translation (emotion preserved)
5. RVC Model → Dubbed lyrics in original singer's voice style
6. FFmpeg → Merges Hindi vocals + original music
7. Returns complete dubbed song
```

---

## 📱 App Screens

| Screen | Description |
|--------|-------------|
| **Splash Screen** | Animated logo with tagline |
| **Home / Dashboard** | Upload section, recent projects, quick actions |
| **Dubbing Studio** | 4-step dubbing workflow |
| **Processing Screen** | Real-time progress with step indicators |
| **Dubbed Output Player** | Waveform player with download option |
| **My Projects** | All, In Progress, Completed tabs |
| **Voice Library** | Browse and preview voices |
| **Language Selection** | 24+ languages with flags |
| **Settings** | Profile, subscription, theme toggle |
| **Analytics** | Usage stats and history |

### Theme
- 🌞 **Light Mode** (Default) — Clean white + professional blue
- 🌙 **Dark Mode** (Optional) — Deep navy + blue
- Toggle available in Settings

---

## 🌍 Language Support

### 🌐 International Languages (12)
| Language | Code | Voice |
|----------|------|-------|
| English | `en` | en-US-JennyNeural |
| Spanish | `es` | es-ES-ElviraNeural |
| French | `fr` | fr-FR-DeniseNeural |
| German | `de` | de-DE-KatjaNeural |
| Japanese | `ja` | ja-JP-NanamiNeural |
| Korean | `ko` | ko-KR-SunHiNeural |
| Chinese | `zh-CN` | zh-CN-XiaoxiaoNeural |
| Portuguese | `pt` | pt-BR-FranciscaNeural |
| Russian | `ru` | ru-RU-SvetlanaNeural |
| Arabic | `ar` | ar-SA-ZariyahNeural |
| Italian | `it` | it-IT-ElsaNeural |
| Turkish | `tr` | tr-TR-EmelNeural |

### 🇮🇳 Indian Languages (12)
| Language | Code | Voice |
|----------|------|-------|
| Hindi | `hi` | hi-IN-SwaraNeural |
| Bengali | `bn` | bn-IN-TanishaaNeural |
| Telugu | `te` | te-IN-ShrutiNeural |
| Tamil | `ta` | ta-IN-PallaviNeural |
| Marathi | `mr` | mr-IN-AarohiNeural |
| Gujarati | `gu` | gu-IN-DhwaniNeural |
| Kannada | `kn` | kn-IN-SapnaNeural |
| Malayalam | `ml` | ml-IN-SobhanaNeural |
| Punjabi | `pa` | pa-IN-OjaswiniNeural |
| Urdu | `ur` | ur-PK-UzmaNeural |
| Odia | `or` | Coming Soon |
| Assamese | `as` | Coming Soon |

---

## 🚀 Getting Started

### Prerequisites
- Python 3.10+
- Flutter SDK 3.x
- FFmpeg installed
- Git

### Backend Setup

```bash
# 1. Clone the repository
git clone https://github.com/Asiiifa/echovani-ai.git
cd echovani-ai/backend

# 2. Create virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Mac/Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Create .env file
cp .env.example .env
# Add your API keys in .env

# 5. Run the backend
uvicorn app:app --reload
```

### Flutter App Setup

```bash
# 1. Navigate to frontend
cd echovani-ai/frontend

# 2. Install dependencies
flutter pub get

# 3. Run the app
flutter run
```

### Environment Variables

Create a `.env` file in the backend folder:

```env
SUPABASE_URL=your_supabase_url
SUPABASE_KEY=your_supabase_key
SECRET_KEY=your_jwt_secret_key
```

> ⚠️ **Never commit your .env file to GitHub!**

---

## 📡 API Documentation

### Base URL
```
Local: http://localhost:8000
Production: https://echovani-backend.onrender.com
```

### Endpoints

#### Health Check
```http
GET /health
```
**Response:**
```json
{
  "status": "Echovani backend running!"
}
```

#### Dub Audio/Video
```http
POST /dub/
```
**Parameters:**
| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `file` | File | ✅ Yes | — | Audio or video file |
| `target_lang` | String | ❌ No | `hi` | Target language code |

**Response:** Returns dubbed audio file (MP3)

**Example:**
```bash
curl -X POST "http://localhost:8000/dub/?target_lang=hi" \
  -F "file=@your_audio.mp3"
```

**Error Response:**
```json
{
  "error": "Error message here"
}
```

---

## 💰 Business Model

### Pricing Plans

| Plan | Price | Features |
|------|-------|---------|
| **Free** | ₹0/month | Basic dubbing + 5 free uses of each premium feature |
| **Basic** | ₹99/month | 20 files/month + All languages + Standard quality |
| **Pro** | ₹299/month | Unlimited + All features + HD quality + Priority |
| **Business** | ₹999/month | API access + Bulk + Custom voices + Team |

### Monthly Feature Drops
Every month, one new premium feature is released with **5 free uses** before going paid. This keeps users engaged and converts free users to paid subscribers.

---

## 🗺️ Project Roadmap

- [x] Project planning and architecture
- [x] FastAPI backend setup
- [x] Whisper AI integration
- [x] deep-translator integration
- [x] edge-tts integration
- [x] Flutter app created
- [ ] **Phase 1** — Production Foundation (logging, rate limiting, validation)
- [ ] **Phase 2** — Core Features complete (FFmpeg, Demucs, RVC)
- [ ] **Phase 3** — Security (Supabase Auth, JWT, encryption)
- [ ] **Phase 4** — Flutter UI complete (all screens)
- [ ] **Phase 5** — Quality (testing, documentation)
- [ ] **Phase 6** — DevOps (Render deploy, monitoring)
- [ ] **Phase 7** — Play Store launch 🚀

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.

---

## 👩‍💻 Developer

**Asifa Hamid Khan**

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0077B5?style=for-the-badge&logo=linkedin)](https://linkedin.com/in/asifa-hamid-aiml)
[![GitHub](https://img.shields.io/badge/GitHub-Follow-181717?style=for-the-badge&logo=github)](https://github.com/Asiiifa)
[![Portfolio](https://img.shields.io/badge/Portfolio-Visit-FF5722?style=for-the-badge)](https://asiiifa.github.io/asifa-portfolio)

> *"I built EchoVani AI because I personally experienced the frustration of language barriers while consuming content. Every feature in this app solves a real problem I faced."*

---



**⭐ Star this repo if you find it useful!**

Made with ❤️ by Asifa Hamid Khan


