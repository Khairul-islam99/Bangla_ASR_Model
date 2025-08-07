# 🗣️ Bangla ASR API (Speech to Text)

This project provides a **FastAPI-based ASR (Automatic Speech Recognition)** API that transcribes **Bangla speech audio (.wav)** into text using a fine-tuned **Whisper** model.

The model is sourced from Hugging Face:  
🔗 https://huggingface.co/bangla-speech-processing/BanglaASR

---

## 🚀 Features

- 🎙️ Input: `.wav` audio files (mono/stereo)
- 📜 Output: Transcribed Bangla text
- 🤖 Model: Whisper (fine-tuned on Mozilla Common Voice Bangla)
- 🐳 Docker Support for easy deployment
- 🔁 Sample rate auto-resampling (to 16kHz if needed)

---

## 🧪 API Usage

### Endpoint: `POST /transcribe`

**Request:**
- `multipart/form-data`
- Key: `file`
- Value: Upload a `.wav` file

**Example using `curl`:**

```bash
curl -X 'POST' \
  'http://localhost:7860/transcribe' \
  -F 'file=@path_to_audio.wav'

```
🐍 Local Development
✅ Requirements
Python ≥ 3.10

git, ffmpeg, espeak-ng

Dependencies from requirements.txt

🐳 Docker Setup
🏗️ Build the Image (no cache)

docker build --no-cache -t bangla-asr-app .

docker run -p 7860:7860 bangla-asr-app


