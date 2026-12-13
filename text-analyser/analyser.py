import argparse
import string
import sys
from pathlib import Path


def read_lines(path):
    """Read a file and return its lines."""
    with open(path, encoding="utf-8") as file:
        return file.read().splitlines()


def count_lines(lines):
    """Return the total number of lines."""
    return len(lines)


def extract_words(lines):
    """Extract lowercase words from lines."""
    words = []

    for line in lines:
        for word in line.lower().split():
            word = word.strip(string.punctuation)

            if word:
                words.append(word)

    return words


def count_words(words):
    """Return a dictionary containing each word's frequency."""
    count = {}

    for word in words:
        count[word] = count.get(word, 0) + 1

    return count


def most_common(count, n):
    """Return top n words sorted by frequency."""
    sorted_words = sorted(count.items(), key=lambda item: (-item[1], item[0]))

    return sorted_words[:n]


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

    path = Path(args.path)

    if not path.exists():
        sys.exit(f"Error: file not found: {args.path}")

    if not path.is_file():
        sys.exit(f"Error: not a file: {args.path}")

    try:
        lines = read_lines(path)
    except UnicodeDecodeError:
        sys.exit("Error: file is not readable text")

    if not any(line.strip() for line in lines):
        sys.exit("Error: file is empty")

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
