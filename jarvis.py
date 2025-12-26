# file: voice_assistant.py
import speech_recognition as sr
import pyttsx3
import webbrowser
import threading
import sys
import musiclibrary
from gtts import gTTS
from new_headline import get_top_headlines
engine = pyttsx3.init('sapi5')
engine.setProperty("rate", 175)  # Faster speaking
engine.setProperty("volume", 0.9)
newsapi="USE_YOUR_OWN_API_KEY"

def speak(words: str) -> None:
    print("Speaking:", words)
    engine.say(words)
    engine.runAndWait()
    headlines = get_top_headlines()

def processing(command: str) -> None:
    try:
        cmd = command.lower().strip()
        if cmd == "open google":
            webbrowser.open("https://www.google.com")
        elif cmd == "open youtube":
            webbrowser.open("https://www.youtube.com")
        elif cmd == "open facebook":
            webbrowser.open("https://www.facebook.com")
        elif cmd == "open whatsapp":
            webbrowser.open("https://www.whatsapp.com")
        elif cmd.startswith("play "):
            song = cmd.split(" ", 1)[1]
            link = musiclibrary.music.get(song.lower())
            if link:
                webbrowser.open(link)
            else:
                speak(f"Sorry, I could not find {song} in your library.")
        elif "news" in command:
            for idx, headline in enumerate(get_top_headlines(), start=1):
                speak(headline)
        elif "exit" in command:
            print("exisitng")
            sys.exit()
            
        else:
            speak("Command not recognized.")
    except Exception as e:
        print("Error:", e)
        speak("Something went wrong while processing your command.")

def listen_command(recognizer: sr.Recognizer, source: sr.Microphone) -> str | None:
    try:
        print("Listening...")
        audio = recognizer.listen(source, timeout=5, phrase_time_limit=6)
        text = recognizer.recognize_google(audio, language="en-US")
        print("You said:", text)
        return text
    except sr.WaitTimeoutError:
        return None
    except sr.UnknownValueError:
        print("Sorry, I could not understand the audio.")
        return None
    except sr.RequestError:
        print("Could not request results; check internet.")
        return None

def assistant_loop():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        speak("Voice assistant activated.")
        
        while True:
            try:
                command = listen_command(recognizer, source)
                if "exit" in command:
                    print("Exiting...")
                    speak("Goodbye!")
                    sys.exit()   # terminates whole program
                else:
                    threading.Thread(target=processing, args=(command,), daemon=True).start()
            except Exception as e:
                print (e)


if __name__ == "__main__":
    assistant_loop()
