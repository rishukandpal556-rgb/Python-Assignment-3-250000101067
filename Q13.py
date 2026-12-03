"""Q13: Check whether a string starts and ends with a character."""
text = input("Enter a string: ")
character = input("Enter one character to check: ")
if len(character) != 1:
    print("Please enter exactly one character.")
else:
    print("Starts with character:", text.startswith(character))
    print("Ends with character:", text.endswith(character))
