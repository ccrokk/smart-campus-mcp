# Smart Campus MCP

Smart Campus MCP is a sample [Model Context Protocol (MCP)](https://modelcontextprotocol.io/) server that gives an MCP-compatible AI assistant access to campus information. It reads local JSON files to answer questions about available study rooms and upcoming events, provide campus reference material and supply campus-navigation prompts.

The project is intended as a lightweight demonstration. Its data is static sample data; it does not connect to a live campus database, reserve rooms, register attendees, or calculate routes.

## Features

### Tools

Tools can be called by an MCP client:

- **`find_study_rooms(building)`** — returns rooms marked as available for a building. The building name must match the sample data (for example, `Library` or `Engineering Building`).
- **`get_campus_events()`** — returns events dated today or later, based on the machine's local date.

### Resources

Resources provide campus reference information:

- **`campus://reference/events`** — a Markdown table of all events in the sample event data.
- **`campus://reference/buildings`** — a Markdown table of the locations and descriptions in the campus map data.

### Prompts

Prompts help an MCP client start campus-related conversations:

- **`navigate_campus()`** — a general prompt about campus information, rooms, and events.
- **`navigate_assistant(from_location, to_location)`** — a prompt requesting directions between two locations. It creates prompt text; it does not look up the routes in `campus_map.json` or calculate a path.

## Requirements

- Python 3.10 or later
- `pip`

## Dependencies

Runtime and development dependencies are listed in [`requirements.txt`](requirements.txt).
