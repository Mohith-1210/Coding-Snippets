import string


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
