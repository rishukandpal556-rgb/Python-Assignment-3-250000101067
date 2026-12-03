"""Q15: Replace a word in a sentence."""
sentence = input("Enter a sentence: ")
old_word = input("Word to replace: ")
new_word = input("Replacement word: ")
if not old_word:
    print("The word to replace cannot be empty.")
else:
    print("Updated sentence:", sentence.replace(old_word, new_word))
