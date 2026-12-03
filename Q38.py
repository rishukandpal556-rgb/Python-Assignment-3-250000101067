"""Q38: Remove duplicates while preserving the original order."""
values = input("Enter list elements separated by spaces: ").split()
unique_values = list(dict.fromkeys(values))
print("List without duplicates:", unique_values)
