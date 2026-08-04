import os
from dotenv import load_dotenv

load_dotenv()

openai_api_key = os.getenv("OpenRouter_API_Key")
deepseek_api_key = os.getenv("Deepseek_API_Key")
gemini_api_key = os.getenv("Gemini_API_Key")

print(f"OpenRouter API Key detected: {'Yes' if os.getenv("OpenRouter_API_Key") else 'No'}")
print(f"Deepseek API Key detected: {'Yes' if os.getenv("Deepseek_API_Key") else 'No'}")
print(f"Gemini API Key detected: {'Yes' if os.getenv("Gemini_API_Key") else 'No'}")
