import json
import datetime

def find_study_rooms(building: str) -> list:
    """
    Find available study rooms in a specified building.
    
    Args:
        building (str): The name of the building to search for study rooms.
    """
    building = building.strip().lower()
    print(f"building name: {building}")

    if not building:
        raise ValueError("Building name cannot be empty.")
    
    # filter the buildings json data to find the specified building from the json file in data folder
    with open("data/buildings.json", "r") as buildings:
        buildings_data = json.load(buildings)

    filtered_buildings = []

    for building_data in buildings_data["buildings"]:
       if building_data["building_name"].lower() == building:
            filtered_buildings = [building_data]
            break
    
    if not filtered_buildings:
        raise ValueError(f"No building found with the name '{building}'.") 

    for building_data in filtered_buildings:
        available_rooms = [room for room in building_data["available_rooms"] if room["status"] == "available"]

    return available_rooms

def campus_events() -> list:
    """
    Get a list of upcoming campus events.
    
    Returns:
        list: A list of upcoming campus events.
    """
    with open("data/campus_events.json", "r") as events:
        events_data = json.load(events)
        upcoming_events = []
        for event in events_data["events"]:
            event_date = datetime.datetime.strptime(event["date"], "%Y-%m-%d").date()
            if event_date >= datetime.date.today():
                upcoming_events.append(event)
    return upcoming_events
    

