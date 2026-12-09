def group_words(words):
    group = {}

    for word in words:
        if word[0] in group:
            group[word[0]].append(word)
        else:
            group[word[0]] = [word]
    return group


words = ["apple", "ant", "banana", "ball", "cat"]
for key, value in group_words(words).items():
    print(f"{key} : {value}")
