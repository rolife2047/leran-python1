"""
Functions - Reusable Code Blocks

Functions are reusable pieces of code that perform specific tasks.
"""

# Simple function - no parameters, no return
def greet():
    print("Hello, welcome to Python!")

greet()  # Call the function

# Function with parameters
def greet_person(name):
    print(f"Hello, {name}!")

greet_person("Alice")
greet_person("Bob")

# Function with multiple parameters
def add_numbers(a, b):
    result = a + b
    print(f"{a} + {b} = {result}")

add_numbers(5, 3)
add_numbers(10, 20)

# Function with return value
def multiply(x, y):
    return x * y

result = multiply(4, 5)
print(f"4 × 5 = {result}")

# Function with default parameters
def introduce(name, age=25):
    print(f"My name is {name} and I am {age} years old.")

introduce("Charlie")  # Uses default age
introduce("Diana", 30)  # Overrides default age

# Function with multiple return values
def get_min_max(numbers):
    return min(numbers), max(numbers)

nums = [3, 7, 1, 9, 4]
minimum, maximum = get_min_max(nums)
print(f"Min: {minimum}, Max: {maximum}")

# Function documentation (docstring)
def calculate_area(length, width):
    """
    Calculate the area of a rectangle.
    
    Args:
        length: The length of the rectangle
        width: The width of the rectangle
    
    Returns:
        The area of the rectangle
    """
    return length * width

area = calculate_area(5, 3)
print(f"Area: {area}")
