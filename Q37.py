"""Q37: Find the second-largest distinct value in a list."""
numbers = [float(value) for value in input("Enter numbers separated by spaces: ").split()]
distinct_numbers = sorted(set(numbers), reverse=True)
if len(distinct_numbers) >= 2:
    print("Second-largest value:", distinct_numbers[1])
else:
    print("At least two distinct values are required.")
