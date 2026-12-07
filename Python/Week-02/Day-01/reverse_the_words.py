sentence = input("Enter a sentence: ")

words = sentence.split()
words.reverse()

reversed_sentence = " ".join(words)

print("Original sentence:", sentence)
print("Reversed sentence:", reversed_sentence)
