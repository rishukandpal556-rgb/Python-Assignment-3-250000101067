"""Q19: Display the frequency of each character."""
text = input("Enter a string: ")
frequencies = {}
for char in text:
    frequencies[char] = frequencies.get(char, 0) + 1
for char, count in frequencies.items():
    label = repr(char)
    print(f"{label}: {count}")
