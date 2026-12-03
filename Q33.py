"""Q33: Remove an element from a list using remove()."""
values = input("Enter list elements separated by spaces: ").split()
item = input("Enter the element to remove: ")
if item in values:
    values.remove(item)
    print("Updated list:", values)
else:
    print("Element not found; list unchanged:", values)
