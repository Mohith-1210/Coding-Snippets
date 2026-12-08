words = ["banana", "cat", "apple", "elephant", "dog"]

result = sorted(words, key=len)

for index, word in enumerate(result):
    print(f"{index + 1}. {word}")
