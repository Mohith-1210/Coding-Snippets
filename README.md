# Coding Snippets

Small Python exercises, DSA solutions and projects I build while learning backend software engineering.

I am following a 16-week plan (Nov 30, 2026 to Mar 21, 2027) and share my progress every Sunday.

## How to Run

Run commands from the repository root.

**Run an individual Python exercise:**

```bash
python "Python/Week-01/Day-01/1. Reverse a list.py"
```

**Run a DSA solution:**

```bash
g++ DSA/Week-02/3_sum.cpp -o solution
./solution
```

On Windows PowerShell, run the compiled program using:

```powershell
.\solution.exe
```

**Run the Text Analyser:**

```bash
python text-analyser/analyser.py text-analyser/sample.txt
```

## Folder Structure

```text
Coding-Snippets/
│
├── DSA/
│   ├── Week-01/
│   └── Week-02/
│
├── Python/
│   ├── Week-01/
│   │   ├── Day-01/
│   │   ├── Day-02/
│   │   ├── Day-03/
│   │   ├── Day-04/
│   │   ├── Day-05/
│   │   └── Week-01-revision/
│   │
│   └── Week-02/
│       ├── Day-01/
│       ├── Day-02/
│       ├── Day-03/
│       └── Day-04/
│
├── text-analyser/
│   ├── analyser.py
│   ├── test_analyser.py
│   ├── sample.txt
│   ├── empty.txt
│   └── one_line.txt
│
└── README.md
```

## DSA

C++ solutions to Data Structures and Algorithms problems, organized by week.

### Week 1

| # | Problem | File | What it does |
|---|---|---|---|
| 1 | Contains Duplicate | `DSA/Week-01/contains_duplicate.cpp` | Checks whether an array contains duplicate elements |
| 2 | Group Anagrams | `DSA/Week-01/group_anagrams` | Groups words that are anagrams |
| 3 | Longest Consecutive Sequence | `DSA/Week-01/longest_consecutive_sequence` | Finds the longest consecutive number sequence |
| 4 | Move Zeroes | `DSA/Week-01/move_zeroes.cpp` | Moves zeroes to the end while maintaining the order of other elements |
| 5 | Product of Array Except Self | `DSA/Week-01/product_of_array_except_self.cpp` | Calculates products excluding the current element |
| 6 | Two Sum | `DSA/Week-01/two_sum.cpp` | Finds two elements that add up to a target |
| 7 | Valid Anagram | `DSA/Week-01/valid_anagram.cpp` | Checks whether two strings are anagrams |

### Week 2

| # | Problem | File | What it does |
|---|---|---|---|
| 1 | 3Sum | `DSA/Week-02/3_sum.cpp` | Finds unique triplets whose sum is zero |
| 2 | Best Time to Buy and Sell Stock | `DSA/Week-02/best_time_to_buy_and_sell_stock.cpp` | Finds the maximum profit from one buy and one sell |
| 3 | Container With Most Water | `DSA/Week-02/container_with_most_water.cpp` | Finds the maximum water a container can hold |
| 4 | Longest Substring Without Repeating Characters | `DSA/Week-02/longest_substring_without_repeating_characters.cpp` | Finds the longest substring without repeated characters |
| 5 | Maximum Subarray Sum | `DSA/Week-02/maximum_subarray_sum.cpp` | Finds the maximum sum of a contiguous subarray |
| 6 | Subarray Sum Equals K | `DSA/Week-02/subarray_sum_equals_k.cpp` | Counts subarrays whose sum equals a target |
| 7 | Valid Palindrome | `DSA/Week-02/valid_palindrome.cpp` | Checks whether a string is a palindrome |

## Python Exercises

Python exercises covering fundamentals, data structures, problem-solving and programming techniques.

### Week 1

| Day | Topic | File | What it does |
|---|---|---|---|
| 1 | Lists | `Python/Week-01/Day-01/1. Reverse a list.py` | Reverses a list |
| 1 | Lists | `Python/Week-01/Day-01/2. Remove Duplicates keeping the same order.py` | Removes duplicates while preserving order |
| 1 | Lists | `Python/Week-01/Day-01/3. Rotate list.py` | Rotates a list |
| 1 | Lists | `Python/Week-01/Day-01/4. Second largest element.py` | Finds the second largest element |
| 2 | Sets | `Python/Week-01/Day-02/1. Remove duplicates using a set.py` | Removes duplicates using a set |
| 2 | Dictionaries | `Python/Week-01/Day-02/2. Frequency counter using a dictionary.py` | Counts element frequencies |
| 2 | Dictionaries | `Python/Week-01/Day-02/3. Group words by length using a dictionary of lists.py` | Groups words based on their length |
| 2 | Dictionaries | `Python/Week-01/Day-02/4. Invert a dictionary.py` | Swaps dictionary keys and values |
| 3 | Copying | `Python/Week-01/Day-03/1. Demonstrate the alias bug.py` | Demonstrates the aliasing problem |
| 3 | Copying | `Python/Week-01/Day-03/2. Fix the alias bug using copy().py` | Fixes aliasing using copy() |
| 3 | Copying | `Python/Week-01/Day-03/3. Demonstrate shallow copy vs deep copy.py` | Demonstrates shallow and deep copying |
| 4 | Sorting | `Python/Week-01/Day-04/1. Student records sorting.py` | Sorts student records |
| 5 | Problem Solving | `Python/Week-01/Day-05/1. Two Sum.py` | Finds two numbers that add up to a target |
| 5 | Problem Solving | `Python/Week-01/Day-05/2. Even Odd Counter.py` | Counts even and odd numbers |
| 5 | Problem Solving | `Python/Week-01/Day-05/3. Maximum Minimum.py` | Finds maximum and minimum values |
| 5 | Problem Solving | `Python/Week-01/Day-05/4. Word Counter.py` | Counts words in a string |
| 5 | Problem Solving | `Python/Week-01/Day-05/5. Palindrome Checker.py` | Checks whether a string is a palindrome |
| 5 | Problem Solving | `Python/Week-01/Day-05/6. Common Elements.py` | Finds common elements between lists |
| 5 | Problem Solving | `Python/Week-01/Day-05/7. Dictionary Merge.py` | Merges two dictionaries |
| 5 | Problem Solving | `Python/Week-01/Day-05/8. Sort by Length.py` | Sorts words by their length |
| 5 | Problem Solving | `Python/Week-01/Day-05/9. Student Marks.py` | Manages student marks |
| 5 | Problem Solving | `Python/Week-01/Day-05/10. Group Words.py` | Groups words based on a condition |

### Week 2

| Day | Topic | File | What it does |
|---|---|---|---|
| 1 | Strings | `Python/Week-02/Day-01/check_palindrome.py` | Checks whether a string is a palindrome |
| 1 | Strings | `Python/Week-02/Day-01/clean_messy_input.py` | Cleans messy text input |
| 1 | Strings | `Python/Week-02/Day-01/count_vowels.py` | Counts vowels in a string |
| 1 | Strings | `Python/Week-02/Day-01/reverse_the_words.py` | Reverses the words in a sentence |
| 1 | Strings | `Python/Week-02/Day-01/title-case_a_sentence.py` | Converts a sentence to title case |
| 2 | Looping Techniques | `Python/Week-02/Day-02/even_and_odd_counter_using_enumerate.py` | Counts even and odd numbers using enumerate |
| 2 | Looping Techniques | `Python/Week-02/Day-02/looping_using_zip.py` | Iterates through multiple sequences using zip |
| 2 | Looping Techniques | `Python/Week-02/Day-02/reverse_a_list_using_reverses_and_enumerate.py` | Reverses a list using reversed and enumerate |
| 2 | Sorting | `Python/Week-02/Day-02/sort_words_by_length_using_sorted_and_enumerate.py` | Sorts words by length using sorted and enumerate |
| 2 | Sorting | `Python/Week-02/Day-02/sorting_using_sorted_and_reversed.py` | Demonstrates sorted and reversed |
| 2 | Looping Techniques | `Python/Week-02/Day-02/student_marks_report_using_zip.py` | Generates a student marks report using zip |
| 3 | Functions | `Python/Week-02/Day-03/refactor_common_elements_using_function.py` | Refactors common elements logic into a function |
| 3 | Functions | `Python/Week-02/Day-03/refactor_group_words_using_function.py` | Refactors word grouping logic into a function |
| 3 | Functions | `Python/Week-02/Day-03/refactor_palindrome_checker_using_function.py` | Refactors palindrome checking into a function |
| 4 | Comprehensions | `Python/Week-02/Day-04/five_previous_exercises_using_comprehensions.py` | Rewrites five previous exercises using comprehensions |

## Projects

| Project | Topics | What it does |
|---|---|---|
| Text Analyser | argparse, file handling, functions, dictionaries, sorting, input validation, assertions | Analyses a text file, counts lines and words, and displays the most common words |

## Progress

- **DSA – Week 1:** Arrays, hashing and basic problem-solving.
- **DSA – Week 2:** Two pointers, sliding window, prefix sums and array techniques.
- **Python – Week 1:** Lists, tuples, sets, dictionaries, slicing, copying and sorting records.
- **Python – Week 2:** String operations, looping techniques, functions and comprehensions.
- **Project:** Text Analyser – file handling, command-line arguments, input validation and basic testing.
