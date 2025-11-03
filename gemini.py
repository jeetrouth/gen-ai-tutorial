from dotenv import load_dotenv
load_dotenv()

from google import genai

# The client gets the API key from the environment variable `GEMINI_API_KEY`.
client = genai.Client()

response = client.models.generate_content(
    model="gemini-2.5-flash", contents="Explain how AI works in a few words"
)
print(response.text)

set GEMINI_API_KEY="AIzaSyBleYZQHC_MwGTB4RkYVd0hYf8DgmLRvDc"

import os
import speech_recognition as sr
from gtts import gTTS
from playsound import playsound
from google import genai

# --- 1. Initialization ---
# The client automatically looks for the API key in the GEMINI_API_KEY environment variable.
try:
    client = genai.Client()
except Exception:
    print("Error: The GEMINI_API_KEY environment variable is not set correctly.")
    exit()

# Set up the chat session to maintain conversation history
# We use gemini-2.5-flash for speed
chat = client.chats.create(model="gemini-2.5-flash")

# Initialize the speech recognizer
r = sr.Recognizer()

def text_to_audio(text, filename="response.mp3"):
    """Converts Gemini's text response to an audio file and plays it."""
    print(f"Gemini: {text}")
    try:
        tts = gTTS(text=text, lang='en')
        tts.save(filename)
        playsound(filename)
        # Clean up the file after playing
        os.remove(filename)
    except Exception as e:
        print(f"TTS/Playback Error: {e}")

def listen_for_audio():
    """Listens for the user's voice and converts it to text (STT)."""
    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source)
        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=10)
        except sr.WaitTimeoutError:
            print("No speech detected.")
            return None

    try:
        # Use Google's STT engine for transcription
        user_prompt = r.recognize_google(audio)
        print(f"You said: {user_prompt}")
        return user_prompt.lower()
    except sr.UnknownValueError:
        print("Could not understand audio.")
        text_to_audio("I'm sorry, I didn't quite catch that. Can you please repeat?")
        return None
    except sr.RequestError:
        print("Speech service is unavailable.")
        return None

# --- 2. Main Chat Loop ---
print("\n--- Gemini Voice Assistant Started ---")
text_to_audio("Hello! I am your Gemini audio assistant. How can I help you today?")

while True:
    prompt = listen_for_audio()

    if prompt is None:
        continue
    
    # Exit condition
    if "exit" in prompt or "stop" in prompt:
        text_to_audio("Goodbye! Have a wonderful day.")
        break
    
    try:
        # Send user's text to the Gemini chat session
        response = chat.send_message(prompt)
        
        # Convert Gemini's response to audio and play it
        text_to_audio(response.text)
        
    except Exception as e:
        print(f"Gemini API Error: {e}")
        text_to_audio("I'm having trouble connecting to the Gemini service right now.")
