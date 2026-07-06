from google import genai
from google.genai import types
from dotenv import load_dotenv
import os
#from objprint import objprint

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
#url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-flash-latest:generateContent?key={api_key}"



client = genai.Client(api_key=api_key)

thinking_config = types.ThinkingConfig(
    thinking_budget=64
)

config = types.GenerateContentConfig(
    thinking_config=thinking_config
)
print("Chat with Gemini-2.5-flash initialised. Type 'exit' to quit.")

# response = client.models.generate_content(
#     model='gemini-2.5-flash',
#     contents='Hello'
# )

# print(response.text)

chat_history = []

while True:
    user_inp = input("You: ")

    if user_inp.lower().strip() == "exit":
        print("Closing Chat...")
        break

    if not user_inp.strip():
        continue

    user_message = {
        "role":"user",
        "parts":[{"text":user_inp}]
    }

    chat_history.append(user_message)

    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=chat_history,
        config=config
    )

    print(f"Gemini-2.5-flash : {response.text}")

    model_message ={
        "role":"model",
        "parts":[{"text":response.text}]
    }

    chat_history.append(model_message)

    usage = response.usage_metadata

    print('-----Token analysis-----')
    print(f"Input Tokens (The History):  {usage.prompt_token_count}")
    print(f"Output Tokens (The Answer):  {usage.candidates_token_count}")
    print(f"Thought tokens : {usage.thoughts_token_count}")
    print(f"Total Tokens Billed:         {usage.total_token_count}")   #Also includes thoughtTokens (internal tokens)
    print("------------------------------------\n")

#print(chat_history)


#objprint(response)
# resp_to_list = list(response)
# print(resp_to_list)