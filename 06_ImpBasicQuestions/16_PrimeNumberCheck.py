# ---------------- Python Prime Number Check ----------------

"""
Definition:
-----------
A Prime Number is a natural number greater than 1 that has exactly
two factors:

1. 1
2. The number itself

Examples:
---------
2 -> Prime Number
3 -> Prime Number
5 -> Prime Number
7 -> Prime Number
11 -> Prime Number

Non-Prime Numbers:
------------------
1 -> Not Prime
4 -> Not Prime because it is divisible by 2
6 -> Not Prime because it is divisible by 2 and 3

Logic:
------
Step 1: Take a number.
Step 2: Check whether the number is less than or equal to 1.
Step 3: If yes, it is not Prime.
Step 4: Check divisibility from 2 up to the square root of the number.
Step 5: If any number divides it completely, it is not Prime.
Step 6: Otherwise, it is Prime.

Syntax:
-------
if number <= 1:
    print("Not Prime")
else:
    for value in range(2, int(number ** 0.5) + 1):
        if number % value == 0:
            print("Not Prime")
            break
    else:
        print("Prime")

Important Points:
-----------------
1. Prime numbers are greater than 1.
2. 0 and 1 are not Prime Numbers.
3. 2 is the smallest Prime Number.
4. Checking up to the square root improves efficiency.
5. Prime Number problems are commonly asked in coding interviews.

"""


# ---------------- Concept 1: Basic Prime Number Check ----------------

# Store a number
number = 29

# Assume the number is Prime
is_prime = True

# Check numbers less than or equal to 1
if number <= 1:

    # Mark the number as Non-Prime
    is_prime = False

else:

    # Check divisibility up to square root
    for value in range(2, int(number ** 0.5) + 1):

        # Check whether the number is divisible
        if number % value == 0:

            # Mark the number as Non-Prime
            is_prime = False

            # Stop checking further
            break

# Display the result
if is_prime:
    print(number, "is a Prime Number")
else:
    print(number, "is Not a Prime Number")



# ---------------- Concept 2: Check a Non-Prime Number ----------------

# Store a number
number = 20

# Assume the number is Prime
is_prime = True

# Check whether the number is valid
if number <= 1:

    # Mark the number as Non-Prime
    is_prime = False

else:

    # Check possible factors
    for value in range(2, int(number ** 0.5) + 1):

        # Check divisibility
        if number % value == 0:

            # Mark the number as Non-Prime
            is_prime = False

            # Stop the loop
            break

# Display the result
if is_prime:
    print(number, "is a Prime Number")
else:
    print(number, "is Not a Prime Number")



# ---------------- Concept 3: Check Using User Input ----------------

# Take a number from the user
number = int(input("Enter a number: "))

# Assume the number is Prime
is_prime = True

# Check whether number is greater than 1
if number <= 1:

    # Mark the number as Non-Prime
    is_prime = False

else:

    # Check possible factors
    for value in range(2, int(number ** 0.5) + 1):

        # Check divisibility
        if number % value == 0:

            # Mark the number as Non-Prime
            is_prime = False

            # Stop checking
            break

# Display the result
if is_prime:
    print(number, "is a Prime Number")
else:
    print(number, "is Not a Prime Number")



# ---------------- Concept 4: Simple Prime Check ----------------

# Store a number
number = 17

# Check whether the number is Prime
if number <= 1:

    # Display Non-Prime result
    print(number, "is Not a Prime Number")

else:
    # Check all possible factors
    for value in range(2, number):

        # Check divisibility
        if number % value == 0:

            # Display Non-Prime result
            print(number, "is Not a Prime Number")
            break

    # Execute when no break occurs
    else:
        # Display Prime result
        print(number, "is a Prime Number")



# ---------------- Concept 5: Prime Check Using Function ----------------

# Define a function to check Prime Number
def is_prime_number(number):

    # Check numbers less than or equal to 1
    if number <= 1:
        return False

    # Check possible factors up to square root
    for value in range(2, int(number ** 0.5) + 1):

        # Return False if divisible
        if number % value == 0:
            return False

    # Return True when no factor is found
    return True

# Store a number
number = 37

# Check whether the number is Prime
if is_prime_number(number):

    # Display Prime result
    print(number, "is a Prime Number")

else:
    # Display Non-Prime result
    print(number, "is Not a Prime Number")



# ---------------- Concept 6: Check Multiple Numbers ----------------

# Create a List of numbers
numbers = [1, 2, 3, 4, 5, 10, 17, 20, 29]

# Check each number
for number in numbers:

    # Assume the number is Prime
    is_prime = True

    # Check invalid Prime numbers
    if number <= 1:

        # Mark as Non-Prime
        is_prime = False

    else:

        # Check possible factors
        for value in range(2, int(number ** 0.5) + 1):

            # Check divisibility
            if number % value == 0:

                # Mark as Non-Prime
                is_prime = False

                # Stop checking
                break

    # Display the result
    if is_prime:
        print(number, "-> Prime")
    else:
        print(number, "-> Not Prime")



# ---------------- Concept 7: Display Factors of a Number ----------------

# Store a number
number = 12

# Initialize factor count
factor_count = 0

# Check all possible factors
for value in range(1, number + 1):

    # Check divisibility
    if number % value == 0:

        # Display the factor
        print("Factor:", value)

        # Increase factor count
        factor_count += 1

# Check factor count
if factor_count == 2:

    # Display Prime result
    print(number, "is a Prime Number")

else:
    # Display Non-Prime result
    print(number, "is Not a Prime Number")



# ---------------- Concept 8: Check First Prime Numbers ----------------

# Initialize Prime counter
count = 0

# Start checking from 2
number = 2

# Find the first 10 Prime Numbers
while count < 10:

    # Assume the number is Prime
    is_prime = True

    # Check possible factors
    for value in range(2, int(number ** 0.5) + 1):

        # Check divisibility
        if number % value == 0:
            
            # Mark as Non-Prime
            is_prime = False

            # Stop checking
            break

    # Display Prime Number
    if is_prime:
        print(number)

        # Increase Prime counter
        count += 1

    # Check the next number
    number += 1