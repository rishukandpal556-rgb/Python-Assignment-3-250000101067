"""Q05: Check whether a string is a palindrome (ignoring case and spaces)."""
text = input("Enter a string: ")
normalized = "".join(char.lower() for char in text if not char.isspace())
if normalized == normalized[::-1]:
    print("Palindrome")
else:
    print("Not a palindrome")
