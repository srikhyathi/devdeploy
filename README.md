# DevDeploy — Automated Multi-Stage Docker & CI/CD Pipeline Hub

A clean, containerized Flask notes web application built for **Week 1: Git Basics & Your First Dockerfile** of the SkillMe DevOps / CI-CD Internship.

---

## Project Architecture & Flow

```mermaid
flowchart LR
    A["Developer<br/>(app.py + requirements.txt)"] --> B["Git & GitHub<br/>(srikhyathi/devdeploy)"]
    B --> C["Docker Build<br/>(python:3.12-slim)"]
    C --> D["Docker Image<br/>(devdeploy)"]
    D --> E["Running Container<br/>(0.0.0.0:8000)"]
    E --> F["GET /<br/>Welcome Message"]
    E --> G["GET /notes<br/>In-Memory Notes"]
    E --> H["GET /health<br/>status: ok"]
```

---

## API Routes

| Method | Endpoint | Response | Description |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | `200 OK` JSON | Welcome message & list of available routes |
| `GET` | `/notes` | `200 OK` JSON | Returns the in-memory list of notes |
| `GET` | `/health` | `200 OK` JSON | Returns `{"status": "ok"}` |

---

## Quick Start (For Anyone Running This Repo)

> **Note:** `localhost:8000` always points to **your own computer** after you start the app. A live public URL will be added in **Week 4 (Auto-Deploy to the Cloud)**.

```bash
git clone https://github.com/srikhyathi/devdeploy.git
cd devdeploy
```

---

## Run Locally (Without Docker)

```bash
# 1. Create and activate a virtual environment
python -m venv .venv
.venv\Scripts\activate       # Windows (PowerShell)
# source .venv/bin/activate  # macOS / Linux

# 2. Install dependencies
pip install -r requirements.txt

# 3. Start the Flask server
python app.py
```

Open in your browser:
- http://localhost:8000/
- http://localhost:8000/notes
- http://localhost:8000/health

---

## Build & Run with Docker

```bash
# 1. Build the Docker image
docker build -t devdeploy .

# 2. Run the container (foreground)
docker run -p 8000:8000 devdeploy

# 3. Run in the background (detached) and check logs
docker run -d -p 8000:8000 --name devdeploy-app devdeploy
docker logs devdeploy-app

# 4. Stop and remove the container
docker stop devdeploy-app && docker rm devdeploy-app
```

---

## Stretch Goal: Slim Base Image

This project's `Dockerfile` uses `python:3.12-slim` instead of the full `python:3.12` image and copies `requirements.txt` before `app.py` to leverage Docker layer caching for faster rebuilds.

Compare image sizes with:

```bash
docker images devdeploy
```

---

## Project Structure

```text
devdeploy/
├── app.py              # Flask web app (/, /notes, /health)
├── requirements.txt    # Pinned Python dependencies (Flask)
├── Dockerfile          # Slim container definition (python:3.12-slim)
├── .dockerignore       # Excludes unnecessary files from build context
├── .gitignore          # Excludes venv, cache, and secrets from Git
└── README.md           # Documentation & architecture flowchart
```
