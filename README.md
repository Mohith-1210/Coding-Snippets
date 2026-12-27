# Coding Snippets

A record of my learning journey toward becoming a backend software engineer. It holds Python exercises, C++ DSA solutions and small projects, following a 16-week plan (Nov 30, 2026 to Mar 21, 2027). I share progress every Sunday.

## How to Run

Run commands from the repository root.

**Python exercise:**

```bash
python Python/Week-01/Day-01/<file-name>.py
```

**DSA solution (C++):**

```bash
g++ DSA/Week-01/two-sum.cpp -o solution
./solution
```

On Windows PowerShell, run `.\solution.exe` instead of `./solution`.

**Text Analyser:**

```bash
python text-analyser/analyser.py text-analyser/sample.txt
```

**Expense Tracker:**

```bash
uv run --project expense-tracker expense-tracker/cli.py list
```

## DSA

C++ solutions to LeetCode problems, organized by week.

### Week 1: Arrays and Hashing

| # | Problem | File |
|---|---|---|
| 1 | Contains Duplicate | `contains-duplicate.cpp` |
| 2 | Group Anagrams | `group-anagrams.cpp` |
| 3 | Longest Consecutive Sequence | `longest-consecutive-sequence.cpp` |
| 4 | Move Zeroes | `move-zeroes.cpp` |
| 5 | Product of Array Except Self | `product-of-array-except-self.cpp` |
| 6 | Two Sum | `two-sum.cpp` |
| 7 | Valid Anagram | `valid-anagram.cpp` |

### Week 2: Two Pointers, Sliding Window and Subarrays

| # | Problem | File |
|---|---|---|
| 8 | 3Sum | `3-sum.cpp` |
| 9 | Best Time to Buy and Sell Stock | `best-time-to-buy-and-sell-stock.cpp` |
| 10 | Container With Most Water | `container-with-most-water.cpp` |
| 11 | Longest Substring Without Repeating Characters | `longest-substring-without-repeating-characters.cpp` |
| 12 | Maximum Subarray | `maximum-subarray-sum.cpp` |
| 13 | Subarray Sum Equals K | `subarray-sum-equals-k.cpp` |
| 14 | Valid Palindrome | `valid-palindrome.cpp` |

### Week 3: Binary Search

| # | Problem | File |
|---|---|---|
| 15 | Binary Search | `binary-search.cpp` |
| 16 | Find First and Last Position of Element in Sorted Array | `find-first-and-last-position-of-element-in-sorted-array.cpp` |
| 17 | Find Minimum in Rotated Sorted Array | `find-minimum-in-rotated-sorted-array.cpp` |
| 18 | Koko Eating Bananas | `koko-eating-bananas.cpp` |
| 19 | Merge Sorted Array | `merge-sorted-array.cpp` |
| 20 | Search in Rotated Sorted Array | `search-in-rotated-sorted-array.cpp` |
| 21 | Search Insert Position | `search-insertion-position.cpp` |

### Week 4: Linked Lists and Stacks

| # | Problem | File |
|---|---|---|
| 22 | Daily Temperatures | `daily-temperatures.cpp` |
| 23 | Linked List Cycle II | `linked-list-cycle-ii.cpp` |
| 24 | Linked List Cycle | `linked-list-cycle.cpp` |
| 25 | Merge Two Sorted Lists | `merge-two-sorted-lists.cpp` |
| 26 | Middle of the Linked List | `middle-of-the-linked-list.cpp` |
| 27 | Reverse Linked List | `reverse-linked-list.cpp` |
| 28 | Valid Parentheses | `valid-parentheses.cpp` |

## Python Exercises

### Week 1

- **Topics:** lists, tuples, sets, dictionaries, slicing, copying (shallow vs deep) and sorting records.
- **Problems solved:** reversing and rotating lists, removing duplicates, finding the second largest element, counting frequencies, grouping and inverting with dictionaries, the alias bug and how to fix it, sorting student records, and small problem-solving tasks such as Two Sum, palindromes and merging dictionaries.

### Week 2

- **Topics:** string methods, looping techniques (`enumerate`, `zip`, `sorted`, `reversed`), functions and comprehensions.
- **Problems solved:** cleaning messy text, counting vowels, reversing words, title-casing sentences, checking palindromes, generating reports with `zip`, and refactoring earlier exercises into functions and comprehensions.

### Week 3

- **Topics:** JSON storage, file handling with `pathlib`, input validation, error handling, logging, modules, dataclasses, type hints, and tooling with Pyright, Ruff and uv.
- **What I did:** learned these concepts and applied them by building and improving the Expense Tracker CLI.

## Developer Tools and SQL

### Week 4

- **Topics:** Git (init, add, commit, status, log, diff, `.gitignore`, branching, merging and pull requests), the Linux terminal (navigation, files, `grep`, `find`, environment variables and processes), and SQL (`SELECT`, `WHERE`, `ORDER BY`, aggregate functions with `GROUP BY`, and `JOIN`).
- **What I did:** practised Git on a practice repository with small, clear commits, branches and merges; wrote my own notes on Linux commands; and solved beginner SQL exercises on pgexercises, saving the queries in an `.sql` file. The files are in the `Week-04` folder.

## Projects

### Text Analyser

A command-line tool that reads a text file and reports the number of lines, the number of words and the most common words. The `--top N` option sets how many common words to show. It is built from small functions (read, clean, count, rank) and handles bad input: a missing file, a folder instead of a file, an empty file and a non-text file each give a clear error message instead of a crash. It includes assertion-based checks for its core functions.

**Skills practised:** argparse, file handling, functions, dictionaries, sorting, input validation, assertions.

### Expense Tracker CLI

A command-line application for recording and managing daily expenses. It supports four commands: `add`, `list`, `summary` (total spending and category-wise totals) and `delete`. Expenses are saved to a JSON file, so data stays available between runs. It is built with three modules (`cli.py`, `models.py`, `storage.py`), validates titles, amounts and dates, and records errors in a log file. See `expense-tracker/README.md` for full usage.

**Skills practised:** modular design, argparse subcommands, JSON storage, pathlib, dataclasses, type hints, logging, Pyright, Ruff, uv.

## Progress

- **DSA – Week 1:** Arrays, hashing and basic problem-solving.
- **DSA – Week 2:** Two pointers, sliding window, prefix sums and array techniques.
- **DSA – Week 3:** Binary search, rotated arrays, binary search on the answer and merging sorted arrays.
- **DSA – Week 4:** Linked lists (reversal, merging, cycle detection with slow and fast pointers) and the monotonic stack.
- **Python – Week 1:** Lists, tuples, sets, dictionaries, slicing, copying and sorting records.
- **Python – Week 2:** String operations, looping techniques, functions and comprehensions.
- **Python – Week 3:** JSON, file handling, input validation, error handling, logging, dataclasses and type hints.
- **Developer tools – Week 4:** Git workflows, the Linux terminal and introductory SQL.
- **Projects:** Text Analyser (file handling, command-line arguments, input validation, basic testing) and Expense Tracker CLI (modular design, JSON persistence, logging, static type checking).