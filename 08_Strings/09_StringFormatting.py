# ---------------- Python String Formatting ----------------

"""
Definition:
-----------
String Formatting is used to insert variables or values inside a String
in a clean and readable way.

Common String Formatting Methods:
---------------------------------
1. f-Strings
2. format() Method
3. % Operator (Old Style Formatting)

Important Points:
-----------------
1. f-Strings are the most commonly used modern method.
2. format() can insert values using placeholders.
3. % formatting is an older formatting method.
4. Formatting can include numbers, Strings, and expressions.
5. Numbers can be formatted using decimal precision and commas.

"""


# ---------------- Concept 1: Basic f-String ----------------

# Store a name
name = "Aditya"

# Insert variable using f-String
message = f"Hello, {name}"

# Display the formatted String
print(message)



# ---------------- Concept 2: Multiple Variables in f-String ----------------

# Store variables
name = "Aditya"
age = 20

# Insert multiple variables
message = f"My name is {name} and I am {age} years old."

# Display the result
print(message)



# ---------------- Concept 3: Expression Inside f-String ----------------

# Store numbers
number1 = 10
number2 = 20

# Perform calculation inside f-String
message = f"Sum = {number1 + number2}"

# Display the result
print(message)



# ---------------- Concept 4: Float Formatting ----------------

# Store a decimal number
price = 1234.56789

# Display value with two decimal places
print(f"Price: {price:.2f}")



# ---------------- Concept 5: Comma Number Formatting ----------------

# Store a large number
population = 123456789

# Add commas to the number
print(f"Population: {population:,}")



# ---------------- Concept 6: Percentage Formatting ----------------

# Store a decimal value
percentage = 0.856

# Convert decimal to percentage format
print(f"Percentage: {percentage:.2%}")



# ---------------- Concept 7: String Alignment ----------------

# Store a String
name = "Aditya"

# Align text to the left
print(f"|{name:<15}|")

# Align text to the right
print(f"|{name:>15}|")

# Align text to the center
print(f"|{name:^15}|")



# ---------------- Concept 8: Fill Characters ----------------

# Store a String
text = "Python"

# Center text using - as fill character
print(f"{text:-^20}")



# ---------------- Concept 9: Basic format() Method ----------------

# Store a name
name = "Aditya"

# Insert value using format()
message = "Hello, {}".format(name)

# Display the result
print(message)



# ---------------- Concept 10: Multiple Values Using format() ----------------

# Store variables
name = "Aditya"
age = 20

# Insert multiple values
message = "Name: {}, Age: {}".format(name, age)

# Display the result
print(message)



# ---------------- Concept 11: Positional Arguments in format() ----------------

# Store values
name = "Aditya"
age = 20

# Use positions to insert values
message = "Age: {1}, Name: {0}".format(name, age)

# Display the result
print(message)



# ---------------- Concept 12: Named Placeholders in format() ----------------

# Insert values using names
message = "Name: {name}, Age: {age}".format(
    name="Aditya",
    age=20
)

# Display the result
print(message)



# ---------------- Concept 13: Decimal Formatting Using format() ----------------

# Store a decimal number
price = 1234.56789

# Display two decimal places
print("Price: {:.2f}".format(price))



# ---------------- Concept 14: Comma Formatting Using format() ----------------

# Store a large number
number = 1234567

# Add commas
print("Number: {:,}".format(number))



# ---------------- Concept 15: Old Style % Formatting ----------------

# Store a name
name = "Aditya"

# Insert String using %s
message = "Hello, %s" % name

# Display the result
print(message)



# ---------------- Concept 16: Integer Formatting Using % ----------------

# Store an Integer
age = 20

# Insert Integer using %d
message = "Age: %d" % age

# Display the result
print(message)



# ---------------- Concept 17: Float Formatting Using % ----------------

# Store a Float
price = 123.456

# Display Float with two decimal places
message = "Price: %.2f" % price

# Display the result
print(message)



# ---------------- Concept 18: Multiple Values Using % ----------------

# Store values
name = "Aditya"
age = 20

# Insert multiple values using a Tuple
message = "Name: %s, Age: %d" % (name, age)

# Display the result
print(message)



# ---------------- Concept 19: Formatting User Input ----------------

# Take user input
name = input("Enter your name: ")

# Take age input
age = int(input("Enter your age: "))

# Format user information
message = f"Hello {name}, you are {age} years old."

# Display the result
print(message)



# ---------------- Concept 20: Real-Life Example - Student Report ----------------

# Store student information
name = "Aditya"
marks = 89.567
total_marks = 100

# Calculate percentage
percentage = marks / total_marks

# Display formatted report
print(f"Student Name : {name}")
print(f"Marks        : {marks:.2f}")
print(f"Percentage   : {percentage:.2%}")



# ---------------- Concept 21: Real-Life Example - Product Bill ----------------

# Store product information
product = "Laptop"
price = 55000
quantity = 2

# Calculate total price
total = price * quantity

# Display formatted bill
print(f"Product  : {product}")
print(f"Price    : ₹{price:,}")
print(f"Quantity : {quantity}")
print(f"Total    : ₹{total:,}")