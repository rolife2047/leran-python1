"""
Sets - Unordered Unique Collections

Sets store unique items with no duplicates, unordered.
"""

# Creating sets
fruits = {"apple", "banana", "orange"}
numbers = {1, 2, 3, 4, 5}
empty_set = set()  # Note: {} creates an empty dict, not set!

print("Fruits:", fruits)

# Sets automatically remove duplicates
duplicate_numbers = {1, 2, 2, 3, 3, 3, 4, 4}
print("With duplicates removed:", duplicate_numbers)

# Adding elements
fruits.add("grape")
print("\nAfter add:", fruits)

# Removing elements
fruits.remove("banana")  # Error if not found
print("After remove:", fruits)

fruits.discard("kiwi")  # No error if not found
print("After discard:", fruits)

# Set operations
set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}

# Union (all elements from both sets)
print("\nUnion:", set1 | set2)
print("Union (method):", set1.union(set2))

# Intersection (common elements)
print("Intersection:", set1 & set2)
print("Intersection (method):", set1.intersection(set2))

# Difference (elements in set1 but not in set2)
print("Difference:", set1 - set2)
print("Difference (method):", set1.difference(set2))

# Symmetric difference (elements in either set, but not both)
print("Symmetric difference:", set1 ^ set2)

# Checking membership (very fast!)
print("\nIs 3 in set1?", 3 in set1)
print("Is 10 in set1?", 10 in set1)

# Converting to/from lists
my_list = [1, 2, 2, 3, 3, 3, 4]
unique_numbers = set(my_list)  # Remove duplicates
print("\nUnique from list:", unique_numbers)

back_to_list = list(unique_numbers)
print("Back to list:", sorted(back_to_list))

# Practical example: Finding unique words
sentence = "the quick brown fox jumps over the lazy dog"
words = sentence.split()
unique_words = set(words)
print(f"\nSentence has {len(words)} words, {len(unique_words)} unique")
print("Unique words:", sorted(unique_words))
