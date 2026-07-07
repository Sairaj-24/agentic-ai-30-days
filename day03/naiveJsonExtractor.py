from google import genai
import json

def naive_contact_extractor(user_message:str) -> dict|None:
    client = genai.Client()

    prompt = f"""Extract the following information from the customer message:
    - name
    - email
    - plan_interest
    - demo_requested (true/false)
    
    Respond ONLY with a valid JSON object matching these keys. Do not include any other text.
    
    Customer message: {user_message}
    """

    response = client.models.generate_content(
        model='gemini-2.5-flash-lite',
        contents=prompt
    )

    raw_text = response.text
    print(f"\n---Raw response----\n{raw_text}\n-------- ")

    try:
        data = json.loads(raw_text)
        return data
    except json.JSONDecodeError as e:
        print(f"Json parsing error {e}")
        return None
    
test_messages = [
    "Hi, I'm Priya, priya@email.com, interested in the Pro plan, want a demo Thursday",
    "Yo, mark here (mark.v@outlook.com). Down to check out the Enterprise tier. Can we set up a call?",
    "Hey! I am writing on behalf of Sarah Lee (sarah@startup.io). We want to try your basic plan. No demo needed for now, we just want to look around.",
    "Please send info to sales@corp.com regarding the custom plan. - Jonathan",
    "Can someone help me? My email is help@me.com. I want a demo of the Pro features ASAP!!"
]

if __name__ == "__main__":
    print("Running naive contact extractor")
    success_count = 0

    for msg in test_messages:
        contact = naive_contact_extractor(msg)
        if contact:
            print(f"Extracted successfully {contact}")
            success_count +=1

    print(f"Out of {len(test_messages)} test messages, {success_count} contacts extracted successfully.")
    
