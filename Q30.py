"""Q30: Count even and odd elements in a list."""
numbers = [int(value) for value in input("Enter integers separated by spaces: ").split()]
even_count = sum(1 for number in numbers if number % 2 == 0)
odd_count = len(numbers) - even_count
print("Even elements:", even_count)
print("Odd elements:", odd_count)
