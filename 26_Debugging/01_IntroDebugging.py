# ---------------- Introduction of Debugging ----------------

"""
Definition:
-----------
Debugging is the process of finding, understanding, and fixing errors or
unexpected behavior in a program.

A debugger allows a programmer to execute code step by step, inspect variable
values, follow program execution, and identify where a problem occurs.

Syntax:
-------
breakpoint()

import pdb
pdb.set_trace()

Examples:
---------
def divide(a, b):
    breakpoint()
    return a / b

result = divide(10, 2)
print(result)

Logic:
------
Step 1: Run the program and observe its behavior.
Step 2: Identify where the output or behavior becomes incorrect.
Step 3: Inspect variables and program execution.
Step 4: Find the cause of the problem.
Step 5: Fix the code.
Step 6: Run the program again to verify the fix.

Important Points:
-----------------
1. Debugging is used to find and fix problems in programs.
2. A bug is an error or unexpected behavior in a program.
3. breakpoint() pauses program execution at a specific line.
4. pdb is Python's built-in debugger module.
5. Debugging helps inspect variables and follow program execution.
6. print() can be used for simple debugging.
7. IDEs such as VS Code and PyCharm provide graphical debugging tools.
8. Debugging is different from testing; testing finds problems, while debugging investigates and fixes them.
"""


# ---------------- Concept 1: Debugging with print() ----------------

def calculate_total(price, quantity):

    # Display values while debugging
    print("Price:", price)
    print("Quantity:", quantity)

    return price * quantity


result = calculate_total(100, 5)

print("Total:", result)



# ---------------- Concept 2: Finding a Logic Error ----------------

def calculate_average(a, b, c):

    # Check the values during debugging
    print("Values:", a, b, c)

    total = a + b + c

    # Check the calculated total
    print("Total:", total)

    return total / 3


average = calculate_average(80, 90, 100)

print("Average:", average)



# ---------------- Concept 3: Using breakpoint() ----------------

def calculate_sum(a, b):

    # Pause execution here during debugging
    breakpoint()

    result = a + b

    return result


result = calculate_sum(10, 20)

print("Result:", result)



# ---------------- Concept 4: Inspecting Variables with breakpoint() ----------------

def calculate_total(price, quantity):

    total = price * quantity

    # Pause and inspect variables here
    breakpoint()

    return total


result = calculate_total(100, 5)

print("Total:", result)



# ---------------- Concept 5: Debugging with pdb ----------------

import pdb


def calculate_sum(a, b):

    # Start the Python debugger
    pdb.set_trace()

    result = a + b

    return result


result = calculate_sum(10, 20)

print("Result:", result)



# ---------------- Concept 6: Common pdb Commands ----------------

"""
When the debugger pauses, commonly used commands include:

n
    Execute the next line.

s
    Step into a function.

c
    Continue execution.

p variable
    Print the value of a variable.

l
    Show the surrounding source code.

q
    Quit the debugger.

Example:

(Pdb) p a
10

(Pdb) p b
20

(Pdb) n
"""


# ---------------- Concept 7: Debugging an Exception ----------------

def divide(a, b):

    # Check values before division
    print("a:", a)
    print("b:", b)

    return a / b


try:
    result = divide(10, 0)
    print("Result:", result)

except ZeroDivisionError:
    # Handle the discovered error
    print("Cannot divide by zero.")



# ---------------- Concept 8: Debugging Workflow ----------------

"""
Debugging Workflow:

Run Program
     ↓
Observe Problem
     ↓
Locate Problem Area
     ↓
Inspect Variables
     ↓
Understand the Cause
     ↓
Fix the Code
     ↓
Run Again
     ↓
Verify the Result
"""


# ---------------- Concept 9: Debugging Tools ----------------

"""
print()
    Simple way to inspect values.

breakpoint()
    Pauses execution and starts the debugger.

pdb
    Python's built-in debugger.

IDE Debugger
    Provides breakpoints, step-by-step execution,
    variable inspection, and call-stack information.
"""


# ---------------- Concept 10: Debugging Summary ----------------

"""
Debugging helps answer questions such as:

1. Where is the problem?
2. What value does a variable contain?
3. Which line is causing the unexpected behavior?
4. Which function was called?
5. Why is the program producing the wrong result?

Important tools:

print()
breakpoint()
pdb.set_trace()

The main goal of debugging is to understand the cause of a problem
and fix the program correctly.
"""