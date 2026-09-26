# ---------------- Python Creating Functions ----------------

"""
Definition:
-----------
A Function is a reusable block of code that performs a specific task.

Instead of writing the same code multiple times, we can create a function
and call it whenever needed.

Syntax:
-------
def function_name():
    statements

function_name()

Logic:
------
Step 1: Define a function using the def keyword.
Step 2: Give the function a meaningful name.
Step 3: Write the code inside the function body.
Step 4: Call the function to execute it.

Important Points:
-----------------
1. Functions are created using the def keyword.
2. A function name should follow Python naming conventions.
3. Function code does not execute until the function is called.
4. Parentheses () are required while defining and calling a function.
5. Functions help avoid repeated code.

"""

# ---------------- Concept 1: Creating a Simple Function ----------------

# Define a function
def greet():

    # Display a greeting message
    print("Hello, Welcome to Python")

# Call the function
greet()



# ---------------- Concept 2: Function Called Multiple Times ----------------

# Define a function
def welcome():

    # Display a welcome message
    print("Welcome to Python Programming")

# Call the function multiple times
welcome()
welcome()
welcome()



# ---------------- Concept 3: Function to Print a Message ----------------

# Define a function
def show_message():

    # Display the message
    print("Learning Python Functions")

# Call the function
show_message()



# ---------------- Concept 4: Function to Perform Calculation ----------------

# Define a function
def addition():

    # Store the first number
    number1 = 10

    # Store the second number
    number2 = 20

    # Calculate the sum
    result = number1 + number2

    # Display the result
    print("Addition:", result)

# Call the function
addition()



# ---------------- Concept 5: Function with Multiple Statements ----------------

# Define a function
def student_information():

    # Store student information
    name = "Aditya"
    age = 20
    course = "Python"

    # Display student information
    print("Name:", name)
    print("Age:", age)
    print("Course:", course)

# Call the function
student_information()



# ---------------- Concept 6: Function Execution Order ----------------

# Define the first function
def first_function():

    # Display first message
    print("First Function")

# Define the second function
def second_function():

    # Display second message
    print("Second Function")

# Call the first function
first_function()

# Call the second function
second_function()



# ---------------- Concept 7: Function Calling Another Function ----------------

# Define the first function
def greet_user():

    # Display greeting
    print("Hello User")

# Define the second function
def welcome_user():

    # Call another function
    greet_user()

    # Display welcome message
    print("Welcome to Python")

# Call the function
welcome_user()



# ---------------- Concept 8: Function for Even or Odd Check ----------------

# Define a function
def check_even_odd():

    # Store a number
    number = 10

    # Check whether the number is Even or Odd
    if number % 2 == 0:
        print(number, "is Even")
    else:
        print(number, "is Odd")

# Call the function
check_even_odd()



# ---------------- Concept 9: Function with User Input ----------------

# Define a function
def get_name():

    # Take name from the user
    name = input("Enter your name: ")

    # Display the name
    print("Hello,", name)

# Call the function
get_name()



# ---------------- Concept 10: Empty Function Using pass ----------------

# Define an empty function
def future_function():

    # Use pass as a placeholder
    pass

# Call the empty function
future_function()



# ---------------- Concept 11: Function Naming Convention ----------------

# Function names should use snake_case
def calculate_total_price():

    # Display a message
    print("Calculating Total Price")

# Call the function
calculate_total_price()



# ---------------- Concept 12: Real-Life Example - Login Function ----------------

# Define a login function
def login():
    
    # Display login message
    print("User Login Successful")

# Call the login function
login()