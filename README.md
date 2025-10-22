Project url = https://roadmap.sh/projects/task-tracker
# Task Tracker CLI

A powerful command-line interface for managing your tasks, built with Python, FastAPI, and PostgreSQL. This application allows you to track what you need to do, what you have done, and what you are currently working on.

## Features

- ✅ Add, update, and delete tasks
- ✅ Mark tasks as in progress or done
- ✅ List all tasks or filter by status
- ✅ RESTful API backend with FastAPI
- ✅ PostgreSQL database for data persistence
- ✅ Command-line interface for easy task management
- ✅ Error handling and validation

## Prerequisites

Before you begin, ensure you have the following installed:

- Python 3.8 or higher
- PostgreSQL 12 or higher
- pip (Python package installer)

## Installation

1. **Clone or download the project**
   ```bash
   git clone <repository-url>
   cd task-tracker
   ```

2. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up PostgreSQL database**
   - Install PostgreSQL on your system
   - Create a database user and database for the application
   - Update the environment variables (see Configuration section)

4. **Configure environment variables**
   - Copy `env.example` to `.env`
   - Update the database connection details in `.env`

5. **Set up the database**
   ```bash
   python setup_database.py
   ```

## Configuration

Create a `.env` file in the project root with the following variables:

```env
DATABASE_URL=postgresql://username:password@localhost:5432/tasktracker
DB_HOST=localhost
DB_PORT=5432
DB_NAME=tasktracker
DB_USER=username
DB_PASSWORD=password
API_HOST=127.0.0.1
API_PORT=8000
```

Replace the database credentials with your actual PostgreSQL credentials.

## Usage

### Starting the API Server

1. **Start the FastAPI server**
   ```bash
   python main.py
   ```
   
   The API will be available at `http://127.0.0.1:8000`

2. **View API documentation**
   - Open your browser and go to `http://127.0.0.1:8000/docs`
   - This provides an interactive API documentation interface

### Using the CLI

The CLI provides a simple interface to manage your tasks. Make sure the API server is running before using the CLI.

#### Basic Commands

**Add a new task:**
```bash
python task-cli add "Buy groceries"
# Output: Task added successfully (ID: 1)
```

**Update a task:**
```bash
python task-cli update 1 "Buy groceries and cook dinner"
# Output: Task 1 updated successfully
```

**Delete a task:**
```bash
python task-cli delete 1
# Output: Task 1 deleted successfully
```

**Mark a task as in progress:**
```bash
python task-cli mark-in-progress 1
# Output: Task 1 marked as in progress
```

**Mark a task as done:**
```bash
python task-cli mark-done 1
# Output: Task 1 marked as done
```

**List all tasks:**
```bash
python task-cli list
```

**List tasks by status:**
```bash
python task-cli list todo
python task-cli list in-progress
python task-cli list done
```

#### Task Status

Tasks can have three statuses:
- **todo**: New tasks that haven't been started
- **in-progress**: Tasks currently being worked on
- **done**: Completed tasks

## API Endpoints

The FastAPI backend provides the following REST endpoints:

### Tasks
- `GET /tasks/` - Get all tasks (optionally filtered by status)
- `POST /tasks/` - Create a new task
- `GET /tasks/{task_id}` - Get a specific task
- `PUT /tasks/{task_id}` - Update a task
- `DELETE /tasks/{task_id}` - Delete a task
- `PATCH /tasks/{task_id}/mark-in-progress` - Mark task as in progress
- `PATCH /tasks/{task_id}/mark-done` - Mark task as done

### Example API Usage

**Create a task:**
```bash
curl -X POST "http://127.0.0.1:8000/tasks/" \
     -H "Content-Type: application/json" \
     -d '{"description": "Buy groceries", "status": "todo"}'
```

**Get all tasks:**
```bash
curl -X GET "http://127.0.0.1:8000/tasks/"
```

**Get tasks by status:**
```bash
curl -X GET "http://127.0.0.1:8000/tasks/?status=todo"
```

## Project Structure

```
task-tracker/
├── alembic/                 # Database migration files
├── alembic.ini             # Alembic configuration
├── cli.py                  # Command-line interface
├── crud.py                 # Database CRUD operations
├── database.py             # Database configuration
├── main.py                 # FastAPI application
├── models.py               # Database models
├── schemas.py              # Pydantic schemas
├── setup_database.py       # Database setup script
├── task-cli                # CLI entry point
├── requirements.txt        # Python dependencies
├── env.example             # Environment variables template
└── README.md               # This file
```

## Database Schema

The application uses a single `tasks` table with the following structure:

| Column | Type | Description |
|--------|------|-------------|
| id | Integer | Primary key, auto-increment |
| description | String | Task description |
| status | Enum | Task status (todo, in-progress, done) |
| created_at | DateTime | Task creation timestamp |
| updated_at | DateTime | Last update timestamp |

## Development

### Running in Development Mode

1. **Start the database**
   Make sure PostgreSQL is running and accessible

2. **Start the API server**
   ```bash
   python main.py
   ```

3. **Use the CLI**
   ```bash
   python task-cli --help
   ```

### Database Migrations

The project uses Alembic for database migrations:

```bash
# Create a new migration
alembic revision --autogenerate -m "Description of changes"

# Apply migrations
alembic upgrade head

# Rollback migrations
alembic downgrade -1
```

## Troubleshooting

### Common Issues

1. **Database connection errors**
   - Verify PostgreSQL is running
   - Check database credentials in `.env`
   - Ensure the database exists

2. **API server not starting**
   - Check if the port is already in use
   - Verify all dependencies are installed
   - Check the logs for specific error messages

3. **CLI connection errors**
   - Ensure the API server is running
   - Check the API_HOST and API_PORT in `.env`
   - Verify network connectivity

### Logs and Debugging

- API server logs are displayed in the terminal
- Database errors are logged with detailed information
- CLI errors are displayed with helpful error messages

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Support

If you encounter any issues or have questions:

1. Check the troubleshooting section
2. Review the API documentation at `/docs`
3. Check the project issues on GitHub
4. Create a new issue with detailed information about your problem
