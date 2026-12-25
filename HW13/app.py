import csv
import os
from flask import Flask, jsonify, request

app = Flask(__name__)

CSV_FILE = "students.csv"
FIELDNAMES = ["id", "first_name", "last_name", "age"]
ALLOWED_FIELDS = {"first_name", "last_name", "age"}


def ensure_csv_exists() -> None:
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
            writer.writeheader()


def load_students() -> list[dict]:
    ensure_csv_exists()
    students: list[dict] = []
    with open(CSV_FILE, mode="r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if not row or not row.get("id"):
                continue
            try:
                students.append({
                    "id": int(row["id"]),
                    "first_name": row["first_name"],
                    "last_name": row["last_name"],
                    "age": int(row["age"]),
                })
            except (ValueError, TypeError):
                continue
    return students


def save_students(students: list[dict]) -> None:
    with open(CSV_FILE, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        for student in students:
            writer.writerow({
                "id": student["id"],
                "first_name": student["first_name"],
                "last_name": student["last_name"],
                "age": student["age"],
            })


def get_next_id(students: list[dict]) -> int:
    if not students:
        return 1
    return max(student["id"] for student in students) + 1


def find_student_by_id(students: list[dict], student_id: int) -> dict | None:
    for student in students:
        if student["id"] == student_id:
            return student
    return None


def validate_payload(data: object, required_fields: set[str], allowed_fields: set[str]) -> tuple[bool, str]:
    if not isinstance(data, dict) or len(data) == 0:
        return False, "Must be infill and it must be JSON-object"

    unknown_fields = set(data.keys()) - allowed_fields
    if unknown_fields:
        return False, f"Unkown fields returned: {', '.join(sorted(unknown_fields))}"

    missing_fields = required_fields - set(data.keys())
    if missing_fields:
        return False, f"Absent required fields: {', '.join(sorted(missing_fields))}"

    if "first_name" in data:
        if not isinstance(data["first_name"], str) or not data["first_name"].strip():
            return False, "Field 'first_name' must be filled in"

    if "last_name" in data:
        if not isinstance(data["last_name"], str) or not data["last_name"].strip():
            return False, "Field 'last_name' must not be empty"

    if "age" in data:
        age = data["age"]
        if isinstance(age, bool) or not isinstance(age, int) or age <= 0:
            return False, "Field 'age' must be a whole number"

    return True, ""


@app.route("/students", methods=["GET"])
def get_students():
    last_name_param = request.args.get("last_name")
    students = load_students()

    if last_name_param is not None:
        matched = [
            s for s in students if s["last_name"].lower() == last_name_param.strip().lower()
        ]
        if not matched:
            return jsonify({"error": f"Students with lastname '{last_name_param}' didn't found"}), 404
        return jsonify(matched), 200

    return jsonify(students), 200


@app.route("/students/<int:student_id>", methods=["GET"])
def get_student_by_id(student_id: int):
    students = load_students()
    student = find_student_by_id(students, student_id)
    if student is None:
        return jsonify({"error": f"Student with id {student_id} didn't found"}), 404
    return jsonify(student), 200


@app.route("/students/lastname/<string:last_name>", methods=["GET"])
def get_students_by_lastname(last_name: str):
    students = load_students()
    matched = [
        s for s in students if s["last_name"].lower() == last_name.strip().lower()
    ]
    if not matched:
        return jsonify({"error": f"Student with lastname '{last_name}' didn't found"}), 404
    return jsonify(matched), 200


@app.route("/students", methods=["POST"])
def create_student():
    data = request.get_json(silent=True)
    is_valid, error_msg = validate_payload(
        data=data,
        required_fields={"first_name", "last_name", "age"},
        allowed_fields=ALLOWED_FIELDS,
    )
    if not is_valid:
        return jsonify({"error": error_msg}), 400

    students = load_students()
    new_student = {
        "id": get_next_id(students),
        "first_name": data["first_name"].strip(),
        "last_name": data["last_name"].strip(),
        "age": data["age"],
    }
    students.append(new_student)
    save_students(students)
    return jsonify(new_student), 201


@app.route("/students/<int:student_id>", methods=["PUT"])
def update_student_put(student_id: int):
    data = request.get_json(silent=True)
    is_valid, error_msg = validate_payload(
        data=data,
        required_fields={"first_name", "last_name", "age"},
        allowed_fields=ALLOWED_FIELDS,
    )
    if not is_valid:
        return jsonify({"error": error_msg}), 400

    students = load_students()
    student = find_student_by_id(students, student_id)
    if student is None:
        return jsonify({"error": f"Student whit id {student_id} didn't found"}), 404

    student["first_name"] = data["first_name"].strip()
    student["last_name"] = data["last_name"].strip()
    student["age"] = data["age"]
    save_students(students)
    return jsonify(student), 200


@app.route("/students/<int:student_id>", methods=["PATCH"])
def update_student_age_patch(student_id: int):
    data = request.get_json(silent=True)
    is_valid, error_msg = validate_payload(
        data=data,
        required_fields={"age"},
        allowed_fields={"age"},
    )
    if not is_valid:
        return jsonify({"error": error_msg}), 400

    students = load_students()
    student = find_student_by_id(students, student_id)
    if student is None:
        return jsonify({"error": f"Student with id {student_id} didn't found"}), 404

    student["age"] = data["age"]
    save_students(students)
    return jsonify(student), 200


@app.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id: int):
    students = load_students()
    student = find_student_by_id(students, student_id)
    if student is None:
        return jsonify({"error": f"Student with id {student_id} didn't found"}), 404

    remaining_students = [s for s in students if s["id"] != student_id]
    save_students(remaining_students)
    return jsonify({"message": f"Student with id {student_id} deleted"}), 200


if __name__ == "__main__":
    ensure_csv_exists()
    app.run(host="127.0.0.1", port=5000, debug=True)