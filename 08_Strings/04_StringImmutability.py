# ---------------- Python String Immutability ----------------

"""
Definition:
-----------
String Immutability means that once a String is created, its individual
characters cannot be changed.

In Python, Strings are Immutable objects.

Example:
--------
text = "Python"

text[0] = "J"

The above code produces a TypeError because String characters cannot
be modified using Indexing.

Logic:
------
Step 1: Create a String.
Step 2: Python stores the String as an Immutable object.
Step 3: You cannot change an individual character directly.
Step 4: Create a new String instead when changes are needed.

Important Points:
-----------------
1. Strings are Immutable in Python.
2. Individual characters cannot be changed using Indexing.
3. String methods usually return a new String.
4. String concatenation creates a new String.
5. Variables can be reassigned to a new String.

"""


# ---------------- Concept 1: String Characters Cannot Be Changed ----------------

# Create a String
text = "Python"

# Incorrect example
"""
text[0] = "J"

This produces a TypeError because String characters
cannot be changed directly.
"""



# ---------------- Concept 2: Create a New String Instead ----------------

# Create a String
text = "Python"

# Create a new String with modified first character
new_text = "J" + text[1:]

# Display the new String
print(new_text)



# ---------------- Concept 3: Variable Reassignment ----------------

# Store the first String
language = "Python"

# Display the original value
print(language)

# Reassign the variable to a new String
language = "Java"

# Display the new value
print(language)



# ---------------- Concept 4: String Concatenation Creates New String ----------------

# Create the first String
first_name = "Aditya"

# Create the second String
last_name = "Gupta"

# Combine both Strings
full_name = first_name + " " + last_name

# Display the new String
print(full_name)



# ---------------- Concept 5: Using upper() Does Not Modify Original String ----------------

# Create a String
text = "python"

# Create a new uppercase String
uppercase_text = text.upper()

# Display the original String
print("Original:", text)

# Display the new String
print("Uppercase:", uppercase_text)



# ---------------- Concept 6: Using lower() Does Not Modify Original String ----------------

# Create a String
text = "PYTHON"

# Create a new lowercase String
lowercase_text = text.lower()

# Display the original String
print("Original:", text)

# Display the new String
print("Lowercase:", lowercase_text)



# ---------------- Concept 7: Using replace() Creates New String ----------------

# Create a String
text = "I like Java"

# Replace Java with Python
new_text = text.replace("Java", "Python")

# Display the original String
print("Original:", text)

# Display the new String
print("Modified:", new_text)



# ---------------- Concept 8: String Slicing Creates New String ----------------

# Create a String
text = "Python"

# Extract part of the String
new_text = text[:3]

# Display the original String
print("Original:", text)

# Display the sliced String
print("Sliced:", new_text)



# ---------------- Concept 9: Add Text to a String Variable ----------------

# Create a String
message = "Hello"

# Create a new String and reassign it
message = message + " Aditya"

# Display the updated variable
print(message)



# ---------------- Concept 10: Remove a Character Using Slicing ----------------

# Create a String
text = "Python"

# Remove the first character by creating a new String
new_text = text[1:]

# Display the new String
print(new_text)



# ---------------- Concept 11: Replace a Character Using Slicing ----------------

# Create a String
text = "Python"

# Replace the first character
new_text = "J" + text[1:]

# Display the new String
print(new_text)



# ---------------- Concept 12: String Methods Return New Strings ----------------

# Create a String
text = "  Python  "

# Create a new String without extra spaces
new_text = text.strip()

# Display the original String
print("Original:", text)

# Display the new String
print("Modified:", new_text)



# ------ Concept 13: Check Object Identity Before and After Modification ------

# Create a String
text = "Python"

# Store the original object ID
original_id = id(text)

# Create a new String
text = text + " Programming"

# Store the new object ID
new_id = id(text)

# Display both object IDs
print("Original ID:", original_id)
print("New ID:", new_id)



# ---------------- Concept 14: Real-Life Example - Update Username ----------------

# Store the original username
username = "aditya123"

# Create a new username
new_username = username.upper()

# Display the original username
print("Original Username:", username)

# Display the updated username
print("New Username:", new_username)