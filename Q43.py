"""Q43: Find the index of an element in a list."""
values = input("Enter list elements separated by spaces: ").split()
item = input("Enter the element to find: ")
if item in values:
    print("First index:", values.index(item))
else:
    print("Element not found.")
