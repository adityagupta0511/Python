# ---------------- Python Local Variables ----------------

"""
Definition:
-----------
A Local Variable is a variable created inside a function.

It can only be accessed inside the function where it is created.

Local Variables are created when the function is called and are generally
not accessible outside that function.

Example:
--------
def greet():
    name = "Aditya"
    print(name)

Here, name is a Local Variable.

Logic:
------
Step 1: Define a function.
Step 2: Create a variable inside the function.
Step 3: Use the variable inside the function.
Step 4: The variable cannot normally be accessed outside the function.

Important Points:
-----------------
1. Local Variables are created inside a function.
2. They can be accessed only inside that function.
3. Local Variables are created when the function is executed.
4. Local Variables are not directly accessible outside the function.
5. Function parameters are also Local Variables.

"""


# ---------------- Concept 1: Basic Local Variable ----------------

# Define a function
def greet():

    # Create a Local Variable
    name = "Aditya"

    # Access the Local Variable
    print("Hello,", name)

# Call the function
greet()



# ---------------- Concept 2: Local Variable in Calculation ----------------

# Define a function
def add_numbers():

    # Create Local Variables
    number1 = 10
    number2 = 20

    # Calculate the sum
    result = number1 + number2

    # Display the result
    print("Addition:", result)

# Call the function
add_numbers()



# ---------------- Concept 3: Local Variable Cannot Be Accessed Outside ----------------

# Define a function
def show_number():

    # Create a Local Variable
    number = 100

    # Display the Local Variable
    print("Inside Function:", number)

# Call the function
show_number()

# Incorrect example
"""
print(number)

This produces a NameError because number is a
Local Variable and exists only inside show_number().
"""



# ---------- Concept 4: Same Local Variable Name in Different Functions ---------

# Define the first function
def first_function():

    # Create a Local Variable
    number = 10

    # Display the value
    print("First Function:", number)

# Define the second function
def second_function():
    # Create another Local Variable with the same name
    number = 20

    # Display the value
    print("Second Function:", number)

# Call both functions
first_function()
second_function()



# ---------------- Concept 5: Local Variable Inside Conditional Statement ----------------

# Define a function
def check_number(number):

    # Check whether the number is positive
    if number > 0:
        # Create a Local Variable
        message = "Positive Number"

    else:
        # Create a Local Variable
        message = "Zero or Negative Number"

    # Display the Local Variable
    print(message)

# Call the function
check_number(10)



# ---------------- Concept 6: Local Variable Inside Loop ----------------

# Define a function
def print_numbers():

    # Loop from 1 to 5
    for number in range(1, 6):
        print(number)

# Call the function
print_numbers()



# ---------------- Concept 7: Function Parameters Are Local Variables ----------------

# Define a function with a parameter
def greet_user(name):
    print("Hello,", name)

# Pass an argument
greet_user("Aditya")



# -------- Concept 8: Local Variable Does Not Affect Global Variable ----------------

# Create a Global Variable
number = 100

# Define a function
def change_number():
    # Create a different Local Variable
    number = 50

    # Display the Local Variable
    print("Inside Function:", number)

# Call the function
change_number()

# Display the Global Variable
print("Outside Function:", number)



# ---------------- Concept 9: Local Variables with User Input ----------------

# Define a function
def get_user_name():

    # Take input and store it locally
    name = input("Enter your name: ")

    # Display the Local Variable
    print("Hello,", name)

# Call the function
get_user_name()



# ---------------- Concept 10: Local Variable with Return Statement ----------------

# Define a function
def calculate_square(number):

    # Create a Local Variable
    result = number * number

    # Return the Local Variable value
    return result

# Store the returned value
square = calculate_square(5)

# Display the result
print("Square:", square)



# ---------------- Concept 11: Local Variables Are Created on Function Call ----------------

# Define a function
def show_count():

    # Local Variable starts from 1 every function call
    count = 1

    # Display the count
    print("Count:", count)

# Call the function multiple times
show_count()
show_count()
show_count()



# ---------------- Concept 12: Local Variables in Nested Functions ----------------

# Define the outer function
def outer_function():

    # Create an Outer Local Variable
    outer_value = 10

    # Define the inner function
    def inner_function():

        # Create an Inner Local Variable
        inner_value = 20

        # Access the Outer Local Variable
        print("Outer Value:", outer_value)

        # Access the Inner Local Variable
        print("Inner Value:", inner_value)

    # Call the inner function
    inner_function()

# Call the outer function
outer_function()



# ---------------- Concept 13: Real-Life Example - Calculate Student Result ----------------

# Define a function
def calculate_result(marks):
    
    # Create a Local Variable for total marks
    total = sum(marks)

    # Create a Local Variable for average marks
    average = total / len(marks)

    # Display the results
    print("Total Marks:", total)
    print("Average Marks:", average)

# Create a List of marks
marks = [80, 90, 75, 85, 95]

# Call the function
calculate_result(marks)