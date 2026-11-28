def check_palindrome(text):
    if text == text[::-1]:
        return True
    return False

word = input("Enter a word: ")

if check_palindrome(word.lower()):
    print("Palindrome")
else:
    print("Not a Palindrome")
