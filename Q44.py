"""Q44: Compare direct list assignment with copy()."""
original = [10, 20, 30]
direct = original
copied = original.copy()
original.append(40)
print("Original after append:", original)
print("Direct assignment sees the change:", direct)
print("copy() keeps a separate list:", copied)
