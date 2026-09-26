# ---------------- read() Method ----------------

"""
Definition:
-----------
The `read()` method is used to read data from an opened file.
By default, `read()` reads the entire remaining content of the file.
It can also accept a number to read a specific number of characters.

Syntax:
-------
file.read()
file.read(size)

Examples:
---------
with open("data.txt", "r") as file:
    content = file.read()

with open("data.txt", "r") as file:
    content = file.read(10)

Logic:
------
Step 1: Open the file in read mode.
Step 2: Use the `read()` method on the file object.
Step 3: Without an argument, `read()` reads all remaining content.
Step 4: With a number, `read(size)` reads that many characters.
Step 5: The file cursor moves forward after reading.
Step 6: Use `seek()` to move the cursor back when needed.

Important Points:
-----------------
1. `read()` is used to read file content.
2. `read()` without an argument reads all remaining content.
3. `read(size)` reads a specific number of characters.
4. `read()` returns the file content as a string in text mode.
5. After reading, the file cursor moves to the end of the read content.
6. Calling `read()` again continues from the current cursor position.
7. `with open()` is recommended because it automatically closes the file.
"""


# ---------------- Concept 1: Read the Entire File ----------------

# Open the file in read mode
with open("data.txt", "r") as file:

    # Read the complete file
    content = file.read()

    # Display the content
    print(content)



# ---------------- Concept 2: Read a Specific Number of Characters ----------------

# Open the file in read mode
with open("data.txt", "r") as file:

    # Read the first 10 characters
    content = file.read(10)

    # Display the content
    print(content)



# ---------------- Concept 3: read() Without Argument ----------------

# Open the file in read mode
with open("data.txt", "r") as file:

    # Read all remaining content
    content = file.read()

    print("Content:", content)



# ---------------- Concept 4: read() Multiple Times ----------------

# Open the file in read mode
with open("data.txt", "r") as file:

    # Read the first 5 characters
    first_part = file.read(5)

    # Read the next 5 characters
    second_part = file.read(5)

    print("First Part:", first_part)
    print("Second Part:", second_part)



# ---------------- Concept 5: read() and File Cursor ----------------

# Open the file in read mode
with open("data.txt", "r") as file:

    # Read the first 5 characters
    first_part = file.read(5)

    # Move the cursor back to the beginning
    file.seek(0)

    # Read the complete file again
    content = file.read()

    print("First Part:", first_part)
    print("Complete Content:", content)



# ---------------- Concept 6: read() with try-except ----------------

try:
    # Open the file in read mode
    with open("data.txt", "r") as file:

        # Read the file content
        content = file.read()

        print(content)

except FileNotFoundError:
    # Handle missing file
    print("File does not exist.")