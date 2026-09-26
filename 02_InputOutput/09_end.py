# ---------------- Python end Parameter ----------------

"""
Definition:
-----------
The end parameter is used with the print() function to specify what should be
printed at the end of the output.

By default, print() ends with a new line.

Syntax:
-------
print(value, end="ending")

Example:
print("Hello", end=" ")
print("Aditya")

Logic:
------
Step 1: Use the print() function.
Step 2: Add the end parameter.
Step 3: Specify what should appear after the output.
Step 4: Python prints the specified value instead of moving to a new line.

Important Points:
-----------------
1. end is used with the print() function.
2. By default, end is equal to a new line (\n).
3. end can be used to print multiple values on the same line.
4. end can contain spaces, symbols, or any String.
5. sep controls the space between values, while end controls the ending.

"""


# ---------------- Concept 1: Default end Behavior ----------------

# print() moves to a new line by default
print("Hello")
print("Aditya")



# ---------------- Concept 2: Using Space with end ----------------

# Print Hello without moving to a new line
print("Hello", end=" ")

# Continue printing on the same line
print("Aditya")



# ---------------- Concept 3: Using Hyphen with end ----------------

# Add a hyphen after Python
print("Python", end=" - ")

# Continue on the same line
print("Programming")



# ---------------- Concept 4: Using Comma with end ----------------

# Add a comma after each value
print("Apple", end=", ")
print("Mango", end=", ")
print("Banana")



# ---------------- Concept 5: Using Empty String with end ----------------

# Prevent space and new line after output
print("Hello", end="")

# Continue immediately after Hello
print("World")



# ---------------- Concept 6: Printing Numbers on the Same Line ----------------

# Print numbers with spaces
print(10, end=" ")
print(20, end=" ")
print(30, end=" ")
print(40)



# ---------------- Concept 7: Using Custom Symbols with end ----------------

# Add arrow after each value
print("Start", end=" -> ")
print("Process", end=" -> ")
print("End")



# ---------------- Concept 8: Using end with Variables ----------------

# Store user information
name = "Aditya"
age = 20

# Print name and age on the same line
print("Name:", name, end=" | ")
print("Age:", age)



# ---------------- Concept 9: Creating a Simple Pattern ----------------

# Print symbols on the same line
print("*", end=" ")
print("*", end=" ")
print("*", end=" ")
print("*", end=" ")
print("*")



# ---------------- Concept 10: Combining sep and end ----------------

# Use custom separator and ending
print("2026", "09", "05", sep="-", end=" ")

# Continue printing on the same line
print("Python Learning")



# ---------------- Concept 11: Using end Inside a Loop ----------------

# Print numbers from 1 to 5 on the same line
for number in range(1, 6):
    print(number, end=" ")

# Move to the next line after the loop
print()