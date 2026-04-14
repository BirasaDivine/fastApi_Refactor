# Todo API

Implemented a simple TODO REST API using FastAPI.

## Project Structure

```
todo_api/
├── main.py
├── models.py
├── routers/
│   └── tasks.py
├── services/
│   └── task_service.py
└── schemas/
    └── task.py
```

## Features

- CRUD operations for tasks (create, read, update, delete)
- Modular structure with routers, services, and schemas
- Async endpoints
- Background task for post-creation logging
- Partial updates using PATCH with optional fields

## Getting Started

**Install dependencies**
```bash
pip install fastapi uvicorn
```

**Run the server**
```bash
uvicorn main:app --reload
```

**Open the interactive docs**
```
http://127.0.0.1:8000/docs
```

## Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/tasks` | Get all tasks |
| GET | `/tasks/{id}` | Get a single task |
| POST | `/tasks` | Create a task |
| PATCH | `/tasks/{id}` | Update a task |
| DELETE | `/tasks/{id}` | Delete a task |
