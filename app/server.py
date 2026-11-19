import json
import argparse
import os

import requests
from fastmcp import FastMCP
from dotenv import load_dotenv

import json_data_filtering

load_dotenv()
mcp = FastMCP(name="Smart Campus Assistant")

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
def get_campus_events() -> list:
    """
    Get upcoming campus events.
    
    Returns:
        list: A list of upcoming campus events.
    """
    events = json_data_filtering.campus_events()

    return events

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--transport", choices=("http", "stdio"), default="http")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=os.environ.get("PORT", "8000"))
    args = parser.parse_args()
    if args.transport == "stdio":
        mcp.run(transport="stdio")
    else:
        mcp.run(transport="http", host=args.host, port=args.port, stateless_http=True)
