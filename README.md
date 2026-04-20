# 🎙️ Nexa AI – Voice Assistant

Nexa AI is a Python-based voice assistant that uses speech recognition, text-to-speech, and AI API integration to perform tasks, open websites, and generate intelligent real-time responses through voice commands.

---

## 🚀 Features

- 🎤 Wake word detection ("Nexa")
- 🗣️ Speech-to-Text using Google Speech Recognition
- 🔊 Text-to-Speech responses
- 🤖 AI-powered responses using external API
- 🌐 Open websites via voice commands (Google, YouTube, etc.)
- 🧠 Smart command processing
- 📝 Command & response logging
- ⚠️ Error handling (timeout, network issues, API errors)

---

## 🧠 How It Works

1. Listens continuously for the wake word **"Nexa"**
2. Activates and listens for user command
3. Processes command:
   - Opens websites (if predefined)
   - Sends query to AI API (if not matched)
4. Speaks the response back to the user

---

## 🛠️ Tech Stack

- **Python**
- `speech_recognition`
- `pyttsx3`
- `requests`
- `webbrowser`

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/your-username/nexa-ai-voice-assistant.git
cd nexa-ai-voice-assistant
