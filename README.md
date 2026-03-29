# FastAPI Advicer

A simple REST API built with FastAPI that stores and serves random pieces of advice.

## Tech Stack

- **FastAPI** - Web framework
- **SQLAlchemy** - ORM
- **PostgreSQL** - Database (via Supabase)
- **Pydantic** - Data validation

## Setup

1. Clone the repository and create a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create a `.env` file with your database URL:

```
DATABASE_URL=postgresql://user:password@host:5432/dbname
```

4. Run the server:

```bash
uvicorn main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.

## API Endpoints

### `POST /api/advice`

Create a new advice.

**Request body:**
```json
{
  "text": "Always be kind to others."
}
```

**Response:**
```json
{
  "id": 1,
  "text": "Always be kind to others."
}
```

### `GET /api/advice`

Get a random advice from the database.

**Response:**
```json
{
  "id": 3,
  "text": "Stay curious and never stop learning."
}
```

Returns `404` if no advices exist yet.

## API Docs

FastAPI auto-generates interactive docs at:

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`
