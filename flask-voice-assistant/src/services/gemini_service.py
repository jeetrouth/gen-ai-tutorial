import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

class GeminiService:
    def __init__(self):
        self.client = self._initialize_client()

    def _initialize_client(self):
        try:
            return genai.Client()
        except Exception:
            raise Exception("Error: The GEMINI_API_KEY environment variable is not set correctly.")

    def generate_content(self, prompt):
        response = self.client.models.generate_content(
            model="gemini-2.5-flash", contents=prompt
        )
        return response.text

    def create_chat_session(self):
        return self.client.chats.create(model="gemini-2.5-flash")