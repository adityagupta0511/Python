# ---------------- seek() Method ----------------

"""
Definition:
-----------
The `seek()` method is used to move the file cursor to a specific position in a file.
It allows us to move the cursor forward, backward, or back to the beginning of the file.

Syntax:
-------
file.seek(position)
file.seek(position, whence)

Examples:
---------
file.seek(0)
file.seek(5)
file.seek(0, 2)

Logic:
------
Step 1: Open the file in the required mode.
Step 2: Read or write data from the file.
Step 3: Use `seek()` to move the file cursor.
Step 4: The position is measured from the beginning by default.
Step 5: Use `seek(0)` to move the cursor back to the beginning.

Important Points:
-----------------
1. `seek()` changes the current file cursor position.
2. `seek(0)` moves the cursor to the beginning.
3. `seek(n)` moves the cursor to position `n`.
4. `tell()` can be used to check the current cursor position.
5. `seek()` is commonly used with `read()` when data needs to be read again.
6. The optional `whence` argument specifies the reference point.
7. `whence=0` means beginning, `whence=1` means current position, and `whence=2` means end.
"""


# ---------------- Concept 1: Move Cursor to Beginning ----------------

with open("data.txt", "r") as file:

    # Read the first few characters
    print("First:", file.read(5))

    # Move cursor back to the beginning
    file.seek(0)

    # Read from the beginning again
    print("Again:", file.read(5))



# ---------------- Concept 2: Move Cursor to a Specific Position ----------------

with open("data.txt", "r") as file:

    # Move cursor to position 5
    file.seek(5)

    # Read from position 5
    content = file.read()

    print("Content:", content)



# ---------------- Concept 3: seek() with read() ----------------

with open("data.txt", "r") as file:

    # Read first 5 characters
    first = file.read(5)

    # Move cursor back to beginning
    file.seek(0)

    # Read complete content
    content = file.read()

    print("First:", first)
    print("Complete Content:", content)



# ---------------- Concept 4: seek(0) to Read Again ----------------

with open("data.txt", "r") as file:

    # Read the complete file
    content = file.read()

    print("First Read:", content)

    # Move cursor back to beginning
    file.seek(0)

    # Read the file again
    content = file.read()

    print("Second Read:", content)



# ---------------- Concept 5: seek() with whence ----------------

with open("data.txt", "r") as file:

    # Move cursor to the beginning
    file.seek(0, 0)

    print(file.read(5))