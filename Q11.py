"""Q11: Count occurrences of a character in a string."""
text = input("Enter a string: ")
character = input("Enter the character to count: ")
if len(character) != 1:
    print("Please enter exactly one character.")
else:
    print("Occurrences:", text.count(character))
