# ---------------- Python Reverse a Number ----------------

"""
Definition:
-----------
This program reverses the digits of a number.

Example:
--------
Number = 12345

Reversed Number = 54321

The last digit is extracted and added to the reversed number repeatedly.

Logic:
------
Step 1: Take a number.
Step 2: Extract the last digit using % 10.
Step 3: Add the digit to the reversed number.
Step 4: Remove the last digit using // 10.
Step 5: Repeat until the number becomes 0.

Syntax:
-------
reverse = 0

while number > 0:
    digit = number % 10
    reverse = reverse * 10 + digit
    number //= 10

Important Points:
-----------------
1. % 10 extracts the last digit.
2. // 10 removes the last digit.
3. reverse * 10 shifts existing digits to the left.
4. Negative numbers require separate handling.
5. This problem is commonly asked in interviews.

"""

# ---------------- Concept 1: Basic Reverse a Number ----------------

# Store a number
number = 12345

# Store the original number
original_number = number

# Initialize reverse with 0
reverse = 0

# Reverse the number
while number > 0:

    # Extract the last digit
    digit = number % 10

    # Add the digit to reverse
    reverse = reverse * 10 + digit

    # Remove the last digit
    number //= 10

# Display the original number
print("Original Number:", original_number)

# Display the reversed number
print("Reversed Number:", reverse)



# ---------------- Concept 2: Reverse a Three Digit Number ----------------

# Store a number
number = 123

# Initialize reverse with 0
reverse = 0

# Reverse the number
while number > 0:

    # Extract the last digit
    digit = number % 10

    # Add the digit to reverse
    reverse = reverse * 10 + digit

    # Remove the last digit
    number //= 10

# Display the result
print("Reversed Number:", reverse)



# ---------------- Concept 3: Reverse Using User Input ----------------

# Take a number from the user
number = int(input("Enter a number: "))

# Store the original number
original_number = number

# Handle negative numbers
if number < 0:

    # Convert number to positive
    number = abs(number)

    # Initialize reverse
    reverse = 0

    # Reverse the digits
    while number > 0:

        # Extract the last digit
        digit = number % 10

        # Add the digit to reverse
        reverse = reverse * 10 + digit

        # Remove the last digit
        number //= 10

    # Add the negative sign back
    reverse = -reverse

else:
    # Initialize reverse
    reverse = 0

    # Reverse the digits
    while number > 0:

        # Extract the last digit
        digit = number % 10

        # Add the digit to reverse
        reverse = reverse * 10 + digit

        # Remove the last digit
        number //= 10

# Display the original number
print("Original Number:", original_number)

# Display the reversed number
print("Reversed Number:", reverse)



# ---------------- Concept 4: Reverse Using String Slicing ----------------

# Store a number
number = 12345

# Convert the number into String
number_string = str(number)

# Reverse the String
reversed_number = number_string[::-1]

# Convert back to Integer
reversed_number = int(reversed_number)

# Display the result
print("Reversed Number:", reversed_number)



# ---------------- Concept 5: Reverse a Negative Number Using String ----------------

# Store a negative number
number = -12345

# Check whether the number is negative
if number < 0:

    # Reverse digits and keep negative sign
    reversed_number = -int(str(abs(number))[::-1])

else:
    # Reverse the number
    reversed_number = int(str(number)[::-1])

# Display the result
print("Reversed Number:", reversed_number)



# ---------------- Concept 6: Check Reverse of Multiple Numbers ----------------

# Create a List of numbers
numbers = [123, 4567, 89012]

# Reverse each number
for number in numbers:

    # Store the original number
    original_number = number

    # Initialize reverse
    reverse = 0

    # Reverse the number
    while number > 0:

        # Extract the last digit
        digit = number % 10

        # Add the digit to reverse
        reverse = reverse * 10 + digit

        # Remove the last digit
        number //= 10

    # Display original and reversed number
    print(original_number, "->", reverse)



# ---------------- Concept 7: Reverse Using a Function ----------------

# Define a function to reverse a number
def reverse_number(number):

    # Store the sign
    sign = -1 if number < 0 else 1

    # Convert number to positive
    number = abs(number)

    # Initialize reverse
    reverse = 0

    # Reverse the number
    while number > 0:

        # Extract the last digit
        digit = number % 10

        # Add the digit to reverse
        reverse = reverse * 10 + digit

        # Remove the last digit
        number //= 10

    # Return the reversed number with sign
    return sign * reverse

# Call the function
result = reverse_number(98765)

# Display the result
print("Reversed Number:", result)



# ---------------- Concept 8: Reverse and Check Palindrome ----------------

# Store a number
number = 1221

# Store the original number
original_number = number

# Initialize reverse
reverse = 0

# Reverse the number
while number > 0:

    # Extract the last digit
    digit = number % 10

    # Add the digit to reverse
    reverse = reverse * 10 + digit

    # Remove the last digit
    number //= 10

# Compare original and reversed numbers
if original_number == reverse:

    # Display Palindrome result
    print("The Number is a Palindrome")

else:
    # Display Non-Palindrome result
    print("The Number is Not a Palindrome")



# ---------------- Concept 9: Reverse a Number Using List ----------------

# Store a number
number = 12345

# Convert number into String
number_string = str(number)

# Create a List of digits
digits = list(number_string)

# Reverse the List
digits.reverse()

# Join the digits and convert to Integer
reversed_number = int("".join(digits))

# Display the result
print("Reversed Number:", reversed_number)