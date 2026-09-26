# ---------------- Python Global Variables ----------------

"""
Definition:
-----------
A Global Variable is a variable created outside all functions.

It can be accessed from different parts of the program, including inside
functions.

Example:
--------
name = "Aditya"

def greet():
    print(name)

Here, name is a Global Variable.

Logic:
------
Step 1: Create a variable outside the function.
Step 2: The variable becomes a Global Variable.
Step 3: Access the Global Variable inside or outside functions.
Step 4: Use the global keyword when modifying it inside a function.

Important Points:
-----------------
1. Global Variables are created outside all functions.
2. They can be accessed inside functions.
3. They can also be accessed outside functions.
4. To modify a Global Variable inside a function, use global keyword.
5. Avoid excessive use of Global Variables in large programs.

"""

# ---------------- Concept 1: Basic Global Variable ----------------

# Create a Global Variable
name = "Aditya"

# Define a function
def greet():

    # Access the Global Variable
    print("Hello,", name)

# Call the function
greet()



# ---------------- Concept 2: Access Global Variable Outside Function ----------------

# Create a Global Variable
age = 20

# Define a function
def display_age():

    # Access the Global Variable
    print("Inside Function:", age)

# Call the function
display_age()

# Access the Global Variable outside the function
print("Outside Function:", age)



# ---------------- Concept 3: Multiple Functions Using Global Variable ----------------

# Create a Global Variable
city = "Lucknow"

# Define the first function
def show_city():
    # Access the Global Variable
    print("City:", city)

# Define the second function
def welcome():

    # Access the Global Variable
    print("Welcome to", city)

# Call both functions
show_city()
welcome()



# -------Concept 4: Local Variable Does Not Change Global Variable ----------------

# Create a Global Variable
number = 100

# Define a function
def change_number():

    # Create a Local Variable with the same name
    number = 50

    # Display the Local Variable
    print("Inside Function:", number)

# Call the function
change_number()

# Display the original Global Variable
print("Outside Function:", number)



# ---------------- Concept 5: Modify Global Variable Using global ----------------

# Create a Global Variable
count = 0

# Define a function
def increase_count():

    # Use the Global Variable
    global count

    # Modify the Global Variable
    count += 1

# Call the function
increase_count()

# Display the updated value
print("Count:", count)



# ---------------- Concept 6: Modify Global Variable Multiple Times ----------------

# Create a Global Variable
score = 0

# Define a function
def add_score():

    # Use the Global Variable
    global score

    # Increase the score
    score += 10

# Call the function multiple times
add_score()
add_score()
add_score()

# Display the final score
print("Score:", score)



# ---------------- Concept 7: Global Variable in Calculation ----------------

# Create Global Variables
price = 500
quantity = 3

# Define a function
def calculate_total():

    # Access Global Variables
    total = price * quantity

    # Display the total
    print("Total Price:", total)

# Call the function
calculate_total()



# ---------------- Concept 8: Global Variable with Conditional Statement ----------------

# Create a Global Variable
age = 20

# Define a function
def check_voting_eligibility():

    # Access the Global Variable
    if age >= 18:
        print("Eligible for Voting")
    else:
        print("Not Eligible for Voting")

# Call the function
check_voting_eligibility()



# ---------------- Concept 9: Global Variable with User Input ----------------

# Take input and create a Global Variable
user_name = input("Enter your name: ")

# Define a function
def greet_user():

    # Access the Global Variable
    print("Hello,", user_name)

# Call the function
greet_user()



# ---------------- Concept 10: Global Variable with Return Statement ----------------

# Create a Global Variable
number = 10

# Define a function
def calculate_square():

    # Access the Global Variable
    result = number * number

    # Return the result
    return result

# Store the returned value
square = calculate_square()

# Display the result
print("Square:", square)



# ---------------- Concept 11: Global Variable in Multiple Functions ----------------

# Create a Global Variable
balance = 1000

# Define a function to add money
def add_money(amount):

    # Use the Global Variable
    global balance

    # Add amount to balance
    balance += amount

# Define a function to withdraw money
def withdraw_money(amount):

    # Use the Global Variable
    global balance

    # Check available balance
    if amount <= balance:
        balance -= amount
        print("Withdrawal Successful")
    else:
        print("Insufficient Balance")

# Add money
add_money(500)

# Withdraw money
withdraw_money(300)

# Display the final balance
print("Balance:", balance)



# ---------------- Concept 12: Global Keyword Is Not Needed for Reading ----------------

# Create a Global Variable
message = "Welcome to Python"

# Define a function
def display_message():

    # Read the Global Variable directly
    print(message)

# Call the function
display_message()



# ---------------- Concept 13: Incorrect Global Modification Example ----------------

# Create a Global Variable
number = 10

# Incorrect example
"""
def increase_number():
    number += 1

This produces an error because Python treats number
as a Local Variable when assigning a new value.
"""



# ---------------- Concept 14: Real-Life Example - Website Visitor Counter ----------------

# Create a Global visitor counter
visitor_count = 0

# Define a function
def visit_website():
    
    # Use the Global Variable
    global visitor_count

    # Increase visitor count
    visitor_count += 1

    # Display current visitors
    print("Visitor Count:", visitor_count)

# Simulate website visits
visit_website()
visit_website()
visit_website()