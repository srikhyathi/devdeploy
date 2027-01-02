# DevDeploy: Automated Multi-Stage Docker & CI/CD Pipeline Hub

![Python](https://img.shields.io/badge/Python-3.12--slim-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.1-000000?logo=flask&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16--alpine-4169E1?logo=postgresql&logoColor=white)
![Docker Compose](https://img.shields.io/badge/Docker%20Compose-Ready-2496ED?logo=docker&logoColor=white)
![Port](https://img.shields.io/badge/Port-8000-2ea44f)

A containerized **Flask Notes API + PostgreSQL** stack orchestrated with **Docker Compose**, persistent named volumes, startup retry logic, and health checks.

---

## Architecture

```mermaid
flowchart LR
    Client["Client<br/>(curl / Browser / Postman)"] -->|":8000"| App["app Service<br/>Flask API (python:3.12-slim)"]
    App -->|"Compose Network<br/>host: db:5432"| DB["db Service<br/>PostgreSQL 16-alpine"]
    DB --> Vol[("Named Volume<br/>postgres_data")]
    Env[".env<br/>(gitignored)"] -.->|"DATABASE_URL &<br/>POSTGRES_*"| App
    Env -.-> DB
```

---

## Services

| Service | Image / Build | Purpose |
| :--- | :--- | :--- |
| **`app`** | Built from `Dockerfile` (`python:3.12-slim`) | Flask REST API exposing `/`, `/notes` (`GET`/`POST`), and `/health`. Reads `DATABASE_URL`, auto-creates the `notes` table on startup with retry logic, and waits for `db` to be healthy. |
| **`db`** | `postgres:16-alpine` | PostgreSQL database storing notes persistently inside the named volume `postgres_data`, with a `pg_isready` healthcheck. |

---

## API Endpoints

| Method | Route | Description |
| :--- | :--- | :--- |
| `GET` | `/` | Welcome message and available routes |
| `GET` | `/notes` | Returns all notes stored in PostgreSQL |
| `POST` | `/notes` | Creates a new note (`{"title": "...", "content": "..."}`) |
| `GET` | `/health` | Returns `{"status": "ok"}` |

---

## Run with Docker Compose

### 1. Clone & configure environment

```bash
git clone https://github.com/srikhyathi/devdeploy.git
cd devdeploy

cp .env.example .env
# Edit .env with your own local password before starting
```

> **Security:** `.env` is listed in `.gitignore` and is **never** committed to Git. Only `.env.example` is tracked.

### 2. Start both services

```bash
docker compose up --build
```

*(Add `-d` to run in the background: `docker compose up --build -d`)*

### 3. Test creating & reading notes

```bash
# Create a note
curl -X POST http://localhost:8000/notes \
  -H "Content-Type: application/json" \
  -d '{"title":"First DB Note","content":"Saved in PostgreSQL!"}'

# Read all notes
curl http://localhost:8000/notes

# Health check
curl http://localhost:8000/health
```

### 4. Verify persistence across restarts

```bash
docker compose down
docker compose up -d
curl http://localhost:8000/notes   # Your note is still there!
```

### 5. Useful commands

```bash
docker compose logs app    # View Flask API logs
docker compose logs db     # View PostgreSQL logs
docker compose ps          # Check service health & ports
docker compose down        # Stop containers (KEEPS database volume)
docker compose down -v     # Stop containers AND DELETE database volume (wipes data!)
```

---

## Structure

```text
devdeploy/
├── app.py               # Flask API + PostgreSQL init & startup retries
├── requirements.txt     # Flask + psycopg2-binary
├── Dockerfile           # Slim container image (python:3.12-slim)
├── docker-compose.yml   # app + db services, named volume, healthcheck
├── .env.example         # Safe template for environment variables
├── .dockerignore        # Build context exclusions
├── .gitignore           # Excludes .env, venv, and cache files
└── README.md            # Documentation & architecture diagram
```
