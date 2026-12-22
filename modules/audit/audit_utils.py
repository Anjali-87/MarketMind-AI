from datetime import datetime
import json
import os


def get_timestamp():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def save_json(data, filename):
    os.makedirs("logs", exist_ok=True)

    filepath = os.path.join("logs", filename)

    with open(filepath, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

    return filepath


def read_json(filename):
    filepath = os.path.join("logs", filename)

    if not os.path.exists(filepath):
        return []

    with open(filepath, "r", encoding="utf-8") as file:
        return json.load(file)