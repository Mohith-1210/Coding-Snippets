import json
from pathlib import Path

DATA_FILE = Path(__file__).parent / "expenses.json"


def load_expenses():
    """Read expenses from JSON file"""
    if not DATA_FILE.exists():
        return []

    with DATA_FILE.open("r", encoding="utf-8") as file:
        data = json.load(file)

    if not isinstance(data, dict) or not isinstance(data.get("expenses"), list):
        raise TypeError("Invalid expense data format.")

    return data["expenses"]


def save_expenses(expenses):
    """Save expenses in to the JSON file."""

    data = {"expenses": expenses}

    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)
