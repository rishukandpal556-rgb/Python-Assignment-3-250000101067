"""Q07: Count digits, alphabets, and special characters."""
text = input("Enter a string: ")
digits = sum(1 for char in text if char.isdigit())
alphabets = sum(1 for char in text if char.isalpha())
special = sum(1 for char in text if not char.isdigit() and not char.isalpha() and not char.isspace())
print("Digits:", digits)
print("Alphabets:", alphabets)
print("Special characters:", special)
