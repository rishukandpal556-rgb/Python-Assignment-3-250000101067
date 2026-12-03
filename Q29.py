"""Q29: Calculate the sum and average of list elements."""
numbers = [float(value) for value in input("Enter numbers separated by spaces: ").split()]
if numbers:
    total = sum(numbers)
    print("Sum:", total)
    print("Average:", total / len(numbers))
else:
    print("No numbers were entered.")
