# To-Do List Application

A full-featured web application for managing tasks with RESTful APIs, built using Django without ORM or generic viewsets.

## Features

- ✅ Create, Read, Update, and Delete tasks
- 📝 Web interface for task management
- 🔌 RESTful API endpoints
- 🗄️ SQLite database with raw SQL queries
- 📊 Comprehensive logging
- ⚠️ Exception handling
- 🧪 Complete test suite
- 📚 API documentation

## Project Structure

```
todo_project/
├── manage.py
├── todo_app.log
├── db.sqlite3
├── todo_project/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── tasks/
│   ├── __init__.py
│   ├── views.py
│   ├── urls.py
│   ├── database.py
│   ├── tests.py
│   └── templates/
│       └── tasks/
│           ├── task_list.html
│           └── add_task.html
└── README.md
```

## Requirements

- Python 3.8+
- Django 4.0+
- pytest (for testing)
- pytest-django (for testing)

## Installation & Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd todo_project
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install django pytest pytest-django
   ```

4. **Initialize the database**
   The database will be automatically created when you first run the application.

5. **Run the development server**
   ```bash
   python manage.py runserver
   ```

6. **Access the application**
   - Web Interface: http://127.0.0.1:8000/
   - Add Task: http://127.0.0.1:8000/add/
   - API Base: http://127.0.0.1:8000/api/tasks/

## Database Schema

### Tasks Table

| Column | Type | Description |
|--------|------|-------------|
| id | INTEGER | Primary key (auto-increment) |
| title | TEXT | Task title (required) |
| description | TEXT | Task description |
| due_date | TEXT | Due date (YYYY-MM-DD format) |
| status | TEXT | Task status (pending/in-progress/completed) |
| created_at | TEXT | Creation timestamp |
| updated_at | TEXT | Last update timestamp |

## API Documentation

### Base URL
```
http://127.0.0.1:8000/api/tasks/
```

### Authentication
No authentication required (for demonstration purposes).

### Endpoints

#### 1. Create Task
**POST** `/api/tasks/create/`

Creates a new task.

**Request Body:**
```json
{
  "title": "Buy groceries",
  "description": "Milk, bread, eggs",
  "due_date": "2025-11-25",
  "status": "pending"
}
```

**Response (201 Created):**
```json
{
  "message": "Task created successfully",
  "task": {
    "id": 1,
    "title": "Buy groceries",
    "description": "Milk, bread, eggs",
    "due_date": "2025-11-25",
    "status": "pending",
    "created_at": "2025-11-20 10:30:00",
    "updated_at": "2025-11-20 10:30:00"
  }
}
```

**Error Response (400 Bad Request):**
```json
{
  "error": "Title is required"
}
```

#### 2. Get All Tasks
**GET** `/api/tasks/`

Retrieves all tasks.

**Response (200 OK):**
```json
{
  "tasks": [
    {
      "id": 1,
      "title": "Buy groceries",
      "description": "Milk, bread, eggs",
      "due_date": "2025-11-25",
      "status": "pending",
      "created_at": "2025-11-20 10:30:00",
      "updated_at": "2025-11-20 10:30:00"
    }
  ],
  "count": 1
}
```

#### 3. Get Single Task
**GET** `/api/tasks/<task_id>/`

Retrieves a specific task by ID.

**Response (200 OK):**
```json
{
  "task": {
    "id": 1,
    "title": "Buy groceries",
    "description": "Milk, bread, eggs",
    "due_date": "2025-11-25",
    "status": "pending",
    "created_at": "2025-11-20 10:30:00",
    "updated_at": "2025-11-20 10:30:00"
  }
}
```

**Error Response (404 Not Found):**
```json
{
  "error": "Task not found"
}
```

#### 4. Update Task
**PUT** `/api/tasks/<task_id>/update/`

Updates an existing task. All fields are optional.

**Request Body:**
```json
{
  "title": "Buy groceries and cook dinner",
  "status": "in-progress"
}
```

**Response (200 OK):**
```json
{
  "message": "Task updated successfully",
  "task": {
    "id": 1,
    "title": "Buy groceries and cook dinner",
    "description": "Milk, bread, eggs",
    "due_date": "2025-11-25",
    "status": "in-progress",
    "created_at": "2025-11-20 10:30:00",
    "updated_at": "2025-11-20 11:45:00"
  }
}
```

**Error Response (404 Not Found):**
```json
{
  "error": "Task not found"
}
```

#### 5. Delete Task
**DELETE** `/api/tasks/<task_id>/delete/`

Deletes a task.

**Response (200 OK):**
```json
{
  "message": "Task deleted successfully"
}
```

**Error Response (404 Not Found):**
```json
{
  "error": "Task not found"
}
```

### Status Codes

| Code | Description |
|------|-------------|
| 200 | OK - Request successful |
| 201 | Created - Resource created successfully |
| 400 | Bad Request - Invalid input |
| 404 | Not Found - Resource not found |
| 500 | Internal Server Error - Server error |

## Testing

### Run All Tests
```bash
pytest tasks/tests.py -v
```

### Run Specific Test Class
```bash
pytest tasks/tests.py::TestAPIEndpoints -v
```

### Test Coverage
The test suite includes:
- Database layer tests (CRUD operations)
- API endpoint tests (all HTTP methods)
- View rendering tests
- Integration tests (complete workflows)
- Error handling tests

## Logging

Logs are written to `todo_app.log` in the project root directory.

**Log Format:**
```
INFO 2025-11-20 10:30:00 database Task created successfully with ID: 1
```

**Log Levels:**
- INFO: Successful operations
- WARNING: Non-critical issues (e.g., task not found)
- ERROR: Critical errors and exceptions

## Exception Handling

The application implements comprehensive exception handling:

1. **Database Errors**: Caught and logged with appropriate error messages
2. **JSON Parsing Errors**: Returns 400 Bad Request with error details
3. **Resource Not Found**: Returns 404 with clear error messages
4. **Validation Errors**: Returns 400 with specific validation messages
5. **General Exceptions**: Returns 500 with generic error message

## Usage Examples

### Using cURL

**Create a task:**
```bash
curl -X POST http://127.0.0.1:8000/api/tasks/create/ \
  -H "Content-Type: application/json" \
  -d '{"title":"Complete assignment","description":"Django To-Do app","due_date":"2025-11-20","status":"in-progress"}'
```

**Get all tasks:**
```bash
curl http://127.0.0.1:8000/api/tasks/
```

**Get specific task:**
```bash
curl http://127.0.0.1:8000/api/tasks/1/
```

**Update task:**
```bash
curl -X PUT http://127.0.0.1:8000/api/tasks/1/update/ \
  -H "Content-Type: application/json" \
  -d '{"status":"completed"}'
```

**Delete task:**
```bash
curl -X DELETE http://127.0.0.1:8000/api/tasks/1/delete/
```

### Using Python Requests

```python
import requests

BASE_URL = "http://127.0.0.1:8000/api/tasks"

# Create task
response = requests.post(f"{BASE_URL}/create/", json={
    "title": "New Task",
    "description": "Task description",
    "due_date": "2025-12-01",
    "status": "pending"
})
print(response.json())

# Get all tasks
response = requests.get(f"{BASE_URL}/")
print(response.json())

# Update task
response = requests.put(f"{BASE_URL}/1/update/", json={
    "status": "completed"
})
print(response.json())

# Delete task
response = requests.delete(f"{BASE_URL}/1/delete/")
print(response.json())
```

## Web Interface

### Task List Page (/)
- Displays all tasks with their details
- Color-coded status badges
- Quick actions: Complete and Delete buttons
- Add new task button

### Add Task Page (/add/)
- Form to create new tasks
- Fields: Title (required), Description, Due Date, Status
- Real-time validation
- Success/error messages

## Design Decisions

1. **No ORM**: Direct SQL queries using sqlite3 for better control and understanding
2. **No Generic ViewSets**: Custom view functions for explicit control over API behavior
3. **Logging**: Comprehensive logging for debugging and monitoring
4. **Exception Handling**: Try-catch blocks at all critical points
5. **Context Managers**: Used for safe database connection management
6. **Separation of Concerns**: Database operations separated from view logic

## Deployment Considerations

For production deployment:

1. Change `SECRET_KEY` in settings.py
2. Set `DEBUG = False`
3. Configure `ALLOWED_HOSTS`
4. Use PostgreSQL or MySQL instead of SQLite
5. Implement authentication and authorization
6. Add rate limiting
7. Use environment variables for sensitive data
8. Enable HTTPS
9. Implement proper CSRF protection
10. Add input validation and sanitization

## Troubleshooting

**Database locked error:**
- Ensure only one process is accessing the database
- Check if any test processes are still running

**Port already in use:**
```bash
python manage.py runserver 
```

**Tests failing:**
- Ensure test database is cleaned up after each test
- Check if test fixtures are properly set up

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new features
5. Ensure all tests pass
6. Submit a pull request

## License

This project is created for educational purposes as part of a Python Developer assessment.

## Contact

For questions or issues, please contact the development team.

---

**Note**: This application is built without using Django ORM and generic viewsets as per the assignment requirements.