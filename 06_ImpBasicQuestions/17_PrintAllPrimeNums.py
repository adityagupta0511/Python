# ---------------- Python Print All Prime Numbers ----------------

"""
Definition:
-----------
This program prints all Prime Numbers within a given range.

A Prime Number is a natural number greater than 1 that has exactly
two factors:

1. 1
2. The number itself

Example:
--------
Prime Numbers from 1 to 20:

2, 3, 5, 7, 11, 13, 17, 19

Logic:
------
Step 1: Select the starting and ending range.
Step 2: Check each number in the range.
Step 3: Ignore numbers less than or equal to 1.
Step 4: Check whether the number has any factors.
Step 5: If no factor is found, print the number as Prime.

Important Points:
-----------------
1. Prime Numbers are always greater than 1.
2. 0 and 1 are not Prime Numbers.
3. 2 is the smallest Prime Number.
4. Checking up to the square root improves efficiency.
5. This problem is commonly asked in coding interviews.

"""

# ---------------- Concept 1: Print Prime Numbers from 1 to 100 ----------------

# Check numbers from 2 to 100
for number in range(2, 101):

    # Assume the number is Prime
    is_prime = True

    # Check possible factors up to square root
    for value in range(2, int(number ** 0.5) + 1):

        # Check whether the number is divisible
        if number % value == 0:

            # Mark the number as Non-Prime
            is_prime = False

            # Stop checking factors
            break

    # Print the number if it is Prime
    if is_prime:
        print(number)



# ---------------- Concept 2: Print Prime Numbers in a Custom Range ----------------

# Store the starting number
start = 10

# Store the ending number
end = 50

# Check every number in the range
for number in range(start, end + 1):

    # Ignore numbers less than or equal to 1
    if number <= 1:
        continue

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

    # Print the number if it is Prime
    if is_prime:
        print(number)



# ---------------- Concept 3: Print Prime Numbers Using User Input ----------------

# Take the starting range from the user
start = int(input("Enter starting number: "))

# Take the ending range from the user
end = int(input("Enter ending number: "))

# Check every number in the range
for number in range(start, end + 1):

    # Ignore invalid Prime Numbers
    if number <= 1:
        continue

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

    # Print the Prime Number
    if is_prime:
        print(number)



# ---------------- Concept 4: Simple Method Using for-else ----------------

# Store the starting number
start = 1

# Store the ending number
end = 30

# Check every number in the range
for number in range(start, end + 1):

    # Check numbers greater than 1
    if number > 1:

        # Check all possible factors
        for value in range(2, number):

            # Check divisibility
            if number % value == 0:

                # Stop when a factor is found
                break

        # Execute when no factor is found
        else:
            # Print the Prime Number
            print(number)



# ---------------- Concept 5: Print Prime Numbers Using Function ----------------

# Define a function to check Prime Number
def is_prime_number(number):

    # Numbers less than or equal to 1 are not Prime
    if number <= 1:
        return False

    # Check possible factors
    for value in range(2, int(number ** 0.5) + 1):

        # Return False if divisible
        if number % value == 0:
            return False

    # Return True when no factor is found
    return True


# Check numbers from 1 to 50
for number in range(1, 51):

    # Print the number if it is Prime
    if is_prime_number(number):
        print(number)



# ---------------- Concept 6: Store Prime Numbers in a List ----------------

# Create an empty List for Prime Numbers
prime_numbers = []

# Check numbers from 1 to 100
for number in range(2, 101):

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

    # Add the number to List if Prime
    if is_prime:
        prime_numbers.append(number)

# Display all Prime Numbers
print("Prime Numbers:", prime_numbers)



# ---------------- Concept 7: Count Prime Numbers in a Range ----------------

# Initialize Prime counter
prime_count = 0

# Check numbers from 1 to 100
for number in range(2, 101):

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

    # Count the number if Prime
    if is_prime:
        prime_count += 1

# Display the total Prime Numbers
print("Total Prime Numbers:", prime_count)



# ---------------- Concept 8: Print First N Prime Numbers ----------------

# Store how many Prime Numbers are needed
n = 10

# Initialize Prime counter
count = 0

# Start checking from 2
number = 2

# Continue until N Prime Numbers are found
while count < n:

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

    # Print the number if Prime
    if is_prime:
        print(number)

        # Increase the Prime counter
        count += 1

    # Check the next number
    number += 1



# ---------------- Concept 9: Print Prime Numbers and Their Count ----------------

# Store the starting number
start = 1

# Store the ending number
end = 50

# Initialize Prime counter
prime_count = 0

# Check every number in the range
for number in range(start, end + 1):

    # Ignore numbers less than or equal to 1
    if number <= 1:
        continue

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

    # Print and count the Prime Number
    if is_prime:
        print(number)
        prime_count += 1

# Display the total count
print("Total Prime Numbers:", prime_count)