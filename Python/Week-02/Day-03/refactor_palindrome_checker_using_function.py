def palindrome_checker(string):
    l = 0
    r = len(string) - 1
    while l < r:
        if string[l] == " ":
            l += 1
        elif string[r] == " ":
            r -= 1
        else:
            if string[l].lower() != string[r].lower():
                return False
            l += 1
            r -= 1
    return True


String = input("Enter a string: ")
palindrome = palindrome_checker(String)
if palindrome:
    print("The string is a palindrome.")
else:
    print("The string is not a palindrome.")
