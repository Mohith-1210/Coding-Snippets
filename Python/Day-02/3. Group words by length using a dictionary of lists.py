words = ["hi", "cat", "dog", "hello", "go"]

length_dict = {}

for word in words:
    if len(word) in length_dict:
        length_dict[len(word)].append(word)
    else:
        length_dict[len(word)] = [word]

print(length_dict)
