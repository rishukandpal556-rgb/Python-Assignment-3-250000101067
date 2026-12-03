"""Q02: Count vowels in a string."""
text = input("Enter a string: ")
vowel_count = sum(1 for char in text.lower() if char in "aeiou")
print("Number of vowels:", vowel_count)
