"""
For Loops - Repeating Actions

For loops let you repeat actions multiple times.
"""

# Looping through a range of numbers
print("Counting from 1 to 5:")
for i in range(1, 6):  # range(start, stop) - stop is not included
    print(i)

# Looping through a list
fruits = ["apple", "banana", "orange", "grape"]
print("\nMy favorite fruits:")
for fruit in fruits:
    print(fruit)

# Using range() with different arguments
print("\nEven numbers from 0 to 10:")
for num in range(0, 11, 2):  # range(start, stop, step)
    print(num)

# Looping with index and value
print("\nFruits with index:")
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")

# Nested loops
print("\nMultiplication table (1-3):")
for i in range(1, 4):
    for j in range(1, 4):
        print(f"{i} × {j} = {i * j}")
    print()  # Empty line after each row

# Looping through a string
word = "Python"
print("\nLetters in 'Python':")
for letter in word:
    print(letter)
