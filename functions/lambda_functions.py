"""
Lambda Functions - Quick Anonymous Functions

Lambda functions are small, one-line functions without a name.
"""

# Regular function
def square(x):
    return x ** 2

print("Regular function:", square(5))

# Lambda function (same thing)
square_lambda = lambda x: x ** 2
print("Lambda function:", square_lambda(5))

# Lambda with multiple parameters
add = lambda a, b: a + b
print("Addition:", add(3, 4))

# Using lambda with built-in functions
numbers = [1, 2, 3, 4, 5]

# map() - apply function to each element
squared = list(map(lambda x: x ** 2, numbers))
print("Squared:", squared)

# filter() - keep elements that meet condition
evens = list(filter(lambda x: x % 2 == 0, numbers))
print("Even numbers:", evens)

# sorted() with lambda - sort by custom key
students = [
    {"name": "Alice", "grade": 85},
    {"name": "Bob", "grade": 92},
    {"name": "Charlie", "grade": 78}
]

# Sort by grade
sorted_students = sorted(students, key=lambda s: s["grade"], reverse=True)
print("\nStudents sorted by grade:")
for student in sorted_students:
    print(f"{student['name']}: {student['grade']}")

# Lambda in list comprehension alternative
# List comprehension is often more readable than map()
squared_comp = [x ** 2 for x in numbers]
print("\nSquared (comprehension):", squared_comp)

evens_comp = [x for x in numbers if x % 2 == 0]
print("Evens (comprehension):", evens_comp)
