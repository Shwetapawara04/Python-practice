def check_palindrome(text):
    text = text.lower().replace(" ", "")

    if text == text[::-1]:
        return True
    else:
        return False


value = input("Enter a word or number: ")

if check_palindrome(value):
    print("Yes! It is a Palindrome.")
else:
    print("No! It is not a Palindrome.")
