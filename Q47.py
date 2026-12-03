"""Q47: Count an element in a tuple with count()."""
values = tuple(input("Enter tuple elements separated by spaces: ").split())
item = input("Enter the element to count: ")
print("Occurrences:", values.count(item))
