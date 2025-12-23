from flask import Flask, render_template, request
from datetime import datetime

app = Flask(__name__)

# Mock rooms (Building 1 only) - No admin floor
ROOMS = [
    # Biology labs (0400 range)
    {"id": "0401", "building": "Building 1", "floor": 0, "status": "Available", "type": "Lab (Biology)"},
    {"id": "0403", "building": "Building 1", "floor": 0, "status": "Occupied",  "type": "Lab (Biology)"},
    {"id": "0407", "building": "Building 1", "floor": 0, "status": "Available", "type": "Lab (Biology)"},

    # First floor classrooms (1200–1500)
    {"id": "1201", "building": "Building 1", "floor": 1, "status": "Available", "type": "Classroom"},
    {"id": "1210", "building": "Building 1", "floor": 1, "status": "Occupied",  "type": "Classroom"},
    {"id": "1220", "building": "Building 1", "floor": 1, "status": "Available", "type": "Classroom"},
    {"id": "1305", "building": "Building 1", "floor": 1, "status": "Occupied",  "type": "Classroom"},
    {"id": "1412", "building": "Building 1", "floor": 1, "status": "Available", "type": "Classroom"},
    {"id": "1502", "building": "Building 1", "floor": 1, "status": "Occupied",  "type": "Classroom"},
]

ISSUE_TYPES = [
    "Projector not working",
    "Broken chairs",
    "AC too cold/hot",
    "Room needs cleaning",
    "Whiteboard markers missing",
    "Other"
]

# In-memory comments per room_id
# Each comment = {"issue": "...", "details": "...", "time": "..."}
COMMENTS = {
    "0401": [
        {"issue": "Room needs cleaning", "details": "Lab tables need cleaning after last session.", "time": "2025-12-23 18:00"},
        {"issue": "Other", "details": "Microscope #3 is not turning on.", "time": "2025-12-23 18:10"}
    ],
    "1220": [
        {"issue": "Projector not working", "details": "No signal on HDMI.", "time": "2025-12-23 18:15"}
    ]
}

@app.route("/")
def rooms():
    return render_template("rooms.html", rooms=ROOMS)

@app.route("/room/<room_id>", methods=["GET", "POST"])
def room_detail(room_id):
    room = next((r for r in ROOMS if r["id"] == room_id), None)
    if room is None:
        return "Room not found", 404

    error = None

    if request.method == "POST":
        issue = (request.form.get("issue") or "").strip()
        details = (request.form.get("details") or "").strip()

        if issue not in ISSUE_TYPES:
            error = "Invalid issue type."
        elif issue == "Other" and len(details) < 5:
            error = "Please describe the issue (at least 5 characters) when selecting Other."
        else:
            now = datetime.now().strftime("%Y-%m-%d %H:%M")
            COMMENTS.setdefault(room_id, []).insert(0, {
                "issue": issue,
                "details": details,
                "time": now
            })

    room_comments = COMMENTS.get(room_id, [])

    return render_template(
        "room_detail.html",
        room=room,
        issue_types=ISSUE_TYPES,
        comments=room_comments,
        error=error
    )

if __name__ == "__main__":
    app.run(debug=True)
