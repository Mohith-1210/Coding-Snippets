import argparse

parser = argparse.ArgumentParser(
    description="A simple file analyser that counts the number of lines in a given text file."
)
parser.add_argument("filename", help="Name of the text file to analyse")

args = parser.parse_args()

line_count = 0
with open(args.filename, "r") as file:
    for line in file:
        line_count += 1
print()
print(f"The file '{args.filename}' has {line_count} lines.")
print()

# Future features:
# 1. Count the total number of words.
# 2. Count the total number of characters.
# 3. Count the number of blank lines.
# 4. Find the most frequently used word.
# 5. Display the longest word in the file.
