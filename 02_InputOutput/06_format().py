# ---------------- Python format() Method ----------------

"""
Definition:
-----------
The format() method is used to insert values into a String.
It uses curly braces {} as placeholders.

The values passed inside format() replace the placeholders in the String.

Syntax:
-------
"Text {}".format(value)

Example:
name = "Aditya"
print("Hello {}".format(name))

Logic:
------
Step 1: Create a String with placeholders {}.
Step 2: Pass values inside the format() method.
Step 3: Python replaces placeholders with the given values.
Step 4: Display the formatted String.

Important Points:
-----------------
1. format() is used to format Strings.
2. Curly braces {} are used as placeholders.
3. Multiple values can be inserted into a String.
4. Positional indexes can control the order of values.
5. Named arguments can also be used.
6. format() can format numbers and decimal values.

"""


# ---------------- Concept 1: Basic format() ----------------

# Store a name
name = "Aditya"

# Insert the name into the placeholder
print("Hello {}".format(name))



# ---------------- Concept 2: Multiple Values ----------------

# Store user information
name = "Aditya"
age = 20
city = "Lucknow"

# Insert multiple values
print("Name: {}, Age: {}, City: {}".format(name, age, city))



# ---------------- Concept 3: Positional Index ----------------

# Store values
name = "Aditya"
age = 20

# Use indexes to insert values
print("Name: {0}, Age: {1}".format(name, age))



# ---------------- Concept 4: Changing Value Order ----------------

# Store values
name = "Aditya"
age = 20

# Change the order using indexes
print("Age: {1}, Name: {0}".format(name, age))



# ---------------- Concept 5: Reusing the Same Value ----------------

# Store a name
name = "Aditya"

# Use the same value multiple times
print("Hello {0}, Welcome {0}".format(name))



# ---------------- Concept 6: Named Arguments ----------------

# Insert values using names
print("Name: {name}, Age: {age}".format(name="Aditya", age=20))



# ---------------- Concept 7: Formatting Decimal Numbers ----------------

# Store a decimal number
price = 99.9999

# Display two decimal places
print("Price: {:.2f}".format(price))



# ---------------- Concept 8: Adding Comma Separators ----------------

# Store a large number
number = 1000000

# Add comma separators
print("Number: {:,}".format(number))



# ---------------- Concept 9: Percentage Formatting ----------------

# Store a decimal value
percentage = 0.8567

# Convert decimal into percentage
print("Percentage: {:.2%}".format(percentage))



# ---------------- Concept 10: Formatting Multiple Numbers ----------------

# Store marks
marks = 95.5678

# Format the decimal value
print("Marks: {:.2f}".format(marks))



# ---------------- Concept 11: String Alignment ----------------

# Store a name
name = "Aditya"

# Align String to the left
print("Left: {:<15}".format(name))

# Align String to the right
print("Right: {:>15}".format(name))

# Align String to the center
print("Center: {:^15}".format(name))



# ---------------- Concept 12: Combining Text and Calculations ----------------

# Store numbers
number1 = 10
number2 = 20

# Calculate values before using format()
addition = number1 + number2

# Display the result
print("Addition of {} and {} is {}".format(number1, number2, addition))