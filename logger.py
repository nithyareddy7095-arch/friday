import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()

LIVEKIT_URL = os.getenv("wss://jarvis-4na925ni.livekit.cloud")
LIVEKIT_API_KEY = os.getenv("APIkKvdtzQw7FNE")
LIVEKIT_API_SECRET = os.getenv("VJvp9GDx9OjoCrQubjbTxiKcePRJU9lYgy62GOTtzPe")
GOOGLE_API_KEY = os.getenv("AIzaSyCOtvyXfd6kR5HNsR0bwvaXPTXY88LH9lY")

print("LiveKit URL:", LIVEKIT_URL)  # ✅ test
