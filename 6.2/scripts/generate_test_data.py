"""
Generate data files for testing the reservation system.
NOTE: The assignment text said "use files included" - we generate these ourselves.
"""
import json
import os
import sys

# Allow running from project root or from scripts/
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(ROOT, "data")


def ensure_data_dir():
    """Create data directory if it does not exist."""
    os.makedirs(DATA_DIR, exist_ok=True)


def write_json(filename, data):
    """Write JSON file; print errors and continue (Req 5)."""
    path = os.path.join(DATA_DIR, filename)
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        print(f"Written: {path}")
    except OSError as e:
        print(f"[Error] Cannot write {path}: {e}", file=sys.stderr)


def generate_hotels():
    """Generate valid hotels.json."""
    data = [
        {"id": "H1", "name": "Hotel Plaza", "rooms": {"101": False, "102": False}},
        {"id": "H2", "name": "Hotel Norte", "rooms": {"201": False, "202": True}},
    ]
    write_json("hotels.json", data)


def generate_customers():
    """Generate valid customers.json."""
    data = [
        {"id": "C1", "name": "Ana García", "email": "ana@example.com"},
        {"id": "C2", "name": "Luis López", "email": "luis@example.com"},
    ]
    write_json("customers.json", data)


def generate_reservations():
    """Generate valid reservations.json."""
    data = [
        {
            "id": "R1",
            "customer_id": "C1",
            "hotel_id": "H2",
            "room_id": "202",
            "status": "active",
        },
    ]
    write_json("reservations.json", data)


def main():
    """Generate all test data files."""
    ensure_data_dir()
    generate_hotels()
    generate_customers()
    generate_reservations()
    print("Test data generation complete.")


if __name__ == "__main__":
    main()
