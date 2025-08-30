import os
import jwt
import datetime
from flask import Flask, request, jsonify
from flask_cors import CORS
from werkzeug.security import generate_password_hash, check_password_hash
import face_recognition

app = Flask(__name__)
CORS(app)
app.config['SECRET_KEY'] = 'your_jwt_secret'

# Dummy user database
users = {"user1": generate_password_hash("password1")}

# Register endpoint
@app.route("/register", methods=["POST"])
def register():
    data = request.json
    username = data.get("username")
    password = data.get("password")
    if username in users:
        return jsonify({"msg": "User exists"}), 400
    users[username] = generate_password_hash(password)
    return jsonify({"msg": "Registered!"})

# Login endpoint
@app.route("/login", methods=["POST"])
def login():
    data = request.json
    username = data.get("username")
    password = data.get("password")
    if username not in users or not check_password_hash(users[username], password):
        return jsonify({"msg": "Bad credentials"}), 401
    token = jwt.encode({
        'user': username,
        'exp': datetime.datetime.utcnow() + datetime.timedelta(hours=12)
    }, app.config['SECRET_KEY'], algorithm="HS256")
    return jsonify({"token": token})

# Attendance endpoint (secured)
@app.route("/mark_attendance", methods=["POST"])
def mark_attendance():
    token = request.headers.get("Authorization", "").replace("Bearer ", "")
    try:
        payload = jwt.decode(token, app.config['SECRET_KEY'], algorithms=["HS256"])
    except Exception:
        return jsonify({"msg": "Invalid token"}), 401
    data = request.json
    img_data = data.get("image_data")
    known_face_encodings = []  # Load faces from db in real app
    known_face_names = []      # Load names from db in real app
    # Demo: Accept any image, always "Student Name"
    return jsonify({"status": "success", "name": payload['user']})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, ssl_context="adhoc")
