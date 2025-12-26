# Jarvis – Python Voice Assistant

Jarvis is a Python-based voice assistant that listens to spoken commands, processes them, and performs actions like opening websites, playing music, and reading top news headlines using voice output.

This project is built as a command-line voice assistant focusing on speech recognition, text-to-speech, and basic task automation.

---

## Features

- Voice command recognition using microphone input
- Text-to-speech responses using `pyttsx3`
- Open popular websites via voice commands
- Play songs using a predefined music library
- Read top news headlines using a news API
- Multithreaded command processing
- Graceful exit via voice command

---

## Tech Stack

- Python 3.x
- SpeechRecognition
- PyAudio
- pyttsx3
- gTTS (optional / experimental)
- Webbrowser (built-in)

---

## Project Structure

```
jarvis/
│── voice_assistant.py
│── musiclibrary.py
│── new_headline.py
│── requirements.txt
│── README.md
│── .gitignore
```

> `musiclibrary.py` and `new_headline.py` are required for the project to work.

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/jarvis-voice-assistant.git
cd jarvis-voice-assistant
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv venv
source venv/bin/activate      # macOS/Linux
venv\Scripts\activate       # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

> **Windows users:**  
> `pyaudio` may fail to install via pip.  
> Download the compatible `.whl` file from:  
> https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio  
> and install it manually.

---

## Usage

Run the voice assistant:

```bash
python voice_assistant.py
```

Ensure:
- A working microphone is connected
- Internet is available for speech recognition and news fetching

---

## Supported Voice Commands

Examples:
- Open Google
- Open YouTube
- Open Facebook
- Play <song name>
- News
- Exit

---

## Notes & Limitations

- News functionality depends on an external API
- API key is currently hard-coded (not recommended for production)
- Requires a quiet environment for better accuracy
- No wake word detection
- Not designed for continuous background execution

---

## Future Improvements

- Move API keys to environment variables
- Add wake word detection
- Improve natural language understanding
- Add error recovery for microphone failures
- Add cross-platform TTS improvements

---

## Disclaimer

This project is intended for learning and experimentation purposes only.  
It is not production-ready.

---

## Author

Vaibhav  
Computer Science Student
