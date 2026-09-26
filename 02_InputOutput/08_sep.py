# ---------------- Python sep Parameter ----------------

"""
Definition:
-----------
The sep parameter is used with the print() function to specify the separator
between multiple values.

By default, print() separates multiple values with a space.

Syntax:
-------
print(value1, value2, sep="separator")

Example:
print("Python", "AI", sep="-")

Logic:
------
Step 1: Pass multiple values to print().
Step 2: Use the sep parameter.
Step 3: Specify the separator.
Step 4: Python places the separator between the values.

Important Points:
-----------------
1. sep stands for Separator.
2. sep is used with the print() function.
3. The default separator is a space.
4. sep can use any String as a separator.
5. sep works when multiple values are passed to print().

"""

# ---------------- Concept 1: Default Separator ----------------

# By default, print() uses a space
print("Python", "AI", "Machine Learning")



# ---------------- Concept 2: Using Hyphen as Separator ----------------

# Use hyphen between values
print("Python", "AI", "Machine Learning", sep="-")



# ---------------- Concept 3: Using Space with Hyphen ----------------

# Use formatted separator
print("Python", "AI", "Machine Learning", sep=" - ")



# ---------------- Concept 4: Using Comma as Separator ----------------

# Use comma between values
print("Aditya", 20, "Lucknow", sep=", ")



# ---------------- Concept 5: Using Slash as Separator ----------------

# Create a date format
print("05", "09", "2026", sep="/")



# ---------------- Concept 6: Using Colon as Separator ----------------

# Create a time format
print("12", "30", "45", sep=":")



# ---------------- Concept 7: Using Empty String as Separator ----------------

# Join values without spaces
print("P", "Y", "T", "H", "O", "N", sep="")



# ---------------- Concept 8: Using Custom Separator ----------------

# Use a custom symbol
print("Python", "AI", "ML", sep=" | ")



# ---------------- Concept 9: Using sep with Numbers ----------------

# Separate numbers using arrows
print(10, 20, 30, 40, sep=" -> ")



# ---------------- Concept 10: Using sep with Variables ----------------

# Store values in variables
name = "Aditya"
age = 20
city = "Lucknow"

# Print variables with custom separator
print(name, age, city, sep=" | ")



# ---------------- Concept 11: Using sep for File Path Style ----------------

# Create a path using separator
print("Users", "Aditya", "Documents", sep="\\")



# ---------------- Concept 12: Combining Different Data Types ----------------

# Print different data types with separator
print("Name", "Aditya", "Age", 20, "Student", True, sep=" : ")