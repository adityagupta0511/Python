# ---------------- Python Multiple Return Values ----------------

"""
Definition:
-----------
Python functions can return multiple values using a single return statement.

When multiple values are returned, Python automatically packs them into
a Tuple.

Example:
--------
def calculate(number1, number2):
    return number1 + number2, number1 - number2

addition, subtraction = calculate(10, 5)

Logic:
------
Step 1: Define a function.
Step 2: Calculate multiple values.
Step 3: Return values separated by commas.
Step 4: Python packs the values into a Tuple.
Step 5: Receive the returned values using unpacking.

Syntax:
-------
def function_name():
    return value1, value2

variable1, variable2 = function_name()

Important Points:
-----------------
1. A function can return multiple values.
2. Multiple values are separated using commas.
3. Python returns the values as a Tuple.
4. Returned values can be stored in multiple variables.
5. This process is called Tuple Unpacking.
6. The number of receiving variables should usually match the returned values.

"""

# ---------------- Concept 1: Return Two Values ----------------

# Define a function
def calculate(number1, number2):

    # Calculate addition
    addition = number1 + number2

    # Calculate subtraction
    subtraction = number1 - number2

    # Return both values
    return addition, subtraction

# Receive returned values
addition, subtraction = calculate(20, 10)

# Display the results
print("Addition:", addition)
print("Subtraction:", subtraction)



# ---------------- Concept 2: Return Three Values ----------------

# Define a function
def student_info():

    # Store student information
    name = "Aditya"
    age = 20
    city = "Lucknow"

    # Return multiple values
    return name, age, city

# Receive returned values
name, age, city = student_info()

# Display the values
print("Name:", name)
print("Age:", age)
print("City:", city)



# ---------------- Concept 3: Return Multiple Calculation Results ----------------

# Define a function
def calculate_all(number1, number2):

    # Calculate addition
    addition = number1 + number2

    # Calculate subtraction
    subtraction = number1 - number2

    # Calculate multiplication
    multiplication = number1 * number2

    # Calculate division
    division = number1 / number2

    # Return all results
    return addition, subtraction, multiplication, division

# Receive all returned values
addition, subtraction, multiplication, division = calculate_all(20, 10)

# Display the results
print("Addition:", addition)
print("Subtraction:", subtraction)
print("Multiplication:", multiplication)
print("Division:", division)



# ---------------- Concept 4: Store Multiple Returned Values in a Tuple ----------------

# Define a function
def get_numbers():

    # Return multiple numbers
    return 10, 20, 30

# Store all returned values in one variable
numbers = get_numbers()

# Display the Tuple
print(numbers)

# Display the data type
print(type(numbers))



# ---------------- Concept 5: Return Multiple Values with User Input ----------------

# Define a function
def calculate(number1, number2):

    # Calculate addition
    addition = number1 + number2

    # Calculate multiplication
    multiplication = number1 * number2

    # Return both values
    return addition, multiplication

# Take first number from the user
number1 = int(input("Enter first number: "))

# Take second number from the user
number2 = int(input("Enter second number: "))

# Receive returned values
addition, multiplication = calculate(number1, number2)

# Display the results
print("Addition:", addition)
print("Multiplication:", multiplication)



# ---------------- Concept 6: Return Minimum and Maximum Values ----------------

# Define a function
def find_min_max(numbers):

    # Find the minimum value
    minimum = min(numbers)

    # Find the maximum value
    maximum = max(numbers)

    # Return both values
    return minimum, maximum

# Create a List
numbers = [10, 50, 20, 5, 100]

# Receive minimum and maximum values
minimum, maximum = find_min_max(numbers)

# Display the results
print("Minimum:", minimum)
print("Maximum:", maximum)



# ---------------- Concept 7: Return Quotient and Remainder ----------------

# Define a function
def divide_numbers(number1, number2):

    # Calculate quotient
    quotient = number1 // number2

    # Calculate remainder
    remainder = number1 % number2

    # Return both values
    return quotient, remainder

# Receive returned values
quotient, remainder = divide_numbers(17, 5)

# Display the results
print("Quotient:", quotient)
print("Remainder:", remainder)



# ---------------- Concept 8: Return Values and Ignore Some Values ----------------

# Define a function
def get_data():

    # Return three values
    return "Aditya", 20, "Lucknow"

# Receive only required values
name, _, city = get_data()

# Display the required values
print("Name:", name)
print("City:", city)



# ---------------- Concept 9: Return Multiple Values Using a Function ----------------

# Define a function
def calculate_square_cube(number):

    # Calculate square
    square = number ** 2

    # Calculate cube
    cube = number ** 3

    # Return both values
    return square, cube

# Receive returned values
square, cube = calculate_square_cube(5)

# Display the results
print("Square:", square)
print("Cube:", cube)



# ---------------- Concept 10: Real-Life Example - Student Result ----------------

# Define a function
def calculate_result(marks):
    
    # Calculate total marks
    total = sum(marks)

    # Calculate average marks
    average = total / len(marks)

    # Return total and average
    return total, average

# Create a List of marks
marks = [80, 90, 75, 85, 95]

# Receive returned values
total, average = calculate_result(marks)

# Display the results
print("Total Marks:", total)
print("Average Marks:", average)