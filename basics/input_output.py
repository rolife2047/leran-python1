"""
Input and Output - Interacting with Users

Learn how to get input from users and display output.
"""

# Getting input from the user
# Note: input() always returns a string
name = input("What is your name? ")
print("Hello,", name)

# Getting a number from the user
# We need to convert the string to an integer
age_text = input("What is your age? ")
age = int(age_text)  # Convert string to integer

# Calculating with the input
years_to_100 = 100 - age
print("You will be 100 years old in", years_to_100, "years!")

# Formatted output using f-strings (Python 3.6+)
print(f"\nSummary: {name} is {age} years old")

# Another way to format output
print("\nSummary: {} is {} years old".format(name, age))
