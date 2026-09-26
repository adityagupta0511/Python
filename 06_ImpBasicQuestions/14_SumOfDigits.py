# ---------------- Python Sum of Digits ----------------

"""
Definition:
-----------
The Sum of Digits means adding all the individual digits of a number.

Example:
--------
Number = 12345

Sum = 1 + 2 + 3 + 4 + 5
Sum = 15

Logic:
------
Step 1: Take a number.
Step 2: Extract the last digit using % 10.
Step 3: Add the digit to the total.
Step 4: Remove the last digit using // 10.
Step 5: Repeat until the number becomes 0.

Syntax:
-------
total = 0

while number > 0:
    digit = number % 10
    total += digit
    number //= 10

Important Points:
-----------------
1. % 10 extracts the last digit.
2. // 10 removes the last digit.
3. Negative numbers should be handled using abs().
4. The sum of digits of 0 is 0.
5. This problem is commonly asked in coding interviews.

"""

# ---------------- Concept 1: Basic Sum of Digits ----------------

# Store a number
number = 12345

# Store the original number
original_number = number

# Initialize total with 0
total = 0

# Calculate the sum of digits
while number > 0:

    # Extract the last digit
    digit = number % 10

    # Add the digit to total
    total += digit

    # Remove the last digit
    number //= 10

# Display the original number
print("Number:", original_number)

# Display the sum of digits
print("Sum of Digits:", total)



# ---------------- Concept 2: Sum of Digits Using User Input ----------------

# Take a number from the user
number = int(input("Enter a number: "))

# Store the original number
original_number = number

# Convert negative number to positive
number = abs(number)

# Initialize total with 0
total = 0

# Calculate the sum of digits
while number > 0:

    # Extract the last digit
    digit = number % 10

    # Add the digit to total
    total += digit

    # Remove the last digit
    number //= 10

# Display the original number
print("Number:", original_number)

# Display the sum of digits
print("Sum of Digits:", total)



# ---------------- Concept 3: Sum of Digits of Zero ----------------

# Store zero
number = 0

# Initialize total with 0
total = 0

# Check whether the number is zero
if number == 0:

    # Display the sum
    print("Sum of Digits:", total)

else:

    # Calculate the sum of digits
    while number > 0:

        # Extract the last digit
        digit = number % 10

        # Add the digit to total
        total += digit

        # Remove the last digit
        number //= 10



# ---------------- Concept 4: Sum of Digits Using String ----------------

# Store a number
number = 12345

# Convert number into String
number_string = str(abs(number))

# Initialize total with 0
total = 0

# Check each digit
for digit in number_string:

    # Convert digit into Integer and add it
    total += int(digit)

# Display the sum
print("Sum of Digits:", total)



# ---------------- Concept 5: Sum Using sum() and Generator Expression ----------------

# Store a number
number = 98765

# Convert digits and calculate their sum
total = sum(int(digit) for digit in str(abs(number)))

# Display the sum
print("Sum of Digits:", total)



# ---------------- Concept 6: Display Each Digit and Total ----------------

# Store a number
number = 1234

# Store the original number
original_number = number

# Initialize total with 0
total = 0

# Calculate the sum
while number > 0:

    # Extract the last digit
    digit = number % 10

    # Display the extracted digit
    print("Digit:", digit)

    # Add the digit to total
    total += digit

    # Remove the last digit
    number //= 10

# Display the original number
print("Number:", original_number)

# Display the final sum
print("Sum of Digits:", total)



# ---------------- Concept 7: Sum of Digits Using a Function ----------------

# Define a function to calculate sum of digits
def sum_of_digits(number):

    # Convert negative number to positive
    number = abs(number)

    # Initialize total with 0
    total = 0

    # Calculate the sum of digits
    while number > 0:

        # Extract the last digit
        digit = number % 10

        # Add the digit to total
        total += digit

        # Remove the last digit
        number //= 10

    # Return the total
    return total

# Call the function
result = sum_of_digits(56789)

# Display the result
print("Sum of Digits:", result)



# ---------------- Concept 8: Sum of Digits for Multiple Numbers ----------------

# Create a List of numbers
numbers = [123, 456, 789]

# Check each number
for number in numbers:

    # Store the original number
    original_number = number

    # Initialize total with 0
    total = 0

    # Calculate the sum of digits
    while number > 0:

        # Extract the last digit
        digit = number % 10

        # Add the digit to total
        total += digit

        # Remove the last digit
        number //= 10

    # Display the number and its digit sum
    print(original_number, "->", total)



# ---------------- Concept 9: Check Digital Root ----------------

# Store a number
number = 98765

# Convert negative number to positive
number = abs(number)

# Keep calculating digit sum until one digit remains
while number >= 10:

    # Initialize total with 0
    total = 0

    # Calculate the sum of digits
    while number > 0:
        
        # Extract the last digit
        digit = number % 10

        # Add the digit to total
        total += digit

        # Remove the last digit
        number //= 10

    # Update number with digit sum
    number = total

# Display the final single digit
print("Digital Root:", number)