"""Q50: Perform common set operations on two sets."""
first = {int(value) for value in input("Enter first-set integers separated by spaces: ").split()}
second = {int(value) for value in input("Enter second-set integers separated by spaces: ").split()}
print("Union:", first | second)
print("Intersection:", first & second)
print("Difference (first - second):", first - second)
print("Symmetric difference:", first ^ second)
