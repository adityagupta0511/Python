# ---------------- Python Function Parameters ----------------

"""
Definition:
-----------
Parameters are variables written inside the parentheses of a function
definition.

They allow us to pass data into a function.

Example:
--------
def greet(name):
    print("Hello,", name)

Here, name is a parameter.

Syntax:
-------
def function_name(parameter):
    statements

function_name(argument)

Logic:
------
Step 1: Define a function.
Step 2: Add one or more parameters inside parentheses.
Step 3: Use the parameters inside the function.
Step 4: Pass values while calling the function.
Step 5: The function uses those values.

Important Points:
-----------------
1. Parameters are defined inside the function parentheses.
2. Arguments are values passed when calling a function.
3. A function can have one or multiple parameters.
4. Parameters make functions reusable.
5. The number of arguments should match the required parameters.

"""

# ---------------- Concept 1: Function with One Parameter ----------------

# Define a function with one parameter
def greet(name):

    # Display the received name
    print("Hello,", name)

# Pass an argument to the function
greet("Aditya")



# ---------------- Concept 2: Function with Different Arguments ----------------

# Define a function with one parameter
def welcome(name):

    # Display a welcome message
    print("Welcome,", name)

# Call the function with different arguments
welcome("Aditya")
welcome("Rahul")
welcome("Aman")



# ---------------- Concept 3: Function with Multiple Parameters ----------------

# Define a function with two parameters
def student_info(name, age):

    # Display student information
    print("Name:", name)
    print("Age:", age)

# Pass arguments to the function
student_info("Aditya", 20)



# ---------------- Concept 4: Function with Three Parameters ----------------

# Define a function with three parameters
def employee_info(name, age, city):

    # Display employee information
    print("Name:", name)
    print("Age:", age)
    print("City:", city)

# Pass values to the function
employee_info("Aditya", 20, "Lucknow")



# ---------------- Concept 5: Parameters in Calculations ----------------

# Define a function with two parameters
def add_numbers(number1, number2):

    # Calculate the addition
    result = number1 + number2

    # Display the result
    print("Addition:", result)

# Pass numbers to the function
add_numbers(10, 20)



# ---------------- Concept 6: Parameters with Different Data Types ----------------

# Define a function with multiple parameters
def display_data(name, age, marks, is_student):

    # Display all received values
    print("Name:", name)
    print("Age:", age)
    print("Marks:", marks)
    print("Student:", is_student)

# Pass different data types
display_data("Aditya", 20, 95.5, True)



# ---------------- Concept 7: Parameters in Conditional Statements ----------------

# Define a function with one parameter
def check_even_odd(number):

    # Check whether the number is Even
    if number % 2 == 0:
        print(number, "is Even")
    else:
        print(number, "is Odd")

# Pass a number to the function
check_even_odd(15)



# ---------------- Concept 8: Parameters in Loops ----------------

# Define a function with one parameter
def print_numbers(limit):

    # Print numbers from 1 to limit
    for number in range(1, limit + 1):
        print(number)

# Pass the limit
print_numbers(5)



# ---------------- Concept 9: Parameter Values Are Local ----------------

# Define a function with a parameter
def show_number(number):

    # Change the local parameter value
    number = 100

    # Display the local value
    print("Inside Function:", number)

# Store a value outside the function
number = 10

# Call the function
show_number(number)

# Display the original value
print("Outside Function:", number)



# ---------------- Concept 10: Reusable Function with Parameters ----------------

# Define a reusable function
def calculate_square(number):

    # Calculate the square
    result = number * number

    # Display the result
    print("Square:", result)

# Call the function with different values
calculate_square(5)
calculate_square(10)
calculate_square(15)



# ---------------- Concept 11: Parameters with User Input ----------------

# Define a function with one parameter
def greet_user(name):

    # Display a greeting
    print("Hello,", name)

# Take input from the user
name = input("Enter your name: ")

# Pass user input to the function
greet_user(name)



# ---------------- Concept 12: Real-Life Example - Calculate Total Price ----------------

# Define a function with price and quantity
def calculate_total(price, quantity):
    
    # Calculate the total price
    total = price * quantity

    # Display the total
    print("Total Price:", total)

# Pass product price and quantity
calculate_total(500, 3)