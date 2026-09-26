# ---------------- Python Nested Conditions ----------------

"""
Definition:
-----------
Nested Conditions means using one Conditional Statement inside another
Conditional Statement.

A nested condition is used when the second condition should be checked
only after the first condition is True.

Syntax:
-------
if condition1:
    if condition2:
        statement

Example:
age = 20
has_id = True

if age >= 18:
    if has_id:
        print("Access Allowed")

Logic:
------
Step 1: Python checks the outer condition.
Step 2: If the outer condition is True, Python enters the outer block.
Step 3: Python checks the inner condition.
Step 4: If the inner condition is True, its block executes.
Step 5: If the outer condition is False, inner conditions are skipped.

Important Points:
-----------------
1. A Nested Condition is a condition inside another condition.
2. Nested Conditions use indentation to define levels.
3. The inner condition depends on the outer condition.
4. Nested Conditions can use if, elif, and else.
5. Avoid unnecessary deep nesting because it can make code difficult to read.

"""


# ---------------- Concept 1: Basic Nested if ----------------

# Store age and ID status
age = 20
has_id = True

# Check age first
if age >= 18:

    # Check ID only if age condition is True
    if has_id:
        print("Access Allowed")



# ---------------- Concept 2: Nested if with Inner else ----------------

# Store age and ID status
age = 20
has_id = False

# Check age first
if age >= 18:

    # Check ID status
    if has_id:
        print("Access Allowed")
    else:
        print("ID Required")



# ---------------- Concept 3: Nested if with Outer else ----------------

# Store age
age = 15

# Check age first
if age >= 18:
    print("You are an Adult")
else:
    print("You are a Minor")



# ---------------- Concept 4: Nested if-else ----------------

# Store age and student status
age = 20
is_student = True

# Check age first
if age >= 18:

    # Check student status
    if is_student:
        print("Adult Student")
    else:
        print("Adult Non-Student")
else:
    print("Minor")



# ---------------- Concept 5: Login Example ----------------

# Store username and password
username = "Aditya"
password = "python123"

# Check username first
if username == "Aditya":

    # Check password only if username is correct
    if password == "python123":
        print("Login Successful")
    else:
        print("Incorrect Password")
else:
    print("Invalid Username")



# ---------------- Concept 6: Student Result Example ----------------

# Store marks and attendance
marks = 75
attendance = 80

# Check passing marks first
if marks >= 40:

    # Check attendance after passing marks
    if attendance >= 75:
        print("Student Passed")
    else:
        print("Low Attendance")
else:
    print("Student Failed")



# ---------------- Concept 7: Bank Transaction Example ----------------

# Store account details
balance = 5000
withdraw_amount = 2000

# Check sufficient balance first
if balance >= withdraw_amount:

    # Check withdrawal amount
    if withdraw_amount > 0:
        print("Transaction Successful")
    else:
        print("Invalid Amount")
else:
    print("Insufficient Balance")



# ---------------- Concept 8: Number Checking ----------------

# Store a number
number = 10

# Check whether number is positive
if number >= 0:

    # Check whether number is zero
    if number == 0:
        print("Zero")
    else:
        print("Positive Number")
else:
    print("Negative Number")



# ---------------- Concept 9: Nested Conditions with Multiple Levels ----------------

# Store user information
age = 25
has_id = True
is_verified = True

# Check age first
if age >= 18:

    # Check ID status
    if has_id:

        # Check verification status
        if is_verified:
            print("User Fully Verified")
        else:
            print("User Not Verified")
    else:
        print("ID Required")
else:
    print("Age Not Eligible")



# ---------------- Concept 10: User Input Example ----------------

# Take age from the user
age = int(input("Enter your age: "))

# Check age
if age >= 18:

    # Take ID status only for adults
    has_id = input("Do you have an ID (yes/no): ")

    # Check ID status
    if has_id == "yes":
        print("Access Allowed")
    else:
        print("ID Required")
else:
    print("You are not eligible")



# ---------------- Concept 11: Nested if-elif-else ----------------

# Store marks
marks = 85
attendance = 90

# Check marks first
if marks >= 40:

    # Check attendance
    if attendance >= 75:
        if marks >= 90:
            print("Excellent")
        elif marks >= 75:
            print("Very Good")
        else:
            print("Good")
    else:
        print("Low Attendance")
else:
    print("Failed")



# ---------------- Concept 12: Real-Life Access Example ----------------

# Store user information
age = 22
has_ticket = True

# Check age requirement
if age >= 18:
    
    # Check ticket availability
    if has_ticket:
        print("Entry Allowed")
    else:
        print("Ticket Required")
else:
    print("Age Restriction")