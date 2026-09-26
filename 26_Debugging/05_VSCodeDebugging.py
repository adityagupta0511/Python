# ---------------- VS Code Debugger ----------------

"""
Definition:
-----------
The VS Code Debugger is a debugging tool in Visual Studio Code that allows
you to run Python programs step by step, pause execution at breakpoints,
inspect variables, follow function calls, and identify errors.

Syntax:
-------
# No special Python syntax is required.

# Python code is debugged using VS Code's Debug features.

Examples:
---------
# Set a breakpoint on this line
result = a + b

# Start debugging from VS Code
Run and Debug → Python Debugger

Logic:
------
Step 1: Open the Python project in VS Code.
Step 2: Open the Python file you want to debug.
Step 3: Set a breakpoint on an important line.
Step 4: Start the program using Run and Debug.
Step 5: Execution pauses at the breakpoint.
Step 6: Inspect variables and the call stack.
Step 7: Use Step Over, Step Into, Step Out, or Continue.
Step 8: Find and fix the problem.
Step 9: Run the program again to verify the fix.

Important Points:
-----------------
1. VS Code provides a graphical debugger for Python.
2. A breakpoint pauses program execution at a selected line.
3. Step Over executes the current line without entering a called function.
4. Step Into enters a function being called.
5. Step Out finishes the current function and returns to the caller.
6. Continue resumes execution until the next breakpoint.
7. The Variables panel shows current variable values.
8. The Call Stack shows the active function-call sequence.
9. The Debug Console allows you to evaluate expressions while paused.
10. The Python Debugger extension is used for Python debugging in VS Code.
"""


# ---------------- Concept 1: Basic Python Program for Debugging ----------------

def calculate_total(price, quantity):

    # Set a breakpoint on the next line in VS Code
    total = price * quantity

    return total


price = 100
quantity = 5

result = calculate_total(price, quantity)

print("Total:", result)



# ---------------- Concept 2: Setting a Breakpoint ----------------

def calculate(a, b):

    result = a + b

    return result


x = 10
y = 20

# Set a VS Code breakpoint on this line
answer = calculate(x, y)

print("Answer:", answer)



# ---------------- Concept 3: Start Debugging ----------------

def greet(name):

    message = "Hello, " + name

    return message


name = "Aditya"

# Set a breakpoint here
result = greet(name)

print(result)

"""
VS Code workflow:

1. Open this Python file.
2. Click beside the line:
       result = greet(name)
3. A red breakpoint appears.
4. Open Run and Debug.
5. Start the Python debugger.
6. Program pauses at the breakpoint.
"""



# ---------------- Concept 4: Inspecting Variables ----------------

def calculate_marks(math_marks, python_marks):

    total = math_marks + python_marks
    average = total / 2

    return average


math_marks = 90
python_marks = 95

# Set a breakpoint here
average = calculate_marks(math_marks, python_marks)

print("Average:", average)

"""
When the program pauses, the Variables panel can show:

math_marks
python_marks
average

You can inspect their current values without adding print() statements.
"""



# ---------------- Concept 5: Step Over ----------------

def calculate_total(a, b):

    return a + b


x = 10
y = 20

# Set a breakpoint here
result = calculate_total(x, y)

print("Result:", result)

"""
Step Over:

If execution is paused at:

result = calculate_total(x, y)

Step Over executes the function call as one step and moves
to the next line without entering calculate_total().
"""



# ---------------- Concept 6: Step Into ----------------

def calculate_total(a, b):

    # Step Into can enter this function
    total = a + b

    return total


x = 10
y = 20

# Set a breakpoint here
result = calculate_total(x, y)

print("Result:", result)

"""
Step Into:

When execution reaches:

result = calculate_total(x, y)

Step Into enters calculate_total() so you can inspect
its execution line by line.
"""



# ---------------- Concept 7: Step Out ----------------

def calculate_total(a, b):

    total = a + b

    # If paused here, Step Out can finish this function
    return total


def main():

    result = calculate_total(10, 20)

    return result


# Set a breakpoint inside calculate_total()
answer = main()

print("Answer:", answer)

"""
Step Out:

If you are currently inside calculate_total(),
Step Out finishes that function and returns to main().
"""



# ---------------- Concept 8: Continue Execution ----------------

def check_number(number):

    if number > 0:
        return "Positive"

    return "Not Positive"


number = 10

# Set a breakpoint here
result = check_number(number)

print(result)

"""
Continue:

After inspecting the current program state,
Continue resumes execution until another breakpoint
is reached or the program finishes.
"""



# ---------------- Concept 9: Debugging the Call Stack ----------------

def level_three():

    # Set a breakpoint here
    value = 100

    return value


def level_two():

    return level_three()


def level_one():

    return level_two()


result = level_one()

print("Result:", result)

"""
Call Stack:

level_three()
     ↑
level_two()
     ↑
level_one()
     ↑
main program

The Call Stack helps you understand which functions
called the current function.
"""



# ---------------- Concept 10: Debug Console ----------------

def calculate(a, b):

    result = a * b

    # Set a breakpoint here
    return result


x = 10
y = 5

answer = calculate(x, y)

print("Answer:", answer)

"""
When execution is paused, the VS Code Debug Console can be
used to inspect expressions.

Examples:

x
y
x + y
x * y
type(x)
answer
"""



# ---------------- Concept 11: Debugging a Logic Error ----------------

def calculate_average(numbers):

    total = sum(numbers)

    # Set a breakpoint here
    average = total / len(numbers)

    return average


numbers = [80, 90, 100]

result = calculate_average(numbers)

print("Average:", result)

"""
During debugging, inspect:

numbers
total
len(numbers)
average

This helps identify which value is incorrect if
the final result is unexpected.
"""


# ---------------- Concept 12: VS Code Debugger Controls ----------------

"""
Continue
--------
Resume execution until the next breakpoint.

Step Over
---------
Execute the current line and move to the next line.

Step Into
---------
Enter the function called on the current line.

Step Out
--------
Finish the current function and return to the caller.

Restart
-------
Restart the debugging session.

Stop
----
Stop the debugging session.

Breakpoint
----------
Pause execution at a selected line.

Variables
---------
Inspect current variable values.

Watch
-----
Monitor selected expressions or variables.

Call Stack
----------
See the active chain of function calls.

Debug Console
-------------
Evaluate expressions while execution is paused.
"""


# ---------------- Concept 13: VS Code Debugger Workflow ----------------

"""
Open Python File
       ↓
Set Breakpoint
       ↓
Run and Debug
       ↓
Program Pauses
       ↓
Inspect Variables
       ↓
Step Over / Step Into / Step Out
       ↓
Inspect Call Stack
       ↓
Find the Problem
       ↓
Fix the Code
       ↓
Restart and Test Again
"""


# ---------------- Concept 14: VS Code Debugger Summary ----------------

"""
VS Code Debugger is useful for:

1. Finding logic errors.
2. Inspecting variable values.
3. Following program execution.
4. Debugging function calls.
5. Understanding the call stack.
6. Stepping through code.
7. Testing conditions and expressions.
8. Finding the exact point where program behavior becomes unexpected.

Most important controls:

Breakpoint
Continue
Step Over
Step Into
Step Out
Variables
Call Stack
Debug Console
"""