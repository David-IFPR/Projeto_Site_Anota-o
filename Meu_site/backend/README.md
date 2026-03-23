# Django Notes Backend

This is the backend for a notes and tasks management system built with Django and Django REST Framework.

## Features

- User registration and authentication with JWT
- CRUD operations for notes
- Notes are private to each user
- CORS enabled for frontend integration

## API Endpoints

- `POST /api/register/` - Register a new user
- `POST /api/login/` - Login and get JWT tokens
- `POST /api/token/refresh/` - Refresh JWT token
- `GET /api/notes/` - List user's notes
- `POST /api/notes/` - Create a new note
- `GET /api/notes/{id}/` - Get a specific note
- `PUT /api/notes/{id}/` - Update a note
- `DELETE /api/notes/{id}/` - Delete a note

## Installation

1. Clone the repository and navigate to the backend directory.

2. Create a virtual environment:
   ```
   python -m venv venv
   ```

3. Activate the virtual environment:
   - On Windows: `venv\Scripts\activate`
   - On macOS/Linux: `source venv/bin/activate`

4. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

5. Run migrations:
   ```
   python manage.py migrate
   ```

6. Create a superuser (optional):
   ```
   python manage.py createsuperuser
   ```

7. Run the server:
   ```
   python manage.py runserver
   ```

The API will be available at `http://127.0.0.1:8000/api/`

## Usage Examples

### Register a user
```
POST /api/register/
{
    "username": "testuser",
    "password": "testpass",
    "email": "test@example.com"
}
```

### Login
```
POST /api/login/
{
    "username": "testuser",
    "password": "testpass"
}
```
Response includes `access` and `refresh` tokens.

### Create a note (include Authorization header with Bearer token)
```
POST /api/notes/
{
    "title": "My Note",
    "content": "This is the content of my note."
}
```

### List notes
```
GET /api/notes/
```

## Database

Uses SQLite by default. For production, configure PostgreSQL in `settings.py`.

## CORS

CORS is configured to allow requests from `http://localhost:5173` (Vite dev server).