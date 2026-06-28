# VoiceIt 

A multilanguage text-to-speech desktop app built with Flask, gTTS, and SQLite.

# Features
-  Supports 15 languages including Urdu, Arabic, Hindi, French, German and more
- Conversation history saved to SQLite database
-  Translation cache for faster repeated translations
- Delete individual history entries
- Dark themed UI

# Tech Stack
- **Backend:** Python, Flask, SQLite
- **Text to Speech:** gTTS (Google Text to Speech)
- **Translation:** Deep Translator (Google Translate)
- **Audio:** Pygame
- **Frontend:** HTML, CSS, JavaScript

# Installation

1. Clone the repository
   git clone https://github.com/ayeshaasghar109/voiceit.git
   cd voiceit

2. Install dependencies
   pip install -r requirements.txt

3. Run the app
   python app.py

4. Open browser and go to
   http://127.0.0.1:5000

# Note
This is v1.0 — runs locally only. Audio plays on the machine running the app.
v2.0 will be able to support browser audio and cloud deployment.

# Author
Ayesha Asghar — GCUF Software Engineering