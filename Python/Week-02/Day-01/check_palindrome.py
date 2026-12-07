String = input("Enter a string: ")

l = 0
r = len(String) - 1

while l < r:
    if String[l] == " ":
        l += 1
    elif String[r] == " ":
        r -= 1
    else:
        if String[l].lower() != String[r].lower():
            print("The string is not a palindrome.")
            break
        l += 1
        r -= 1
else:
    print("The string is a palindrome.")
