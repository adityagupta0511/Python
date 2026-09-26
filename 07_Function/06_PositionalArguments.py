# ---------------- Python Positional Arguments ----------------

"""
Definition:
-----------
Positional Arguments are arguments passed to a function in the same
order as the parameters defined in the function.

The position of each argument determines which parameter receives it.

Example:
--------
def student_info(name, age):
    print(name)
    print(age)

student_info("Aditya", 20)

Here:
"Aditya" -> name
20 -> age

Logic:
------
Step 1: Define a function with parameters.
Step 2: Call the function with arguments.
Step 3: Python assigns arguments based on their position.
Step 4: The first argument goes to the first parameter.
Step 5: The second argument goes to the second parameter.

Syntax:
-------
def function_name(parameter1, parameter2):
    statements

function_name(argument1, argument2)

Important Points:
-----------------
1. Arguments are assigned according to their position.
2. The order of arguments is important.
3. Changing the argument order can change the result.
4. The number of arguments should match required parameters.
5. Positional Arguments are the most common type of arguments.

"""

# ---------------- Concept 1: Basic Positional Arguments ----------------

# Define a function with two parameters
def student_info(name, age):

    # Display student information
    print("Name:", name)
    print("Age:", age)

# Pass arguments in correct order
student_info("Aditya", 20)



# ---------------- Concept 2: Order of Arguments Matters ----------------

# Define a function
def display_info(name, city):

    # Display the values
    print("Name:", name)
    print("City:", city)

# Pass arguments according to parameter positions
display_info("Aditya", "Lucknow")



# ---------------- Concept 3: Changing Argument Order ----------------

# Define a function
def employee_info(name, age):

    # Display employee information
    print("Name:", name)
    print("Age:", age)

# Pass arguments in a different order
employee_info(20, "Aditya")



# ---------------- Concept 4: Positional Arguments in Calculation ----------------

# Define a function
def subtract_numbers(number1, number2):

    # Calculate subtraction
    result = number1 - number2

    # Display the result
    print("Subtraction:", result)

# Pass arguments by position
subtract_numbers(20, 10)



# ---------------- Concept 5: Multiple Positional Arguments ----------------

# Define a function with three parameters
def student_details(name, age, city):

    # Display student details
    print("Name:", name)
    print("Age:", age)
    print("City:", city)

# Pass three arguments in order
student_details("Aditya", 20, "Lucknow")



# ---------------- Concept 6: Positional Arguments with Variables ----------------

# Define a function
def product_info(name, price):

    # Display product information
    print("Product:", name)
    print("Price:", price)

# Store argument values
product_name = "Laptop"
product_price = 50000

# Pass variables as positional arguments
product_info(product_name, product_price)



# ---------------- Concept 7: Positional Arguments in Conditional Logic ----------------

# Define a function
def check_eligibility(age, minimum_age):

    # Compare both values
    if age >= minimum_age:
        print("Eligible")
    else:
        print("Not Eligible")

# Pass arguments according to position
check_eligibility(20, 18)



# ---------------- Concept 8: Positional Arguments in Mathematical Formula ----------------

# Define a function
def calculate_area(length, width):

    # Calculate rectangle area
    area = length * width

    # Display the area
    print("Area:", area)

# Pass length and width by position
calculate_area(10, 5)



# ---------------- Concept 9: Missing Positional Argument ----------------

# Define a function with two required parameters
def add_numbers(number1, number2):

    # Return the addition
    return number1 + number2

# Correct function call
result = add_numbers(10, 20)

# Display the result
print("Addition:", result)

# Incorrect function call example
"""
add_numbers(10)

This will produce an error because number2 is missing.
"""



# ---------------- Concept 10: Extra Positional Argument ----------------

# Define a function with two parameters
def multiply_numbers(number1, number2):

    # Return the multiplication
    return number1 * number2

# Correct function call
result = multiply_numbers(5, 10)

# Display the result
print("Multiplication:", result)

# Incorrect function call example
"""
multiply_numbers(5, 10, 15)

This will produce an error because an extra argument is passed.
"""


# ---------------- Concept 11: Positional Arguments with User Input ----------------

# Define a function
def greet_user(name, age):

    # Display user information
    print("Hello,", name)
    print("Age:", age)

# Take name from the user
name = input("Enter your name: ")

# Take age from the user
age = int(input("Enter your age: "))

# Pass user input by position
greet_user(name, age)



# ---------------- Concept 12: Real-Life Example - Order Calculation ----------------

# Define a function
def calculate_total(price, quantity):
    
    # Calculate total price
    total = price * quantity

    # Display the total
    print("Total Price:", total)

# Pass price and quantity by position
calculate_total(500, 3)