# ---------------- Python Function Arguments ----------------

"""
Definition:
-----------
Arguments are the actual values passed to a function when the function
is called.

Parameters receive these values inside the function.

Example:
--------
def greet(name):
    print("Hello,", name)

greet("Aditya")

Here:
name -> Parameter
"Aditya" -> Argument

Syntax:
-------
def function_name(parameter):
    statements

function_name(argument)

Logic:
------
Step 1: Define a function with parameters.
Step 2: Call the function.
Step 3: Pass values to the function.
Step 4: These values are called arguments.
Step 5: Parameters receive and use the arguments.

Important Points:
-----------------
1. Arguments are values passed during a function call.
2. Parameters receive arguments inside the function.
3. Arguments can be numbers, strings, variables, Lists, etc.
4. A function can receive multiple arguments.
5. The next topics explain different types of arguments.

"""

# ---------------- Concept 1: Basic Function Argument ----------------

# Define a function with a parameter
def greet(name):

    # Display the received argument
    print("Hello,", name)

# Pass an argument
greet("Aditya")



# ---------------- Concept 2: Passing Different Arguments ----------------

# Define a function
def welcome(name):

    # Display welcome message
    print("Welcome,", name)

# Pass different arguments
welcome("Aditya")
welcome("Rahul")
welcome("Aman")



# ---------------- Concept 3: Multiple Arguments ----------------

# Define a function with two parameters
def add_numbers(number1, number2):

    # Calculate the addition
    result = number1 + number2

    # Display the result
    print("Addition:", result)

# Pass two arguments
add_numbers(10, 20)



# ---------------- Concept 4: Arguments Using Variables ----------------

# Define a function
def student_info(name, age):

    # Display student information
    print("Name:", name)
    print("Age:", age)

# Store values in variables
student_name = "Aditya"
student_age = 20

# Pass variables as arguments
student_info(student_name, student_age)



# ---------------- Concept 5: Arguments with Different Data Types ----------------

# Define a function
def display_data(name, age, marks, is_student):

    # Display received values
    print("Name:", name)
    print("Age:", age)
    print("Marks:", marks)
    print("Student:", is_student)

# Pass arguments with different data types
display_data("Aditya", 20, 95.5, True)



# ---------------- Concept 6: Arguments in Mathematical Operations ----------------

# Define a function
def calculate_product(number1, number2):

    # Calculate multiplication
    result = number1 * number2

    # Display the result
    print("Product:", result)

# Pass numeric arguments
calculate_product(5, 10)



# ---------------- Concept 7: Arguments in Conditional Statements ----------------

# Define a function
def check_voting_eligibility(age):

    # Check voting eligibility
    if age >= 18:
        print("Eligible for Voting")
    else:
        print("Not Eligible for Voting")

# Pass an argument
check_voting_eligibility(20)



# ---------------- Concept 8: Arguments in Loops ----------------

# Define a function
def print_table(number):

    # Print multiplication table
    for count in range(1, 11):
        print(number, "x", count, "=", number * count)

# Pass an argument
print_table(5)



# ---------------- Concept 9: Passing List as an Argument ----------------

# Define a function
def display_numbers(numbers):

    # Print each List value
    for number in numbers:
        print(number)

# Create a List
numbers = [10, 20, 30, 40, 50]

# Pass the List as an argument
display_numbers(numbers)



# ---------------- Concept 10: Passing Expression as an Argument ----------------

# Define a function
def display_result(result):

    # Display the received result
    print("Result:", result)

# Pass an expression as an argument
display_result(10 + 20)



# ---------------- Concept 11: Passing User Input as an Argument ----------------

# Define a function
def greet_user(name):

    # Display greeting message
    print("Hello,", name)

# Take input from the user
name = input("Enter your name: ")

# Pass user input as an argument
greet_user(name)



# ---------------- Concept 12: Real-Life Example - Product Purchase ----------------

# Define a function
def purchase_product(product_name, quantity):
    
    # Display purchase information
    print("Product:", product_name)
    print("Quantity:", quantity)

# Pass product details as arguments
purchase_product("Laptop", 2)