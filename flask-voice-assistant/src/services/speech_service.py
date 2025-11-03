import os
import speech_recognition as sr
from gtts import gTTS
from playsound import playsound

class SpeechService:
    def __init__(self):
        self.recognizer = sr.Recognizer()

    def text_to_audio(self, text, filename="response.mp3"):
        """Converts text to an audio file and plays it."""
        print(f"Gemini: {text}")
        try:
            tts = gTTS(text=text, lang='en')
            tts.save(filename)
            playsound(filename)
            os.remove(filename)  # Clean up the file after playing
        except Exception as e:
            print(f"TTS/Playback Error: {e}")

    def listen_for_audio(self):
        """Listens for audio input and converts it to text."""
        with sr.Microphone() as source:
            print("Listening...")
            self.recognizer.adjust_for_ambient_noise(source)
            try:
                audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=10)
            except sr.WaitTimeoutError:
                print("No speech detected.")
                return None

        try:
            user_prompt = self.recognizer.recognize_google(audio)
            print(f"You said: {user_prompt}")
            return user_prompt.lower()
        except sr.UnknownValueError:
            print("Could not understand audio.")
            self.text_to_audio("I'm sorry, I didn't quite catch that. Can you please repeat?")
            return None
        except sr.RequestError:
            print("Speech service is unavailable.")
            return None