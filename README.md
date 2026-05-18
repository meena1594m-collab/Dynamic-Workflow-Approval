# Dynamic Workflow Approval System API

A backend system built using FastAPI where users can create requests that move through configurable multi-level approval workflows.

---

## Features

- JWT Authentication
- Role-Based Access Control
- Dynamic Workflow Configuration
- Sequential Approval Engine
- Request Tracking
- Audit Logs
- Swagger UI Testing

---

## Roles

- Admin
- Manager
- Employee

---

## Tech Stack

- FastAPI
- SQLite
- SQLAlchemy
- JWT Authentication

---

## Project Structure

```text
app/
├── auth/
├── dependencies/
├── models/
├── routers/
├── schemas/
├── services/
└── main.py
```
## API Endpoints

### Authentication

- POST /auth/register
- POST /auth/login

### Workflows

- POST /workflows
- GET /workflows

### Requests
- POST /requests
- GET /requests/my
- GET /requests/{id}

### Approvals
- PATCH /approvals/{id}/approve
- PATCH /approvals/{id}/reject

### Audit Logs
- GET /logs/{request_id}


## Workflow Example

```text
Employee submits request
        ↓
Manager Approval
        ↓
Admin Approval
        ↓
Final Approved
```

---

## Run Project

Install dependencies:

```bash
pip install -r requirements.txt
```

Run server:

```bash
uvicorn app.main:app --reload
```

---

## Swagger UI

Open in browser:

```text
http://127.0.0.1:8000/docs
```









