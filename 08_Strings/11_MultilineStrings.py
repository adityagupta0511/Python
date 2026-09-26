# ---------------- Python Multiline Strings ----------------

"""
Definition:
-----------
A Multiline String is a String that contains text on multiple lines.

Multiline Strings are created using:

1. Triple Double Quotes ("*3)
2. Triple Single Quotes (''')

They are useful for:
- Long text
- Messages
- Paragraphs
- Documentation
- SQL Queries
- Templates

Syntax:
-------
text = \"\"\"
Line 1
Line 2
Line 3
\"\"\"

or

text = '''
Line 1
Line 2
Line 3
'''

Important Points:
-----------------
1. Triple quotes create Multiline Strings.
2. Line breaks are preserved inside the String.
3. Both triple single and triple double quotes can be used.
4. Multiline Strings can contain quotes.
5. Triple quotes are also commonly used for Docstrings.

"""


# ---------------- Concept 1: Basic Multiline String ----------------

# Create a Multiline String
text = """
Hello
Welcome to Python
Programming
"""

# Display the String
print(text)



# ---------------- Concept 2: Triple Single Quotes ----------------

# Create a Multiline String using triple single quotes
text = '''
Python
Java
C++
'''

# Display the String
print(text)



# ---------------- Concept 3: Triple Double Quotes ----------------

# Create a Multiline String using triple double quotes
text = """
Python is easy to learn.
Python is powerful.
Python is popular.
"""

# Display the String
print(text)



# ---------------- Concept 4: Line Breaks Are Preserved ----------------

# Create a Multiline String
message = """First Line
Second Line
Third Line"""

# Display the String
print(message)



# ---------------- Concept 5: Multiline String with Quotes ----------------

# Create a String containing single and double quotes
text = """
He said, "Python is easy."
It's a great programming language.
"""

# Display the String
print(text)



# ---------------- Concept 6: Store Address ----------------

# Create a Multiline Address
address = """
Aditya Gupta
Lucknow, Uttar Pradesh
India
"""

# Display the Address
print(address)



# ------- Concept 7: Multiline String with Variables Using f-String ----------------

# Store variables
name = "Aditya"
course = "Python Programming"

# Create a formatted Multiline String
message = f"""
Student Name: {name}
Course: {course}
Status: Learning
"""

# Display the formatted String
print(message)



# ---------------- Concept 8: Multiline String with Escape Characters ----------------

# Create a normal String using \n
text = "Python\nJava\nC++"

# Display the String
print(text)



# ---------------- Concept 9: Multiline String Length ----------------

# Create a Multiline String
text = """Python
Programming"""

# Find the total number of characters
print("Length:", len(text))



# ---------------- Concept 10: Split Multiline String ----------------

# Create a Multiline String
text = """Python
Java
C++
JavaScript"""

# Split the String into individual lines
lines = text.splitlines()

# Display the List of lines
print(lines)



# ---------------- Concept 11: Iterate Through Multiline String Lines ----------------

# Create a Multiline String
text = """Python
Java
C++
"""

# Split the String into lines
lines = text.splitlines()

# Loop through each line
for line in lines:

    # Display each line
    print(line)



# ---------------- Concept 12: Multiline String with Indentation ----------------

# Create an indented Multiline String
text = """
    Python
    Java
    C++
"""

# Display the String
print(text)



# ---------------- Concept 13: Remove Extra Spaces from Multiline String ----------------

# Create a Multiline String
text = """
    Python
    Programming
"""

# Remove spaces from both ends
cleaned_text = text.strip()

# Display cleaned String
print(cleaned_text)



# ---------------- Concept 14: Multiline User Message ----------------

# Take user details
name = input("Enter your name: ")
age = input("Enter your age: ")

# Create a Multiline message
message = f"""
Name: {name}
Age: {age}
Welcome to Python Programming!
"""

# Display the message
print(message)



# ---------------- Concept 15: Multiline String as Documentation ----------------

# Define a function
def greet():
    """
    This function prints a greeting message.
    It demonstrates the use of a Multiline String
    as a Docstring.
    """
    
    # Print greeting
    print("Hello, Welcome!")

# Call the function
greet()



# ---------------- Concept 16: Real-Life Example - Student Report ----------------

# Store student details
name = "Aditya"
course = "Python Programming"
marks = 90

# Create a Multiline Report
report = f"""
---------------- Student Report ----------------

Name   : {name}
Course : {course}
Marks  : {marks}

Status : Passed

--------------------------------------------------
"""

# Display the report
print(report)