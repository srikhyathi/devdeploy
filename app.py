from flask import Flask, jsonify

app = Flask(__name__)

# In-memory list of notes for Week 1
notes = [
    {"id": 1, "title": "Welcome to DevDeploy", "content": "First containerized Flask notes app."},
    {"id": 2, "title": "Week 1 Goal", "content": "Learn Git basics and write a clean Dockerfile."},
]


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Welcome to DevDeploy: Automated Multi-Stage Docker & CI/CD Pipeline Hub",
        "routes": ["/", "/notes", "/health"],
    })


@app.route("/notes", methods=["GET"])
def get_notes():
    return jsonify({"notes": notes})


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
