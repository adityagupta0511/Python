# ---------------- Opening Files ----------------

"""
Definition:
-----------
Opening a file means creating a connection between a Python program and a file.
Python uses the built-in `open()` function to open files for reading, writing, or other operations.
The `open()` function returns a file object that can be used to work with the file.

Syntax:
-------
file = open("filename", "mode")
file = open("filename", "mode", encoding="utf-8")

Examples:
---------
file = open("data.txt", "r")
file = open("data.txt", "w")
file = open("data.txt", "a")

Logic:
------
Step 1: Specify the file name or file path.
Step 2: Specify the required file mode.
Step 3: `open()` returns a file object.
Step 4: Use the file object to read or write data.
Step 5: Close the file after completing the operation.
Step 6: Prefer `with open()` because it automatically closes the file.

Important Points:
-----------------
1. `open()` is a built-in Python function.
2. The first argument is the file name or path.
3. The second argument specifies the file mode.
4. `"r"` opens a file for reading.
5. `"w"` opens a file for writing and can overwrite existing content.
6. `"a"` opens a file for appending data.
7. `encoding="utf-8"` is commonly used when working with text files.
8. `with open()` is recommended because it automatically closes the file.
"""


# ---------------- Concept 1: Open a File in Read Mode ----------------

# Open the file for reading
file = open("data.txt", "r")

# Display the file object
print(file)

# Close the file
file.close()



# ---------------- Concept 2: Open a File in Write Mode ----------------

# Open the file for writing
file = open("data.txt", "w")

# Write data into the file
file.write("Hello Python")

# Close the file
file.close()



# ---------------- Concept 3: Open a File in Append Mode ----------------

# Open the file for adding data
file = open("data.txt", "a")

# Add data at the end of the file
file.write("\nWelcome to Python")

# Close the file
file.close()



# ---------------- Concept 4: Open a File Using File Path ----------------

# Open a file using its path
file = open("folder/data.txt", "r")

# Close the file
file.close()



# ---------------- Concept 5: Open a File with Encoding ----------------

# Open a text file using UTF-8 encoding
file = open("data.txt", "r", encoding="utf-8")

# Read the file content
content = file.read()

# Display the content
print(content)

# Close the file
file.close()



# ---------------- Concept 6: Opening a File Using with ----------------

# Open the file using a context manager
with open("data.txt", "r", encoding="utf-8") as file:

    # Read the file content
    content = file.read()

    # Display the content
    print(content)

# File is automatically closed here