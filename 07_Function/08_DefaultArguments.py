# ---------------- Python Default Arguments ----------------

"""
Definition:
-----------
Default Arguments are parameters that have a predefined default value.

If an argument is not provided while calling the function, Python uses
the default value.

Example:
--------
def greet(name="Guest"):
    print("Hello,", name)

greet()
greet("Aditya")

Logic:
------
Step 1: Define a function parameter with a default value.
Step 2: Call the function without passing that argument.
Step 3: Python uses the default value.
Step 4: If an argument is provided, Python uses the given value instead.

Syntax:
-------
def function_name(parameter=value):
    statements

function_name()
function_name(argument)

Important Points:
-----------------
1. Default Arguments have predefined values.
2. Default values are used when arguments are not provided.
3. Provided arguments override default values.
4. Parameters with default values should come after required parameters.
5. Default Arguments make functions more flexible.

"""

# ---------------- Concept 1: Basic Default Argument ----------------

# Define a function with a default value
def greet(name="Guest"):

    # Display greeting message
    print("Hello,", name)

# Use the default value
greet()

# Override the default value
greet("Aditya")



# ---------------- Concept 2: Default Argument with Number ----------------

# Define a function with default age
def display_age(age=18):

    # Display the age
    print("Age:", age)

# Use the default age
display_age()

# Provide a different age
display_age(25)



# ---------------- Concept 3: Multiple Default Arguments ----------------

# Define a function with default values
def student_info(name="Guest", age=18, city="Lucknow"):

    # Display student information
    print("Name:", name)
    print("Age:", age)
    print("City:", city)

# Use all default values
student_info()

# Override one value
student_info("Aditya")

# Override multiple values
student_info("Aditya", 20, "Delhi")



# ---------------- Concept 4: Required and Default Arguments ----------------

# Define a function with required and default parameters
def employee_info(name, age=18):

    # Display employee information
    print("Name:", name)
    print("Age:", age)

# Provide only the required argument
employee_info("Aditya")

# Provide both arguments
employee_info("Rahul", 25)



# ---------------- Concept 5: Default Arguments with Keyword Arguments ----------------

# Define a function
def product_info(name, price=1000, quantity=1):

    # Calculate total price
    total = price * quantity

    # Display product information
    print("Product:", name)
    print("Price:", price)
    print("Quantity:", quantity)
    print("Total:", total)

# Use default values
product_info("Keyboard")

# Override price using Keyword Argument
product_info("Mouse", price=500)

# Override quantity using Keyword Argument
product_info("Laptop", quantity=2)



# ---------------- Concept 6: Default Argument in Calculation ----------------

# Define a function with default tax
def calculate_price(price, tax=18):

    # Calculate tax amount
    tax_amount = price * tax / 100

    # Calculate final price
    final_price = price + tax_amount

    # Display the final price
    print("Final Price:", final_price)

# Use default tax
calculate_price(1000)

# Provide different tax
calculate_price(1000, 5)



# ---------------- Concept 7: Default Argument with Conditional Statement ----------------

# Define a function
def check_voting_eligibility(age=18):

    # Check voting eligibility
    if age >= 18:
        print("Eligible for Voting")
    else:
        print("Not Eligible for Voting")

# Use the default age
check_voting_eligibility()

# Provide a different age
check_voting_eligibility(16)



# ---------------- Concept 8: Default Argument with User Input ----------------

# Define a function with default city
def greet_user(name, city="Lucknow"):

    # Display user information
    print("Hello,", name)
    print("City:", city)

# Take name from the user
name = input("Enter your name: ")

# Use the default city
greet_user(name)



# ---------------- Concept 9: Overriding Default Values ----------------

# Define a function
def calculate_discount(price, discount=10):

    # Calculate discount amount
    discount_amount = price * discount / 100

    # Calculate final price
    final_price = price - discount_amount

    # Display the final price
    print("Final Price:", final_price)

# Use the default discount
calculate_discount(1000)

# Override the discount
calculate_discount(1000, 20)



# ---------------- Concept 10: Function with All Default Arguments ----------------

# Define a function with default values
def create_profile(name="Guest", age=18, course="Python"):

    # Display profile information
    print("Name:", name)
    print("Age:", age)
    print("Course:", course)

# Call using all defaults
create_profile()

# Override selected values
create_profile(name="Aditya", course="AI")



# ---------------- Concept 11: Incorrect Default Argument Order ----------------

# Incorrect example
"""
def student_info(age=18, name):
    print(name, age)

This produces an error because required parameters cannot
come after parameters with default values.
"""



# ---------------- Concept 12: Real-Life Example - Online Order ----------------

# Define a function with default delivery charge
def calculate_order_total(price, quantity=1, delivery_charge=50):
    
    # Calculate product total
    product_total = price * quantity

    # Calculate final amount
    final_amount = product_total + delivery_charge

    # Display order details
    print("Product Total:", product_total)
    print("Delivery Charge:", delivery_charge)
    print("Final Amount:", final_amount)

# Use default quantity and delivery charge
calculate_order_total(500)

# Override quantity
calculate_order_total(500, 3)

# Override all default values
calculate_order_total(500, 3, 0)