import csv
from pathlib import Path

FIELDS = ["id", "name", "age", "grade"]

def read_records(filename):
    path = Path(filename)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {filename}")
    with path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != FIELDS:
            raise ValueError(f"CSV columns must be: {', '.join(FIELDS)}")
        records = []
        for line, row in enumerate(reader, start=2):
            try:
                item = {"id": int(row["id"]), "name": row["name"].strip(),
                        "age": int(row["age"]), "grade": float(row["grade"])}
            except (TypeError, ValueError):
                raise ValueError(f"Invalid data on line {line}")
            if not item["name"] or item["age"] < 0 or not 0 <= item["grade"] <= 100:
                raise ValueError(f"Invalid data on line {line}")
            records.append(item)
    return records

def write_records(filename, records):
    with Path(filename).open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(records)

def search_records(records, name):
    q = name.casefold()
    return [r for r in records if q in r["name"].casefold()]

def filter_records(records, min_grade):
    if not 0 <= min_grade <= 100:
        raise ValueError("Minimum grade must be between 0 and 100")
    return [r for r in records if r["grade"] >= min_grade]

def calculate_stats(records):
    if not records:
        raise ValueError("Cannot calculate statistics for an empty dataset")
    grades = [r["grade"] for r in records]
    return {"count": len(grades), "average": sum(grades) / len(grades),
            "highest": max(grades), "lowest": min(grades)}

def add_record(records, name, age, grade):
    name = name.strip()
    if not name:
        raise ValueError("Name cannot be empty")
    if age < 0:
        raise ValueError("Age cannot be negative")
    if not 0 <= grade <= 100:
        raise ValueError("Grade must be between 0 and 100")
    if any(r["name"].casefold() == name.casefold() for r in records):
        raise ValueError("A student with this name already exists")
    new_id = max((r["id"] for r in records), default=0) + 1
    return records + [{"id": new_id, "name": name, "age": age, "grade": float(grade)}]

def remove_record(records, record_id):
    result = [r for r in records if r["id"] != record_id]
    if len(result) == len(records):
        raise ValueError(f"No student found with ID {record_id}")
    return result
