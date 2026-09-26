# ---------------- Python continue Statement ----------------

"""
Definition:
-----------
The continue statement is used to skip the current iteration of a loop.

When Python encounters continue, it skips the remaining code of the
current iteration and moves to the next iteration.

The continue statement can be used inside:
- for loops
- while loops
- Nested Loops

Syntax:
-------
for variable in sequence:
    if condition:
        continue
    statement

Example:
for number in range(1, 6):
    if number == 3:
        continue
    print(number)

Logic:
------
Step 1: The loop starts.
Step 2: Python checks the current iteration.
Step 3: If the continue condition is True, continue executes.
Step 4: The remaining code of the current iteration is skipped.
Step 5: The loop moves to the next iteration.

Important Points:
-----------------
1. continue skips only the current iteration.
2. continue does not stop the entire loop.
3. The loop continues with the next iteration.
4. continue can be used with for and while loops.
5. In Nested Loops, continue affects only the nearest loop.
"""

# ---------------- Concept 1: Basic continue Statement ----------------

# Iterate from 1 to 5
for number in range(1, 6):

    # Skip number 3
    if number == 3:
        continue

    # Print all numbers except 3
    print(number)



# ---------------- Concept 2: Skip Even Numbers ----------------

# Iterate from 1 to 10
for number in range(1, 11):

    # Check whether the number is even
    if number % 2 == 0:

        # Skip the current even number
        continue

    # Print odd numbers only
    print(number)



# ---------------- Concept 3: Skip Odd Numbers ----------------

# Iterate from 1 to 10
for number in range(1, 11):

    # Check whether the number is odd
    if number % 2 != 0:

        # Skip the current odd number
        continue

    # Print even numbers only
    print(number)



# ---------------- Concept 4: continue in while Loop ----------------

# Initialize the counter
number = 0

# Run the loop until number reaches 10
while number < 10:

    # Increase the number first
    number += 1

    # Skip number 5
    if number == 5:
        continue

    # Print all numbers except 5
    print(number)



# ---------------- Concept 5: Skip Negative Numbers ----------------

# Create a List of numbers
numbers = [10, -5, 20, -10, 30]

# Check each number
for number in numbers:

    # Skip negative numbers
    if number < 0:
        continue

    # Print positive numbers
    print(number)



# ---------------- Concept 6: Skip Empty Strings ----------------

# Create a List of names
names = ["Aditya", "", "Rahul", "", "Aman"]

# Check each name
for name in names:

    # Skip empty Strings
    if name == "":
        continue

    # Print valid names
    print(name)



# ---------------- Concept 7: Skip a Specific Value ----------------

# Create a List
numbers = [10, 20, 30, 40, 50]

# Check each number
for number in numbers:

    # Skip number 30
    if number == 30:
        continue

    # Print remaining numbers
    print(number)



# ---------------- Concept 8: continue with String ----------------

# Store a String
name = "Aditya"

# Check each character
for character in name:

    # Skip the character i
    if character == "i":
        continue

    # Print remaining characters
    print(character)



# ---------------- Concept 9: continue in Nested Loops ----------------

# Run the outer loop
for i in range(1, 4):

    # Run the inner loop
    for j in range(1, 4):

        # Skip when j is equal to 2
        if j == 2:
            continue

        # Print remaining values
        print(i, j)



# ---------------- Concept 10: Skip Numbers Divisible by 3 ----------------

# Iterate from 1 to 15
for number in range(1, 16):

    # Check whether number is divisible by 3
    if number % 3 == 0:

        # Skip the current number
        continue

    # Print numbers not divisible by 3
    print(number)



# ---------------- Concept 11: User Input Example ----------------

# Run the loop continuously
while True:

    # Take input from the user
    number = int(input("Enter a positive number: "))

    # Stop when user enters 0
    if number == 0:
        break

    # Skip negative numbers
    if number < 0:
        print("Negative number skipped")
        continue

    # Display valid positive number
    print("Valid Number:", number)



# ---------------- Concept 12: Password Validation Example ----------------

# Create a List of passwords
passwords = ["", "123", "python123", "", "admin"]

# Check each password
for password in passwords:

    # Skip empty passwords
    if password == "":
        continue

    # Display the valid password
    print("Password:", password)



# ---------------- Concept 13: Real-Life Student Example ----------------

# Create a List of marks
marks = [85, -1, 90, -1, 75]

# Check each mark
for mark in marks:
    
    # Skip invalid marks
    if mark == -1:
        continue

    # Display valid marks
    print("Marks:", mark)