import zoneinfo, datetime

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
    

if __name__=="__main__":

    user_inp = input("User : ")

    print(get_current_time(user_inp)) 