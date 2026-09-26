# ---------------- Python String Modification ----------------

"""
Definition:
-----------
String Modification means creating a modified version of a String.

Strings are Immutable in Python, so individual characters cannot be
changed directly.

Instead, String Methods, Slicing, Concatenation, and Replacement are
used to create a new String.

Common Ways to Modify Strings:
------------------------------
1. upper()
2. lower()
3. replace()
4. strip()
5. Slicing
6. Concatenation
7. join()

Important Points:
-----------------
1. Strings are Immutable.
2. Original Strings are not directly modified.
3. String Methods usually return a new String.
4. Variables can be reassigned to modified Strings.
5. Slicing and Concatenation can modify String content indirectly.

"""

# ---------------- Concept 1: Convert String to Uppercase ----------------

# Create a String
text = "python programming"

# Create a new uppercase String
modified_text = text.upper()

# Display the result
print(modified_text)



# ---------------- Concept 2: Convert String to Lowercase ----------------

# Create a String
text = "PYTHON PROGRAMMING"

# Create a new lowercase String
modified_text = text.lower()

# Display the result
print(modified_text)



# ---------------- Concept 3: Convert String to Title Case ----------------

# Create a String
text = "python programming language"

# Capitalize the first letter of each word
modified_text = text.title()

# Display the result
print(modified_text)



# ---------------- Concept 4: Capitalize First Character ----------------

# Create a String
text = "python programming"

# Capitalize the first character
modified_text = text.capitalize()

# Display the result
print(modified_text)



# ---------------- Concept 5: Replace a Word ----------------

# Create a String
text = "I am learning Java"

# Replace Java with Python
modified_text = text.replace("Java", "Python")

# Display the result
print(modified_text)



# ---------------- Concept 6: Replace Multiple Occurrences ----------------

# Create a String
text = "Java Java Java"

# Replace all occurrences of Java
modified_text = text.replace("Java", "Python")

# Display the result
print(modified_text)



# ---------------- Concept 7: Replace a Single Character ----------------

# Create a String
text = "Python"

# Replace P with J
modified_text = text.replace("P", "J")

# Display the result
print(modified_text)



# ---------------- Concept 8: Remove Spaces Using strip() ----------------

# Create a String with extra spaces
text = "   Python Programming   "

# Remove spaces from both sides
modified_text = text.strip()

# Display the result
print(modified_text)



# ---------------- Concept 9: Remove Left Spaces Using lstrip() ----------------

# Create a String with leading spaces
text = "   Python"

# Remove spaces from the left side
modified_text = text.lstrip()

# Display the result
print(modified_text)



# ---------------- Concept 10: Remove Right Spaces Using rstrip() ----------------

# Create a String with trailing spaces
text = "Python   "

# Remove spaces from the right side
modified_text = text.rstrip()

# Display the result
print(modified_text)



# ---------------- Concept 11: Add Text Using Concatenation ----------------

# Create a String
text = "Hello"

# Create a new String by adding text
modified_text = text + " Aditya"

# Display the result
print(modified_text)



# ---------------- Concept 12: Add Text at the Beginning ----------------

# Create a String
text = "Python"

# Add text before the String
modified_text = "Learn " + text

# Display the result
print(modified_text)



# ---------------- Concept 13: Remove First Character Using Slicing ----------------

# Create a String
text = "Python"

# Create a new String without the first character
modified_text = text[1:]

# Display the result
print(modified_text)



# ---------------- Concept 14: Remove Last Character Using Slicing ----------------

# Create a String
text = "Python"

# Create a new String without the last character
modified_text = text[:-1]

# Display the result
print(modified_text)



# ---------------- Concept 15: Replace First Character Using Slicing ----------------

# Create a String
text = "Python"

# Replace first character by creating a new String
modified_text = "J" + text[1:]

# Display the result
print(modified_text)



# ---------------- Concept 16: Replace Last Character Using Slicing ----------------

# Create a String
text = "Python"

# Replace last character by creating a new String
modified_text = text[:-1] + "!"

# Display the result
print(modified_text)



# ---------------- Concept 17: Insert Text Using Slicing ----------------

# Create a String
text = "Pyhon"

# Insert missing character at index 2
modified_text = text[:2] + "t" + text[2:]

# Display the result
print(modified_text)



# ---------------- Concept 18: Remove a Word Using replace() ----------------

# Create a String
text = "I like Python Programming"

# Remove Programming from the String
modified_text = text.replace(" Programming", "")

# Display the result
print(modified_text)



# ---------------- Concept 19: Swap Uppercase and Lowercase ----------------

# Create a String
text = "PyThOn"

# Swap the character cases
modified_text = text.swapcase()

# Display the result
print(modified_text)



# ---------------- Concept 20: Modify String Using split() and join() ----------------

# Create a String
text = "Python Java C++"

# Split String into a List
words = text.split()

# Join words using a comma
modified_text = ", ".join(words)

# Display the result
print(modified_text)



# ---------------- Concept 21: Replace Spaces with Hyphens ----------------

# Create a String
text = "Python Programming Language"

# Replace spaces with hyphens
modified_text = text.replace(" ", "-")

# Display the result
print(modified_text)



# ---------------- Concept 22: Remove All Spaces ----------------

# Create a String
text = "P y t h o n"

# Remove all spaces
modified_text = text.replace(" ", "")

# Display the result
print(modified_text)



# ---------------- Concept 23: Modify User Input ----------------

# Take input from the user
name = input("Enter your name: ")

# Remove extra spaces
name = name.strip()

# Convert the name to Title Case
name = name.title()

# Display the modified name
print("Welcome,", name)



# ---------------- Concept 24: Real-Life Example - Clean Email Input ----------------

# Take Email input from the user
email = input("Enter your email: ")

# Remove extra spaces
email = email.strip()

# Convert Email to lowercase
email = email.lower()

# Display cleaned Email
print("Clean Email:", email)



# ---------------- Concept 25: Real-Life Example - Create Username ----------------

# Store full name
full_name = "Aditya Gupta"

# Convert name to lowercase
username = full_name.lower()

# Replace spaces with underscores
username = username.replace(" ", "_")

# Add numbers to the username
username = username + "123"

# Display the username
print("Username:", username)