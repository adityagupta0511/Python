# ---------------- Python Factorial of a Number ----------------

"""
Definition:
-----------
The Factorial of a positive integer is the multiplication of all positive
integers from 1 to that number.

Symbol:
-------
n!

Example:
--------
5! = 5 × 4 × 3 × 2 × 1
5! = 120

Special Case:
-------------
0! = 1

Formula:
--------
n! = n × (n - 1) × (n - 2) × ... × 1

Logic:
------
Step 1: Take a number.
Step 2: Check whether the number is negative.
Step 3: If negative, factorial does not exist.
Step 4: Otherwise, start factorial from 1.
Step 5: Multiply factorial by every number from 1 to N.
Step 6: Display the factorial.

Important Points:
-----------------
1. Factorial is defined for non-negative integers.
2. The factorial of 0 is always 1.
3. Factorial values grow very quickly.
4. Factorial can be calculated using loops, recursion, or math.factorial().

"""

# ---------------- Concept 1: Factorial Using for Loop ----------------

# Store a number
number = 5

# Initialize factorial with 1
factorial = 1

# Multiply numbers from 1 to number
for value in range(1, number + 1):

    # Update the factorial
    factorial *= value

# Display the factorial
print("Factorial of", number, "is:", factorial)



# ---------------- Concept 2: Factorial of Zero ----------------

# Store zero
number = 0

# Initialize factorial with 1
factorial = 1

# Multiply numbers from 1 to number
for value in range(1, number + 1):

    # Update the factorial
    factorial *= value

# Display the factorial
print("Factorial of", number, "is:", factorial)



# ---------------- Concept 3: Factorial Using while Loop ----------------

# Store a number
number = 6

# Initialize factorial with 1
factorial = 1

# Start the counter from 1
value = 1

# Calculate factorial using while loop
while value <= number:

    # Update the factorial
    factorial *= value

    # Move to the next number
    value += 1

# Display the factorial
print("Factorial of", number, "is:", factorial)



# ---------------- Concept 4: Factorial Using User Input ----------------

# Take a number from the user
number = int(input("Enter a non-negative integer: "))

# Check whether the number is negative
if number < 0:

    # Display invalid message
    print("Factorial does not exist for negative numbers")

else:
    # Initialize factorial with 1
    factorial = 1

    # Calculate factorial
    for value in range(1, number + 1):
        # Update the factorial
        factorial *= value

    # Display the result
    print("Factorial of", number, "is:", factorial)



# ---------------- Concept 5: Factorial Using Recursion ----------------

# Define a recursive function
def factorial_recursive(number):

    # Handle negative numbers
    if number < 0:
        return "Factorial does not exist for negative numbers"

    # Base case for 0 and 1
    elif number == 0 or number == 1:
        return 1

    # Recursive calculation
    else:
        return number * factorial_recursive(number - 1)

# Store a number
number = 5

# Call the recursive function
result = factorial_recursive(number)

# Display the result
print("Factorial of", number, "is:", result)



# ---------------- Concept 6: Factorial Using math Module ----------------

# Import the math module
import math

# Store a number
number = 7

# Calculate factorial using math.factorial()
factorial = math.factorial(number)

# Display the result
print("Factorial of", number, "is:", factorial)



# ---------------- Concept 7: Display Factorial Calculation ----------------

# Store a number
number = 5

# Initialize factorial with 1
factorial = 1

# Display the calculation heading
print("Calculation:")

# Multiply numbers one by one
for value in range(1, number + 1):

    # Update the factorial
    factorial *= value

    # Display the current factorial
    print(value, "->", factorial)

# Display the final result
print("Final Factorial:", factorial)



# ---------------- Concept 8: Factorial Using a Function ----------------

# Define a function to calculate factorial
def calculate_factorial(number):

    # Check for negative number
    if number < 0:
        return "Invalid Input"

    # Initialize factorial with 1
    factorial = 1

    # Calculate factorial
    for value in range(1, number + 1):

        # Update the factorial
        factorial *= value

    # Return the factorial
    return factorial

# Call the function
result = calculate_factorial(8)

# Display the result
print("Factorial:", result)



# ---------------- Concept 9: Check Large Factorial ----------------

# Store a number
number = 10

# Initialize factorial with 1
factorial = 1

# Calculate factorial
for value in range(1, number + 1):

    # Update the factorial
    factorial *= value

# Display the number
print("Number:", number)

# Display the factorial
print("Factorial:", factorial)



# ---------------- Concept 10: Real-Life Example - Number of Arrangements ----------------

# Store the number of objects
objects = 4

# Initialize arrangements with 1
arrangements = 1

# Calculate possible arrangements
for value in range(1, objects + 1):
    
    # Update the arrangements
    arrangements *= value

# Display the total arrangements
print("Possible Arrangements:", arrangements)