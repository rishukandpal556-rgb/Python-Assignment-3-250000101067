"""Q34: Remove an element at an index using pop()."""
values = input("Enter list elements separated by spaces: ").split()
if not values:
    print("The list is empty.")
else:
    index = int(input(f"Enter an index (0 to {len(values) - 1}): "))
    if 0 <= index < len(values):
        removed = values.pop(index)
        print("Removed element:", removed)
        print("Updated list:", values)
    else:
        print("Index is outside the list.")
