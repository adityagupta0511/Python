# ---------------- File Modes ----------------

"""
Definition:
-----------
File Modes specify how a file should be opened and what operations Python can perform on it.
The mode is passed as the second argument to the `open()` function.
Common modes are `r` for reading, `w` for writing, `a` for appending, and `x` for creating.

Syntax:
-------
open("filename", "r")
open("filename", "w")
open("filename", "a")
open("filename", "x")
open("filename", "r+")
open("filename", "w+")
open("filename", "a+")

Examples:
---------
file = open("data.txt", "r")
file = open("data.txt", "w")
file = open("data.txt", "a")
file = open("data.txt", "x")

Logic:
------
Step 1: Pass the file name to `open()`.
Step 2: Pass the required mode as the second argument.
Step 3: Python opens the file according to the specified mode.
Step 4: Perform the required read or write operation.
Step 5: Close the file or use `with open()` to close it automatically.

Important Points:
-----------------
1. `"r"` means read mode.
2. `"w"` means write mode and replaces existing content.
3. `"a"` means append mode and adds data at the end.
4. `"x"` means create mode and creates a new file.
5. `"r+"` allows reading and writing.
6. `"w+"` allows reading and writing but overwrites existing content.
7. `"a+"` allows reading and appending.
8. `"b"` is used for binary files, such as images and PDFs.
9. `"t"` represents text mode and is the default mode.
10. Use `with open()` to automatically close the file.
"""


# ---------------- Concept 1: Read Mode - "r" ----------------

# Open the file for reading
with open("data.txt", "r") as file:

    # Read the file content
    content = file.read()

    # Display the content
    print(content)



# ---------------- Concept 2: Write Mode - "w" ----------------

# Open the file for writing
with open("data.txt", "w") as file:

    # Write new content
    file.write("Hello Python")

# Existing content is replaced



# ---------------- Concept 3: Append Mode - "a" ----------------

# Open the file for appending
with open("data.txt", "a") as file:

    # Add content at the end
    file.write("\nWelcome to Python")

# Existing content remains unchanged



# ---------------- Concept 4: Create Mode - "x" ----------------

# Create a new file
with open("new_data.txt", "x") as file:

    # Write initial content
    file.write("New File Created")

# Raises FileExistsError if the file already exists



# ---------------- Concept 5: Read and Write Mode - "r+" ----------------

# Open an existing file for reading and writing
with open("data.txt", "r+") as file:

    # Read existing content
    content = file.read()

    # Display the content
    print(content)



# ---------------- Concept 6: Write and Read Mode - "w+" ----------------

# Open the file for writing and reading
with open("data.txt", "w+") as file:

    # Write new content
    file.write("Python File Handling")

    # Move the file cursor to the beginning
    file.seek(0)

    # Read the content
    content = file.read()

    # Display the content
    print(content)



# ---------------- Concept 7: Append and Read Mode - "a+" ----------------

# Open the file for appending and reading
with open("data.txt", "a+") as file:

    # Add new content
    file.write("\nLearning Python")

    # Move the cursor to the beginning
    file.seek(0)

    # Read the complete content
    content = file.read()

    # Display the content
    print(content)



# ---------------- Concept 8: Binary Mode - "rb" and "wb" ----------------

# Open a binary file for reading
with open("image.jpg", "rb") as file:

    # Read binary data
    data = file.read()

    print("Binary Data Read")


# Open a binary file for writing
with open("copy.jpg", "wb") as file:

    # Write binary data
    file.write(data)

    print("Binary Data Written")