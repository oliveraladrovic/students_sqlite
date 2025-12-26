# Students Management API

A simple RESTful API for managing student records using **FastAPI**, **SQLite**, and **SQLAlchemy**.  
The API allows you to create, retrieve, update, and delete student entries with automatic database handling.

---

## Tech Stack

- **FastAPI** – Python web framework for APIs
- **SQLite** – lightweight embedded database
- **SQLAlchemy** – ORM (Object Relational Mapper) for database interaction
- **Pydantic** – data validation and serialization

---

## How to Run

1. **Install dependencies**

```
pip install -r requirements.txt
```

4. **Run the API**

```
uvicorn app:app --reload
```

---

## Project Structure

```
.
├── app.py            # Main FastAPI application
├── database.py       # DB engine and session setup
├── models.py         # SQLAlchemy ORM models
├── students.db       # SQLite database file (created automatically)
├── requirements.txt  # Dependencies
└── README.md
```

---

## API Endpoints

| Method | Route              | Description                     |
|--------|--------------------|---------------------------------|
| GET    | /students          | Get all students                |
| GET    | /students/{id}     | Get a student by ID             |
| POST   | /students          | Add a new student               |
| PUT    | /students/{id}     | Update an existing student      |
| DELETE | /students/{id}     | Delete a student                |

---

## Example Student

```
{
  "first_name": "John",
  "last_name": "Doe",
  "average": 2.3
}
```

---

## Notes

- Students with average < 1.5 are considered not passed.
- ID is auto-incremented.
- DB file is created automatically if it doesn't exist.
