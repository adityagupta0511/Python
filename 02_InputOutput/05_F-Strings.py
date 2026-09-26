# ---------------- Python F-Strings ----------------

"""
Definition:
-----------
F-Strings are a modern and easy way to format Strings in Python.
F-String means Formatted String Literal.

It allows us to insert variables, values, and expressions directly inside
a String using curly braces {}.

Syntax:
-------

f"Text {variable}"
      or
f'Text {variable}'

Example:
name = "Aditya"
print(f"Hello {name}")

Logic:
------
Step 1: Add f before the String.
Step 2: Write the variable or expression inside curly braces {}.
Step 3: Python replaces the curly braces with the actual value.
Step 4: Display the formatted String.

Important Points:
-----------------
1. F-String stands for Formatted String Literal.
2. f or F is written before the String.
3. Variables are written inside curly braces {}.
4. Expressions can also be used inside curly braces.
5. F-Strings are easier and more readable than many other formatting methods.
6. F-Strings are commonly used in Python programs and projects.

"""


# ---------------- Concept 1: Basic F-String ----------------

# Store a name
name = "Aditya"

# Insert the variable inside the String
print(f"Hello {name}")



# ---------------- Concept 2: Multiple Variables ----------------

# Store user information
name = "Aditya"
age = 20
city = "Lucknow"

# Insert multiple variables
print(f"Name: {name}, Age: {age}, City: {city}")



# ---------------- Concept 3: F-String with Numbers ----------------

# Store numbers
number1 = 10
number2 = 20

# Display numbers using F-String
print(f"Number 1: {number1}")
print(f"Number 2: {number2}")



# ---------------- Concept 4: F-String with Expressions ----------------

# Store numbers
number1 = 10
number2 = 20

# Perform addition inside F-String
print(f"Addition: {number1 + number2}")

# Perform multiplication inside F-String
print(f"Multiplication: {number1 * number2}")



# ---------------- Concept 5: F-String with Calculations ----------------

# Store marks
marks1 = 80
marks2 = 90

# Calculate total inside F-String
print(f"Total Marks: {marks1 + marks2}")

# Calculate average inside F-String
print(f"Average Marks: {(marks1 + marks2) / 2}")



# ---------------- Concept 6: F-String with Decimal Formatting ----------------

# Store a decimal value
price = 99.9999

# Display value with two decimal places
print(f"Price: {price:.2f}")



# ---------------- Concept 7: F-String with Integer Formatting ----------------

# Store a large number
number = 1000000

# Add comma separators
print(f"Number: {number:,}")



# ---------------- Concept 8: F-String with Percentage Formatting ----------------

# Store a decimal value
percentage = 0.8567

# Convert decimal into percentage
print(f"Percentage: {percentage:.2%}")



# ---------------- Concept 9: F-String with Boolean ----------------

# Store Boolean value
is_student = True

# Display Boolean value
print(f"Is Student: {is_student}")



# ---------------- Concept 10: F-String with String Methods ----------------

# Store a name
name = "aditya"

# Use upper() inside F-String
print(f"Uppercase Name: {name.upper()}")

# Use title() inside F-String
print(f"Title Case Name: {name.title()}")



# ---------------- Concept 11: F-String with Conditional Expression ----------------

# Store age
age = 20

# Use a conditional expression inside F-String
print(f"Status: {'Adult' if age >= 18 else 'Minor'}")



# ---------------- Concept 12: F-String with Input ----------------

# Take name input from the user
name = input("Enter your name: ")

# Display the entered name
print(f"Hello {name}")



# ---------------- Concept 13: Multiline F-String ----------------

# Store user information
name = "Aditya"
age = 20
city = "Lucknow"

# Display information on multiple lines
print(f"""
Name: {name}
Age: {age}
City: {city}
""")