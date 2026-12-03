"""Q35: Sort numbers in ascending and descending order."""
numbers = [float(value) for value in input("Enter numbers separated by spaces: ").split()]
print("Ascending:", sorted(numbers))
print("Descending:", sorted(numbers, reverse=True))
