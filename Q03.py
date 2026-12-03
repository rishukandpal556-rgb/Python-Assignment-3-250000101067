"""Q03: Count vowels and consonants in a string."""
text = input("Enter a string: ")
vowels = sum(1 for char in text.lower() if char in "aeiou")
consonants = sum(1 for char in text.lower() if char.isalpha() and char not in "aeiou")
print("Vowels:", vowels)
print("Consonants:", consonants)
