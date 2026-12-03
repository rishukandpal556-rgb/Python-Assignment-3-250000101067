"""Q31: Insert an element at a specified list position."""
values = input("Enter list elements separated by spaces: ").split()
position = int(input(f"Enter an insertion position (0 to {len(values)}): "))
item = input("Enter the element to insert: ")
if 0 <= position <= len(values):
    values.insert(position, item)
    print("Updated list:", values)
else:
    print("Position is outside the list.")
