# ---------------- Python Multiplication Table ----------------

"""
Definition:
-----------
A Multiplication Table displays the multiples of a number.

For example, the multiplication table of 5 is:

5 x 1 = 5
5 x 2 = 10
5 x 3 = 15

Loops are commonly used to generate multiplication tables.

Logic:
------
Step 1: Take a number.
Step 2: Start the counter from 1.
Step 3: Multiply the number by the counter.
Step 4: Display the result.
Step 5: Repeat until the required limit is reached.

Syntax:
-------
for count in range(1, 11):
    print(number, "x", count, "=", number * count)

Important Points:
-----------------
1. for loop is commonly used for multiplication tables.
2. range() controls the number of iterations.
3. The multiplication table usually starts from 1.
4. The limit can be changed according to requirements.

"""

# ---------------- Concept 1: Basic Multiplication Table ----------------

# Store a number
number = 5

# Generate the table from 1 to 10
for count in range(1, 11):

    # Calculate and display the result
    print(number, "x", count, "=", number * count)



# ---------------- Concept 2: Multiplication Table Using User Input ----------------

# Take a number from the user
number = int(input("Enter a number: "))

# Generate the table from 1 to 10
for count in range(1, 11):

    # Display the multiplication result
    print(number, "x", count, "=", number * count)



# ---------------- Concept 3: Multiplication Table Using while Loop ----------------

# Store a number
number = 7

# Initialize the counter
count = 1

# Generate the table until 10
while count <= 10:

    # Display the multiplication result
    print(number, "x", count, "=", number * count)

    # Move to the next multiplier
    count += 1



# ---------------- Concept 4: Custom Range Multiplication Table ----------------

# Take a number from the user
number = int(input("Enter a number: "))

# Take the starting value
start = int(input("Enter starting value: "))

# Take the ending value
end = int(input("Enter ending value: "))

# Generate the table for the custom range
for count in range(start, end + 1):

    # Display the multiplication result
    print(number, "x", count, "=", number * count)



# ---------------- Concept 5: Multiplication Table Up to 20 ----------------

# Store a number
number = 8

# Generate the table from 1 to 20
for count in range(1, 21):

    # Display the multiplication result
    print(number, "x", count, "=", number * count)



# ---------------- Concept 6: Multiple Multiplication Tables ----------------

# Generate tables from 1 to 5
for number in range(1, 6):

    # Display the table heading
    print("Multiplication Table of", number)

    # Generate each multiplication table
    for count in range(1, 11):

        # Display the multiplication result
        print(number, "x", count, "=", number * count)

    # Print a separator
    print()



# ---------------- Concept 7: Reverse Multiplication Table ----------------

# Store a number
number = 5

# Generate the table from 10 to 1
for count in range(10, 0, -1):

    # Display the multiplication result
    print(number, "x", count, "=", number * count)



# ---------------- Concept 8: Multiplication Table Using Function ----------------

# Define a function to print a table
def multiplication_table(number, limit):

    # Generate the multiplication table
    for count in range(1, limit + 1):

        # Display the multiplication result
        print(number, "x", count, "=", number * count)

# Call the function
multiplication_table(6, 10)



# ---------------- Concept 9: Real-Life Example - Student Practice Tables ----------------

# Create a List of numbers
numbers = [2, 5, 10]

# Generate a table for each number
for number in numbers:

    # Display the table heading
    print("Table of", number)

    # Generate the table from 1 to 10
    for count in range(1, 11):
        
        # Display the multiplication result
        print(number, "x", count, "=", number * count)

    # Print a separator
    print()