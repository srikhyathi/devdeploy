# DevDeploy: Automated Multi-Stage Docker & CI/CD Pipeline Hub

![Python](https://img.shields.io/badge/Python-3.12--slim-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.1-000000?logo=flask&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?logo=docker&logoColor=white)
![Port](https://img.shields.io/badge/Port-8000-2ea44f)

A lightweight, containerized **Flask Notes API** built with clean Git history and a slim Docker image.

---

## Architecture

```mermaid
flowchart LR
    Code["app.py<br/>Flask API"] --> Image["Docker Image<br/>python:3.12-slim"]
    Image --> Container["Container<br/>0.0.0.0:8000"]
    Container --> Root["GET /<br/>Welcome"]
    Container --> Notes["GET /notes<br/>Notes List"]
    Container --> Health["GET /health<br/>Health Check"]
```

---

## Endpoints

| Method | Route | Example Response |
| :--- | :--- | :--- |
| `GET` | `/` | `{"message": "Welcome to DevDeploy: ...", "routes": ["/", "/notes", "/health"]}` |
| `GET` | `/notes` | `{"notes": [{"id": 1, "title": "...", "content": "..."}]}` |
| `GET` | `/health` | `{"status": "ok"}` |

---

## Run with Docker

```bash
git clone https://github.com/srikhyathi/devdeploy.git
cd devdeploy

docker build -t devdeploy .
docker run -p 8000:8000 devdeploy
```

Check container logs:

```bash
docker run -d -p 8000:8000 --name devdeploy-app devdeploy
docker logs devdeploy-app
```

Stop & remove:

```bash
docker stop devdeploy-app && docker rm devdeploy-app
```

---

## Run Locally (Python)

```bash
python -m venv .venv
.venv\Scripts\activate      # Windows
# source .venv/bin/activate # macOS / Linux

pip install -r requirements.txt
python app.py
```

Open: `http://localhost:8000/` · `/notes` · `/health`

---

## Optimization

* Uses **`python:3.12-slim`** base image for a smaller footprint.
* Installs **`requirements.txt` before copying `app.py`** to leverage Docker layer caching.
* Check image size: `docker images devdeploy`

---

## Structure

```text
devdeploy/
├── app.py            # Flask routes (/, /notes, /health)
├── requirements.txt  # Pinned dependencies
├── Dockerfile        # Slim container image
├── .dockerignore     # Build context exclusions
├── .gitignore        # Git exclusions
└── README.md         # Documentation
```
