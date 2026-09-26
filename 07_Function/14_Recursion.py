# ---------------- Python Recursion ----------------

"""
Definition:
-----------
Recursion is a technique where a function calls itself.

A Recursive Function solves a problem by breaking it into smaller
similar problems.

Every Recursive Function must have:
1. Base Case
2. Recursive Case

Base Case:
----------
The condition that stops the function from calling itself.

Recursive Case:
---------------
The part where the function calls itself with a smaller or modified value.

Example:
--------
def countdown(number):
    if number == 0:
        return

    print(number)
    countdown(number - 1)

Logic:
------
Step 1: Call the Recursive Function.
Step 2: Check the Base Case.
Step 3: If Base Case is True, stop the recursion.
Step 4: Otherwise, call the function again.
Step 5: Pass a smaller or modified value.
Step 6: Continue until the Base Case is reached.

Important Points:
-----------------
1. A Recursive Function calls itself.
2. Every Recursive Function needs a Base Case.
3. Without a Base Case, recursion can continue indefinitely.
4. Recursion is useful for problems that can be divided into smaller problems.
5. Recursive calls use the Call Stack.
6. Too many Recursive Calls can cause a RecursionError.

"""


# ---------------- Concept 1: Basic Recursion ----------------

# Define a Recursive Function
def countdown(number):

    # Base Case stops recursion
    if number == 0:
        return

    # Display the current number
    print(number)

    # Recursive Call with smaller value
    countdown(number - 1)

# Start recursion
countdown(5)



# ---------------- Concept 2: Print Numbers from 1 to N ----------------

# Define a Recursive Function
def print_numbers(number):

    # Base Case
    if number == 0:
        return

    # Recursive Call first
    print_numbers(number - 1)

    # Print while returning from recursion
    print(number)

# Start recursion
print_numbers(5)



# ---------------- Concept 3: Calculate Sum Using Recursion ----------------

# Define a Recursive Function
def calculate_sum(number):

    # Base Case
    if number == 1:
        return 1

    # Return current number plus Recursive Call
    return number + calculate_sum(number - 1)

# Calculate sum from 1 to 5
result = calculate_sum(5)

# Display the result
print("Sum:", result)



# ---------------- Concept 4: Factorial Using Recursion ----------------

# Define a Recursive Function
def factorial(number):

    # Base Case
    if number == 0 or number == 1:
        return 1

    # Multiply current number with Recursive Call
    return number * factorial(number - 1)

# Calculate factorial
result = factorial(5)

# Display the result
print("Factorial:", result)



# ---------------- Concept 5: Calculate Power Using Recursion ----------------

# Define a Recursive Function
def calculate_power(base, exponent):

    # Base Case
    if exponent == 0:
        return 1

    # Multiply base with Recursive Call
    return base * calculate_power(base, exponent - 1)

# Calculate power
result = calculate_power(2, 5)

# Display the result
print("Power:", result)



# ---------------- Concept 6: Fibonacci Series Using Recursion ----------------

# Define a Recursive Function
def fibonacci(number):

    # Base Case for first two numbers
    if number <= 1:
        return number

    # Return sum of previous two Fibonacci numbers
    return fibonacci(number - 1) + fibonacci(number - 2)

# Print Fibonacci Series
for number in range(10):
    print(fibonacci(number), end=" ")

print()



# ---------------- Concept 7: Reverse a String Using Recursion ----------------

# Define a Recursive Function
def reverse_string(text):

    # Base Case
    if len(text) <= 1:
        return text

    # Move first character to the end
    return reverse_string(text[1:]) + text[0]

# Store the String
text = "Python"

# Reverse the String
result = reverse_string(text)

# Display the result
print("Reversed String:", result)



# ---------------- Concept 8: Count Digits Using Recursion ----------------

# Define a Recursive Function
def count_digits(number):

    # Base Case for single digit
    if number < 10:
        return 1

    # Remove last digit and count again
    return 1 + count_digits(number // 10)

# Store a number
number = 12345

# Count the digits
result = count_digits(number)

# Display the result
print("Total Digits:", result)



# ---------------- Concept 9: Sum of Digits Using Recursion ----------------

# Define a Recursive Function
def sum_of_digits(number):

    # Base Case
    if number == 0:
        return 0

    # Add last digit with Recursive Call
    return number % 10 + sum_of_digits(number // 10)

# Store a number
number = 12345

# Calculate sum of digits
result = sum_of_digits(number)

# Display the result
print("Sum of Digits:", result)



# ---------------- Concept 10: Check Palindrome Using Recursion ----------------

# Define a Recursive Function
def is_palindrome(text):

    # Base Case
    if len(text) <= 1:
        return True

    # Compare first and last characters
    if text[0] != text[-1]:
        return False

    # Check remaining characters recursively
    return is_palindrome(text[1:-1])

# Store a String
text = "madam"

# Check whether the String is Palindrome
if is_palindrome(text):
    print("Palindrome")
else:
    print("Not Palindrome")



# ---------------- Concept 11: Recursion with User Input ----------------

# Define a Recursive Function
def calculate_sum(number):

    # Base Case
    if number == 0:
        return 0

    # Add numbers recursively
    return number + calculate_sum(number - 1)

# Take a number from the user
number = int(input("Enter a number: "))

# Calculate the sum
result = calculate_sum(number)

# Display the result
print("Sum:", result)



# ---------------- Concept 12: Base Case Is Important ----------------

# Incorrect Recursive Function Example
"""
def infinite_recursion():
    print("Hello")
    infinite_recursion()

This causes RecursionError because there is no Base Case.
"""



# ---------------- Concept 13: Real-Life Example - Countdown Timer Logic ----------------

# Define a Recursive Function
def launch_countdown(number):
    
    # Base Case
    if number == 0:
        print("Launch!")
        return

    # Display countdown number
    print(number)

    # Continue countdown
    launch_countdown(number - 1)

# Start the countdown
launch_countdown(5)