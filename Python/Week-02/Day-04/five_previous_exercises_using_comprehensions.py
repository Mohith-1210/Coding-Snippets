# 1. Remove duplicates using a set

numbers = [1, 2, 2, 3, 4, 4, 5]

unique_numbers = {num for num in numbers}

print(unique_numbers)

# 2. Invert a dictionary using a dictionary comprehension

data = {"a": 1, "b": 2, "c": 3}

inverted = {value: key for key, value in data.items()}

print(inverted)

# 3. Common Elements

list1 = [1, 2, 3, 4, 5]
list2 = [3, 4, 5, 6, 7]

common = {num for num in list1 if num in list2}

print(sorted(common))

# 4. Title-case a sentence

sentence = "python is an interesting language"

title_words = [word.title() for word in sentence.split()]

print(" ".join(title_words))

# 5. Count vowels

text = "Hello Python World"

vowels = [char for char in text if char.lower() in "aeiou"]
count = len(vowels)

print("Vowels:", vowels)
print("Vowel count:", count)
