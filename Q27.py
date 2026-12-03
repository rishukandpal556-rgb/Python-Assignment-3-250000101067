"""Q27: Access the first, last, and middle list elements."""
numbers = [int(value) for value in input("Enter list numbers separated by spaces: ").split()]
if numbers:
    print("First element:", numbers[0])
    print("Last element:", numbers[-1])
    print("Middle element:", numbers[len(numbers) // 2])
else:
    print("The list is empty.")
