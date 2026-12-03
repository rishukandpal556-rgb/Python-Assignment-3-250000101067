"""Q48: Demonstrate tuple concatenation, repetition, and slicing."""
first = tuple(input("Enter the first tuple items separated by spaces: ").split())
second = tuple(input("Enter the second tuple items separated by spaces: ").split())
print("Concatenation:", first + second)
print("First tuple repeated twice:", first * 2)
print("First tuple slice [1:]:", first[1:])
