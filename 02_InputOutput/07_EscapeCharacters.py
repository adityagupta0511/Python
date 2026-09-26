# ---------------- Python Escape Characters ----------------

"""
Definition:
-----------
Escape Characters are special characters used inside Strings.

They start with a backslash (\) and allow us to perform special actions
such as creating a new line, adding a tab, or displaying quotes.

Common Escape Characters:
-------------------------
\n  -> New Line
\t  -> Horizontal Tab
\\  -> Backslash
\'  -> Single Quote
\"  -> Double Quote
\r  -> Carriage Return
\b  -> Backspace

Syntax:
-------
"Text \n Text"

"Text \t Text"

"Text \" Text \""

Logic:
------
Step 1: Write a backslash (\).
Step 2: Add an escape character after the backslash.
Step 3: Python performs the special action.

Important Points:
-----------------
1. Escape Characters are used inside Strings.
2. Escape Characters start with a backslash (\).
3. \n is used to create a new line.
4. \t is used to create horizontal spacing.
5. \\ is used to display a backslash.
6. \" and \' are used to display quotes inside Strings.

"""

# ---------------- Concept 1: New Line (\n) ----------------

# \n moves text to the next line
print("Hello\nAditya")



# ---------------- Concept 2: Multiple New Lines ----------------

# Each \n creates a new line
print("Python\nAI\nMachine Learning")



# ---------------- Concept 3: Horizontal Tab (\t) ----------------

# \t adds horizontal tab spacing
print("Name:\tAditya")



# ---------------- Concept 4: Multiple Tabs ----------------

# Tabs separate multiple values
print("Name:\tAditya\tAge:\t20")



# ---------------- Concept 5: Backslash (\\) ----------------

# \\ displays a single backslash
print("C:\\Users\\Aditya\\Documents")



# ---------------- Concept 6: Single Quote (\') ----------------

# \' displays a single quote inside a String
print('It\'s a beautiful day')



# ---------------- Concept 7: Double Quote (\") ----------------

# \" displays double quotes inside a String
print("He said, \"Hello Aditya\"")



# ---------------- Concept 8: Carriage Return (\r) ----------------

# \r moves the cursor to the beginning of the line
print("Hello\rPython")



# ---------------- Concept 9: Backspace (\b) ----------------

# \b removes the previous character
print("Hello\bPython")



# ---------------- Concept 10: Combining Escape Characters ----------------

# Combine new line and tab
print("Student Information:\nName:\tAditya\nAge:\t20\nCity:\tLucknow")



# ---------------- Concept 11: Using Escape Characters in Variables ----------------

# Store formatted text in a variable
message = "Hello\nWelcome to Python"

# Display the formatted message
print(message)



# ---------------- Concept 12: Raw String ----------------

# r prevents Python from interpreting escape characters
path = r"C:\Users\Aditya\Documents"

print(path)