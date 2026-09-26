# ---------------- Python Fibonacci Series ----------------

"""
Definition:
-----------
The Fibonacci Series is a sequence in which each number is the sum of
the previous two numbers.

The series usually starts with:

0, 1

Example:
--------
0, 1, 1, 2, 3, 5, 8, 13, 21, ...

Logic:
------
Step 1: Start with the first two numbers, 0 and 1.
Step 2: Print the current number.
Step 3: Add the previous two numbers.
Step 4: Update the numbers.
Step 5: Repeat until the required number of terms is reached.

Formula:
--------
next_number = first_number + second_number

Important Points:
-----------------
1. Fibonacci Series starts with 0 and 1.
2. Every next number is the sum of the previous two numbers.
3. Fibonacci can be generated using for loop or while loop.
4. Fibonacci can also be solved using recursion.
5. This problem is commonly asked in coding interviews.

"""

# ---------------- Concept 1: Basic Fibonacci Series ----------------

# Store the number of terms
n = 10

# Initialize the first number
first_number = 0

# Initialize the second number
second_number = 1

# Generate the Fibonacci Series
for count in range(n):

    # Print the current number
    print(first_number)

    # Calculate the next number
    next_number = first_number + second_number

    # Update the first number
    first_number = second_number

    # Update the second number
    second_number = next_number



# ---------------- Concept 2: Fibonacci Series Using while Loop ----------------

# Store the number of terms
n = 10

# Initialize the first number
first_number = 0

# Initialize the second number
second_number = 1

# Initialize the counter
count = 0

# Generate the Fibonacci Series
while count < n:

    # Print the current number
    print(first_number)

    # Calculate the next number
    next_number = first_number + second_number

    # Update the first number
    first_number = second_number

    # Update the second number
    second_number = next_number

    # Increase the counter
    count += 1



# ---------------- Concept 3: Fibonacci Series Using User Input ----------------

# Take the number of terms from the user
n = int(input("Enter the number of terms: "))

# Check whether the input is valid
if n <= 0:

    # Display invalid input message
    print("Please enter a positive number")

else:
    # Initialize the first number
    first_number = 0

    # Initialize the second number
    second_number = 1

    # Generate the Fibonacci Series
    for count in range(n):

        # Print the current number
        print(first_number)

        # Calculate the next number
        next_number = first_number + second_number

        # Update the first number
        first_number = second_number

        # Update the second number
        second_number = next_number



# ---------------- Concept 4: Store Fibonacci Series in a List ----------------

# Store the number of terms
n = 10

# Create an empty List
fibonacci_series = []

# Initialize the first number
first_number = 0

# Initialize the second number
second_number = 1

# Generate the Fibonacci Series
for count in range(n):

    # Add the current number to the List
    fibonacci_series.append(first_number)

    # Calculate the next number
    next_number = first_number + second_number

    # Update the numbers
    first_number = second_number
    second_number = next_number

# Display the complete Fibonacci Series
print("Fibonacci Series:", fibonacci_series)



# ---------------- Concept 5: Fibonacci Series Using Recursion ----------------

# Define a recursive function
def fibonacci(number):

    # Return the number for 0 or 1
    if number <= 1:
        return number

    # Return the sum of previous two Fibonacci numbers
    return fibonacci(number - 1) + fibonacci(number - 2)


# Store the number of terms
n = 10

# Generate the Fibonacci Series
for number in range(n):

    # Print the Fibonacci Number
    print(fibonacci(number))



# ---------------- Concept 6: Find the Nth Fibonacci Number ----------------

# Store the position
n = 10

# Initialize the first number
first_number = 0

# Initialize the second number
second_number = 1

# Find the Nth Fibonacci Number
for count in range(2, n + 1):

    # Calculate the next number
    next_number = first_number + second_number

    # Update the numbers
    first_number = second_number
    second_number = next_number

# Display the Nth Fibonacci Number
print("Fibonacci Number:", second_number)



# ---------------- Concept 7: Fibonacci Series Using Function ----------------

# Define a function to generate Fibonacci Series
def fibonacci_series(n):

    # Initialize the first number
    first_number = 0

    # Initialize the second number
    second_number = 1

    # Generate the Fibonacci Series
    for count in range(n):

        # Print the current number
        print(first_number)

        # Calculate the next number
        next_number = first_number + second_number

        # Update the numbers
        first_number = second_number
        second_number = next_number


# Call the function
fibonacci_series(10)



# ---------------- Concept 8: Check Whether a Number is in Fibonacci Series ----------------

# Store a number
number = 21

# Initialize the first number
first_number = 0

# Initialize the second number
second_number = 1

# Check whether the number exists
while second_number < number:

    # Calculate the next number
    next_number = first_number + second_number

    # Update the numbers
    first_number = second_number
    second_number = next_number

# Check the result
if number == 0 or second_number == number:

    # Display Fibonacci result
    print(number, "is in the Fibonacci Series")

else:
    # Display Non-Fibonacci result
    print(number, "is not in the Fibonacci Series")



# ---------------- Concept 9: Print Fibonacci Series with Positions ----------------

# Store the number of terms
n = 10

# Initialize the first number
first_number = 0

# Initialize the second number
second_number = 1

# Generate the Fibonacci Series
for position in range(n):
    
    # Display position and Fibonacci Number
    print("Position:", position, "Number:", first_number)

    # Calculate the next number
    next_number = first_number + second_number

    # Update the numbers
    first_number = second_number
    second_number = next_number