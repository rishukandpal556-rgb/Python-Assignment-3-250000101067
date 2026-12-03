"""Q26: Create and display a list of ten numbers."""
numbers = [int(input(f"Enter number {index}: ")) for index in range(1, 11)]
print("List elements:")
for number in numbers:
    print(number)
