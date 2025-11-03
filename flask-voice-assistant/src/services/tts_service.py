import os
from gtts import gTTS
from playsound import playsound

def text_to_audio(text, filename="response.mp3"):
    """Converts text to an audio file and plays it."""
    print(f"Gemini: {text}")
    try:
        tts = gTTS(text=text, lang='en')
        tts.save(filename)
        playsound(filename)
        os.remove(filename)  # Clean up the file after playing
    except Exception as e:
        print(f"TTS/Playback Error: {e}")