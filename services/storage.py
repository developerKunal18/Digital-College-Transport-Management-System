import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

FILES = {
    "buses": DATA_DIR / "buses.json",
    "drivers": DATA_DIR / "drivers.json",
    "routes": DATA_DIR / "routes.json",
    "students": DATA_DIR / "students.json",
    "allocations": DATA_DIR / "allocations.json",
    "payments": DATA_DIR / "payments.json"
}


def initialize_storage():
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    for path in FILES.values():
        if not path.exists():
            path.write_text("[]", encoding="utf-8")


def load_data(name):
    path = FILES[name]

    try:
        with path.open("r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, list):
            raise ValueError(
                f"{path.name} must contain a JSON list."
            )

        return data

    except json.JSONDecodeError as error:
        raise ValueError(
            f"Invalid JSON in {path.name}: {error}"
        ) from error


def save_data(name, data):
    path = FILES[name]

    with path.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def next_id(records):
    return max(
        (record["id"] for record in records),
        default=0
    ) + 1
