"""
Break and Continue - Controlling Loop Flow

Break exits the loop, continue skips to the next iteration.
"""

# Using break to exit a loop early
print("Finding the first number divisible by 7:")
for num in range(1, 101):
    if num % 7 == 0:
        print(f"Found it: {num}")
        break  # Stop the loop

# Using continue to skip iterations
print("\nOdd numbers from 1 to 10:")
for num in range(1, 11):
    if num % 2 == 0:  # If even
        continue  # Skip to next iteration
    print(num)

# Break in nested loops
print("\nFinding a vowel:")
letters = ['b', 'c', 'd', 'e', 'f', 'g']
vowels = ['a', 'e', 'i', 'o', 'u']

for letter in letters:
    if letter in vowels:
        print(f"Found vowel: {letter}")
        break

# Continue with while loop
print("\nPositive numbers only:")
count = -5
while count < 5:
    count += 1
    if count <= 0:
        continue  # Skip negative and zero
    print(count)

# Combining break and continue
print("\nNumbers from 1 to 20, skip multiples of 3, stop at 15:")
for i in range(1, 21):
    if i > 15:
        break  # Stop at 15
    if i % 3 == 0:
        continue  # Skip multiples of 3
    print(i)
