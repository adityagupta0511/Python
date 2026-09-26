# ---------------- Python Pattern Problems ----------------

"""
Definition:
-----------
Pattern Problems use loops to print shapes, numbers, characters, or symbols
in a specific format.

Nested Loops are commonly used for Pattern Problems.

The outer loop usually controls the rows.
The inner loop usually controls the columns.

Common Patterns:
----------------
- Star Patterns
- Number Patterns
- Character Patterns
- Pyramid Patterns
- Reverse Patterns

Logic:
------
Step 1: Decide the number of rows.
Step 2: Use the outer loop to control rows.
Step 3: Use the inner loop to control columns.
Step 4: Print the required value.
Step 5: Move to the next line after each row.

Important Points:
-----------------
1. Pattern Problems mainly use Nested Loops.
2. The outer loop controls the number of rows.
3. The inner loop controls the number of values in each row.
4. end=" " keeps printing on the same line.
5. print() moves to the next line after each row.

"""


# ---------------- Concept 1: Square Star Pattern ----------------

# Run the loop for 5 rows
for row in range(5):

    # Run the loop for 5 columns
    for column in range(5):

        # Print a star on the same line
        print("*", end=" ")

    # Move to the next line
    print()



# ---------------- Concept 2: Right Triangle Star Pattern ----------------

# Run the loop for 5 rows
for row in range(1, 6):

    # Print stars based on the row number
    for column in range(row):

        # Print a star on the same line
        print("*", end=" ")

    # Move to the next line
    print()



# ---------------- Concept 3: Reverse Right Triangle Star Pattern ----------------

# Start from 5 stars and decrease to 1
for row in range(5, 0, -1):

    # Print stars based on the row number
    for column in range(row):

        # Print a star on the same line
        print("*", end=" ")

    # Move to the next line
    print()



# ---------------- Concept 4: Left Triangle Star Pattern ----------------

# Run the loop for 5 rows
for row in range(1, 6):

    # Print spaces before stars
    for space in range(5 - row):

        # Print empty space
        print(" ", end=" ")

    # Print stars
    for star in range(row):

        # Print a star
        print("*", end=" ")

    # Move to the next line
    print()



# ---------------- Concept 5: Pyramid Star Pattern ----------------

# Run the loop for 5 rows
for row in range(1, 6):

    # Print spaces before stars
    for space in range(5 - row):

        # Print empty space
        print(" ", end="")

    # Print stars for the pyramid
    for star in range(2 * row - 1):

        # Print a star
        print("*", end="")

    # Move to the next line
    print()



# ---------------- Concept 6: Inverted Pyramid Star Pattern ----------------

# Start from 5 rows and decrease to 1
for row in range(5, 0, -1):

    # Print spaces before stars
    for space in range(5 - row):

        # Print empty space
        print(" ", end="")

    # Print stars for the inverted pyramid
    for star in range(2 * row - 1):

        # Print a star
        print("*", end="")

    # Move to the next line
    print()



# ---------------- Concept 7: Diamond Star Pattern ----------------

# Print the upper pyramid
for row in range(1, 6):

    # Print spaces before stars
    for space in range(5 - row):

        # Print empty space
        print(" ", end="")

    # Print stars
    for star in range(2 * row - 1):

        # Print a star
        print("*", end="")

    # Move to the next line
    print()

# Print the lower inverted pyramid
for row in range(4, 0, -1):

    # Print spaces before stars
    for space in range(5 - row):

        # Print empty space
        print(" ", end="")

    # Print stars
    for star in range(2 * row - 1):

        # Print a star
        print("*", end="")

    # Move to the next line
    print()



# ---------------- Concept 8: Square Number Pattern ----------------

# Run the loop for 5 rows
for row in range(1, 6):

    # Run the loop for 5 columns
    for column in range(1, 6):

        # Print the column number
        print(column, end=" ")

    # Move to the next line
    print()



# ---------------- Concept 9: Row Number Pattern ----------------

# Run the loop for 5 rows
for row in range(1, 6):

    # Print the row number multiple times
    for column in range(1, 6):

        # Print the current row number
        print(row, end=" ")

    # Move to the next line
    print()



# ---------------- Concept 10: Increasing Number Pattern ----------------

# Run the loop for 5 rows
for row in range(1, 6):

    # Print numbers from 1 to the row number
    for number in range(1, row + 1):

        # Print the current number
        print(number, end=" ")

    # Move to the next line
    print()



# ---------------- Concept 11: Reverse Number Pattern ----------------

# Start from 5 rows and decrease
for row in range(5, 0, -1):

    # Print numbers from 1 to the row number
    for number in range(1, row + 1):

        # Print the current number
        print(number, end=" ")

    # Move to the next line
    print()



# ---------------- Concept 12: Same Number Triangle Pattern ----------------

# Run the loop for 5 rows
for row in range(1, 6):

    # Print the row number based on the row count
    for number in range(row):

        # Print the current row number
        print(row, end=" ")

    # Move to the next line
    print()



# ---------------- Concept 13: Continuous Number Pattern ----------------

# Initialize the starting number
number = 1

# Run the loop for 5 rows
for row in range(1, 6):

    # Print numbers based on the row number
    for column in range(row):

        # Print the current number
        print(number, end=" ")

        # Increase the number
        number += 1

    # Move to the next line
    print()



# ---------------- Concept 14: Alphabet Triangle Pattern ----------------

# Run the loop for 5 rows
for row in range(1, 6):

    # Start with ASCII value of A
    character = 65

    # Print characters based on the row number
    for column in range(row):

        # Convert ASCII value to character
        print(chr(character), end=" ")

        # Move to the next character
        character += 1

    # Move to the next line
    print()



# ---------------- Concept 15: Same Alphabet Triangle Pattern ----------------

# Run the loop for 5 rows
for row in range(5):

    # Convert row number into an alphabet
    character = chr(65 + row)

    # Print the character multiple times
    for column in range(row + 1):

        # Print the current character
        print(character, end=" ")

    # Move to the next line
    print()



# ---------------- Concept 16: Floyd's Triangle ----------------

# Initialize the starting number
number = 1

# Run the loop for 5 rows
for row in range(1, 6):

    # Print numbers based on the row number
    for column in range(row):

        # Print the current number
        print(number, end=" ")

        # Increase the number
        number += 1

    # Move to the next line
    print()



# ---------------- Concept 17: Hollow Square Pattern ----------------

# Run the loop for 5 rows
for row in range(1, 6):

    # Run the loop for 5 columns
    for column in range(1, 6):

        # Check whether the position is a border
        if row == 1 or row == 5 or column == 1 or column == 5:

            # Print a star at the border
            print("*", end=" ")
        else:

            # Print an empty space inside
            print(" ", end=" ")

    # Move to the next line
    print()



# ---------------- Concept 18: User Input Pattern ----------------

# Take the number of rows from the user
rows = int(input("Enter number of rows: "))

# Run the loop for each row
for row in range(1, rows + 1):

    # Print stars based on the row number
    for column in range(row):
        
        # Print a star
        print("*", end=" ")

    # Move to the next line
    print()