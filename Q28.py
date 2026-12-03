"""Q28: Find the largest and smallest values in a list."""
numbers = [float(value) for value in input("Enter numbers separated by spaces: ").split()]
if numbers:
    print("Largest:", max(numbers))
    print("Smallest:", min(numbers))
else:
    print("No numbers were entered.")
