# ---------------- Python Scope ----------------

"""
Definition:
-----------
Scope defines where a variable can be accessed in a Python program.

There are mainly four types of scope:

1. Local Scope
2. Enclosing Scope
3. Global Scope
4. Built-in Scope

Python follows the LEGB Rule to find a variable:

L -> Local
E -> Enclosing
G -> Global
B -> Built-in

Logic:
------
Step 1: Python first searches in Local Scope.
Step 2: Then Python searches in Enclosing Scope.
Step 3: Then Python searches in Global Scope.
Step 4: Finally, Python searches in Built-in Scope.

Important Points:
-----------------
1. A Local variable is created inside a function.
2. A Global variable is created outside all functions.
3. Local variables cannot normally be accessed outside their function.
4. Global variables can be accessed inside functions.
5. global keyword can modify a Global variable inside a function.
6. nonlocal keyword can modify an Enclosing variable.
7. Python follows the LEGB Rule for variable lookup.

"""


# ---------------- Concept 1: Local Scope ----------------

# Define a function
def show_message():

    # Local variable exists only inside this function
    message = "Hello from Local Scope"

    # Display the local variable
    print(message)

# Call the function
show_message()



# ---------------- Concept 2: Local Variable Cannot Be Accessed Outside ----------------

# Define a function
def create_number():

    # Create a local variable
    number = 10

    # Display the local variable
    print("Inside Function:", number)

# Call the function
create_number()

# Incorrect example
"""
print(number)

This will produce a NameError because number is a
Local variable and exists only inside the function.
"""



# ---------------- Concept 3: Global Scope ----------------

# Global variable can be accessed throughout the program
name = "Aditya"

# Define a function
def display_name():

    # Access the Global variable
    print("Inside Function:", name)

# Call the function
display_name()

# Access the Global variable outside the function
print("Outside Function:", name)



# ---------------- Concept 4: Local and Global Variables with Same Name ----------------

# Create a Global variable
number = 100

# Define a function
def show_number():

    # Create a Local variable with the same name
    number = 50

    # Display the Local variable
    print("Inside Function:", number)

# Call the function
show_number()

# Display the Global variable
print("Outside Function:", number)



# ---------------- Concept 5: Access Global Variable Inside Function ----------------

# Create a Global variable
city = "Lucknow"

# Define a function
def display_city():

    # Access the Global variable
    print("City:", city)

# Call the function
display_city()



# ---------------- Concept 6: Modifying Global Variable Using global ----------------

# Create a Global variable
count = 0

# Define a function
def increase_count():

    # Tell Python to use the Global variable
    global count

    # Modify the Global variable
    count += 1

# Call the function
increase_count()

# Display the updated Global value
print("Count:", count)



# ---------------- Concept 7: Global Keyword Example ----------------

# Create a Global variable
balance = 1000

# Define a function
def add_money():

    # Access and modify the Global variable
    global balance

    # Add money to balance
    balance += 500

# Call the function
add_money()

# Display updated balance
print("Balance:", balance)



# ---------------- Concept 8: Enclosing Scope ----------------

# Define the outer function
def outer_function():

    # Variable belongs to Enclosing Scope
    message = "Hello from Outer Function"

    # Define the inner function
    def inner_function():

        # Access the Enclosing variable
        print(message)

    # Call the inner function
    inner_function()

# Call the outer function
outer_function()



# ---------------- Concept 9: Modify Enclosing Variable Using nonlocal ----------------

# Define the outer function
def outer_function():

    # Enclosing variable
    count = 0

    # Define the inner function
    def inner_function():

        # Use the Enclosing variable
        nonlocal count

        # Modify the Enclosing variable
        count += 1

        # Display updated value
        print("Count:", count)

    # Call the inner function
    inner_function()
    inner_function()

# Call the outer function
outer_function()



# ---------------- Concept 10: LEGB Rule ----------------

# Global variable
message = "Global Scope"

# Define the outer function
def outer():

    # Enclosing variable
    message = "Enclosing Scope"

    # Define the inner function
    def inner():

        # Local variable has highest priority
        message = "Local Scope"

        # Display Local variable
        print(message)

    # Call the inner function
    inner()

# Call the outer function
outer()



# ---------------- Concept 11: LEGB Without Local Variable ----------------

# Global variable
message = "Global Scope"

# Define the outer function
def outer():

    # Enclosing variable
    message = "Enclosing Scope"

    # Define the inner function
    def inner():
        print(message)

    # Call the inner function
    inner()

# Call the outer function
outer()



# ---------------- Concept 12: Built-in Scope ----------------

# Define a function
def display_length():

    # Use built-in len() function
    text = "Python"

    # Display text length
    print("Length:", len(text))

# Call the function
display_length()



# ---------------- Concept 13: Global Variable with Function Parameter ----------------

# Global variable
number = 100

# Define a function with a parameter
def display_number(number):

    # Parameter is a Local variable
    print("Inside Function:", number)

# Pass a different value
display_number(50)

# Display the Global variable
print("Outside Function:", number)



# ---------------- Concept 14: Real-Life Example - Website Visit Counter ----------------

# Create a Global counter
website_visits = 0

# Define a function
def visit_website():
    
    # Modify the Global counter
    global website_visits

    # Increase visit count
    website_visits += 1

    # Display current visits
    print("Website Visits:", website_visits)

# Simulate website visits
visit_website()
visit_website()
visit_website()