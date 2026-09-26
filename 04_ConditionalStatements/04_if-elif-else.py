# ---------------- Python if-elif-else Statement ----------------

"""
Definition:
-----------
The if-elif-else statement is used to check multiple conditions.
Python checks the conditions from top to bottom.
The first condition that is True will execute its block of code.
If all conditions are False, the else block executes.

Syntax:
-------
if condition1:
    statement
elif condition2:
    statement
else:
    statement

Example:
marks = 75

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
else:
    print("Grade C")

Logic:
------
Step 1: Python checks the if condition.
Step 2: If True, the if block executes.
Step 3: If False, Python checks the elif condition.
Step 4: Python continues checking elif conditions.
Step 5: The first True condition executes.
Step 6: If all conditions are False, the else block executes.

Important Points:
-----------------
1. if is used for the first condition.
2. elif is used to check additional conditions.
3. else executes when all conditions are False.
4. Only one block executes in an if-elif-else structure.
5. Conditions are checked from top to bottom.
6. The order of conditions is important.

"""


# ---------------- Concept 1: Basic if-elif-else ----------------

# Store marks
marks = 75

# Check marks and assign grade
if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
else:
    print("Grade C")



# ---------------- Concept 2: Multiple elif Conditions ----------------

# Store marks
marks = 65

# Check multiple grade conditions
if marks >= 90:
    print("Grade A")
elif marks >= 80:
    print("Grade B")
elif marks >= 70:
    print("Grade C")
elif marks >= 60:
    print("Grade D")
else:
    print("Fail")



# ---------------- Concept 3: Age Category ----------------

# Store age
age = 20

# Check age category
if age < 13:
    print("Child")
elif age < 18:
    print("Teenager")
elif age < 60:
    print("Adult")
else:
    print("Senior Citizen")



# ---------------- Concept 4: Positive, Negative or Zero ----------------

# Store a number
number = -10

# Check the type of number
if number > 0:
    print("Positive Number")
elif number < 0:
    print("Negative Number")
else:
    print("Zero")



# ---------------- Concept 5: Number Comparison ----------------

# Store two numbers
number1 = 20
number2 = 20

# Compare both numbers
if number1 > number2:
    print("Number 1 is Greater")
elif number1 < number2:
    print("Number 2 is Greater")
else:
    print("Both Numbers are Equal")



# ---------------- Concept 6: Checking Day ----------------

# Store a day
day = "Sunday"

# Check the day
if day == "Monday":
    print("Start of the Week")
elif day == "Friday":
    print("Almost Weekend")
elif day == "Saturday" or day == "Sunday":
    print("Weekend")
else:
    print("Regular Day")



# ---------------- Concept 7: Checking Login Role ----------------

# Store user role
role = "admin"

# Check user role
if role == "admin":
    print("Full Access")
elif role == "editor":
    print("Edit Access")
elif role == "viewer":
    print("View Access")
else:
    print("No Access")



# ---------------- Concept 8: Temperature Category ----------------

# Store temperature
temperature = 35

# Check temperature condition
if temperature >= 40:
    print("Very Hot")
elif temperature >= 30:
    print("Hot")
elif temperature >= 20:
    print("Normal")
else:
    print("Cold")



# ---------------- Concept 9: Using Logical Operators ----------------

# Store age
age = 25

# Check age range
if age < 18:
    print("Minor")
elif age >= 18 and age <= 60:
    print("Adult")
else:
    print("Senior Citizen")



# ---------------- Concept 10: Student Result ----------------

# Store marks
marks = 35

# Check student result
if marks >= 90:
    print("Excellent")
elif marks >= 75:
    print("Very Good")
elif marks >= 60:
    print("Good")
elif marks >= 40:
    print("Pass")
else:
    print("Fail")



# ---------------- Concept 11: User Input Example ----------------

# Take marks from the user
marks = int(input("Enter your marks: "))

# Check grade
if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
elif marks >= 40:
    print("Grade D")
else:
    print("Fail")



# ---------------- Concept 12: Traffic Light Example ----------------

# Store traffic light color
light = "Yellow"

# Check traffic light
if light == "Red":
    print("Stop")
elif light == "Yellow":
    print("Wait")
elif light == "Green":
    print("Go")
else:
    print("Invalid Signal")



# ---------------- Concept 13: Salary Category ----------------

# Store salary
salary = 50000

# Check salary category
if salary >= 100000:
    print("High Salary")
elif salary >= 50000:
    print("Medium Salary")
else:
    print("Low Salary")



# ---------------- Concept 14: Order of Conditions ----------------

# Store marks
marks = 95

# Python executes the first True condition
if marks >= 90:
    print("Grade A")
elif marks >= 80:
    print("Grade B")
elif marks >= 70:
    print("Grade C")
else:
    print("Other Grade")