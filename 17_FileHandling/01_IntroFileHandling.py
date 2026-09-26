# ---------------- Introduction of File Handling ----------------

"""
Definition:
-----------
File Handling is the process of creating, opening, reading, writing, updating, and closing files
using Python.
Python provides the built-in `open()` function to work with files.
File handling is useful for storing data permanently so that it can be used even after the program ends.

Syntax:
-------
file = open("filename", "mode")
file.close()

Examples:
---------
file = open("data.txt", "r")
content = file.read()
file.close()

Logic:
------
Step 1: Open the file using the `open()` function.
Step 2: Specify the file name and required mode.
Step 3: Perform the required operation such as reading or writing.
Step 4: Close the file after completing the operation.
Step 5: Use `with open()` when possible because Python automatically closes the file.

Important Points:
-----------------
1. `open()` is used to open a file.
2. `close()` is used to close an opened file.
3. Common modes are `r`, `w`, `a`, and `x`.
4. `r` is used for reading.
5. `w` is used for writing and can overwrite existing content.
6. `a` is used to add content at the end of a file.
7. `x` is used to create a new file.
8. `with open()` is the recommended way to work with files because it automatically closes the file.
"""


# ---------------- Concept 1: Opening a File ----------------

# Open a file in read mode
file = open("data.txt", "r")

# Close the file after use
file.close()



# ---------------- Concept 2: Writing to a File ----------------

# Open the file in write mode
file = open("data.txt", "w")

# Write data to the file
file.write("Hello Python")

# Close the file
file.close()



# ---------------- Concept 3: Reading from a File ----------------

# Open the file in read mode
file = open("data.txt", "r")

# Read the complete file
content = file.read()

# Display the file content
print(content)

# Close the file
file.close()



# ---------------- Concept 4: Common File Modes ----------------

# Read mode: Read existing file
file = open("data.txt", "r")
file.close()

# Write mode: Write or replace file content
file = open("data.txt", "w")
file.close()

# Append mode: Add content at the end
file = open("data.txt", "a")
file.close()

# Exclusive creation mode: Create a new file
file = open("new_data.txt", "x")
file.close()



# ---------------- Concept 5: Using with open() ----------------

# Open the file using a context manager
with open("data.txt", "r") as file:

    # Read the file content
    content = file.read()

    # Display the content
    print(content)

# File is automatically closed here



# ---------------- Concept 6: Writing and Reading with with open() ----------------

# Open the file in write mode
with open("student.txt", "w") as file:

    # Write data into the file
    file.write("Name: Aditya\n")
    file.write("Age: 20\n")

# Open the file in read mode
with open("student.txt", "r") as file:

    # Read the stored data
    content = file.read()

    # Display the data
    print(content)