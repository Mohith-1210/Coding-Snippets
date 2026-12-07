word = "racecar"
word_lower = word.lower()

st = 0
end = len(word_lower) - 1

while st < end:
    if word_lower[st] != word_lower[end]:
        print("Not a palindrome")
        break
    st += 1
    end -= 1
else:
    print("Palindrome")
