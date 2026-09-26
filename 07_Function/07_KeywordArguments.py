# ---------------- Python Keyword Arguments ----------------

"""
Definition:
-----------
Keyword Arguments are arguments passed to a function using the parameter
name followed by the value.

Unlike Positional Arguments, the order of Keyword Arguments does not matter.

Example:
--------
def student_info(name, age):
    print(name)
    print(age)

student_info(age=20, name="Aditya")

Logic:
------
Step 1: Define a function with parameters.
Step 2: Call the function using parameter_name=value.
Step 3: Python matches each value with the parameter name.
Step 4: The order of Keyword Arguments does not matter.

Syntax:
-------
def function_name(parameter1, parameter2):
    statements

function_name(parameter1=value1, parameter2=value2)

Important Points:
-----------------
1. Keyword Arguments use parameter_name=value syntax.
2. The order of Keyword Arguments does not matter.
3. Parameter names must be written correctly.
4. Keyword Arguments improve code readability.
5. Positional Arguments must come before Keyword Arguments.

"""


# ---------------- Concept 1: Basic Keyword Arguments ----------------

# Define a function with two parameters
def student_info(name, age):

    # Display student information
    print("Name:", name)
    print("Age:", age)

# Pass arguments using parameter names
student_info(name="Aditya", age=20)



# ---------------- Concept 2: Changing Keyword Argument Order ----------------

# Define a function
def employee_info(name, age, city):

    # Display employee information
    print("Name:", name)
    print("Age:", age)
    print("City:", city)

# Pass Keyword Arguments in different order
employee_info(city="Lucknow", name="Aditya", age=20)



# ---------------- Concept 3: Keyword Arguments in Calculation ----------------

# Define a function
def calculate_total(price, quantity):

    # Calculate total price
    total = price * quantity

    # Display the result
    print("Total Price:", total)

# Pass arguments using keywords
calculate_total(price=500, quantity=3)



# ---------------- Concept 4: Keyword Arguments Improve Readability ----------------

# Define a function
def student_details(name, age, course):

    # Display student details
    print("Name:", name)
    print("Age:", age)
    print("Course:", course)

# Clearly identify each argument
student_details(name="Aditya", age=20, course="Python")



# ---------------- Concept 5: Keyword Arguments with Different Data Types ----------------

# Define a function
def display_data(name, age, marks, is_student):

    # Display received data
    print("Name:", name)
    print("Age:", age)
    print("Marks:", marks)
    print("Student:", is_student)

# Pass values using parameter names
display_data(
    name="Aditya",
    age=20,
    marks=95.5,
    is_student=True
)



# ---------------- Concept 6: Positional and Keyword Arguments Together ----------------

# Define a function
def product_info(name, price, quantity):
    # Display product information
    print("Product:", name)
    print("Price:", price)
    print("Quantity:", quantity)

# Positional Argument comes first
product_info("Laptop", price=50000, quantity=2)



# ---------------- Concept 7: Incorrect Argument Order ----------------

# Define a function
def display_info(name, age):

    # Display information
    print(name, age)

# Incorrect example
"""
display_info(name="Aditya", 20)

This produces an error because Positional Arguments cannot
come after Keyword Arguments.
"""



# ---------------- Concept 8: Keyword Argument in Conditional Logic ----------------

# Define a function
def check_eligibility(age, minimum_age):

    # Check eligibility
    if age >= minimum_age:
        print("Eligible")
    else:
        print("Not Eligible")

# Pass values using Keyword Arguments
check_eligibility(age=20, minimum_age=18)



# ---------------- Concept 9: Keyword Arguments with User Input ----------------

# Define a function
def greet_user(name, city):

    # Display user information
    print("Hello,", name)
    print("City:", city)

# Take name from the user
name = input("Enter your name: ")

# Take city from the user
city = input("Enter your city: ")

# Pass values using Keyword Arguments
greet_user(name=name, city=city)



# ---------------- Concept 10: Keyword Arguments with Function Return ----------------

# Define a function
def calculate_area(length, width):

    # Return rectangle area
    return length * width

# Pass arguments using keywords
area = calculate_area(width=5, length=10)

# Display the returned result
print("Area:", area)



# ---------------- Concept 11: Incorrect Keyword Name ----------------

# Define a function
def student(name, age):

    # Display information
    print(name, age)

# Incorrect example
"""
student(student_name="Aditya", age=20)

This produces an error because student_name is not
a parameter of the function.
"""


# ---------------- Concept 12: Real-Life Example - Online Order ----------------

# Define a function
def place_order(product, price, quantity, address):
    
    # Calculate the total amount
    total = price * quantity

    # Display order details
    print("Product:", product)
    print("Quantity:", quantity)
    print("Total Price:", total)
    print("Address:", address)

# Pass order details using Keyword Arguments
place_order(
    product="Laptop",
    quantity=2,
    address="Lucknow",
    price=50000
)