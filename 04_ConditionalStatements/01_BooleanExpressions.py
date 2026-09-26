# ---------------- Python Boolean Expressions ----------------

"""
Definition:
-----------
A Boolean Expression is an expression that produces only one of two values:

True
False

Boolean Expressions are mainly created using:
- Comparison Operators
- Logical Operators
- Membership Operators
- Identity Operators

Boolean Expressions are commonly used in:
- if statements
- elif statements
- while loops
- Logical conditions

Syntax:
-------
expression

Example:
10 > 5

The result is:
True

Logic:
------
Step 1: Create an expression or condition.
Step 2: Python evaluates the expression.
Step 3: Python returns either True or False.
Step 4: The result can be used to make decisions.

Important Points:
-----------------
1. A Boolean Expression always evaluates to True or False.
2. Comparison Operators commonly create Boolean Expressions.
3. Logical Operators can combine Boolean Expressions.
4. Boolean Expressions are important for Conditional Statements.
5. bool() can be used to convert values into Boolean values.

"""


# ---------------- Concept 1: Boolean Values ----------------

# Store Boolean values
is_student = True
is_employee = False

# Display Boolean values
print("Is Student:", is_student)
print("Is Employee:", is_employee)



# ---------------- Concept 2: Greater Than Expression ----------------

# Compare two numbers
result = 10 > 5

# Display the Boolean result
print("10 > 5:", result)



# ---------------- Concept 3: Less Than Expression ----------------

# Compare two numbers
result = 10 < 5

# Display the Boolean result
print("10 < 5:", result)



# ---------------- Concept 4: Equal To Expression ----------------

# Compare two values
result = 10 == 10

# Display the Boolean result
print("10 == 10:", result)



# ---------------- Concept 5: Not Equal To Expression ----------------

# Compare two values
result = 10 != 20

# Display the Boolean result
print("10 != 20:", result)



# ---------------- Concept 6: Greater Than or Equal To ----------------

# Compare two values
result = 20 >= 20

# Display the Boolean result
print("20 >= 20:", result)



# ---------------- Concept 7: Less Than or Equal To ----------------

# Compare two values
result = 10 <= 5

# Display the Boolean result
print("10 <= 5:", result)



# ---------------- Concept 8: Boolean Expression with Variables ----------------

# Store age
age = 20

# Check whether age is greater than or equal to 18
result = age >= 18

print("Is Adult:", result)



# ---------------- Concept 9: Using AND Operator ----------------

# Store age
age = 25

# Check whether age is between 18 and 60
result = age >= 18 and age <= 60

print("Valid Age:", result)



# ---------------- Concept 10: Using OR Operator ----------------

# Store marks
marks = 85

# Check multiple conditions
result = marks >= 90 or marks >= 80

print("Good Marks:", result)



# ---------------- Concept 11: Using NOT Operator ----------------

# Store a Boolean value
is_logged_in = True

# Reverse the Boolean value
result = not is_logged_in

print("Not Logged In:", result)



# -------- Concept 12: Boolean Expression with Membership Operator ----------------

# Create a List
languages = ["Python", "Java", "C++"]

# Check whether Python exists in the List
result = "Python" in languages

print("Python Available:", result)



# --------- Concept 13: Boolean Expression with Identity Operator ----------------

# Assign None to a variable
value = None

# Check whether value is None
result = value is None

print("Value is None:", result)



# ---------------- Concept 14: Using bool() Function ----------------

# Convert different values into Boolean values
print("bool(10):", bool(10))
print("bool(0):", bool(0))
print("bool('Python'):", bool("Python"))
print("bool(''):", bool(""))



# ---------------- Concept 15: Boolean Expression with User Input ----------------

# Take age input
age = int(input("Enter your age: "))

# Check whether the user is an adult
result = age >= 18

print("Is Adult:", result)



# ---------------- Concept 16: Boolean Expression in Real-Life Example ----------------

# Store marks
marks = 75

# Check whether student has passed
result = marks >= 40

print("Passed:", result)



# ---------------- Concept 17: Combining Multiple Boolean Expressions ----------------

# Store user information
age = 20
has_id = True

# Check multiple conditions
result = age >= 18 and has_id

print("Access Allowed:", result)