# ---------------- Python Largest of Two Numbers ----------------

"""
Definition:
-----------
This program is used to find the largest number between two numbers.
The program compares both numbers using comparison operators.

If the first number is greater than the second number,
the first number is the largest.

If the second number is greater than the first number,
the second number is the largest.

If both numbers are equal, both have the same value.

Syntax:
-------
if number1 > number2:
    print("Number 1 is Largest")
elif number2 > number1:
    print("Number 2 is Largest")
else:
    print("Both Numbers are Equal")

Logic:
------
Step 1: Take two numbers.
Step 2: Compare the first number with the second number.
Step 3: If number1 is greater, number1 is the largest.
Step 4: If number2 is greater, number2 is the largest.
Step 5: Otherwise, both numbers are equal.

Important Points:
-----------------
1. Comparison operators are used to compare numbers.
2. > checks whether the left value is greater.
3. < checks whether the left value is smaller.
4. Both numbers should also be checked for equality.
5. max() can also be used to find the largest number.

"""


# ---------------- Concept 1: Basic Largest Number Check ----------------

# Store the first number
number1 = 20

# Store the second number
number2 = 10

# Compare both numbers
if number1 > number2:

    # Display the largest number
    print(number1, "is the Largest Number")

elif number2 > number1:
    # Display the largest number
    print(number2, "is the Largest Number")

else:
    # Display equality message
    print("Both Numbers are Equal")



# ---------------- Concept 2: Using User Input ----------------

# Take the first number from the user
number1 = float(input("Enter first number: "))

# Take the second number from the user
number2 = float(input("Enter second number: "))

# Compare both entered numbers
if number1 > number2:

    # Display the largest number
    print(number1, "is the Largest Number")

elif number2 > number1:
    # Display the largest number
    print(number2, "is the Largest Number")

else:
    # Display equality message
    print("Both Numbers are Equal")



# ---------------- Concept 3: Using Ternary Operator ----------------

# Store the first number
number1 = 50

# Store the second number
number2 = 30

# Find the largest number
largest = number1 if number1 > number2 else number2

# Display the largest number
print("Largest Number:", largest)



# ---------------- Concept 4: Using max() Function ----------------

# Store the first number
number1 = 40

# Store the second number
number2 = 60

# Find the largest number using max()
largest = max(number1, number2)

# Display the largest number
print("Largest Number:", largest)



# ---------------- Concept 5: Using List ----------------

# Create a List with two numbers
numbers = [100, 75]

# Find the largest number
largest = max(numbers)

# Display the largest number
print("Largest Number:", largest)