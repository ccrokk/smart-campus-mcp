from email import header
import json
import argparse
import os

import requests
from fastmcp import FastMCP
from dotenv import load_dotenv

import json_data_filtering

load_dotenv()
mcp = FastMCP(name="Smart Campus Assistant")

# ---------------------------------------------------------------------------
# 1. Tools
# ---------------------------------------------------------------------------

@mcp.tool()
def find_study_rooms(building: str) -> list:
    """
    Find available study rooms in a specified building.
    
    Args:
        building (str): The name of the building to search for study rooms.
    """
    building = building.strip()

    if not building:
        raise ValueError("Building name cannot be empty.")
    
    available_rooms = json_data_filtering.find_study_rooms(building)

    return available_rooms

@mcp.tool()
def get_upcomingcampus_events() -> list:
    """
    Get upcoming campus events.
    
    Returns:
        list: A list of upcoming campus events.
    """
    events = json_data_filtering.campus_events()

    return events

# ---------------------------------------------------------------------------
# 2. Resources
# ---------------------------------------------------------------------------


@mcp.resource("campus://reference/events", mime_type="application/markdown")
def get_campus_events_resource() ->str:
    """
    Get the campus events resource.

    Returns:
        list: A list of all campus events.
    """
    header = """#All campus events
| Title | Category | Date | Location |
| --- | --- | --- | --- |    
"""
    with open("data/campus_events.json", "r") as events:
        events_data = json.load(events)
        for event in events_data["events"]:
            header += f"| {event['title']} | {event['category']} | {event['date']} | {event['location']} |\n"
    return header

@mcp.resource("campus://reference/buildings", mime_type="application/markdown")
def get_campus_buildings_resource() ->str:
    """
    Get the buildings resource.

    Returns:
        list: A list of all campus buildings.
    """
    header = """#All campus buildings
| Building Name | Description |
| --- | --- |  
"""
    with open("data/buildings.json", "r") as buildings:
        buildings_data = json.load(buildings)
        for building in buildings_data["buildings"]:
            header += f"| {building['building_name']} | {building['description']} |\n"
    return header

# ---------------------------------------------------------------------------
# 3. Prompts
# ---------------------------------------------------------------------------

@mcp.prompt()
def navigate_campus() -> str:
    """
    Prompt for navigating the campus.
    
    Returns:
        str: A prompt for navigating the campus.
    """
           
    return "You are a helpful assistant that provides information about the campus, including available study rooms and upcoming events. You can also provide information about campus buildings and their locations."

@mcp.prompt()
def navigate_assistant(from_location: str, to_location: str) -> str:
            """
            Generate routing instructions between campus locations.
            
            Args:
                from_location (str): The starting location.
                to_location (str): The destination location."""
            
            return f"You are a helpful assistant that provides directions from {from_location} to {to_location} on the campus. Please provide clear and concise directions."
            
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--transport", choices=("http", "stdio"), default="http")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=os.environ.get("PORT", "8000"))
    args = parser.parse_args()
    if args.transport == "stdio":
        mcp.run(transport="stdio")
    else:
        mcp.run(transport="streamable-http", host=args.host, port=args.port, stateless_http=True)
