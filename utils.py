# utils.py
import os
import json

def load_json_data(filename: str) -> list:
    """Load data from JSON file, return empty list if file doesn't exist."""
    if not os.path.exists(filename):
        return []
    with open(filename, "r") as file:
        return json.load(file)

def save_json_data(filename: str, data: list) -> None:
    """Save data to JSON file."""
    with open(filename, "w") as file:
        json.dump(data, file, indent=2)

def get_next_id(id_file: str) -> int:
    """Get the next available ID from the ID tracking file."""
    if not os.path.exists(id_file):
        return 1
    with open(id_file, "r") as f:
        ids = [int(x.strip()) for x in f.readlines() if x.strip().isdigit()]
    return max(ids) + 1 if ids else 1

def save_id(id_file: str, new_id: int) -> None:
    """Save a new ID to the tracking file."""
    with open(id_file, "a") as f:
        f.write(f"{new_id}\n")
