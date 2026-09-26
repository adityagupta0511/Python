# ---------------- tell() Method ----------------

"""
Definition:
-----------
The `tell()` method is used to find the current position of the file cursor.
It returns the position of the cursor as an integer.
The position is measured from the beginning of the file.

Syntax:
-------
file.tell()

Examples:
---------
with open("data.txt", "r") as file:
    position = file.tell()

Logic:
------
Step 1: Open the file in the required mode.
Step 2: The file cursor starts at a particular position.
Step 3: Use `tell()` to check the current cursor position.
Step 4: Read or write data and check the position again.
Step 5: Use `seek()` to move the cursor to another position.

Important Points:
-----------------
1. `tell()` returns the current file cursor position.
2. The returned position is an integer.
3. At the beginning of a text file, `tell()` normally returns `0`.
4. Reading data moves the cursor forward.
5. `seek()` can be used to change the cursor position.
6. `tell()` is commonly used together with `seek()`.
"""


# ---------------- Concept 1: Basic tell() ----------------

# Open the file in read mode
with open("data.txt", "r") as file:

    # Check the initial cursor position
    position = file.tell()

    print("Position:", position)



# ---------------- Concept 2: tell() After Reading ----------------

# Open the file in read mode
with open("data.txt", "r") as file:

    # Check initial position
    print("Initial Position:", file.tell())

    # Read 5 characters
    content = file.read(5)

    # Check position after reading
    print("Position After Reading:", file.tell())



# ---------------- Concept 3: tell() with seek() ----------------

# Open the file in read mode
with open("data.txt", "r") as file:

    # Read some characters
    print(file.read(5))

    # Check current position
    print("Current Position:", file.tell())

    # Move cursor to the beginning
    file.seek(0)

    # Check new position
    print("New Position:", file.tell())



# ---------------- Concept 4: tell() After Multiple Reads ----------------

# Open the file in read mode
with open("data.txt", "r") as file:

    # Read first 5 characters
    file.read(5)

    print("Position:", file.tell())

    # Read next 5 characters
    file.read(5)

    print("Position:", file.tell())



# ---------------- Concept 5: tell() and seek() Together ----------------

# Open the file in read mode
with open("data.txt", "r") as file:

    # Display current position
    print("Position:", file.tell())

    # Move cursor to position 10
    file.seek(10)

    # Display new position
    print("Position:", file.tell())

    # Read from position 10
    content = file.read()

    print("Content:", content)