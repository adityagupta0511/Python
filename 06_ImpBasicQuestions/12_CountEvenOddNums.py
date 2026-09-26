# ---------------- Python Count Even and Odd Numbers ----------------

"""
Definition:
-----------
This program counts the total number of Even and Odd numbers.

An Even Number is divisible by 2 without a remainder.
An Odd Number is not divisible by 2 without a remainder.

Examples:
---------
2, 4, 6, 8 -> Even Numbers
1, 3, 5, 7 -> Odd Numbers

Logic:
------
Step 1: Take a collection of numbers.
Step 2: Initialize Even and Odd counters with 0.
Step 3: Check each number using the modulus operator.
Step 4: If number % 2 == 0, increase the Even counter.
Step 5: Otherwise, increase the Odd counter.
Step 6: Display both counts.

Syntax:
-------
if number % 2 == 0:
    even_count += 1
else:
    odd_count += 1

Important Points:
-----------------
1. % is used to find the remainder.
2. Even numbers give remainder 0 when divided by 2.
3. Odd numbers give remainder 1 when divided by 2.
4. Counters are initialized with 0.
5. This problem is commonly solved using loops and conditional statements.

"""

# ---------------- Concept 1: Count Even and Odd Numbers in a List ----------------

# Create a List of numbers
numbers = [10, 15, 20, 25, 30, 35]

# Initialize the Even counter
even_count = 0

# Initialize the Odd counter
odd_count = 0

# Check each number in the List
for number in numbers:

    # Check whether the number is Even
    if number % 2 == 0:

        # Increase the Even counter
        even_count += 1

    else:
        # Increase the Odd counter
        odd_count += 1

# Display the total Even numbers
print("Even Numbers:", even_count)

# Display the total Odd numbers
print("Odd Numbers:", odd_count)



# ---------------- Concept 2: Count Numbers in a Range ----------------

# Initialize the Even counter
even_count = 0

# Initialize the Odd counter
odd_count = 0

# Check numbers from 1 to 10
for number in range(1, 11):

    # Check whether the number is Even
    if number % 2 == 0:

        # Increase the Even counter
        even_count += 1

    else:
        # Increase the Odd counter
        odd_count += 1

# Display the Even count
print("Even Numbers:", even_count)

# Display the Odd count
print("Odd Numbers:", odd_count)



# ---------------- Concept 3: Count Using while Loop ----------------

# Start from 1
number = 1

# Initialize the Even counter
even_count = 0

# Initialize the Odd counter
odd_count = 0

# Check numbers up to 20
while number <= 20:

    # Check whether the number is Even
    if number % 2 == 0:

        # Increase the Even counter
        even_count += 1

    else:
        # Increase the Odd counter
        odd_count += 1

    # Move to the next number
    number += 1

# Display the Even count
print("Even Numbers:", even_count)

# Display the Odd count
print("Odd Numbers:", odd_count)



# ---------------- Concept 4: Using User Input ----------------

# Take the total number of values
n = int(input("How many numbers do you want to enter: "))

# Initialize the Even counter
even_count = 0

# Initialize the Odd counter
odd_count = 0

# Take numbers from the user
for count in range(n):

    # Take a number from the user
    number = int(input("Enter a number: "))

    # Check whether the number is Even
    if number % 2 == 0:

        # Increase the Even counter
        even_count += 1

    else:
        # Increase the Odd counter
        odd_count += 1

# Display the total Even numbers
print("Even Numbers:", even_count)

# Display the total Odd numbers
print("Odd Numbers:", odd_count)



# ---------------- Concept 5: Display Even and Odd Numbers Separately ----------------

# Create a List of numbers
numbers = [5, 10, 15, 20, 25, 30]

# Create an empty List for Even numbers
even_numbers = []

# Create an empty List for Odd numbers
odd_numbers = []

# Check each number
for number in numbers:

    # Check whether the number is Even
    if number % 2 == 0:

        # Add the number to Even List
        even_numbers.append(number)

    else:
        # Add the number to Odd List
        odd_numbers.append(number)

# Display Even numbers
print("Even Numbers:", even_numbers)

# Display Odd numbers
print("Odd Numbers:", odd_numbers)



# ---------------- Concept 6: Count Positive Even and Odd Numbers ----------------

# Create a List of numbers
numbers = [-5, -4, 0, 1, 2, 3, 4, 5]

# Initialize the Even counter
even_count = 0

# Initialize the Odd counter
odd_count = 0

# Check each number
for number in numbers:

    # Check whether the number is Even
    if number % 2 == 0:
        # Increase the Even counter
        even_count += 1

    else:
        # Increase the Odd counter
        odd_count += 1

# Display the Even count
print("Even Numbers:", even_count)

# Display the Odd count
print("Odd Numbers:", odd_count)



# ---------------- Concept 7: Count Using a Function ----------------

# Define a function to count Even and Odd numbers
def count_even_odd(numbers):

    # Initialize the Even counter
    even_count = 0

    # Initialize the Odd counter
    odd_count = 0

    # Check each number
    for number in numbers:

        # Check whether the number is Even
        if number % 2 == 0:

            # Increase the Even counter
            even_count += 1

        else:
            # Increase the Odd counter
            odd_count += 1

    # Return both counts
    return even_count, odd_count

# Create a List of numbers
numbers = [12, 17, 20, 25, 30]

# Call the function
even_count, odd_count = count_even_odd(numbers)

# Display the Even count
print("Even Numbers:", even_count)

# Display the Odd count
print("Odd Numbers:", odd_count)



# ---------------- Concept 8: Count Even and Odd Digits ----------------

# Store a number
number = 123456

# Initialize the Even digit counter
even_count = 0

# Initialize the Odd digit counter
odd_count = 0

# Convert the number into String
number_string = str(number)

# Check each digit
for digit in number_string:

    # Convert the digit into Integer
    digit = int(digit)

    # Check whether the digit is Even
    if digit % 2 == 0:

        # Increase the Even counter
        even_count += 1

    else:
        # Increase the Odd counter
        odd_count += 1

# Display the Even digit count
print("Even Digits:", even_count)

# Display the Odd digit count
print("Odd Digits:", odd_count)



# ---------------- Concept 9: Real-Life Example - Student Roll Numbers ----------------

# Create a List of roll numbers
roll_numbers = [101, 102, 103, 104, 105, 106]

# Initialize the Even counter
even_count = 0

# Initialize the Odd counter
odd_count = 0

# Check each roll number
for roll_number in roll_numbers:

    # Check whether the roll number is Even
    if roll_number % 2 == 0:

        # Increase the Even counter
        even_count += 1
        
    else:
        # Increase the Odd counter
        odd_count += 1

# Display the Even roll number count
print("Even Roll Numbers:", even_count)

# Display the Odd roll number count
print("Odd Roll Numbers:", odd_count)