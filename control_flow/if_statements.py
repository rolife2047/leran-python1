"""
If Statements - Making Decisions

If statements let your program make decisions based on conditions.
"""

# Simple if statement
age = 18
if age >= 18:
    print("You are an adult!")

# If-else statement
temperature = 25
if temperature > 30:
    print("It's hot outside!")
else:
    print("The weather is nice!")

# If-elif-else statement (multiple conditions)
score = 85

if score >= 90:
    print("Grade: A - Excellent!")
elif score >= 80:
    print("Grade: B - Good job!")
elif score >= 70:
    print("Grade: C - Not bad!")
elif score >= 60:
    print("Grade: D - Need to improve!")
else:
    print("Grade: F - Keep trying!")

# Nested if statements
is_weekend = True
is_sunny = True

if is_weekend:
    if is_sunny:
        print("Let's go to the beach!")
    else:
        print("Let's watch a movie at home!")
else:
    print("It's a workday!")

# Multiple conditions
age = 20
has_ticket = True

if age >= 18 and has_ticket:
    print("You can enter the concert!")
else:
    print("Sorry, you cannot enter.")
