# ---------------- Breakpoints ----------------

"""
Definition:
-----------
A Breakpoint is a point in a program where execution is intentionally paused
during debugging. It allows you to inspect variable values, follow program
execution step by step, and identify where a problem occurs.

In Python, breakpoint() is a built-in function that starts the debugger at
the specified line.

Syntax:
-------
breakpoint()

Examples:
---------
def add(a, b):
    breakpoint()
    result = a + b
    return result

answer = add(10, 20)
print(answer)

Logic:
------
Step 1: Identify the part of the program you want to inspect.
Step 2: Place breakpoint() before the important code.
Step 3: Run the program.
Step 4: Python pauses execution at the breakpoint.
Step 5: Inspect variables and program state.
Step 6: Execute the code step by step or continue execution.
Step 7: Fix the problem after identifying its cause.

Important Points:
-----------------
1. breakpoint() pauses program execution.
2. It starts Python's built-in debugger.
3. You can inspect variables while execution is paused.
4. You can execute code one line at a time.
5. breakpoint() is useful for finding logic errors.
6. IDEs such as VS Code and PyCharm provide graphical breakpoints.
7. You can continue execution after inspecting the program.
8. Remove or disable unnecessary breakpoints after debugging.
"""


# ---------------- Concept 1: Basic breakpoint() ----------------

def add(a, b):

    # Pause execution before calculation
    breakpoint()

    result = a + b

    return result


answer = add(10, 20)

print("Answer:", answer)



# ---------------- Concept 2: Inspecting Variables at a Breakpoint ----------------

def calculate_total(price, quantity):

    total = price * quantity

    # Inspect price, quantity, and total here
    breakpoint()

    return total


result = calculate_total(100, 5)

print("Total:", result)



# ---------------- Concept 3: Debugging a Loop with a Breakpoint ----------------

numbers = [10, 20, 30, 40, 50]

total = 0

for number in numbers:

    total += number

    # Pause during each loop iteration
    breakpoint()

print("Total:", total)



# ---------------- Concept 4: Debugging Conditional Logic ----------------

def check_age(age):

    # Pause before checking the condition
    breakpoint()

    if age >= 18:
        return "Adult"

    return "Minor"


result = check_age(20)

print(result)



# ---------------- Concept 5: Debugging Function Calls ----------------

def multiply(a, b):

    # Pause inside the function
    breakpoint()

    return a * b


def calculate():

    x = 10
    y = 20

    # Pause before calling multiply()
    breakpoint()

    result = multiply(x, y)

    return result


answer = calculate()

print("Answer:", answer)



# ---------------- Concept 6: Common Debugger Commands ----------------

"""
When execution stops at breakpoint(), common debugger commands include:

n
    Execute the next line.

s
    Step into a function.

c
    Continue program execution.

p variable
    Display the value of a variable.

l
    Display the surrounding source code.

q
    Quit the debugger.

Example:

(Pdb) p price
100

(Pdb) p quantity
5

(Pdb) n
"""


# ---------------- Concept 7: breakpoint() vs print() ----------------

"""
print() Debugging:
------------------
print("Value:", value)

The program continues running and displays the value.


breakpoint() Debugging:
-----------------------
breakpoint()

The program pauses execution and allows you to inspect the
program interactively.

print()
    Good for simple value checking.

breakpoint()
    Better when you need to inspect program execution step by step.
"""


# ---------------- Concept 8: Breakpoints in an IDE ----------------

"""
Modern IDEs provide graphical breakpoint support.

Typical workflow:

1. Open the Python file.
2. Click next to a line number to create a breakpoint.
3. Start the program in Debug mode.
4. Execution pauses at the breakpoint.
5. Inspect variables.
6. Step over or step into code.
7. Continue execution.
8. Remove the breakpoint when finished.
"""


# ---------------- Concept 9: Breakpoint Debugging Workflow ----------------

"""
Program starts
      ↓
Breakpoint reached
      ↓
Execution pauses
      ↓
Inspect variables
      ↓
Step through code
      ↓
Find incorrect behavior
      ↓
Fix the code
      ↓
Run the program again
      ↓
Verify the result
"""


# ---------------- Concept 10: breakpoint() Summary ----------------

"""
breakpoint()
    Pauses execution and starts the debugger.

Main purposes:
--------------
1. Inspect variables.
2. Follow program execution.
3. Step through code.
4. Investigate logic errors.
5. Understand function calls.
6. Find the exact point where program behavior becomes unexpected.

Example:

def calculate(a, b):
    breakpoint()
    return a + b

calculate(10, 20)
"""