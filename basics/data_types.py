"""
Data Types - Different Kinds of Information

Python has several basic types of data you can work with.
"""

# String (text) - use quotes
name = "Python"
message = 'Learning is fun!'

# Integer (whole numbers)
count = 42
temperature = -5

# Float (decimal numbers)
price = 19.99
pi = 3.14159

# Boolean (True or False)
is_sunny = True
is_raining = False

# You can check the type of any variable
print("Type of name:", type(name))
print("Type of count:", type(count))
print("Type of price:", type(price))
print("Type of is_sunny:", type(is_sunny))

# Converting between types
number_as_string = "123"
number_as_int = int(number_as_string)  # Convert string to integer
print("Converted:", number_as_int, "Type:", type(number_as_int))

# Converting number to string
age = 25
age_text = str(age)
print("Age as text:", age_text, "Type:", type(age_text))
