# ---------------- Python Output Formatting ----------------

"""
Definition:
-----------
Output Formatting means displaying output in a clear and readable format.

Python provides different ways to format output:
1. Using commas (,)
2. Using the sep parameter
3. Using the end parameter
4. Using the format() method
5. Using F-Strings

Syntax:
-------
# Using comma
print(value1, value2)

# Using sep
print(value1, value2, sep="separator")

# Using end
print(value, end="ending")

# Using format()
print("{}".format(value))

# Using F-String
print(f"{value}")

Logic:
------
Step 1: Store values in variables.
Step 2: Choose an output formatting method.
Step 3: Insert values into the output.
Step 4: Display the formatted output.

Important Points:
-----------------
1. Output Formatting makes output clear and readable.
2. Commas automatically add spaces between values.
3. sep controls the separator between multiple values.
4. end controls what is printed at the end.
5. format() inserts values into placeholders.
6. F-Strings are a simple and modern way to format output.

"""

# ---------------- Concept 1: Using Comma ----------------

# Store user information
name = "Aditya"
age = 20

# Print multiple values
print("Name:", name)
print("Age:", age)



# ---------------- Concept 2: Using Multiple Values in print() ----------------

# Store multiple values
name = "Aditya"
age = 20
city = "Lucknow"

# Print all values together
print(name, age, city)



# ---------------- Concept 3: Using sep Parameter ----------------

# Use a hyphen as a separator
print("Python", "AI", "Machine Learning", sep=" - ")

# Use a comma as a separator
print("Aditya", 20, "Lucknow", sep=", ")



# ---------------- Concept 4: Using end Parameter ----------------

# Change the default line ending
print("Hello", end=" ")

# Continue printing on the same line
print("Aditya")



# ---------------- Concept 5: Using end with Different Symbols ----------------

# Use a hyphen at the end
print("Python", end=" - ")

# Continue on the same line
print("Programming")



# ---------------- Concept 6: Using format() Method ----------------

# Store user information
name = "Aditya"
age = 20

# Insert values using format()
print("My name is {} and I am {} years old.".format(name, age))



# ---------------- Concept 7: Using Multiple Placeholders ----------------

# Store student information
name = "Aditya"
age = 20
city = "Lucknow"

# Insert multiple values
print("Name: {}, Age: {}, City: {}".format(name, age, city))



# ---------------- Concept 8: Using Positional Index in format() ----------------

# Store values
name = "Aditya"
age = 20

# Use index positions
print("Name: {0}, Age: {1}".format(name, age))

# Change the order using indexes
print("Age: {1}, Name: {0}".format(name, age))



# ---------------- Concept 9: Formatting Numbers ----------------

# Store a decimal number
price = 99.9999

# Display two decimal places
print("Price: {:.2f}".format(price))



# ---------------- Concept 10: Formatting with F-String ----------------

# Store user information
name = "Aditya"
age = 20

# Insert variables using an F-String
print(f"My name is {name} and I am {age} years old.")



# ---------------- Concept 11: Formatting Expressions ----------------

# Store numbers
number1 = 10
number2 = 20

# Perform calculation inside F-String
print(f"Addition: {number1 + number2}")



# ---------------- Concept 12: Formatting Decimal Numbers ----------------

# Store decimal value
marks = 95.5678

# Display two decimal places using F-String
print(f"Marks: {marks:.2f}")



# ---------------- Concept 13: Combining sep and end ----------------

# Print values with a custom separator and ending
print("2026", "09", "05", sep="-", end=" ")

# Continue printing on the same line
print("Python Learning")