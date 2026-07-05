import requests
import json, os
from dotenv import load_dotenv

load_dotenv()

api_key = os.environ.get("GEMINI_API_KEY")

url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-flash-latest:generateContent?key={api_key}"


headers = {
    "Content-Type" : "application/json"
}

payload = {
    "contents":[
        {
            "role":"user",
            "parts":{"text":"Explain how ai works in few words."}
        }
    ]
}

response = requests.post(url=url,headers=headers,data=json.dumps(payload))


print(response.status_code)
print(response.json())

answer = response.json()



