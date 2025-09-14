# User Data API - Python Flask Version

A Python Flask implementation of a user data management API that replicates the functionality of the Java Spring Boot version. This API manages parent and child relationships with a SQLite database.

## Features

- RESTful API endpoints for managing parents and children
- SQLite database (default Flask database)
- One-to-many relationships between parents and children
- Complete CRUD operations
- Proper data validation and error handling
- Flask-SQLAlchemy ORM integration

## Project Structure

```
user_data_api_python/
├── app.py          # Main Flask application
├── models.py        # SQLAlchemy data models
├── requirements.txt # Python dependencies
├── userdata.db      # SQLite database (auto-generated)
└── README.md        # This file
```

## API Endpoints

### Parent Endpoints

- `GET /api/parents` - Get all parents with their children
- `GET /api/parents/{id}` - Get specific parent by ID
- `POST /api/parents` - Create new parent
- `PUT /api/parents/{id}` - Update parent
- `DELETE /api/parents/{id}` - Delete parent

### Child Endpoints

- `GET /api/children` - Get all children with parent info
- `GET /api/children/{id}` - Get specific child by ID
- `GET /api/children/parent/{parent_id}` - Get children by parent ID
- `POST /api/children` - Create new child
- `PUT /api/children/{id}` - Update child
- `DELETE /api/children/{id}` - Delete child

## Data Models

### User (Base Class)
- `id` - Primary key
- `first_name` - First name
- `last_name` - Last name
- `user_type` - Enum (PARENT/CHILD)

### Parent (extends User)
- `street` - Street address
- `city` - City
- `state` - State
- `zip_code` - ZIP code
- `children` - List of Child objects

### Child (extends User)
- `parent_id` - Foreign key to Parent
- `parent` - Parent object reference

## Setup and Installation

1. **Create virtual environment:**
   ```bash
   python -m venv venv
   ```

2. **Activate virtual environment:**
   ```bash
   # Windows
   venv\Scripts\Activate.ps1
   
   # Linux/Mac
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application:**
   ```bash
   python app.py
   ```

5. **Access the API:**
   - Server runs on: `http://127.0.0.1:5000`
   - API endpoints available at: `http://127.0.0.1:5000/api/`

## Example Usage

### Parent CRUD Operations

#### Create a Parent
```bash
curl -X POST http://127.0.0.1:5000/api/parents \
  -H "Content-Type: application/json" \
  -d '{
    "first_name": "John",
    "last_name": "Doe",
    "street": "123 Main St",
    "city": "New York",
    "state": "NY",
    "zip_code": "10001"
  }'
```

#### Get All Parents
```bash
curl http://127.0.0.1:5000/api/parents
```

#### Get Specific Parent
```bash
curl http://127.0.0.1:5000/api/parents/1
```

#### Update a Parent
```bash
curl -X PUT http://127.0.0.1:5000/api/parents/1 \
  -H "Content-Type: application/json" \
  -d '{
    "first_name": "John",
    "last_name": "Smith",
    "street": "456 Oak Ave",
    "city": "Brooklyn",
    "state": "NY",
    "zip_code": "11201"
  }'
```

#### Delete a Parent
```bash
curl -X DELETE http://127.0.0.1:5000/api/parents/1
```

### Child CRUD Operations

#### Create a Child
```bash
curl -X POST http://127.0.0.1:5000/api/children \
  -H "Content-Type: application/json" \
  -d '{
    "first_name": "Jane",
    "last_name": "Doe",
    "parent_id": 1
  }'
```

#### Get All Children
```bash
curl http://127.0.0.1:5000/api/children
```

#### Get Specific Child
```bash
curl http://127.0.0.1:5000/api/children/2
```

#### Get Children by Parent ID
```bash
curl http://127.0.0.1:5000/api/children/parent/1
```

#### Update a Child
```bash
curl -X PUT http://127.0.0.1:5000/api/children/2 \
  -H "Content-Type: application/json" \
  -d '{
    "first_name": "Janet",
    "last_name": "Smith",
    "parent_id": 1
  }'
```

#### Delete a Child
```bash
curl -X DELETE http://127.0.0.1:5000/api/children/2
```

### PowerShell Examples

#### Parent CRUD Operations

**Create a Parent**
```powershell
$body = '{"first_name": "John", "last_name": "Doe", "street": "123 Main St", "city": "New York", "state": "NY", "zip_code": "10001"}'; Invoke-RestMethod -Uri "http://127.0.0.1:5000/api/parents" -Method Post -ContentType "application/json" -Body $body
```

**Get All Parents**
```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:5000/api/parents" -Method Get
```

**Get Specific Parent**
```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:5000/api/parents/1" -Method Get
```

**Update a Parent**
```powershell
$body = '{"first_name": "John", "last_name": "Smith", "street": "456 Oak Ave", "city": "Brooklyn", "state": "NY", "zip_code": "11201"}'; Invoke-RestMethod -Uri "http://127.0.0.1:5000/api/parents/1" -Method Put -ContentType "application/json" -Body $body
```

**Delete a Parent**
```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:5000/api/parents/1" -Method Delete
```

#### Child CRUD Operations

**Create a Child**
```powershell
$body = '{"first_name": "Jane", "last_name": "Doe", "parent_id": 1}'; Invoke-RestMethod -Uri "http://127.0.0.1:5000/api/children" -Method Post -ContentType "application/json" -Body $body
```

**Get All Children**
```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:5000/api/children" -Method Get
```

**Get Specific Child**
```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:5000/api/children/2" -Method Get
```

**Get Children by Parent ID**
```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:5000/api/children/parent/1" -Method Get
```

**Update a Child**
```powershell
$body = '{"first_name": "Janet", "last_name": "Smith", "parent_id": 1}'; Invoke-RestMethod -Uri "http://127.0.0.1:5000/api/children/2" -Method Put -ContentType "application/json" -Body $body
```

**Delete a Child**
```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:5000/api/children/2" -Method Delete
```

## Database Schema

The application uses SQLite with the following tables:
- `users` - Base user information
- `parents` - Parent-specific information (extends users)
- `children` - Child-specific information (extends users)

## Dependencies

- Flask==3.1.2
- Flask-SQLAlchemy==3.1.1
- SQLAlchemy (included with Flask-SQLAlchemy)
- pytest==8.4.2 (for testing)

## Testing

The project includes comprehensive unit tests using pytest. To run the tests:

```bash
python -m pytest test_app.py -v
```

All tests should pass, demonstrating that the application works correctly.

## Development

The application runs in debug mode by default. For production deployment:
- Set `FLASK_ENV=production`
- Use a production WSGI server like Gunicorn
- Disable debug mode in `app.py`

## Differences from Java Version

- Uses SQLite instead of MySQL
- Flask instead of Spring Boot
- SQLAlchemy instead of JPA/Hibernate
- Python instead of Java
- Simpler project structure

## License

This project is for interview purposes.
