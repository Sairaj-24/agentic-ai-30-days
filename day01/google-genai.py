from google import genai
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

response = client.models.generate_content_stream(
    model = 'gemini-2.5-flash',
    contents = 'Write a short story about a dog'
)

for chunk in response:
    print(chunk.text,end="")