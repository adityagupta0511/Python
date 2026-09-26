# ---------------- readline() and readlines() ----------------

"""
Definition:
-----------
The `readline()` method reads one line at a time from a file.
The `readlines()` method reads all remaining lines from a file and returns them as a list.
Both methods move the file cursor forward after reading.

Syntax:
-------
file.readline()
file.readlines()

Examples:
---------
with open("data.txt", "r") as file:
    line = file.readline()

with open("data.txt", "r") as file:
    lines = file.readlines()

Logic:
------
Step 1: Open the file in read mode.
Step 2: Use `readline()` to read one line.
Step 3: Call `readline()` again to read the next line.
Step 4: Use `readlines()` to read all remaining lines as a list.
Step 5: The file cursor moves forward after each read operation.

Important Points:
-----------------
1. `readline()` reads one line at a time.
2. `readlines()` reads all remaining lines.
3. `readline()` returns a string.
4. `readlines()` returns a list of strings.
5. Both methods include the newline character `\n` when it exists.
6. Both methods move the file cursor forward.
7. Use `readline()` when you need to process lines individually.
8. Use `readlines()` when you need all lines as a list.
"""


# ---------------- Concept 1: Basic readline() ----------------

# Open the file in read mode
with open("data.txt", "r") as file:

    # Read the first line
    line = file.readline()

    # Display the line
    print(line)



# ---------------- Concept 2: readline() Multiple Times ----------------

# Open the file in read mode
with open("data.txt", "r") as file:

    # Read the first line
    line1 = file.readline()

    # Read the second line
    line2 = file.readline()

    # Read the third line
    line3 = file.readline()

    print("Line 1:", line1)
    print("Line 2:", line2)
    print("Line 3:", line3)



# ---------------- Concept 3: Basic readlines() ----------------

# Open the file in read mode
with open("data.txt", "r") as file:

    # Read all lines into a list
    lines = file.readlines()

    # Display the list
    print(lines)



# ---------------- Concept 4: readlines() with for Loop ----------------

# Open the file in read mode
with open("data.txt", "r") as file:

    # Read all lines
    lines = file.readlines()

    # Process each line
    for line in lines:
        print(line)



# ---------------- Concept 5: readline() with for Loop ----------------

# Open the file in read mode
with open("data.txt", "r") as file:

    # Read one line at a time
    for line in file:
        print(line)



# ---------------- Concept 6: readline() vs readlines() ----------------

# readline() returns one line
with open("data.txt", "r") as file:
    line = file.readline()

    print("readline():", line)


# readlines() returns multiple lines as a list
with open("data.txt", "r") as file:
    lines = file.readlines()

    print("readlines():", lines)



# ---------------- Concept 7: readline() and File Cursor ----------------

# Open the file in read mode
with open("data.txt", "r") as file:

    # Read the first line
    first_line = file.readline()

    # Read the next line
    second_line = file.readline()

    print("First:", first_line)
    print("Second:", second_line)