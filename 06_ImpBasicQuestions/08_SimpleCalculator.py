# ---------------- Python Simple Calculator ----------------

"""
Definition:
-----------
A Simple Calculator performs basic mathematical operations on two numbers.

The basic operations are:
- Addition (+)
- Subtraction (-)
- Multiplication (*)
- Division (/)
- Modulus (%)
- Floor Division (//)
- Exponentiation (**)

The operation is selected using conditional statements.

Logic:
------
Step 1: Take two numbers.
Step 2: Take an operator from the user.
Step 3: Check the selected operator.
Step 4: Perform the corresponding calculation.
Step 5: Display the result.

Syntax:
-------
if operator == "+":
    result = number1 + number2
elif operator == "-":
    result = number1 - number2
else:
    print("Invalid Operator")

Important Points:
-----------------
1. Conditional statements are used to select operations.
2. Division by zero must be handled carefully.
3. User input is converted into numbers using float().
4. The calculator can be extended with more operations.
"""

# ---------------- Concept 1: Addition ----------------

# Store two numbers
number1 = 10
number2 = 20

# Calculate the sum
result = number1 + number2

# Display the result
print("Addition:", result)



# ---------------- Concept 2: Subtraction ----------------

# Store two numbers
number1 = 20
number2 = 10

# Calculate the difference
result = number1 - number2

# Display the result
print("Subtraction:", result)



# ---------------- Concept 3: Multiplication ----------------

# Store two numbers
number1 = 10
number2 = 5

# Calculate the product
result = number1 * number2

# Display the result
print("Multiplication:", result)



# ---------------- Concept 4: Division ----------------

# Store two numbers
number1 = 20
number2 = 5

# Calculate the division
result = number1 / number2

# Display the result
print("Division:", result)



# ---------------- Concept 5: Calculator Using if-elif-else ----------------

# Store two numbers
number1 = 20
number2 = 10

# Store the selected operator
operator = "+"

# Check the selected operation
if operator == "+":

    # Perform addition
    result = number1 + number2
    print("Result:", result)

elif operator == "-":

    # Perform subtraction
    result = number1 - number2
    print("Result:", result)

elif operator == "*":

    # Perform multiplication
    result = number1 * number2
    print("Result:", result)

elif operator == "/":

    # Check division by zero
    if number2 != 0:

        # Perform division
        result = number1 / number2
        print("Result:", result)

    else:
        # Display division error
        print("Cannot Divide by Zero")

else:
    # Display invalid operator message
    print("Invalid Operator")



# ---------------- Concept 6: Calculator Using User Input ----------------

# Take the first number from the user
number1 = float(input("Enter first number: "))

# Take the operator from the user
operator = input("Enter operator (+, -, *, /): ")

# Take the second number from the user
number2 = float(input("Enter second number: "))

# Perform the selected operation
if operator == "+":

    # Add both numbers
    result = number1 + number2
    print("Result:", result)

elif operator == "-":

    # Subtract the second number from the first
    result = number1 - number2
    print("Result:", result)

elif operator == "*":

    # Multiply both numbers
    result = number1 * number2
    print("Result:", result)

elif operator == "/":

    # Check division by zero
    if number2 != 0:

        # Divide the numbers
        result = number1 / number2
        print("Result:", result)

    else:
        # Display error message
        print("Cannot Divide by Zero")

else:
    # Display invalid operator message
    print("Invalid Operator")



# ---------------- Concept 7: Calculator with All Basic Operators ----------------

# Store two numbers
number1 = 17
number2 = 5

# Store the selected operator
operator = "%"

# Check the selected operator
if operator == "+":

    # Perform addition
    result = number1 + number2
    print("Result:", result)

elif operator == "-":

    # Perform subtraction
    result = number1 - number2
    print("Result:", result)

elif operator == "*":

    # Perform multiplication
    result = number1 * number2
    print("Result:", result)

elif operator == "/":

    # Check division by zero
    if number2 != 0:
        result = number1 / number2
        print("Result:", result)
    else:
        print("Cannot Divide by Zero")

elif operator == "%":

    # Find the remainder
    result = number1 % number2
    print("Result:", result)

elif operator == "//":

    # Perform floor division
    result = number1 // number2
    print("Result:", result)

elif operator == "**":

    # Calculate the power
    result = number1 ** number2
    print("Result:", result)

else:
    # Display invalid operator message
    print("Invalid Operator")



# ---------------- Concept 8: Calculator Using match-case ----------------

# Store two numbers
number1 = 10
number2 = 5

# Store the selected operator
operator = "*"

# Match the operator
match operator:

    # Perform addition
    case "+":
        print("Result:", number1 + number2)

    # Perform subtraction
    case "-":
        print("Result:", number1 - number2)

    # Perform multiplication
    case "*":
        print("Result:", number1 * number2)

    # Perform division
    case "/":

        # Check division by zero
        if number2 != 0:
            print("Result:", number1 / number2)
        else:
            print("Cannot Divide by Zero")

    # Handle invalid operators
    case _:
        print("Invalid Operator")



# ---------------- Concept 9: Calculator Using Function ----------------

# Define the calculator function
def calculator(number1, number2, operator):

    # Perform addition
    if operator == "+":
        return number1 + number2

    # Perform subtraction
    elif operator == "-":
        return number1 - number2

    # Perform multiplication
    elif operator == "*":
        return number1 * number2

    # Perform division
    elif operator == "/":

        # Check division by zero
        if number2 != 0:
            return number1 / number2
        else:
            return "Cannot Divide by Zero"

    # Handle invalid operators
    else:
        return "Invalid Operator"

# Call the calculator function
result = calculator(25, 5, "/")

# Display the result
print("Result:", result)



# ---------------- Concept 10: Menu-Based Calculator ----------------

# Display calculator options
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

# Take the user's choice
choice = input("Enter your choice (1-4): ")

# Take the first number
number1 = float(input("Enter first number: "))

# Take the second number
number2 = float(input("Enter second number: "))

# Perform operation based on user choice
if choice == "1":

    # Perform addition
    print("Result:", number1 + number2)

elif choice == "2":
    # Perform subtraction
    print("Result:", number1 - number2)

elif choice == "3":
    # Perform multiplication
    print("Result:", number1 * number2)

elif choice == "4":

    # Check division by zero
    if number2 != 0:
        # Perform division
        print("Result:", number1 / number2)
        
    else:
        # Display division error
        print("Cannot Divide by Zero")

else:
    # Display invalid choice message
    print("Invalid Choice")