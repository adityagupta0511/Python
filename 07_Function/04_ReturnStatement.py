# ---------------- Python Return Statement ----------------

"""
Definition:
-----------
The return statement is used to send a value back from a function.

A function can perform a calculation and return the result so that it
can be stored in a variable or used in another operation.

Syntax:
-------
def function_name():
    return value

result = function_name()

Logic:
------
Step 1: Define a function.
Step 2: Perform the required operation.
Step 3: Use the return statement to send a value back.
Step 4: Store or use the returned value.

Important Points:
-----------------
1. return sends a value back from a function.
2. A function stops executing after return is executed.
3. The returned value can be stored in a variable.
4. A function can return different data types.
5. A function can return multiple values.
6. If no return statement is used, Python returns None by default.

"""

# ---------------- Concept 1: Basic Return Statement ----------------

# Define a function
def get_message():

    # Return a String value
    return "Hello, Welcome to Python"

# Store the returned value
message = get_message()

# Display the returned value
print(message)



# ---------------- Concept 2: Return a Number ----------------

# Define a function
def get_number():

    # Return a number
    return 100

# Store the returned number
number = get_number()

# Display the number
print(number)



# ---------------- Concept 3: Return Addition Result ----------------

# Define a function with parameters
def add_numbers(number1, number2):

    # Return the addition result
    return number1 + number2

# Store the returned result
result = add_numbers(10, 20)

# Display the result
print("Addition:", result)



# ---------------- Concept 4: Use Returned Value in Calculation ----------------

# Define a function
def get_price():

    # Return the price
    return 500

# Use the returned value in calculation
total_price = get_price() * 2

# Display the result
print("Total Price:", total_price)



# ---------------- Concept 5: Return String Value ----------------

# Define a function
def get_name():

    # Return a name
    return "Aditya"

# Store the returned name
name = get_name()

# Display the name
print("Name:", name)



# ---------------- Concept 6: Return Boolean Value ----------------

# Define a function
def is_even(number):

    # Check whether the number is Even
    if number % 2 == 0:
        return True
    else:
        return False

# Check the returned value
if is_even(10):
    print("Even Number")
else:
    print("Odd Number")



# ---------------- Concept 7: Return from Conditional Statements ----------------

# Define a function
def check_voting_eligibility(age):

    # Check voting eligibility
    if age >= 18:
        return "Eligible for Voting"
    else:
        return "Not Eligible for Voting"

# Store the returned result
result = check_voting_eligibility(20)

# Display the result
print(result)



# ---------------- Concept 8: Return Multiple Values ----------------

# Define a function
def calculate_values(number1, number2):

    # Calculate addition
    addition = number1 + number2

    # Calculate subtraction
    subtraction = number1 - number2

    # Return multiple values
    return addition, subtraction

# Receive returned values
addition, subtraction = calculate_values(20, 10)

# Display the results
print("Addition:", addition)
print("Subtraction:", subtraction)



# ---------------- Concept 9: Return a List ----------------

# Define a function
def get_numbers():

    # Return a List
    return [10, 20, 30, 40, 50]

# Store the returned List
numbers = get_numbers()

# Display the List
print(numbers)



# ---------------- Concept 10: Return Stops Function Execution ----------------

# Define a function
def check_number(number):

    # Return immediately for positive number
    if number > 0:
        return "Positive Number"

    # This runs only when number is not positive
    return "Zero or Negative Number"

# Display the returned result
print(check_number(10))



# ---------------- Concept 11: Function Without Return ----------------

# Define a function without return
def display_message():

    # Display a message
    print("Hello")

# Store the function result
result = display_message()

# Display the default returned value
print(result)



# ---------------- Concept 12: Return with User Input ----------------

# Define a function
def calculate_square(number):

    # Return the square of the number
    return number * number

# Take a number from the user
number = int(input("Enter a number: "))

# Store the returned result
result = calculate_square(number)

# Display the result
print("Square:", result)



# ---------------- Concept 13: Real-Life Example - Calculate Total Price ----------------

# Define a function
def calculate_total(price, quantity):
    
    # Calculate and return the total
    return price * quantity

# Store product price
price = 500

# Store product quantity
quantity = 3

# Get the total price
total = calculate_total(price, quantity)

# Display the total price
print("Total Price:", total)