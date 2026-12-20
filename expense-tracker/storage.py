import json
from dataclasses import asdict, dataclass
from pathlib import Path

DATA_FILE = Path(__file__).parent / "expenses.json"


@dataclass
class Expense:
    id: int
    title: str
    amount: float
    category: str
    date: str
    note: str = ""


def load_expenses() -> list[Expense]:
    """Read expenses from the JSON file."""
    if not DATA_FILE.exists():
        return []

    with DATA_FILE.open("r", encoding="utf-8") as file:
        data = json.load(file)

    if not isinstance(data, dict) or not isinstance(data.get("expenses"), list):
        raise TypeError("Invalid expense data format.")

    if not all(isinstance(item, dict) for item in data["expenses"]):
        raise TypeError("Each expense must be a dictionary.")

    return [Expense(**item) for item in data["expenses"]]


def save_expenses(expenses: list[Expense]) -> None:
    """Save expenses to the JSON file."""
    data = {"expenses": [asdict(expense) for expense in expenses]}

    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)
