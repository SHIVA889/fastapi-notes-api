# Notes API

A production-structured, asynchronous REST API built with **FastAPI**, **PostgreSQL**, **SQLAlchemy 2.0**, and **JWT Authentication**. Designed with a clean layered architecture (`routers` → `services` → `repositories` → `models`), user-level data isolation, dynamic query filtering, pagination, and full Docker support.


## Tech Stack

- **Framework:** FastAPI (Python 3.13)
- **Database:** PostgreSQL 16 (`asyncpg` driver)
- **ORM & Migrations:** SQLAlchemy 2.0 (Async) & Alembic
- **Validation:** Pydantic v2 & `pydantic-settings`
- **Authentication:** OAuth2 Password Flow, JWT (`PyJWT`), Argon2 Password Hashing (`pwdlib`)
- **Containerization:** Docker & Docker Compose

---

## Project Structure

```text
notes_api/
├── alembic/                 # Database migration scripts
├── app/
│   ├── api/
│   │   └── deps.py          # OAuth2 & JWT current-user dependency
│   ├── core/
│   │   ├── config.py        # Environment settings via Pydantic
│   │   └── security.py      # Password hashing & JWT token utilities
│   ├── db/
│   │   ├── base.py          # SQLAlchemy DeclarativeBase
│   │   |── session.py        # Async engine & session generator
|   |   |--- redis.py         # redis  
│   ├── models/
│   │   ├── note.py          # Note SQLAlchemy model
│   │   └── user.py          # User SQLAlchemy model
│   ├── repositories/
│   │   ├── notes.py         # Async database operations for notes
│   │   └── user.py          # Async database operations for users
│   ├── routers/
│   │   ├── auth.py          # Register & login endpoints
│   │   └── notes.py         # Protected CRUD, filter, & pagination endpoints
│   ├── schemas/
│   │   ├── auth.py          # Auth request/token schemas
│   │   └── note.py          # Note request, partial update, & response schemas
│   ├── services/
│   │   ├── auth.py          # Registration & credential verification logic
│   │   └── notes.py         # Note business rules & error handling
│   └── main.py              # FastAPI app initialization & router registration
├── .dockerignore
├── .env.example
├── .gitignore
├── alembic.ini
├── docker-compose.yml
├── Dockerfile
└── requirements.txt


```

```text
## Key Features

• User Authentication: Secure user registration and login using Argon2 password hashing and signed JWT Bearer tokens.
• Strict Ownership Isolation: Every note is linked to its creator via a UUID foreign key (user_id); users can only read, update, or delete their own notes.
• Partial Updates: PATCH /notes/{note_id} updates only the provided fields without overwriting untouched attributes.
• Query Filtering & Pagination: Filter notes by category and is_published, and paginate results with limit and offset.
• Database Migrations: Schema changes tracked and applied cleanly with async Alembic migrations.

Getting Started
1. Clone the Repository
git clone https://github.com<your-username>/notes-api.git
cd notes-api


2. Configure Environment Variables

Copy .env.example to .env and fill in your values:
bash
cp .env.example .env
Use code with caution.
Example .env variables:
env
DATABASE_URL=postgresql+asyncpg://postgres:password123@localhost:5432/notes_db
SECRET_KEY=your-super-secret-hex-key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRING_MINUTES=30
Use code with caution.

3. Run with Docker (Recommended)
Start both the FastAPI application and PostgreSQL 16 database with automatic Alembic migrations:
bash
docker compose up --build
Use code with caution.

4. Run Locally (Without Docker)

bash
python -m venv .venv
source .venv/bin/activate        # On Windows: .venv\Scripts\activate
pip install -r requirements.txt

alembic upgrade head
uvicorn app.main:app --reload
Use code with caution.
Once running, open the interactive Swagger UI documentation at:
• Swagger UI: http://127.0.0
• Health Check: http://127.0.0




API Endpoints


Health


Method	Endpoint	Description	Auth Required
GET
	/health	Check API server status	No


Authentication


Method	Endpoint	Description	Auth Required
POST
	/auth/register	Register a new user account	No
POST
	/auth/login	Authenticate and receive a JWT Bearer token	No


Notes


Method	Endpoint	Description	Auth Required
POST
	/notes/	Create a new note	Yes
GET
	/notes/	List user's notes (supports category, is_published, limit, offset)	Yes
GET
	/notes/{note_id}	Retrieve a single note by UUID	Yes
PATCH
	/notes/{note_id}	Partially update an existing note	Yes
DELETE
	/notes/{note_id}	Delete a note by UUID


```
