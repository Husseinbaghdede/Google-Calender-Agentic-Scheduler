from .calendar_utils import get_calendar_service,parse_datetime

import datetime


def create_event(
    summary:str,
    start_time:str,
    end_time:str,
) -> dict:
    """
    create a new event in google calender.

    Args:
        summary (str): event title/summary
        start_time (str): Start time (e.g '2023-04-19 14:00')
        end_time (str): End time (e.g '2023-04-19 15:00')
      

    Returns:
        dict:Information about the created event or error details.
    """
    try:
        service = get_calendar_service()
        if not service:
            return{
                "status":"error",
                "message":"failed to authenticate with google calender. Please check credentials"
            }
        calender_id =  "primary"
        
        start_dt  = parse_datetime(start_time)
        end_dt = parse_datetime(end_time)
        
        if not start_dt or not end_dt:
            return {
                "status": "error",
                "message": f"invalid date/time format. please use YYYY-MM-DD HH:mm"
            }
        timezone_id = "America/New_York"
        
        try:
            settings = service.settings().list().execute()
            
            for setting in settings.get("items",[]):
                if setting.get("id") == "timezone":
                    timezone_id = setting.get("value")
                    break
        except Exception as e:
            pass
        
        event_body ={}
        event_body["summary"] = summary
        
        event_body["start"]= {
            "dateTime":start_dt.isoformat(),
            "timeZone":timezone_id,
        }
        
        event_body["end"]={
             "dateTime":end_dt.isoformat(),
             "timeZone":timezone_id,
        }
        
        event = (
            service.events().insert(calendarId=calender_id,body=event_body).execute()
        )
        
        return {
            "status":"success",
            "message":"Event created Succesfully",
            "event_id":event['id'],
            "event_link":event.get("htmlLink","")
        }
    except Exception as e:
        print(e)
        return {
            "status":"error",
            "message":f"Failed to create event:{str(e)}"
        }
        
        
    