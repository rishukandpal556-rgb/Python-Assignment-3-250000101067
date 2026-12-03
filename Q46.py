"""Q46: Access tuple values with positive and negative indexes."""
languages = tuple(input("Enter tuple items separated by spaces: ").split())
if languages:
    print("Tuple:", languages)
    print("First item (positive index):", languages[0])
    print("Last item (negative index):", languages[-1])
else:
    print("The tuple is empty.")
