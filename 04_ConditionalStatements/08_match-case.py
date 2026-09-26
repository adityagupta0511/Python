# ---------------- Python match-case Statement ----------------

"""
Definition:
-----------
The match-case statement is used to compare a value against different patterns
or cases.

It is similar to switch-case statements in other programming languages.

The match statement checks a value, and case defines the possible matches.

Note:
-----
match-case was introduced in Python 3.10.

Syntax:
-------
match value:
    case value1:
        statement
    case value2:
        statement
    case _:
        statement

The underscore (_) works as a default case.

Example:
day = 1

match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case _:
        print("Invalid Day")

Logic:
------
Step 1: Provide a value to match.
Step 2: Python checks each case from top to bottom.
Step 3: When a matching case is found, its block executes.
Step 4: If no case matches, the default case (_) can execute.

Important Points:
-----------------
1. match-case was introduced in Python 3.10.
2. match is used to check a value or pattern.
3. case defines possible matching patterns.
4. _ is used as the default case.
5. match-case can make multiple conditions cleaner and easier to read.

"""

# ---------------- Concept 1: Basic match-case ----------------

# Store a day number
day = 1

# Match the day number
match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case _:
        print("Invalid Day")



# ---------------- Concept 2: Default Case ----------------

# Store a number
number = 10

# Match the number
match number:
    case 1:
        print("One")
    case 2:
        print("Two")
    case _:
        print("Number Not Found")



# ---------------- Concept 3: Matching String Values ----------------

# Store a programming language
language = "Python"

# Match the language
match language:
    case "Python":
        print("You are Learning Python")
    case "Java":
        print("You are Learning Java")
    case "C++":
        print("You are Learning C++")
    case _:
        print("Unknown Language")



# ---------------- Concept 4: Matching Months ----------------

# Store a month number
month = 3

# Match the month
match month:
    case 1:
        print("January")
    case 2:
        print("February")
    case 3:
        print("March")
    case _:
        print("Invalid Month")



# ---------------- Concept 5: Multiple Values in One Case ----------------

# Store a day
day = "Saturday"

# Match multiple values using |
match day:
    case "Saturday" | "Sunday":
        print("Weekend")
    case "Monday" | "Tuesday" | "Wednesday" | "Thursday" | "Friday":
        print("Weekday")
    case _:
        print("Invalid Day")



# ---------------- Concept 6: Simple Calculator ----------------

# Store operator
operator = "+"

# Store numbers
number1 = 10
number2 = 20

# Match the operator
match operator:
    case "+":
        print("Addition:", number1 + number2)
    case "-":
        print("Subtraction:", number1 - number2)
    case "*":
        print("Multiplication:", number1 * number2)
    case "/":
        print("Division:", number1 / number2)
    case _:
        print("Invalid Operator")



# ---------------- Concept 7: User Role ----------------

# Store user role
role = "admin"

# Match the role
match role:
    case "admin":
        print("Full Access")
    case "editor":
        print("Edit Access")
    case "viewer":
        print("View Access")
    case _:
        print("No Access")



# ---------------- Concept 8: Traffic Light ----------------

# Store traffic light color
light = "Green"

# Match the traffic light
match light:
    case "Red":
        print("Stop")
    case "Yellow":
        print("Wait")
    case "Green":
        print("Go")
    case _:
        print("Invalid Signal")



# ---------------- Concept 9: User Input Example ----------------

# Take a number from the user
number = int(input("Enter a number between 1 and 3: "))

# Match user input
match number:
    case 1:
        print("You selected One")
    case 2:
        print("You selected Two")
    case 3:
        print("You selected Three")
    case _:
        print("Invalid Choice")



# ---------------- Concept 10: Matching Tuple Values ----------------

# Store coordinates
point = (10, 20)

# Match the Tuple
match point:
    case (0, 0):
        print("Origin")
    case (x, 0):
        print("Point on X-axis:", x)
    case (0, y):
        print("Point on Y-axis:", y)
    case (x, y):
        print("Point:", x, y)



# ---------------- Concept 11: Using Guards ----------------

# Store age
age = 20

# Match the age using conditions
match age:
    case age if age >= 18:
        print("Adult")
    case age if age >= 13:
        print("Teenager")
    case _:
        print("Child")



# ---------------- Concept 12: Real-Life Menu Example ----------------

# Store menu choice
choice = 2

# Match the selected choice
match choice:
    case 1:
        print("View Profile")
    case 2:
        print("Edit Profile")
    case 3:
        print("Settings")
    case 4:
        print("Logout")
    case _:
        print("Invalid Choice")