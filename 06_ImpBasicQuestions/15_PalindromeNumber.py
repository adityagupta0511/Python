# ---------------- Python Palindrome Number ----------------

"""
Definition:
-----------
A Palindrome Number is a number that remains the same when its digits
are reversed.

Examples:
---------
121 -> Palindrome
1221 -> Palindrome
12321 -> Palindrome

123 -> Not a Palindrome

Logic:
------
Step 1: Store the original number.
Step 2: Reverse the number.
Step 3: Compare the original number with the reversed number.
Step 4: If both are equal, it is a Palindrome.
Step 5: Otherwise, it is not a Palindrome.

Syntax:
-------
original_number = number
reverse = 0

while number > 0:
    digit = number % 10
    reverse = reverse * 10 + digit
    number //= 10

if original_number == reverse:
    print("Palindrome")
else:
    print("Not a Palindrome")

Important Points:
-----------------
1. A Palindrome reads the same forward and backward.
2. % 10 extracts the last digit.
3. // 10 removes the last digit.
4. Negative numbers are generally not considered Palindrome Numbers.
5. This problem is commonly asked in coding interviews.

"""

# ---------------- Concept 1: Basic Palindrome Number Check ----------------

# Store a number
number = 121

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

# Compare original and reversed numbers
if original_number == reverse:

    # Display Palindrome result
    print(original_number, "is a Palindrome Number")

else:
    # Display Non-Palindrome result
    print(original_number, "is Not a Palindrome Number")



# ---------------- Concept 2: Non-Palindrome Number ----------------

# Store a number
number = 123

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

# Compare both numbers
if original_number == reverse:

    # Display Palindrome result
    print(original_number, "is a Palindrome Number")

else:
    # Display Non-Palindrome result
    print(original_number, "is Not a Palindrome Number")



# ---------------- Concept 3: Using User Input ----------------

# Take a number from the user
number = int(input("Enter a number: "))

# Check whether the number is negative
if number < 0:

    # Display invalid Palindrome message
    print("Negative Numbers are Not Palindrome Numbers")

else:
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

    # Compare original and reversed numbers
    if original_number == reverse:

        # Display Palindrome result
        print(original_number, "is a Palindrome Number")

    else:
        # Display Non-Palindrome result
        print(original_number, "is Not a Palindrome Number")



# ---------------- Concept 4: Using String Slicing ----------------

# Store a number
number = 1221

# Convert the number into String
number_string = str(number)

# Reverse the String
reversed_number = number_string[::-1]

# Compare both Strings
if number_string == reversed_number:

    # Display Palindrome result
    print(number, "is a Palindrome Number")

else:
    # Display Non-Palindrome result
    print(number, "is Not a Palindrome Number")



# ---------------- Concept 5: Palindrome Number Using Function ----------------

# Define a function to check Palindrome
def is_palindrome(number):

    # Negative numbers are not considered Palindrome
    if number < 0:
        return False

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

    # Compare original and reversed numbers
    return original_number == reverse

# Store a number
number = 12321

# Check the result
if is_palindrome(number):

    # Display Palindrome result
    print(number, "is a Palindrome Number")

else:
    # Display Non-Palindrome result
    print(number, "is Not a Palindrome Number")



# ---------------- Concept 6: Check Multiple Numbers ----------------

# Create a List of numbers
numbers = [121, 123, 1221, 45654, 987]

# Check each number
for number in numbers:

    # Convert the number into String
    number_string = str(number)

    # Compare String with its reverse
    if number_string == number_string[::-1]:

        # Display Palindrome result
        print(number, "-> Palindrome")

    else:
        # Display Non-Palindrome result
        print(number, "-> Not a Palindrome")



# ---------------- Concept 7: Check Palindrome Including Zero ----------------

# Store a number
number = 0

# Convert the number into String
number_string = str(number)

# Check whether it is a Palindrome
if number_string == number_string[::-1]:

    # Display Palindrome result
    print(number, "is a Palindrome Number")

else:
    # Display Non-Palindrome result
    print(number, "is Not a Palindrome Number")



# ---------------- Concept 8: Real-Life Example - Palindrome IDs ----------------

# Create a List of identification numbers
identification_numbers = [101, 1221, 1234, 2002]

# Check each identification number
for identification_number in identification_numbers:

    # Convert the number into String
    number_string = str(identification_number)

    # Check whether the ID is Palindrome
    if number_string == number_string[::-1]:

        # Display Palindrome result
        print(identification_number, "is a Palindrome ID")
        
    else:
        # Display Non-Palindrome result
        print(identification_number, "is Not a Palindrome ID")