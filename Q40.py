"""Q40: Find common elements between two lists."""
first = input("Enter the first list elements separated by spaces: ").split()
second = input("Enter the second list elements separated by spaces: ").split()
common = list(dict.fromkeys(item for item in first if item in second))
print("Common elements:", common)
