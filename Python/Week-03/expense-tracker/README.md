# Expense Tracker CLI

A command-line application for recording and managing daily expenses, built with modular Python (`argparse`, `dataclasses`, `pathlib`, `logging`, and JSON persistence).

## Features

- Four subcommands: `add`, `list`, `summary` (total spending and category-wise totals), and `delete`
- Persistent JSON storage (`expenses.json`) across runs
- Input validation for titles, amounts, and dates
- Error logging to a local log file
- Type-checked and formatted with Pyright, Ruff, and `uv`

## Project Structure

- `cli.py` — `argparse` subcommands and CLI entry point
- `models.py` — `Expense` dataclass, type hints, and input validation (title, amount, date)
- `storage.py` — JSON read/write handling using `pathlib`
- `expenses.json` — Saved expense records

## Quick Start

```bash
git clone [https://github.com/Mohith-1210/Coding-Snippets.git](https://github.com/Mohith-1210/Coding-Snippets.git)
cd Coding-Snippets/<path-to-expense-tracker>
uv run python cli.py --help

# Add a new expense
uv run python cli.py add --title "Lunch" --amount 150 --category "Food" --date 2026-12-23

# List all expenses
uv run python cli.py list

# Show total spending and category-wise totals
uv run python cli.py summary

# Delete an expense
uv run python cli.py delete --id 1