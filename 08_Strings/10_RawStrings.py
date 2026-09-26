# ---------------- Python Raw Strings ----------------

"""
Definition:
-----------
A Raw String is a String prefixed with r or R.

In a Raw String, backslashes (\) are treated mostly as literal
characters instead of Escape Characters.

Syntax:
-------
r"text"
  or
R"text"

Example:
--------
path = r"C:\Users\Aditya\Documents"

Raw Strings are commonly used for:
1. File Paths
2. Regular Expressions
3. Strings containing many Backslashes

Important Points:
-----------------
1. Raw Strings use the prefix r or R.
2. Escape sequences like \n and \t are treated as literal characters.
3. Raw Strings are useful for Windows file paths.
4. A Raw String cannot end with an odd number of backslashes.

"""


# ---------------- Concept 1: Basic Raw String ----------------

# Create a Raw String
text = r"Hello\nWelcome to Python"

# \n is displayed as literal characters
print(text)



# ---------------- Concept 2: Normal String vs Raw String ----------------

# Create a Normal String
normal_text = "Hello\nPython"

# Create a Raw String
raw_text = r"Hello\nPython"

# Display Normal String
print("Normal String:")
print(normal_text)

# Display Raw String
print("Raw String:")
print(raw_text)



# ---------------- Concept 3: Raw String with Tab ----------------

# Create a Raw String
text = r"Python\tJava\tC++"

# \t is displayed as literal characters
print(text)



# ---------------- Concept 4: Normal Tab vs Raw String ----------------

# Normal String interprets \t as a Tab
normal_text = "Python\tJava"

# Raw String keeps \t as text
raw_text = r"Python\tJava"

# Display both Strings
print("Normal:", normal_text)
print("Raw:", raw_text)



# ---------------- Concept 5: Windows File Path ----------------

# Store Windows path using Raw String
path = r"C:\Users\Aditya\Documents\Python"

# Display the path
print(path)



# ---------------- Concept 6: Problem with Normal File Path ----------------

# Incorrect Normal String example
"""
path = "C:\Users\Aditya\Documents\Python"

This may cause problems because:
\U can start a Unicode escape sequence.
"""



# ---------------- Concept 7: Normal String with Escaped Backslashes ----------------

# Store file path using double backslashes
path = "C:\\Users\\Aditya\\Documents\\Python"

# Display the path
print(path)



# ---------------- Concept 8: Raw String Makes File Paths Easier ----------------

# Store the same path using Raw String
path = r"C:\Users\Aditya\Documents\Python"

# Display the path
print(path)



# ---------------- Concept 9: Raw String with Regular Expression Pattern ----------------

# Store a Regular Expression pattern
pattern = r"\d+"

# Display the pattern
print(pattern)



# ---------------- Concept 10: Raw String with Multiple Backslashes ----------------

# Store text containing multiple Backslashes
text = r"Folder\Subfolder\File.txt"

# Display the String
print(text)



# ---------------- Concept 11: Using Capital R ----------------

# Create a Raw String using capital R
text = R"Hello\nPython"

# Display the String
print(text)



# ---------------- Concept 12: Raw String with Quotes ----------------

# Use Double Quotes outside
text = r"I'm learning Python"

# Display the String
print(text)



# ---------------- Concept 13: Raw String with Double Quotes ----------------

# Use Single Quotes outside
text = r'He said "Hello"'

# Display the String
print(text)



# ---------------- Concept 14: Raw String with User Input Example ----------------

# Take a folder name from the user
folder = input("Enter folder name: ")

# Create a file path using Raw String style
path = r"C:\Users\Aditya" + "\\" + folder

# Display the path
print("Path:", path)



# ---------------- Concept 15: Raw String Limitation ----------------

# Incorrect example
"""
path = r"C:\Users\Aditya\"

A Raw String cannot end with a single Backslash.
"""



# ---------------- Concept 16: Raw String with Double Backslash at End ----------------

# Store a path ending with two Backslashes
path = r"C:\Users\Aditya\\"

# Display the path
print(path)



# ---------------- Concept 17: Real-Life Example - File Path ----------------

# Store a file path
file_path = r"D:\Projects\Python\main.py"

# Display the file path
print("File Path:", file_path)



# ---------------- Concept 18: Real-Life Example - Regex Pattern ----------------

# Store an Email-like pattern
pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

# Display the pattern
print("Regex Pattern:", pattern)