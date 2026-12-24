import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("API key not found!")
else:
    client = genai.Client(api_key=api_key)

    response = client.interactions.create(
        model="gemini-helium",
        input="Hello Gemini! Introduce yourself in one sentence.",
        store=False
    )

    print("Gemini Response:")
    print(response.output_text)