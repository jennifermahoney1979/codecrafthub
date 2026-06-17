from flask import Flask, request, jsonify, render_template
import json
import os
from datetime import date

app = Flask(__name__)

DATA_DIR = "data"
DATA_FILE = os.path.join(DATA_DIR, "courses.json")

ALLOWED_STATUSES = {"Not Started", "In Progress", "Completed"}


def ensure_data_file():
    os.makedirs(DATA_DIR, exist_ok=True)
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w") as f:
            json.dump([], f)


def load_courses():
    ensure_data_file()
    with open(DATA_FILE, "r") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []


def save_courses(courses):
    ensure_data_file()
    with open(DATA_FILE, "w") as f:
        json.dump(courses, f, indent=2)


def get_next_id(courses):
    if not courses:
        return 1
    return max(course["id"] for course in courses) + 1


def is_valid_date(date_str):
    try:
        date.fromisoformat(date_str)
        return True
    except Exception:
        return False


# ---------------------------
#        ROUTES
# ---------------------------

@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")


@app.route("/api/courses", methods=["GET"])
def list_courses():
    courses = load_courses()
    return jsonify(courses), 200


@app.route("/api/courses", methods=["POST"])
def create_course():
    data = request.get_json(force=True) or {}

    name = data.get("name")
    description = data.get("description", "")
    target_date = data.get("target_completion_date")
    status = data.get("status", "Not Started")

    errors = []

    if not name:
        errors.append("name is required")

    if not target_date or not is_valid_date(target_date):
        errors.append("target_completion_date must be in YYYY-MM-DD format")

    if status not in ALLOWED_STATUSES:
        errors.append(f"status must be one of {', '.join(ALLOWED_STATUSES)}")

    if errors:
        return jsonify({"errors": errors}), 400

    courses = load_courses()

    new_course = {
        "id": get_next_id(courses),
        "name": name,
        "description": description,
        "target_completion_date": target_date,
        "status": status
    }

    courses.append(new_course)
    save_courses(courses)

    return jsonify(new_course), 201


@app.route("/api/courses/<int:course_id>", methods=["GET"])
def get_course(course_id):
    courses = load_courses()
    course = next((c for c in courses if c["id"] == course_id), None)

    if not course:
        return jsonify({"error": "Course not found"}), 404

    return jsonify(course), 200


@app.route("/api/courses/<int:course_id>", methods=["PUT"])
def update_course(course_id):
    data = request.get_json(force=True) or {}
    courses = load_courses()

    idx = next((i for i, c in enumerate(courses) if c["id"] == course_id), None)
    if idx is None:
        return jsonify({"error": "Course not found"}), 404

    course = courses[idx]

    if "name" in data:
        if not data["name"]:
            return jsonify({"error": "name cannot be empty"}), 400
        course["name"] = data["name"]

    if "description" in data:
        course["description"] = data["description"]

    if "target_completion_date" in data:
        t = data["target_completion_date"]
        if not is_valid_date(t):
            return jsonify({"error": "target_completion_date must be in YYYY-MM-DD format"}), 400
        course["target_completion_date"] = t

    if "status" in data:
        s = data["status"]
        if s not in ALLOWED_STATUSES:
            return jsonify({"error": f"status must be one of {', '.join(ALLOWED_STATUSES)}"}), 400
        course["status"] = s

    courses[idx] = course
    save_courses(courses)

    return jsonify(course), 200


@app.route("/api/courses/<int:course_id>", methods=["DELETE"])
def delete_course(course_id):
    courses = load_courses()

    idx = next((i for i, c in enumerate(courses) if c["id"] == course_id), None)
    if idx is None:
        return jsonify({"error": "Course not found"}), 404

    removed = courses.pop(idx)
    save_courses(courses)

    return jsonify(removed), 200


if __name__ == "__main__":
    ensure_data_file()
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
