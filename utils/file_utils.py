"""
utils/file_utils.py
Helper functions for file loaded, saving history, etc.
"""

import json
import os
from datetime import datetime

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load_json(rel_path: str) -> dict:
    """Load a JSON file from the project directory."""
    path = os.path.join(base_dir, rel_path)
    try:
        if os.path.exists(path):
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
    except Exception as e:
        print(f"Error loading {rel_path}: {e}")
    return {}


def save_json(data: dict, file_path: str) -> bool:
    """Save data dict to JSON."""
    try:
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
        return True
    except Exception as e:
        print(f"Error saving JSON to {file_path}: {e}")
        return False


def load_crops_db() -> dict:
    return load_json(os.path.join("data", "crops.json"))


def get_timestamp() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def get_filename_timestamp() -> str:
    return datetime.now().strftime("%Y%m%d_%H%M%S")


def save_history(record: dict):
    """Append analysis record to data/history.json."""
    data_dir = os.path.join(base_dir, "data")
    os.makedirs(data_dir, exist_ok=True)
    history_file = os.path.join(data_dir, "history.json")

    history = []
    if os.path.exists(history_file):
        try:
            with open(history_file, "r", encoding="utf-8") as f:
                history = json.load(f)
        except Exception:
            pass
    
    # Prepend new record
    history.insert(0, record)
    
    save_json(history, history_file)

def load_history() -> list:
    """Load past analysis history."""
    history_file = os.path.join("data", "history.json")
    return load_json(history_file) if isinstance(load_json(history_file), list) else []
