# ---------------- Python input() Function ----------------

"""
Definition:
-----------
The input() function is used to take input from the user.
By default, the input() function always returns the entered value as a String.

Syntax:
-------
input()

or

variable_name = input("Message")

Examples:
name = input("Enter your name: ")
age = input("Enter your age: ")

Logic:
------
Step 1: Display a message to the user.
Step 2: Wait for the user to enter a value.
Step 3: Store the entered value in a variable.
Step 4: Python stores the input as a String by default.

Important Points:
-----------------
1. input() is a built-in Python function.
2. It is used to take input from the user.
3. input() always returns a String by default.
4. Type Casting is required for numerical calculations.
5. The entered value can be stored in a variable.

"""


# ---------------- Concept 1: Taking Text Input ----------------

# Take name input from the user
name = input("Enter your name: ")

# Display the entered name
print("Your Name is:", name)



# ---------------- Concept 2: Taking Age Input ----------------

# Take age input from the user
age = input("Enter your age: ")

# Display the entered age
print("Your Age is:", age)



# ---------------- Concept 3: Checking Input Data Type ----------------

# Take input from the user
name = input("Enter your name: ")

# Check the data type of input
print("Name:", name)
print("Data Type:", type(name))



# ---------------- Concept 4: Taking Multiple Inputs ----------------

# Take name input
name = input("Enter your name: ")

# Take city input
city = input("Enter your city: ")

# Display user information
print("Name:", name)
print("City:", city)



# ---------------- Concept 5: Taking Integer Input ----------------

# Convert String input into Integer
age = int(input("Enter your age: "))

# Display the Integer value
print("Age:", age)

# Check the data type
print("Data Type:", type(age))



# ---------------- Concept 6: Taking Float Input ----------------

# Convert String input into Float
marks = float(input("Enter your marks: "))

# Display the Float value
print("Marks:", marks)

# Check the data type
print("Data Type:", type(marks))



# ---------------- Concept 7: Input for Calculation ----------------

# Take the first number as Integer
number1 = int(input("Enter first number: "))

# Take the second number as Integer
number2 = int(input("Enter second number: "))

# Add both numbers
result = number1 + number2

# Display the result
print("Addition:", result)



# ---------------- Concept 8: Input Without a Message ----------------

# Take input without displaying a message
name = input()

# Display the entered name
print("Hello", name)



# ---------------- Concept 9: Taking Different Types of Input ----------------

# Take String input
name = input("Enter your name: ")

# Take Integer input
age = int(input("Enter your age: "))

# Take Float input
marks = float(input("Enter your marks: "))

# Display all values
print("Name:", name)
print("Age:", age)
print("Marks:", marks)



# ---------------- Concept 10: Simple User Information Program ----------------

# Take user name
name = input("Enter your name: ")

# Take user age as Integer
age = int(input("Enter your age: "))

# Take user city
city = input("Enter your city: ")

# Display complete user information
print("Name:", name)
print("Age:", age)
print("City:", city)