import openai
import os
from dotenv import load_dotenv

# Load API key from .env file
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

def text_to_speech(text):
    client = openai.OpenAI(api_key=api_key)  # API key loaded securely
    response = client.audio.speech.create(
        model="tts-1",
        voice="alloy",
        input=text
    )
    return response
