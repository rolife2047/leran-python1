"""
Dictionaries - Key-Value Pairs

Dictionaries store data as key-value pairs for fast lookup.
"""

# Creating dictionaries
student = {
    "name": "Alice",
    "age": 20,
    "grade": "A",
    "courses": ["Math", "Physics", "Chemistry"]
}

print("Student:", student)

# Accessing values
print("\nName:", student["name"])
print("Age:", student["age"])

# Using get() method (safer - returns None if key doesn't exist)
print("Grade:", student.get("grade"))
print("Email:", student.get("email", "Not provided"))  # Default value

# Adding/modifying entries
student["email"] = "alice@example.com"  # Add new key
student["age"] = 21  # Modify existing key
print("\nUpdated student:", student)

# Removing entries
del student["courses"]  # Delete a key
print("After deletion:", student)

# Dictionary methods
print("\nKeys:", list(student.keys()))
print("Values:", list(student.values()))
print("Items:", list(student.items()))

# Checking if key exists
if "name" in student:
    print(f"\nStudent name is {student['name']}")

# Looping through dictionaries
print("\nAll student data:")
for key, value in student.items():
    print(f"{key}: {value}")

# Nested dictionaries
students = {
    "001": {"name": "Alice", "grade": "A"},
    "002": {"name": "Bob", "grade": "B"},
    "003": {"name": "Charlie", "grade": "A"}
}

print("\nStudent 001:", students["001"]["name"])

# Dictionary comprehension
squares = {x: x**2 for x in range(1, 6)}
print("\nSquares dictionary:", squares)

# Counting with dictionaries
text = "hello world"
letter_count = {}
for letter in text:
    if letter != " ":
        letter_count[letter] = letter_count.get(letter, 0) + 1
print("\nLetter frequency:", letter_count)
