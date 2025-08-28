import datetime
from .calendar_utils import format_event_time,get_calendar_service


def list_events(
    start_date:str,
    days:int
) -> dict:
    """
    list upcomung events within a specific date range
    

    Args:
        start_date (str): start date in YYYY-MM-DD format. If empty string ,defaulrs to today's date
        days (int): Number of days to look ahead. Use 1 for today only.7 for a week, 30 for a month, etc.

    Returns:
        dict: Information about upcoming events or error details.
    """
    
    try:
        service = get_calendar_service()
        if not service:
            return {
                "status":"error",
                "message":"Failed to authenticate with google calender. Please check credentials.",
                "event":[]
            }
        max = 100
        calender_id="primary"
        
        if not start_date or start_date.strip() == "":
            start_time = datetime.datetime.utcnow()
        else:
            try:
                start_time = datetime.datetime.strptime(start_date,"%Y-%m-%d")
            except ValueError as e:
                return {
                    "status":"error",
                    "message":f"Invalid date format. Expected YYYY-MM-DD but got {start_date}",
                    "event":[],
                }
        if not days or days <1:
            days = 1
        
        end_time = start_time + datetime.timedelta(days=days)
        
        time_min = start_time.isoformat() + "Z"
        time_max = end_time.isoformat() +"Z"
        
        event_result = (
            service.events().list(calendarId=calender_id,
                                  timeMin=time_min,
                                  timeMax=time_max,
                                  maxResults=max,
                                  singleEvents=True,
                                  orderBy="startTime").execute()
        )
        
        events = event_result.get("items",[])
        
        if not events:
            return{
                "status":"success",
                "message":"No upcoming events found.",
                "events":[]
            }
            
        formatted_events=[]
        
        for event in events:
            formatted_event = {
                "id":event.get("id"),
                "summary":event.get("summary","Untitled event"),
                "start":format_event_time(event.get("start",{})),
                "end":format_event_time(event.get("end",{})),
                "location":event.get("location",""),
                "description":event.get("description",""),
                "attendees":[
                    attendee.get("email") for attendee in event.get("attendees",[]) if "email" in attendee],
                "link":event.get("htmlLink","")
                
            }
            formatted_events.append(formatted_event)
            
        return{
                "status":"success",
                "message":"Upcoming events retrieved successfully.",
                "events":formatted_events
            }
    except Exception as e:
        print(f"Error listing events:{e}")
        return{
            "status":"error",
            "message":f"An error occurred while retrieving events.{str(e)}",
            "events":[]
        }
            
            
            
        