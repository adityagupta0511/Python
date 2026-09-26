# ---------------- Debugging with print() ----------------

"""
Definition:
-----------
Debugging with print() is a simple technique for finding and understanding
problems in a Python program by displaying variable values, function calls,
conditions, and intermediate results during program execution.

Syntax:
-------
print(variable)
print("Label:", variable)
print("Value:", expression)

Examples:
---------
age = 20
print("Age:", age)

total = price * quantity
print("Total:", total)

Logic:
------
Step 1: Identify the part of the program that may contain a problem.
Step 2: Add print() statements before and after important operations.
Step 3: Display variable values and intermediate results.
Step 4: Run the program and observe the output.
Step 5: Compare the actual values with the expected values.
Step 6: Find and fix the incorrect logic.
Step 7: Remove unnecessary debugging print() statements after fixing the problem.

Important Points:
-----------------
1. print() is one of the simplest debugging techniques.
2. It is useful for checking variable values during execution.
3. Print statements can help identify where a program starts behaving incorrectly.
4. Labels make debugging output easier to understand.
5. print() can be used to check function inputs and return values.
6. Too many print() statements can make output difficult to read.
7. For larger programs, breakpoint() and debuggers are usually more powerful.
"""


# ---------------- Concept 1: Checking Variable Values ----------------

name = "Aditya"
age = 20

# Check variable values
print("Name:", name)
print("Age:", age)



# ---------------- Concept 2: Checking Intermediate Results ----------------

price = 100
quantity = 5

# Check input values
print("Price:", price)
print("Quantity:", quantity)

total = price * quantity

# Check calculated result
print("Total:", total)



# ---------------- Concept 3: Finding a Logic Error ----------------

def calculate_average(a, b, c):

    # Check function inputs
    print("Input values:", a, b, c)

    total = a + b + c

    # Check intermediate result
    print("Total:", total)

    average = total / 3

    # Check final calculation
    print("Average:", average)

    return average


result = calculate_average(80, 90, 100)

print("Result:", result)



# ---------------- Concept 4: Debugging a Function ----------------

def calculate_discount(price, discount):

    # Check the received values
    print("Price:", price)
    print("Discount:", discount)

    discount_amount = price * discount / 100

    # Check the discount amount
    print("Discount Amount:", discount_amount)

    final_price = price - discount_amount

    # Check the final price
    print("Final Price:", final_price)

    return final_price


result = calculate_discount(1000, 10)

print("Result:", result)



# ---------------- Concept 5: Debugging a Loop ----------------

numbers = [10, 20, 30, 40, 50]

total = 0

for number in numbers:

    # Check the current value
    print("Current number:", number)

    total += number

    # Check the running total
    print("Running total:", total)


print("Final total:", total)



# ---------------- Concept 6: Debugging Conditional Logic ----------------

age = 20

# Check the value before the condition
print("Age:", age)

if age >= 18:
    print("Condition: age >= 18")
    print("Adult")
else:
    print("Condition: age < 18")
    print("Minor")



# ---------------- Concept 7: Debugging Function Arguments ----------------

def add(a, b):

    # Check arguments received by the function
    print("a:", a)
    print("b:", b)

    result = a + b

    # Check the return value
    print("Result:", result)

    return result


answer = add(10, 20)

print("Answer:", answer)



# ---------------- Concept 8: Debugging Data Types ----------------

number = "100"
quantity = 5

# Check the data types
print("Type of number:", type(number))
print("Type of quantity:", type(quantity))

# Convert the string into an integer
number = int(number)

# Check the new type
print("New type of number:", type(number))

result = number + quantity

print("Result:", result)



# ---------------- Concept 9: Debugging a List ----------------

numbers = [10, 20, 30]

# Check the original list
print("Before:", numbers)

# Add a new element
numbers.append(40)

# Check the list after modification
print("After:", numbers)

# Check the length
print("Length:", len(numbers))



# ---------------- Concept 10: Debugging Step by Step ----------------

def calculate_total(price, quantity, discount):

    # Step 1: Check inputs
    print("Step 1 - Price:", price)
    print("Step 1 - Quantity:", quantity)
    print("Step 1 - Discount:", discount)

    subtotal = price * quantity

    # Step 2: Check subtotal
    print("Step 2 - Subtotal:", subtotal)

    discount_amount = subtotal * discount / 100

    # Step 3: Check discount
    print("Step 3 - Discount Amount:", discount_amount)

    total = subtotal - discount_amount

    # Step 4: Check final result
    print("Step 4 - Total:", total)

    return total


result = calculate_total(500, 3, 10)

print("Final Result:", result)



# ---------------- Concept 11: Debugging with Useful Labels ----------------

x = 10
y = 20

# Use labels to identify values clearly
print("[DEBUG] x =", x)
print("[DEBUG] y =", y)

result = x + y

print("[DEBUG] result =", result)

print("Final Result:", result)



# ---------------- Concept 12: Debugging Workflow ----------------

"""
A useful print() debugging workflow:

1. Find the suspicious section.
2. Print the input values.
3. Print important intermediate values.
4. Print the result of important conditions.
5. Print function arguments.
6. Print function return values.
7. Compare actual values with expected values.
8. Identify the incorrect step.
9. Fix the code.
10. Remove unnecessary debugging output.

Example:

Input
  ↓
print(input)
  ↓
Processing
  ↓
print(intermediate_result)
  ↓
Final Calculation
  ↓
print(final_result)
  ↓
Find the incorrect value
  ↓
Fix the problem
"""