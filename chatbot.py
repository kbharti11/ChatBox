import os
import google.generativeai as genai
from dotenv import load_dotenv

print("Current directory:", os.getcwd())
print("Env file exists:", os.path.exists(".env"))

# Load API key from .env file
load_dotenv()

print("Loaded key:", repr(os.getenv("GEMINI_API_KEY")))


api_key = os.getenv("GEMINI_API_KEY")  # Correct key for Gemini
if not api_key:
    raise ValueError("GEMINI_API_KEY is missing or not loaded correctly from .env file")

# Configure Gemini API
genai.configure(api_key=api_key)

# Start the chatbot
model = genai.GenerativeModel("gemini-2.0-flash-exp")

response = model.generate_content("Hello, how are you?")
print(response.text)