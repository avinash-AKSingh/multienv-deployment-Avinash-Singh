import os
from flask import Flask, jsonify, request

app = Flask(__name__)
tickets = []

@app.get("/health")
def health():
    return jsonify({"status": "ok", "env": os.getenv("APP_ENV", "development")})

@app.get("/tickets")
def list_tickets():
    return jsonify({"env": os.getenv("APP_ENV", "development"), "tickets": tickets})

@app.post("/tickets")
def create_ticket():
    data = request.get_json(force=True) or {}
    ticket = {
        "id": len(tickets) + 1,
        "title": data.get("title", "Untitled"),
        "env": os.getenv("APP_ENV", "development"),
    }
    tickets.append(ticket)
    return jsonify(ticket), 201

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 3001)))
