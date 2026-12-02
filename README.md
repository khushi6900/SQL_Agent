# SQL Agent

A natural language interface for querying SQL databases using LangChain and Hugging Face.

## Project Structure

```
sql-agent/
├── backend/           # FastAPI backend
│   ├── app.py        # Main API application
│   ├── db_conn.py    # Database connection
│   ├── sql__A.py     # LangChain agent setup
│   ├── requirements.txt
│   ├── README.md
│   └── Chinook.db    # Sample SQLite database
│
└── frontend/         # HTML frontend
    └── index.html    # Chat interface
```

## Setup

### Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
venv\Scripts\activate  # On Windows

# Install dependencies
pip install -r requirements.txt

# Create .env file with your Hugging Face token
echo HUGGINGFACEHUB_API_TOKEN=your_token_here > .env

# Run the backend
uvicorn app:app --reload
```

### Frontend

Simply open `frontend/index.html` in a web browser. The frontend connects to the backend at `http://localhost:8000`.

## Features

- Natural language to SQL query conversion
- Interactive chat interface
- Database schema viewer with column types and primary keys
- Support for SQLite databases (Chinook sample database included)

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Health check |
| `/health` | GET | Database connection status |
| `/query` | POST | Execute natural language query |
| `/tables` | GET | List all tables in database |
| `/table-schema/{table}` | GET | Get table schema with columns |

## Tech Stack

- **Backend**: FastAPI, LangChain, Hugging Face
- **Frontend**: Vanilla HTML/CSS/JavaScript
- **Database**: SQLite (Chinook)