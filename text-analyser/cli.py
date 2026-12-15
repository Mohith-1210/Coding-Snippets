import argparse
import sys
from pathlib import Path

from analysis import (
    count_lines,
    count_words,
    extract_words,
    most_common,
    read_lines,
)


def main():
    """Run the text analyser and print its report."""
    parser = argparse.ArgumentParser(
        description="Count lines, words and common words in a text file."
    )

    parser.add_argument("path", help="Path to a text file")
    parser.add_argument(
        "--top", type=int, default=10, help="How many common words to show"
    )

    args = parser.parse_args()

    if args.top < 1:
        parser.error("--top must be 1 or more")

    try:
        path = Path(args.path)

        if not path.exists():
            sys.exit(f"Error: file not found: {args.path}")

        if not path.is_file():
            sys.exit(f"Error: not a file: {args.path}")

        lines = read_lines(path)

        if not any(line.strip() for line in lines):
            raise ValueError("file is empty")

    except UnicodeDecodeError:
        sys.exit("Error: file is not readable text")

    except FileNotFoundError as error:
        sys.exit(f"Error: {error}")

    except PermissionError:
        sys.exit("Error: Permission denied")

    except ValueError as error:
        sys.exit(f"Error: {error}")

    total_lines = count_lines(lines)

    words = extract_words(lines)
    counts = count_words(words)

    top_words = most_common(counts, args.top)

    print("Lines:", total_lines)
    print("Words:", len(words))

    print(f"Top {args.top} words:")

    for word, count in top_words:
        print(f"  {word:<10} {count}")


if __name__ == "__main__":
    main()
