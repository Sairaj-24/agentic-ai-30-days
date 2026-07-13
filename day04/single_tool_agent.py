import zoneinfo, datetime
from google import genai
from google.genai import types

client = genai.Client()
Model_ID = "gemini-3.1-flash-lite"

def get_current_time(timezone:str)->dict:
    """
    Get the current time for a given timezone.

    Use this whenever the user asks for the current time or date in a specific location, city, or zone.

    Args:
        timezone: The IANA timezone string, e.g., 'America/New_York', 'Asia/Kolkata', 'Europe/London'.
    """

    print(f" [System executing tool] get_current_time called with timezone='{timezone}'")

    try:
        zone = zoneinfo.ZoneInfo(timezone)
        now = datetime.datetime.now(zone)
        return {"current_time":now.strftime("%Y-%m-%d %H-%M-%S"),"success":True}
    except Exception as e:
        return{"error":f"Invalid or unknown timezone {timezone}","success":False}


TOOL_MAP = {
    "get_current_time" : get_current_time
} 


def run_agent(user_prompt:str):
    print(f"User: {user_prompt}")


    config = types.GenerateContentConfig(
        tools=[get_current_time],
        temperature=0.0
    )

    messages = [
        types.Content(role="user",parts=[types.Part.from_text(text=user_prompt)])
        ]

    while True:

        response = client.models.generate_content(
            model=Model_ID,
            contents=messages,
            config=config
        )

        function_calls = response.function_calls

        if function_calls:
            for function_call in function_calls:
                tool_name = function_call.name
                tool_args = function_call.args

                print(f"Agent wants to call {tool_name}, ({dict(tool_args)})")

                if tool_name in TOOL_MAP:
                    tool_output = TOOL_MAP[tool_name](**tool_args)

                else :
                    tool_output = {"error":f"tool '{tool_name}' not found"}

                messages.append(
                    types.Content(
                        role="user",
                        parts=[
                            types.Part.from_function_response(
                                name=tool_name,
                                response = tool_output
                            )
                        ]
                    )
                )

                continue

        else:
            print(f"Final response: {response.text}")
            break


if __name__=="__main__":
    user_inp = input("User : ")

    run_agent(user_inp)

