# Activity#4: Remote Command Center Output

## Overview
A headless Django endpoint returns JSON status/telemetry data, and a Tkinter desktop client fetches it with `requests.get()`, verifies `status_code == 200`, displays the returned values, and handles connection errors safely.

## Project Files
- `command_project/` and `command_api/`: Django project and app providing the JSON endpoint (`/status/`).
- `tkinter_client.py`: Desktop GUI client that queries the endpoint and updates labels.
- `status.json`: Sample JSON payload matching the endpoint's response structure.

## JSON Payload Design Note
- **Endpoint:** `GET /status/` (`command_api.views.command_center_status`)
- **Fields:**
  - `command_center` (string): Name of the command center.
  - `status` (string): Current operational status (`online` / `offline`).
  - `active_units` (integer): Number of active units/nodes.
  - `alerts` (integer): Number of pending alerts.
- **Error Handling:** Checks `response.status_code == 200` before calling `.json()`, and catches `requests.exceptions.RequestException` if the Django server is unreachable.

## How to Run
1. Start the Django server in a terminal with `(venv)` active:
   `python manage.py runserver`
2. Open a second terminal with `(venv)` active and run the Tkinter client:
   `python tkinter_client.py`