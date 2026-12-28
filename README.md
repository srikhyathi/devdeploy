# DevDeploy — Automated Multi-Stage Docker & CI/CD Pipeline Hub

A tiny Flask notes web app built for **Week 1 (Git Basics & Your First Dockerfile)** of the SkillMe DevOps / CI-CD Internship.

## Routes

| Method | Path | Description |
| :--- | :--- | :--- |
| `GET` | `/` | Returns a welcome message and available routes |
| `GET` | `/notes` | Returns the list of notes kept in memory |
| `GET` | `/health` | Returns `{"status": "ok"}` |

## Run Locally (without Docker)

```bash
python -m venv .venv
.venv\Scripts\activate      # Windows (PowerShell)
# source .venv/bin/activate # macOS / Linux

pip install -r requirements.txt
python app.py
```

Open in your browser:
- http://localhost:8000/
- http://localhost:8000/notes
- http://localhost:8000/health

## Build & Run with Docker

```bash
# Build the image
docker build -t devdeploy .

# Run the container (maps host port 8000 to container port 8000)
docker run -p 8000:8000 devdeploy

# Run in the background (detached) and view logs
docker run -d -p 8000:8000 --name devdeploy-app devdeploy
docker logs devdeploy-app

# Stop and remove the container
docker stop devdeploy-app && docker rm devdeploy-app
```

## Stretch Goal: Slim Base Image

This `Dockerfile` uses `python:3.12-slim` to keep the final image smaller than the full `python:3.12` image. Check the image size with:

```bash
docker images devdeploy
```
