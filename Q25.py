"""Q25: Compare two strings without regard to case."""
first = input("Enter the first string: ")
second = input("Enter the second string: ")
if first.casefold() == second.casefold():
    print("The strings are equal, ignoring case.")
else:
    print("The strings are different.")
