import json
from pathlib import Path


student_profile = {
    "name": "Alex Morgan",
    "student_id": 1042,
    "courses": [
        {"name": "Python Basics", "grade": "A"},
        {"name": "Data Structures", "grade": "B+"},
    ],
}

profile_path = Path(__file__).with_name("student_profile.json")
with profile_path.open("w", encoding="utf-8") as file:
    json.dump(student_profile, file, indent=4)

with profile_path.open("r", encoding="utf-8") as file:
    loaded_profile = json.load(file)

print(json.dumps(loaded_profile, indent=4))