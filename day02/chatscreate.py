from google import genai
from google.genai import types, chats
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

thinking_config = types.ThinkingConfig(
    thinking_budget=64
)

config = types.GenerateContentConfig(
    thinking_config=thinking_config
)

chat = client.chats.create(model='gemini-2.5-flash-lite')

print("Chat with gemini-2.5-flash-lite, type 'exit' to quit.")

while True:

    user_inp = input("You: ")

    if user_inp.lower().strip() == 'exit':
        print("Ending conversation session.")
        break

    if not user_inp.strip():
        continue

    print("Gemini: ", end="", flush=True)

    response_stream = chat.send_message_stream(user_inp)

    for chunk in response_stream:
        print(chunk.text,end="",flush=True)

    print("\n")


print("\n--- Internal History Structure ---")
for message in chat.get_history():
    print(f"Role: {message.role}")
    print(f"Content: {message.parts[0].text}")
    print("-" * 30)
