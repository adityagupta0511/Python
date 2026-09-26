# ---------------- Python if Statement ----------------

"""
Definition:
-----------
The if statement is used to execute a block of code only when a condition
is True.

If the condition is False, the code inside the if block is skipped.

Syntax:
-------
if condition:
    statement

Example:
age = 20

if age >= 18:
    print("You are an Adult")

Logic:
------
Step 1: Create a condition.
Step 2: Python checks the condition.
Step 3: If the condition is True, the if block executes.
Step 4: If the condition is False, the if block is skipped.

Important Points:
-----------------
1. if is used for decision-making.
2. The condition must return True or False.
3. A colon (:) is required after the condition.
4. Indentation defines the code block.
5. The code inside if executes only when the condition is True.

"""


# ---------------- Concept 1: Basic if Statement ----------------

# Store age
age = 20

# Check whether age is 18 or above
if age >= 18:
    print("You are an Adult")



# ---------------- Concept 2: if Statement with False Condition ----------------

# Store age
age = 15

# This condition is False
if age >= 18:
    print("You are an Adult")

print("Program Finished")



# ---------------- Concept 3: if with Comparison Operator ----------------

# Store marks
marks = 75

# Check whether marks are greater than or equal to 40
if marks >= 40:
    print("You Passed")



# ---------------- Concept 4: if with Logical AND ----------------

# Store age and ID status
age = 20
has_id = True

# Both conditions must be True
if age >= 18 and has_id:
    print("Access Allowed")



# ---------------- Concept 5: if with Logical OR ----------------

# Store marks
marks = 85

# At least one condition must be True
if marks >= 80 or marks >= 90:
    print("Good Performance")



# ---------------- Concept 6: if with NOT Operator ----------------

# Store login status
is_logged_in = False

# Check whether user is not logged in
if not is_logged_in:
    print("Please Login")



# ---------------- Concept 7: if with Membership Operator ----------------

# Create a List
languages = ["Python", "Java", "C++"]

# Check whether Python exists in the List
if "Python" in languages:
    print("Python is Available")



# ---------------- Concept 8: if with String Comparison ----------------

# Store name
name = "Aditya"

# Compare the String
if name == "Aditya":
    print("Welcome Aditya")



# ---------------- Concept 9: if with Multiple Statements ----------------

# Store age
age = 20

# Execute multiple statements when condition is True
if age >= 18:
    print("You are eligible")
    print("You can apply")
    print("Welcome")



# ---------------- Concept 10: if with User Input ----------------

# Take age from the user
age = int(input("Enter your age: "))

# Check the entered age
if age >= 18:
    print("You are an Adult")



# ---------------- Concept 11: if with Boolean Variable ----------------

# Store Boolean value
is_student = True

# Check the Boolean value directly
if is_student:
    print("You are a Student")



# ---------------- Concept 12: if with Empty and Non-Empty Values ----------------

# Store a String
name = "Aditya"

# Non-empty String is considered True
if name:
    print("Name is Available")



# ---------------- Concept 13: Real-Life Example ----------------

# Store account balance
balance = 5000

# Check whether sufficient balance is available
if balance >= 1000:
    print("Transaction Allowed")



# ---------------- Concept 14: Checking Multiple Conditions ----------------

# Store user information
age = 25
has_id = True
is_verified = True

# All conditions must be True
if age >= 18 and has_id and is_verified:
    print("User Verified Successfully")