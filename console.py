import os
import pyttsx3
from dotenv import load_dotenv

def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

def main():
    # Load variables from .env
    load_dotenv()

    livekit_url = os.getenv("LIVEKIT_URL")
    livekit_api_key = os.getenv("LIVEKIT_API_KEY")
    google_api_key = os.getenv("GOOGLE_API_KEY")

    print("=== Friday AI Environment Check ===")
    print("LIVEKIT_URL:     ", livekit_url)
    print("LIVEKIT_API_KEY: ", livekit_api_key)
    print("GOOGLE_API_KEY:  ", google_api_key)
    print("===================================")

    # Friday talks back
    speak("Hello, I am Friday. Your AI assistant is now online.")

if __name__ == "__main__":
    main()

