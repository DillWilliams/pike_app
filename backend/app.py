import os
from flask import Flask, request, jsonify, send_from_directory
from database import init_db, add_attendance

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")

app = Flask(__name__)

# Make sure DB and tables exist
init_db()


# ---------- STATIC FILE ROUTES (HTML / CSS / JS) ----------

@app.route("/")
def index():
    return send_from_directory(FRONTEND_DIR, "index.html")


@app.route("/dashboard")
def dashboard():
    return send_from_directory(FRONTEND_DIR, "dashboard.html")


@app.route("/events")
def events_page():
    return send_from_directory(FRONTEND_DIR, "events.html")


@app.route("/points")
def points_page():
    return send_from_directory(FRONTEND_DIR, "points.html")


@app.route("/attendance-page")
def attendance_page():
    # HTML page for attendance form
    return send_from_directory(FRONTEND_DIR, "attendance.html")


@app.route("/css/<path:filename>")
def css_files(filename):
    return send_from_directory(os.path.join(FRONTEND_DIR, "css"), filename)


@app.route("/js/<path:filename>")
def js_files(filename):
    return send_from_directory(os.path.join(FRONTEND_DIR, "js"), filename)


# ---------- API ROUTES ----------

@app.route("/attendance", methods=["POST"])
def attendance_api():
    data = request.get_json() or request.form
    first = (data.get("first") or "").strip()
    last = (data.get("last") or "").strip()

    if not first or not last:
        return jsonify({"message": "First and last name are required."}), 400

    # default event_id = 1
    add_attendance(first, last, event_id=1)

    return jsonify({"message": f"Attendance recorded for {first} {last}"}), 201


@app.route("/test")
def test():
    return jsonify({"message": "Backend running"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)