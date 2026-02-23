"""
File storage with error handling for invalid data.
Req 5: Errors displayed in console, execution continues.
"""
import json
import os


def load_json(filepath, default=None):
    """
    Load JSON from file. On invalid data, print error and return default.
    Execution continues (Req 5).
    """
    if default is None:
        default = []
    if not os.path.exists(filepath):
        return default
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, list):
            print(f"[Error] Invalid data in {filepath}: expected list, got {type(data)}")
            return default
        return data
    except json.JSONDecodeError as e:
        print(f"[Error] Invalid JSON in {filepath}: {e}")
        return default
    except OSError as e:
        print(f"[Error] Cannot read {filepath}: {e}")
        return default


def save_json(filepath, data):
    """
    Save data as JSON. On error, print to console and continue.
    """
    try:
        os.makedirs(os.path.dirname(filepath) or ".", exist_ok=True)
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        return True
    except OSError as e:
        print(f"[Error] Cannot write {filepath}: {e}")
        return False
    except TypeError as e:
        print(f"[Error] Data not JSON serializable in {filepath}: {e}")
        return False
