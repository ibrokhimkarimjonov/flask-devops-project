from flask import Flask, jsonify
import datetime
import os

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "message": "Flask DevOps Pipeline is running",
        "status": "ok",
        "timestamp": datetime.datetime.utcnow().isoformat() + "Z"
    })

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "service": "flask-devops-app",
        "version": "1.0.0"
    }), 200

@app.route("/info")
def info():
    return jsonify({
        "app": "CIS 4930 Cumulative Project",
        "tools": ["GitHub", "Jenkins", "Docker", "Flask"],
        "environment": os.environ.get("FLASK_ENV", "production")
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
