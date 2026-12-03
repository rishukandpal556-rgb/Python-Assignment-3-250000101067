"""Q49: Demonstrate tuple immutability and create a modified tuple."""
values = (10, 20, 30)
print("Original tuple:", values)
try:
    values[0] = 99
except TypeError as error:
    print("Tuple items cannot be assigned:", error)
modified = (99,) + values[1:]
print("New tuple made by concatenation:", modified)
