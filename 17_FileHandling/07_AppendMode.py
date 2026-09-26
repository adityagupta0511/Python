# ---------------- Append Mode ----------------

"""
Definition:
-----------
Append Mode is used to add new content to the end of an existing file.
Python uses `"a"` as the append mode.
Existing content is preserved, and new content is added at the end of the file.

Syntax:
-------
file = open("filename", "a")
file.write("content")

Examples:
---------
with open("data.txt", "a") as file:
    file.write("New content")

with open("data.txt", "a") as file:
    file.write("\nNew line")

Logic:
------
Step 1: Open the file using `"a"` mode.
Step 2: Python keeps the existing content unchanged.
Step 3: The file cursor is positioned at the end of the file.
Step 4: Use `write()` or `writelines()` to add new content.
Step 5: Close the file or use `with open()`.

Important Points:
-----------------
1. `"a"` stands for append mode.
2. Existing content is not overwritten.
3. New content is added at the end of the file.
4. The file is created automatically if it does not exist.
5. The file cursor is positioned at the end when opened in append mode.
6. Use `write()` to append a string.
7. Use `writelines()` to append multiple strings.
8. Add `\n` manually when new content should appear on a new line.
"""


# ---------------- Concept 1: Basic Append Mode ----------------

# Open the file in append mode
with open("data.txt", "a") as file:

    # Add content at the end
    file.write("Hello Python")



# ---------------- Concept 2: Append Content on a New Line ----------------

# Open the file in append mode
with open("data.txt", "a") as file:

    # Add a new line
    file.write("\nWelcome to Python")



# ---------------- Concept 3: Append Multiple Lines ----------------

# Open the file in append mode
with open("data.txt", "a") as file:

    # Add multiple lines
    file.write("\nPython")
    file.write("\nJava")
    file.write("\nC++")



# ---------------- Concept 4: Append Using writelines() ----------------

lines = [
    "HTML\n",
    "CSS\n",
    "JavaScript\n"
]

# Open the file in append mode
with open("data.txt", "a") as file:

    # Add multiple strings at the end
    file.writelines(lines)



# ---------------- Concept 5: Append Variables to a File ----------------

name = "Aditya"
marks = 85

# Open the file in append mode
with open("student.txt", "a") as file:

    # Add variable values
    file.write(f"\nName: {name}")
    file.write(f"\nMarks: {marks}")



# ---------------- Concept 6: Append Mode Creates a File ----------------

# If the file does not exist, "a" mode creates it
with open("new_data.txt", "a") as file:

    # Write initial content
    file.write("New file created using append mode.")



# ---------------- Concept 7: Append Mode vs Write Mode ----------------

# "w" mode overwrites existing content
with open("write.txt", "w") as file:
    file.write("New Content")


# "a" mode preserves existing content and adds new content
with open("append.txt", "a") as file:
    file.write("Additional Content")