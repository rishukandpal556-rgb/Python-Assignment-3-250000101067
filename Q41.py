"""Q41: Demonstrate list slicing with several index ranges."""
values = input("Enter list elements separated by spaces: ").split()
print("Original list:", values)
print("First three:", values[:3])
print("From index 2 onward:", values[2:])
print("Indices 1 through 4:", values[1:5])
print("Every second element:", values[::2])
print("Reversed using slicing:", values[::-1])
