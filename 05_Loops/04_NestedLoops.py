# ---------------- Python Nested Loops ----------------

"""
Definition:
-----------
A Nested Loop means placing one loop inside another loop.

The inner loop executes completely for every iteration of the outer loop.

Nested Loops can be created using:
- for loop inside for loop
- while loop inside while loop
- for loop inside while loop
- while loop inside for loop

Syntax:
-------
for outer_variable in sequence:
    for inner_variable in sequence:
        statement

Example:
for row in range(1, 4):
    for column in range(1, 4):
        print(row, column)

Logic:
------
Step 1: The outer loop starts its first iteration.
Step 2: The inner loop executes completely.
Step 3: The outer loop moves to the next iteration.
Step 4: The inner loop executes completely again.
Step 5: The process continues until the outer loop finishes.

Important Points:
-----------------
1. A Nested Loop is a loop inside another loop.
2. The inner loop completes all its iterations for each outer loop iteration.
3. Nested Loops are useful for patterns and matrices.
4. Too many Nested Loops can increase program execution time.
5. Nested Loops can combine for and while loops.

"""

# ---------------- Concept 1: Basic Nested for Loop ----------------

# Run the outer loop
for i in range(1, 4):

    # Run the inner loop for each outer iteration
    for j in range(1, 4):

        # Print the current values
        print(i, j)



# ---------------- Concept 2: Understanding Outer and Inner Loop ----------------

# Run the outer loop
for outer in range(1, 3):

    # Print the outer loop value
    print("Outer:", outer)

    # Run the inner loop
    for inner in range(1, 4):

        # Print the inner loop value
        print("Inner:", inner)



# ---------------- Concept 3: Rectangle Pattern ----------------

# Run the loop for rows
for row in range(1, 4):

    # Run the loop for columns
    for column in range(1, 6):

        # Print star without moving to the next line
        print("*", end=" ")

    # Move to the next line after each row
    print()



# ---------------- Concept 4: Square Pattern ----------------

# Run the loop for rows
for row in range(1, 5):

    # Run the loop for columns
    for column in range(1, 5):

        # Print star without moving to the next line
        print("*", end=" ")

    # Move to the next line
    print()



# ---------------- Concept 5: Number Pattern ----------------

# Run the loop for rows
for row in range(1, 4):

    # Run the loop for columns
    for column in range(1, 4):

        # Print the column number
        print(column, end=" ")

    # Move to the next line
    print()



# ---------------- Concept 6: Row Number Pattern ----------------

# Run the loop for rows
for row in range(1, 4):

    # Run the loop for columns
    for column in range(1, 4):

        # Print the row number
        print(row, end=" ")

    # Move to the next line
    print()



# ---------------- Concept 7: Multiplication Table ----------------

# Run the outer loop for numbers
for number in range(1, 4):

    # Print the current table heading
    print("Table of", number)

    # Run the inner loop for multipliers
    for count in range(1, 6):

        # Calculate and print the multiplication result
        print(number, "x", count, "=", number * count)



# ---------------- Concept 8: Nested while Loop ----------------

# Initialize the outer counter
i = 1

# Run the outer loop
while i <= 3:

    # Initialize the inner counter
    j = 1

    # Run the inner loop
    while j <= 3:

        # Print the current values
        print(i, j)

        # Increase the inner counter
        j += 1

    # Increase the outer counter
    i += 1



# ---------------- Concept 9: for Loop Inside while Loop ----------------

# Initialize the outer counter
i = 1

# Run the while loop
while i <= 3:

    # Run the inner for loop
    for j in range(1, 4):

        # Print the current values
        print(i, j)

    # Increase the outer counter
    i += 1



# ---------------- Concept 10: while Loop Inside for Loop ----------------

# Run the outer for loop
for i in range(1, 4):

    # Initialize the inner counter
    j = 1

    # Run the inner while loop
    while j <= 3:

        # Print the current values
        print(i, j)

        # Increase the inner counter
        j += 1



# ---------------- Concept 11: Triangle Star Pattern ----------------

# Run the loop for rows
for row in range(1, 6):

    # Run the loop based on the row number
    for column in range(row):

        # Print star without moving to the next line
        print("*", end=" ")

    # Move to the next line
    print()



# ---------------- Concept 12: Reverse Triangle Pattern ----------------

# Run the loop from 5 to 1
for row in range(5, 0, -1):

    # Run the loop based on the row number
    for column in range(row):

        # Print star without moving to the next line
        print("*", end=" ")

    # Move to the next line
    print()



# ---------------- Concept 13: User Input Example ----------------

# Take the number of rows from the user
rows = int(input("Enter number of rows: "))

# Run the loop for each row
for row in range(1, rows + 1):

    # Print stars based on the row number
    for column in range(row):

        # Print star
        print("*", end=" ")

    # Move to the next line
    print()



# ---------------- Concept 14: Matrix Example ----------------

# Create a two-dimensional List
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Iterate through each row
for row in matrix:

    # Iterate through each value in the row
    for value in row:

        # Print the matrix value
        print(value, end=" ")

    # Move to the next row
    print()



# ---------------- Concept 15: Finding Matching Values ----------------

# Create the first List
list1 = [1, 2, 3]

# Create the second List
list2 = [2, 3, 4]

# Compare each value from both Lists
for value1 in list1:

    # Check each value in the second List
    for value2 in list2:

        # Check whether both values are equal
        if value1 == value2:
            
            # Print the matching value
            print("Match Found:", value1)