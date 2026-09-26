# ---------------- Python Creating Strings ----------------

"""
Definition:
-----------
A String is a sequence of characters used to store text in Python.

Strings can contain:
- Letters
- Numbers
- Symbols
- Spaces
- Special Characters

Strings can be created using:
1. Single Quotes
2. Double Quotes
3. Triple Single Quotes
4. Triple Double Quotes

Example:
--------
name = "Aditya"

Logic:
------
Step 1: Create a variable.
Step 2: Assign text inside quotes.
Step 3: Python stores the text as a String.
Step 4: Use the String variable when needed.

Syntax:
-------
variable_name = "text"
        or
variable_name = 'text'

Important Points:
-----------------
1. Strings are used to store text.
2. Strings must be written inside quotes.
3. Single and Double Quotes can create Strings.
4. Triple Quotes are useful for Multi-line Strings.
5. Strings are Immutable in Python.
6. The type() function can check whether a value is a String.

"""


# ---------------- Concept 1: Creating String Using Double Quotes ----------------

# Create a String using Double Quotes
name = "Aditya"

# Display the String
print(name)



# ---------------- Concept 2: Creating String Using Single Quotes ----------------

# Create a String using Single Quotes
city = 'Lucknow'

# Display the String
print(city)



# ---------------- Concept 3: String with Numbers ----------------

# Numbers inside quotes are treated as String
number = "12345"

# Display the String
print(number)

# Check the data type
print(type(number))



# ---------------- Concept 4: String with Special Characters ----------------

# Store special characters in a String
message = "Hello! @Python #Programming"

# Display the String
print(message)



# ---------------- Concept 5: Empty String ----------------

# Create an Empty String
text = ""

# Display the Empty String
print(text)

# Check the data type
print(type(text))



# ---------------- Concept 6: String with Spaces ----------------

# Spaces are also characters in a String
full_name = "Aditya Gupta"

# Display the String
print(full_name)



# ---------------- Concept 7: String with Single Quote Inside ----------------

# Use Double Quotes outside
message = "I'm learning Python"

# Display the String
print(message)



# ---------------- Concept 8: String with Double Quote Inside ----------------

# Use Single Quotes outside
message = 'He said "Hello"'

# Display the String
print(message)



# ---------------- Concept 9: Triple Single Quotes ----------------

# Create a Multi-line String
message = '''Hello
Welcome to Python
Programming'''

# Display the Multi-line String
print(message)



# ---------------- Concept 10: Triple Double Quotes ----------------

# Create a Multi-line String
message = """Python
is
Easy"""

# Display the Multi-line String
print(message)



# ---------------- Concept 11: String Variable Reassignment ----------------

# Store the first String value
language = "Python"

# Display the value
print(language)

# Assign a new String value
language = "Java"

# Display the updated value
print(language)



# ---------------- Concept 12: Creating Strings from Different Values ----------------

# Convert Integer to String
age = str(20)

# Convert Float to String
marks = str(95.5)

# Convert Boolean to String
is_student = str(True)

# Display converted Strings
print(age, type(age))
print(marks, type(marks))
print(is_student, type(is_student))



# ---------------- Concept 13: String with Escape Characters ----------------

# Use \n for a new line
message = "Hello\nWelcome to Python"

# Display the String
print(message)



# ---------------- Concept 14: User Input Creates a String ----------------

# Take input from the user
name = input("Enter your name: ")

# Input value is stored as a String
print("Name:", name)

# Check the data type
print(type(name))



# ---------------- Concept 15: Real-Life Example - Student Information ----------------

# Store student information as Strings
name = "Aditya Gupta"
course = "Python Programming"
city = "Lucknow"

# Display student information
print("Name:", name)
print("Course:", course)
print("City:", city)