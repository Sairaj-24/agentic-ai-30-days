from google import genai
from pydantic import BaseModel, Field


class ContactInfo(BaseModel):
    name:str=Field(description="The user's name or 'Unknown'")
    email:str=Field(description="The user's email or 'Unknown'")
    plan_interest:str=Field(description="The plan they want, or 'Unknown'")
    demo_requested:bool


def extract_contact_typed(user_msg:str)->ContactInfo:
    client = genai.Client()

    prompt = f"Extract contact information from this message: {user_msg} "

    response = client.models.generate_content(
        model="gemini-2.5-flash-lite",
        contents=prompt,
        config={
            'response_mime_type':'application/json',
            'response_schema':ContactInfo,
            'temperature':0.1
        }
    )

    contact_object = ContactInfo.model_validate_json(response.text)
    return contact_object

test_messages = [
    "Hi, I'm Priya, priya@email.com, interested in the Pro plan, want a demo Thursday",
    "Yo, mark here (mark.v@outlook.com). Down to check out the Enterprise tier. Can we set up a call?",
    "Hey! I am writing on behalf of Sarah Lee (sarah@startup.io). We want to try your basic plan. No demo needed for now, we just want to look around.",
    "Please send info to sales@corp.com regarding the custom plan. - Jonathan",
    "Can someone help me? My email is help@me.com. I want a demo of the Pro features ASAP!!"
]


if __name__=="__main__":

    for msg in test_messages:
        result = extract_contact_typed(msg)
        print(f"Name:{result.name},Email:{result.email},Interested in: {result.plan_interest},Demo_req:{result.demo_requested}")