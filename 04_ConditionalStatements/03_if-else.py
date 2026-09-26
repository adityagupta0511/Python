# ---------------- Python if-else Statement ----------------

"""
Definition:
-----------
The if-else statement is used to execute one block of code when a condition
is True and another block of code when the condition is False.

Syntax:
-------
if condition:
    statement
else:
    statement

Example:
age = 20

if age >= 18:
    print("You are an Adult")
else:
    print("You are a Minor")

Logic:
------
Step 1: Create a condition.
Step 2: Python checks the condition.
Step 3: If the condition is True, the if block executes.
Step 4: If the condition is False, the else block executes.

Important Points:
-----------------
1. if checks a condition.
2. else executes when the if condition is False.
3. Only one block executes: if or else.
4. A colon (:) is required after if and else.
5. Indentation defines the code blocks.

"""


# ---------------- Concept 1: Basic if-else Statement ----------------

# Store age
age = 20

# Check whether age is 18 or above
if age >= 18:
    print("You are an Adult")
else:
    print("You are a Minor")



# ---------------- Concept 2: if-else with False Condition ----------------

# Store age
age = 15

# Check whether age is 18 or above
if age >= 18:
    print("You are an Adult")
else:
    print("You are a Minor")



# ---------------- Concept 3: if-else with Marks ----------------

# Store marks
marks = 75

# Check whether the student passed
if marks >= 40:
    print("You Passed")
else:
    print("You Failed")



# ---------------- Concept 4: if-else with Even and Odd Number ----------------

# Store a number
number = 10

# Check whether the number is even
if number % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")



# ---------------- Concept 5: if-else with Positive and Negative Number ----------------

# Store a number
number = -10

# Check whether the number is positive
if number >= 0:
    print("Positive Number")
else:
    print("Negative Number")



# ---------------- Concept 6: if-else with Boolean Value ----------------

# Store login status
is_logged_in = True

# Check login status
if is_logged_in:
    print("Welcome User")
else:
    print("Please Login")



# ---------------- Concept 7: if-else with String Comparison ----------------

# Store username
username = "Aditya"

# Check the username
if username == "Aditya":
    print("Welcome Aditya")
else:
    print("Unknown User")



# ---------------- Concept 8: if-else with Logical AND ----------------

# Store user information
age = 20
has_id = True

# Check both conditions
if age >= 18 and has_id:
    print("Access Allowed")
else:
    print("Access Denied")



# ---------------- Concept 9: if-else with Logical OR ----------------

# Store user information
has_degree = False
has_experience = True

# Check whether at least one condition is True
if has_degree or has_experience:
    print("Eligible")
else:
    print("Not Eligible")



# ---------------- Concept 10: if-else with User Input ----------------

# Take age from the user
age = int(input("Enter your age: "))

# Check the entered age
if age >= 18:
    print("You are an Adult")
else:
    print("You are a Minor")



# ---------------- Concept 11: Password Check ----------------

# Store correct password
correct_password = "python123"

# Take password from the user
password = input("Enter password: ")

# Check the password
if password == correct_password:
    print("Login Successful")
else:
    print("Incorrect Password")



# ---------------- Concept 12: Real-Life Example ----------------

# Store account balance
balance = 500

# Check whether sufficient balance is available
if balance >= 1000:
    print("Transaction Allowed")
else:
    print("Insufficient Balance")



# ---------------- Concept 13: Checking Empty String ----------------

# Store a String
name = ""

# Check whether the String has a value
if name:
    print("Name:", name)
else:
    print("Name is Empty")



# ---------------- Concept 14: Number Comparison ----------------

# Store two numbers
number1 = 20
number2 = 10

# Compare both numbers
if number1 > number2:
    print("Number 1 is Greater")
else:
    print("Number 2 is Greater or Equal")