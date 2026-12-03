"""Q20: Demonstrate format() and f-string formatting."""
name = input("Enter your name: ")
score = float(input("Enter your score: "))
print("Using format(): Hello, {}. Your score is {:.2f}.".format(name, score))
print(f"Using f-string: Hello, {name}. Your score is {score:.2f}.")
