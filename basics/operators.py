"""
Operators - Doing Math and Comparisons

Operators let you perform calculations and compare values.
"""

# Arithmetic operators
a = 10
b = 3

print("Addition:", a + b)        # 13
print("Subtraction:", a - b)     # 7
print("Multiplication:", a * b)  # 30
print("Division:", a / b)        # 3.333...
print("Integer Division:", a // b)  # 3 (no decimal)
print("Modulus (remainder):", a % b)  # 1
print("Power:", a ** b)          # 1000 (10^3)

# Comparison operators (result is True or False)
x = 5
y = 10

print("\nComparisons:")
print("Equal:", x == y)          # False
print("Not equal:", x != y)      # True
print("Greater than:", x > y)    # False
print("Less than:", x < y)       # True
print("Greater or equal:", x >= 5)  # True
print("Less or equal:", y <= 10)    # True

# Logical operators
is_adult = True
has_license = False

print("\nLogical operations:")
print("AND:", is_adult and has_license)  # False (both must be True)
print("OR:", is_adult or has_license)    # True (at least one is True)
print("NOT:", not is_adult)              # False (inverts the value)
