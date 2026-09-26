# ---------------- Python pass Statement ----------------

"""
Definition:
-----------
The pass statement is a null statement in Python.

It is used when Python syntax requires a statement, but we do not want
to execute any code.

The pass statement does nothing when executed.

It is commonly used as a placeholder for:
- Empty functions
- Empty classes
- Empty loops
- Empty conditions
- Future code implementation

Syntax:
-------
pass

Example:
if True:
    pass

Logic:
------
Step 1: Python reaches a block that requires a statement.
Step 2: pass is placed inside the block.
Step 3: Python does nothing.
Step 4: The program continues normally.

Important Points:
-----------------
1. pass does nothing when executed.
2. It is used as a placeholder for future code.
3. pass prevents syntax errors in empty code blocks.
4. It can be used inside if, for, while, functions, and classes.
5. pass is different from break and continue.

"""

# ---------------- Concept 1: Basic pass Statement ----------------

# Check the condition
if True:

    # Do nothing
    pass

# Continue the program
print("Program Continues")



# ---------------- Concept 2: pass in if Statement ----------------

# Store a number
number = 10

# Check whether the number is positive
if number > 0:

    # Placeholder for future code
    pass

# Display the number
print("Number:", number)



# ---------------- Concept 3: pass in else Statement ----------------

# Store a number
number = -5

# Check whether the number is positive
if number > 0:

    # Display positive number message
    print("Positive Number")
else:
    # Placeholder for future code
    pass

# Continue the program
print("Check Completed")



# ---------------- Concept 4: pass in for Loop ----------------

# Iterate from 1 to 5
for number in range(1, 6):

    # Placeholder inside the loop
    pass

# Display message after loop
print("For Loop Completed")



# ---------------- Concept 5: pass in while Loop ----------------

# Initialize the counter
number = 1

# Run the loop until number reaches 5
while number <= 5:

    # Increase the number
    number += 1

    # Placeholder for future code
    pass

# Display message after loop
print("While Loop Completed")



# ---------------- Concept 6: pass with Specific Condition ----------------

# Iterate from 1 to 5
for number in range(1, 6):

    # Check whether number is 3
    if number == 3:

        # Do nothing for number 3
        pass

    # Print the current number
    print(number)



# ---------------- Concept 7: pass in Empty Function ----------------

# Create a function for future implementation
def calculate_sum():

    # Placeholder for function code
    pass

# Call the function
calculate_sum()



# ---------------- Concept 8: pass in Empty Class ----------------

# Create an empty class
class Student:

    # Placeholder for class code
    pass

# Create an object of Student class
student = Student()

# Display the object
print(student)



# ---------------- Concept 9: pass with Exception Handling ----------------

# Try to perform division
try:

    # Divide a number by zero
    result = 10 / 0
except ZeroDivisionError:

    # Ignore the error temporarily
    pass

# Continue the program
print("Program Continues")



# ---------------- Concept 10: pass vs continue ----------------

# Iterate from 1 to 5
for number in range(1, 6):

    # Check whether number is 3
    if number == 3:

        # pass does nothing and loop continues normally
        pass

    # This executes for every number
    print(number)



# ---------------- Concept 11: pass vs break ----------------

# Iterate from 1 to 5
for number in range(1, 6):

    # Check whether number is 3
    if number == 3:

        # pass does not stop the loop
        pass

    # Print every number
    print(number)



# ---------------- Concept 12: Real-Life Example ----------------

# Create a List of tasks
tasks = ["Study Python", "Practice Coding", "Project"]

# Check each task
for task in tasks:

    # Check whether the task is Project
    if task == "Project":
        
        # Placeholder for future project logic
        pass

    # Display the current task
    print("Task:", task)