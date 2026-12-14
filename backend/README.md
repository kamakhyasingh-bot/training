# Task Manager Backend

A FastAPI REST API for managing tasks, structured using a layered MVC architecture (`routes` -> `controllers` -> `services` -> `models`) and backed by MongoDB (`pymongo`).

## Tech Stack

- **Framework:** FastAPI
- **ASGI Server:** Uvicorn
- **Database:** MongoDB (`pymongo`, database `task`, collection `tasks`)
- **Environment Config:** `python-dotenv` (`.env`)

## Project Structure

```text
backend/
├── app/
│   ├── __init__.py
│   ├── main.py                      # FastAPI app setup, .env loading, /health route, router mounting
│   ├── config/
│   │   ├── __init__.py
│   │   └── settings.py              # Loads MONGODB_URI from environment variables
│   ├── controllers/
│   │   ├── __init__.py
│   │   └── task_controller.py       # HTTP status codes and JSON response formatting
│   ├── models/
│   │   ├── __init__.py
│   │   └── task.py                  # MongoDB client, ObjectId validation, and DB CRUD queries
│   ├── routes/
│   │   ├── __init__.py
│   │   └── task_routes.py           # /tasks API route definitions
│   └── services/
│       ├── __init__.py
│       └── task_service.py          # Input validation and business logic
├── .env                             # Local environment variables (ignored by Git)
├── .gitignore
├── README.md
└── requirements.txt
```

## Setup & Installation

1. **Navigate to the `backend` folder:**
   ```bash
   cd backend
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables:**
   Create a `.env` file in `backend/` with your MongoDB connection string:
   ```env
   MONGODB_URI=mongodb://localhost:27017
   ```

## Running the Server

Start the development server with auto-reload from inside `backend/`:

```bash
uvicorn app.main:app --reload
```

- **Base URL:** `http://127.0.0.1:8000`
- **Swagger UI:** `http://127.0.0.1:8000/docs`
- **ReDoc:** `http://127.0.0.1:8000/redoc`

## API Endpoints

### Health Check

| Method | Endpoint | Description | Success Response |
| :--- | :--- | :--- | :--- |
| `GET` | `/health` | Check if the API is running | `200` `{"status": "ok"}` |

### Tasks (`/tasks`)

| Method | Endpoint | Description | Success Response | Error Responses |
| :--- | :--- | :--- | :--- | :--- |
| `POST` | `/tasks` | Create a new task | `201` `{"data": <task>}` | `400` validation error |
| `GET` | `/tasks` | List all tasks | `200` `{"data": [<task>, ...]}` | — |
| `GET` | `/tasks/{task_id}` | Get a task by MongoDB ID | `200` `{"data": <task>}` | `404` task not found |
| `PATCH` | `/tasks/{task_id}` | Update task fields | `200` `{"data": <task>}` | `400` invalid input, `404` not found |
| `DELETE` | `/tasks/{task_id}` | Delete a task by ID | `200` `{"message": "Task deleted"}` | `404` task not found |

### Task Payload & Response Format

**Create Task (`POST /tasks`):**
- `title` (`string`, required, non-empty)
- `description` (`string`, optional, defaults to `""`)
- `completed` (`boolean`, optional, defaults to `false`)

```json
{
  "title": "Finish Day 5 testing",
  "description": "Add unit and API tests",
  "completed": false
}
```

**Sample Task Object (`data`):**
```json
{
  "id": "67581234abcd5678ef901234",
  "title": "Finish Day 5 testing",
  "description": "Add unit and API tests",
  "completed": false
}
```

**Update Task (`PATCH /tasks/{task_id}`):**
Send at least one valid field (`title`, `description`, or `completed`):
```json
{
  "completed": true
}
```

**Error Format:**
```json
{
  "error": "Task not found"
}
```

## Example `curl` Commands

```bash
# Health check
curl http://127.0.0.1:8000/health

# Create a task
curl -X POST http://127.0.0.1:8000/tasks \
  -H "Content-Type: application/json" \
  -d '{"title": "Learn FastAPI", "description": "Practice CRUD routes"}'

# Get all tasks
curl http://127.0.0.1:8000/tasks

# Update a task
curl -X PATCH http://127.0.0.1:8000/tasks/<task_id> \
  -H "Content-Type: application/json" \
  -d '{"completed": true}'

# Delete a task
curl -X DELETE http://127.0.0.1:8000/tasks/<task_id>
```
