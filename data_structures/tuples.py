"""
Tuples - Immutable Ordered Collections

Tuples are like lists but cannot be changed after creation.
"""

# Creating tuples
coordinates = (10, 20)
rgb_color = (255, 128, 0)
single_item = (42,)  # Note the comma for single item
empty_tuple = ()

print("Coordinates:", coordinates)

# Accessing elements (same as lists)
print("X coordinate:", coordinates[0])
print("Y coordinate:", coordinates[1])

# Tuples are immutable (cannot be changed)
# coordinates[0] = 15  # This would cause an error!

# Multiple assignment (tuple unpacking)
x, y = coordinates
print(f"\nUnpacked: x={x}, y={y}")

r, g, b = rgb_color
print(f"RGB: Red={r}, Green={g}, Blue={b}")

# Tuples with different types
person = ("Alice", 25, "Engineer")
name, age, job = person
print(f"\nPerson: {name}, {age}, {job}")

# When to use tuples vs lists?
# Tuples: When data shouldn't change (coordinates, RGB values, etc.)
# Lists: When data needs to change (shopping cart, todo list, etc.)

# Tuple operations
print("\nLength:", len(coordinates))
print("Is 10 in tuple?", 10 in coordinates)

# Converting between tuples and lists
my_list = list(coordinates)  # Tuple to list
print("As list:", my_list)

my_tuple = tuple(my_list)  # List to tuple
print("Back to tuple:", my_tuple)

# Tuples can be used as dictionary keys (lists cannot)
locations = {
    (0, 0): "Origin",
    (1, 0): "East",
    (0, 1): "North"
}
print("\nLocations:", locations[(0, 0)])

# Returning multiple values from a function uses tuples
def get_name_and_age():
    return "Bob", 30  # This is actually a tuple

name, age = get_name_and_age()
print(f"Function returned: {name}, {age}")
