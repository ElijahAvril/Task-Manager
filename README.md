# Task Manager API

A full-stack backend REST API for managing tasks with per-user authentication, built to explore production-grade backend patterns — from raw HTTP routes up through containerized cloud deployment with CI.

**🔗 Live demo:** `https://your-app-name.up.railway.app/docs` *(replace with your Railway URL)*
**📦 Repo:** `https://github.com/your-username/task-manager-api` *(replace with your repo URL)*

---

## Overview

This API lets authenticated users create, read, update, and delete their own tasks, with each user's data fully isolated from every other user's. It started as a way to learn FastAPI and grew into a project covering the full backend lifecycle: database design, authentication, caching, automated testing, containerization, and cloud deployment with continuous integration.

## Features

- **Full CRUD** on tasks — `GET`, `POST`, `PUT`, `PATCH`, `DELETE`, with correct HTTP status codes throughout
- **JWT authentication** — registration, login, and bcrypt password hashing
- **Per-user data isolation** — users can only see, edit, or delete their own tasks (verified with automated tests, not just assumed)
- **Redis caching** with a cache-aside pattern and correct invalidation on writes
- **PostgreSQL persistence** via SQLAlchemy ORM
- **Structured logging** and a global exception handler for clean, consistent error responses
- **Automated test suite** (`pytest`) covering CRUD behavior, auth flows, and cross-user access control
- **Containerized** with Docker and Docker Compose (API + Postgres + Redis as separate services)
- **CI pipeline** via GitHub Actions — every push runs the full test suite against a live, ephemeral Postgres/Redis
- **Deployed on Railway** — publicly reachable, real production environment

## Tech Stack

| Layer | Technology |
|---|---|
| API framework | FastAPI |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Caching | Redis |
| Auth | JWT (python-jose), bcrypt (passlib) |
| Testing | pytest, httpx |
| Containerization | Docker, Docker Compose |
| CI/CD | GitHub Actions |
| Hosting | Railway |

## API Endpoints

| Method | Endpoint | Description | Auth required |
|---|---|---|---|
| POST | `/register` | Create a new user account | No |
| POST | `/login` | Authenticate and receive a JWT | No |
| GET | `/tasks` | List the current user's tasks | Yes |
| POST | `/tasks` | Create a new task | Yes |
| GET | `/tasks/{id}` | Get a single task | Yes |
| PUT | `/tasks/{id}` | Replace a task | Yes |
| PATCH | `/tasks/{id}` | Partially update a task | Yes |
| DELETE | `/tasks/{id}` | Delete a task | Yes |

Full interactive documentation (Swagger UI) is available at `/docs` on both the live deployment and local runs.

## Architecture

```
Client
  │
  ▼
FastAPI (routes, validation, JWT auth)
  │
  ├──► Redis  (cache-aside for GET /tasks, invalidated on writes)
  │
  └──► PostgreSQL  (via SQLAlchemy ORM — persistent source of truth)
```

Each service (API, Postgres, Redis) runs as an independent container, both locally via Docker Compose and in production on Railway, communicating over an internal network rather than public endpoints.

## Running Locally

**Prerequisites:** Docker Desktop installed and running.

```bash
git clone https://github.com/your-username/task-manager-api.git
cd task-manager-api
cp .env.example .env   # then fill in your own SECRET_KEY
docker compose up --build
```

The API will be available at `http://localhost:8000/docs`.

To generate a `SECRET_KEY`:
```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

## Running Tests

```bash
pip install -r requirements.txt
pytest -v
```

Tests use an isolated SQLite database and spin up their own throwaway state per test — they don't touch your local Postgres/Redis instances at all, and are safe to run repeatedly.

## CI/CD

Every push to `main` triggers a GitHub Actions workflow that:
1. Spins up a fresh Ubuntu runner with an ephemeral Redis service container
2. Installs dependencies
3. Runs the full `pytest` suite

See [`.github/workflows/tests.yml`](.github/workflows/tests.yml).

## Project Structure

```
.
├── main.py               # Route definitions
├── models.py              # SQLAlchemy models (database tables)
├── database.py             # DB engine, session, connection setup
├── auth.py                # Password hashing, JWT creation/validation
├── cache.py                # Redis client and connection config
├── logging_config.py         # Logging setup
├── test_main.py             # Automated test suite
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── .github/workflows/tests.yml
```

## What This Project Demonstrates

Built end-to-end as a self-directed learning project covering:
- RESTful API design and correct HTTP semantics
- Relational database modeling and ORM usage
- Authentication/authorization and secure credential handling
- Caching strategy and cache invalidation
- Automated testing of both functionality and security properties (data isolation)
- Containerization and multi-service orchestration
- Cloud deployment and continuous integration

## License

MIT
