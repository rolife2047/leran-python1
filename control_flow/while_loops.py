"""
While Loops - Looping with Conditions

While loops keep repeating as long as a condition is true.
"""

# Simple while loop
print("Countdown:")
count = 5
while count > 0:
    print(count)
    count -= 1  # Same as: count = count - 1
print("Blast off!")

# While loop with user input
print("\nGuessing game:")
secret_number = 7
guess = 0

while guess != secret_number:
    guess = int(input("Guess a number between 1 and 10: "))
    if guess < secret_number:
        print("Too low! Try again.")
    elif guess > secret_number:
        print("Too high! Try again.")
    else:
        print("Correct! You won!")

# While loop with counter
print("\nPrinting even numbers:")
num = 0
while num <= 10:
    print(num)
    num += 2

# Infinite loop with break (use carefully!)
print("\nType 'quit' to exit:")
while True:
    user_input = input("Enter something: ")
    if user_input == "quit":
        print("Goodbye!")
        break  # Exit the loop
    print(f"You entered: {user_input}")
