# ---------------- Python Multiple Conditions ----------------

"""
Definition:
-----------
Multiple Conditions means checking more than one condition at the same time.

Python uses Logical Operators to combine multiple conditions:

and  -> All conditions must be True.
or   -> At least one condition must be True.
not  -> Reverses the Boolean result.

Syntax:
-------
condition1 and condition2
condition1 or condition2

Example:
age = 20
has_id = True

if age >= 18 and has_id:
    print("Access Allowed")

Logic:
------
Step 1: Create multiple conditions.
Step 2: Combine the conditions using Logical Operators.
Step 3: Python evaluates all required conditions.
Step 4: The result becomes True or False.
Step 5: The Conditional Statement executes accordingly.

Important Points:
-----------------
1. Multiple Conditions are combined using and, or, and not.
2. and requires all conditions to be True.
3. or requires at least one condition to be True.
4. Parentheses can make complex conditions easier to understand.
5. Multiple Conditions are commonly used in real-world programs.

"""


# ---------------- Concept 1: Using AND Operator ----------------

# Store user information
age = 20
has_id = True

# Both conditions must be True
if age >= 18 and has_id:
    print("Access Allowed")



# ---------------- Concept 2: AND with False Condition ----------------

# Store user information
age = 20
has_id = False

# Both conditions are required
if age >= 18 and has_id:
    print("Access Allowed")
else:
    print("Access Denied")



# ---------------- Concept 3: Using OR Operator ----------------

# Store qualifications
has_degree = False
has_experience = True

# At least one condition must be True
if has_degree or has_experience:
    print("Eligible")
else:
    print("Not Eligible")



# ---------------- Concept 4: Multiple AND Conditions ----------------

# Store user information
age = 25
has_id = True
is_verified = True

# All conditions must be True
if age >= 18 and has_id and is_verified:
    print("User Verified Successfully")



# ---------------- Concept 5: Multiple OR Conditions ----------------

# Store a day
day = "Sunday"

# Check multiple possible values
if day == "Saturday" or day == "Sunday":
    print("Weekend")
else:
    print("Weekday")



# ---------------- Concept 6: Using NOT Operator ----------------

# Store login status
is_logged_in = False

# Check whether user is not logged in
if not is_logged_in:
    print("Please Login")



# ---------------- Concept 7: Combining AND and OR ----------------

# Store user information
age = 20
has_id = True
has_permission = False

# Combine multiple conditions
if (age >= 18 and has_id) or has_permission:
    print("Access Allowed")
else:
    print("Access Denied")



# ---------------- Concept 8: Checking Age Range ----------------

# Store age
age = 25

# Check whether age is between 18 and 60
if age >= 18 and age <= 60:
    print("Valid Age")
else:
    print("Invalid Age")



# ---------------- Concept 9: Student Result ----------------

# Store marks and attendance
marks = 75
attendance = 80

# Both conditions are required
if marks >= 40 and attendance >= 75:
    print("Student Passed")
else:
    print("Student Failed")



# ---------------- Concept 10: Login Validation ----------------

# Store username and password
username = "Aditya"
password = "python123"

# Check both login details
if username == "Aditya" and password == "python123":
    print("Login Successful")
else:
    print("Invalid Username or Password")



# ---------------- Concept 11: Discount Eligibility ----------------

# Store user information
age = 65
is_student = False

# Check different discount conditions
if age >= 60 or is_student:
    print("Discount Available")
else:
    print("No Discount")



# ---------------- Concept 12: Complex Multiple Conditions ----------------

# Store user information
age = 22
has_id = True
is_verified = False
has_permission = True

# Use parentheses to make the condition clear
if (age >= 18 and has_id and is_verified) or has_permission:
    print("Access Allowed")
else:
    print("Access Denied")



# ---------------- Concept 13: User Input Example ----------------

# Take age from the user
age = int(input("Enter your age: "))

# Take ID status from the user
has_id = input("Do you have an ID (yes/no): ")

# Check both conditions
if age >= 18 and has_id == "yes":
    print("You are Eligible")
else:
    print("You are Not Eligible")



# ---------------- Concept 14: Checking Number Range ----------------

# Store a number
number = 50

# Check whether number is between 1 and 100
if number >= 1 and number <= 100:
    print("Number is Between 1 and 100")
else:
    print("Number is Outside the Range")



# ---------------- Concept 15: Real-Life Job Eligibility ----------------

# Store candidate information
age = 25
has_degree = True
has_experience = True

# Check all job requirements
if age >= 18 and has_degree and has_experience:
    print("Candidate is Eligible")
else:
    print("Candidate is Not Eligible")