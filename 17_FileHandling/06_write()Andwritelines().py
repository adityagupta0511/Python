# ---------------- write() and writelines() ----------------

"""
Definition:
-----------
The `write()` method is used to write a single string into a file.
The `writelines()` method is used to write multiple strings into a file.
Neither method automatically adds a newline character (`\n`).

Syntax:
-------
file.write(string)
file.writelines(iterable_of_strings)

Examples:
---------
with open("data.txt", "w") as file:
    file.write("Hello Python")

with open("data.txt", "w") as file:
    file.writelines(["Python\n", "Java\n", "C++\n"])

Logic:
------
Step 1: Open the file in write or append mode.
Step 2: Use `write()` to write a single string.
Step 3: Use `writelines()` to write multiple strings.
Step 4: Add `\n` manually when separate lines are required.
Step 5: Close the file or use `with open()`.

Important Points:
-----------------
1. `write()` writes a single string.
2. `writelines()` writes multiple strings from an iterable.
3. Neither `write()` nor `writelines()` automatically adds `\n`.
4. `"w"` mode replaces existing file content.
5. `"a"` mode adds content to the end of the file.
6. `write()` returns the number of characters written.
7. `writelines()` does not return the number of characters written.
8. Use `writelines()` when writing multiple strings together.
"""


# ---------------- Concept 1: Basic write() ----------------

# Open the file in write mode
with open("data.txt", "w") as file:

    # Write a string into the file
    file.write("Hello Python")



# ---------------- Concept 2: write() with Multiple Lines ----------------

# Open the file in write mode
with open("data.txt", "w") as file:

    # Write each line with \n
    file.write("Python\n")
    file.write("Java\n")
    file.write("C++\n")



# ---------------- Concept 3: write() with Variables ----------------

name = "Aditya"
age = 20

# Open the file in write mode
with open("student.txt", "w") as file:

    # Write variable values into the file
    file.write(f"Name: {name}\n")
    file.write(f"Age: {age}\n")



# ---------------- Concept 4: Basic writelines() ----------------

lines = ["Python\n", "Java\n", "C++\n"]

# Open the file in write mode
with open("languages.txt", "w") as file:

    # Write multiple strings
    file.writelines(lines)



# ---------------- Concept 5: writelines() Without Newline ----------------

lines = ["Python", "Java", "C++"]

# Open the file in write mode
with open("languages.txt", "w") as file:

    # Write strings without adding new lines
    file.writelines(lines)



# ---------------- Concept 6: writelines() with Newline ----------------

lines = [
    "Python\n",
    "Java\n",
    "C++\n"
]

# Open the file in write mode
with open("languages.txt", "w") as file:

    # Write each string as a separate line
    file.writelines(lines)



# ---------------- Concept 7: write() vs writelines() ----------------

# write() writes one string
with open("data.txt", "w") as file:
    file.write("Python\n")


# writelines() writes multiple strings
with open("data.txt", "a") as file:
    file.writelines(["Java\n", "C++\n"])