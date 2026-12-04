words = ["apple", "ant", "banana", "ball", "cat"]

grouped_words = {}

for word in words:
    if word[0] in grouped_words:
        grouped_words[word[0]].append(word)
    else:
        grouped_words[word[0]] = [word]

print("Grouped words :", grouped_words)
