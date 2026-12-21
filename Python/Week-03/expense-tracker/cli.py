import argparse
import json
import logging
import sys
from datetime import date, datetime
from pathlib import Path

from models import Expense
from storage import load_expenses, save_expenses

# Configure logging
LOG_FILE = Path(__file__).parent / "expense_tracker.log"

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.ERROR,
    encoding="utf-8",
    format="%(asctime)s - %(levelname)s - %(message)s",
)

logger = logging.getLogger(__name__)


def add_expense(args: argparse.Namespace) -> None:
    """Add a new expense."""
    if not args.title.strip():
        raise ValueError("Title cannot be empty.")

    if args.amount <= 0:
        raise ValueError("Amount must be greater than zero.")

    expense_date = args.date or date.today().isoformat()

    try:
        datetime.strptime(expense_date, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Date must be in YYYY-MM-DD format.") from None

    expenses = load_expenses()

    new_id = max((expense.id for expense in expenses), default=0) + 1

    expense = Expense(
        id=new_id,
        title=args.title.strip(),
        amount=args.amount,
        category=args.category,
        date=expense_date,
        note=args.note,
    )

    expenses.append(expense)
    save_expenses(expenses)

    print(f"Expense added successfully! ID: {new_id}")


def list_expenses(args: argparse.Namespace) -> None:
    """Display all expenses."""
    expenses = load_expenses()

    if not expenses:
        print("No expenses found.")
        return

    print("\nYour Expenses")
    print("-" * 65)

    for expense in expenses:
        print(
            f"ID: {expense.id} | {expense.title} | "
            f"Rs.{expense.amount:.2f} | {expense.category} | "
            f"{expense.date}"
        )

    print("-" * 65)


def show_summary(args: argparse.Namespace) -> None:
    """Display total spending and category-wise spending."""
    expenses = load_expenses()

    if not expenses:
        print("No expenses to summarize.")
        return

    total: float = 0
    categories: dict[str, float] = {}

    for expense in expenses:
        amount = expense.amount
        category = expense.category

        total += amount
        categories[category] = categories.get(category, 0) + amount

    print("\nExpense Summary")
    print("-" * 30)

    print(f"Total expenses: Rs.{total:.2f}")

    print("\nCategory-wise spending:")

    for category, amount in sorted(categories.items()):
        print(f"{category}: Rs.{amount:.2f}")


def delete_expense(args: argparse.Namespace) -> None:
    """Delete an expense using its ID."""
    expenses = load_expenses()

    updated_expenses = [expense for expense in expenses if expense.id != args.id]

    if len(updated_expenses) == len(expenses):
        print(f"No expense found with ID {args.id}")
        return

    save_expenses(updated_expenses)

    print(f"Expense {args.id} deleted successfully!")


def main() -> None:
    """Parse commands and run the appropriate operation."""
    parser = argparse.ArgumentParser(
        description="A simple command-line expense tracker."
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    # Add command
    add_parser = subparsers.add_parser("add", help="Add a new expense")

    add_parser.add_argument("--title", required=True, help="Expense title")
    add_parser.add_argument("--amount", required=True, type=float, help="Amount spent")
    add_parser.add_argument("--category", required=True, help="Expense category")
    add_parser.add_argument("--date", help="Expense date in YYYY-MM-DD format")
    add_parser.add_argument("--note", default="", help="Additional note")

    # List command
    subparsers.add_parser("list", help="Display all expenses")

    # Summary command
    subparsers.add_parser("summary", help="Display spending summary")

    # Delete command
    delete_parser = subparsers.add_parser("delete", help="Delete an expense")
    delete_parser.add_argument(
        "--id", required=True, type=int, help="ID of the expense"
    )

    args = parser.parse_args()

    try:
        if args.command == "add":
            add_expense(args)

        elif args.command == "list":
            list_expenses(args)

        elif args.command == "summary":
            show_summary(args)

        elif args.command == "delete":
            delete_expense(args)

    except json.JSONDecodeError:
        logger.exception("Invalid JSON data in expenses.json")
        sys.exit("An error occurred. Check expense_tracker.log")

    except OSError:
        logger.exception("File operation failed")
        sys.exit("A file error occurred. Check expense_tracker.log")

    except (ValueError, TypeError):
        logger.exception("Invalid expense data or input")
        sys.exit("An error occurred. Check expense_tracker.log")


if __name__ == "__main__":
    main()
