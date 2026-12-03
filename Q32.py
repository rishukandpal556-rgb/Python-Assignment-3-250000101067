"""Q32: Append five elements to an existing list."""
values = input("Enter existing list elements separated by spaces: ").split()
for index in range(1, 6):
    values.append(input(f"Enter appended element {index}: "))
print("Updated list:", values)
