"""
Lists - Ordered Collections

Lists are ordered collections that can hold multiple items.
"""

# Creating lists
fruits = ["apple", "banana", "orange"]
numbers = [1, 2, 3, 4, 5]
mixed = [1, "hello", 3.14, True]  # Can mix types
empty_list = []

print("Fruits:", fruits)

# Accessing elements (indexing starts at 0)
print("\nFirst fruit:", fruits[0])
print("Second fruit:", fruits[1])
print("Last fruit:", fruits[-1])  # Negative index from end

# Slicing (getting a portion)
print("\nFirst two fruits:", fruits[0:2])
print("From second onwards:", fruits[1:])

# Modifying lists
fruits[1] = "blueberry"  # Change an element
print("Modified:", fruits)

# Adding elements
fruits.append("grape")  # Add to end
print("After append:", fruits)

fruits.insert(1, "mango")  # Insert at position
print("After insert:", fruits)

# Removing elements
fruits.remove("orange")  # Remove by value
print("After remove:", fruits)

popped = fruits.pop()  # Remove and return last item
print("Popped:", popped)
print("After pop:", fruits)

# List operations
print("\nLength:", len(fruits))
print("Is 'apple' in list?", "apple" in fruits)

# Combining lists
more_fruits = ["kiwi", "pear"]
all_fruits = fruits + more_fruits
print("Combined:", all_fruits)

# Sorting
numbers = [3, 1, 4, 1, 5, 9, 2]
numbers.sort()  # Sort in place
print("\nSorted numbers:", numbers)

# List comprehension (advanced but useful!)
squares = [x ** 2 for x in range(1, 6)]
print("Squares:", squares)
