# ---------------- Python *args ----------------

"""
Definition:
-----------
*args allows a function to accept any number of Positional Arguments.

Instead of defining a fixed number of parameters, *args collects all
extra Positional Arguments into a Tuple.

Example:
--------
def add_numbers(*numbers):
    print(numbers)

add_numbers(10, 20, 30)

Output:
-------
(10, 20, 30)

Logic:
------
Step 1: Define a function using *args.
Step 2: Pass any number of Positional Arguments.
Step 3: Python collects all arguments into a Tuple.
Step 4: Access or process the values using a loop.

Syntax:
-------
def function_name(*args):
    statements

function_name(value1, value2, value3)

Important Points:
-----------------
1. *args accepts any number of Positional Arguments.
2. The values are stored as a Tuple.
3. The name args is conventional and can be changed.
4. Only the * is important for variable Positional Arguments.
5. *args is useful when the number of arguments is unknown.

"""

# ---------------- Concept 1: Basic *args ----------------

# Define a function with *args
def display_numbers(*numbers):

    # Display all arguments as a Tuple
    print(numbers)

# Pass multiple arguments
display_numbers(10, 20, 30)



# ---------------- Concept 2: *args with Different Number of Arguments ----------------

# Define a function with *args
def greet_users(*names):

    # Display each name
    for name in names:
        print("Hello,", name)

# Pass multiple names
greet_users("Aditya", "Rahul", "Aman")

# Pass fewer names
greet_users("Rohan")



# ---------------- Concept 3: *args is Stored as a Tuple ----------------

# Define a function with *args
def show_data(*values):

    # Display the Tuple
    print(values)

    # Display the data type
    print(type(values))

# Pass multiple values
show_data(10, "Python", True, 95.5)



# ---------------- Concept 4: Calculate Sum Using *args ----------------

# Define a function with *args
def add_numbers(*numbers):

    # Initialize total
    total = 0

    # Add all numbers
    for number in numbers:
        total += number

    # Display the total
    print("Sum:", total)

# Pass multiple numbers
add_numbers(10, 20, 30, 40)



# ---------------- Concept 5: Calculate Sum Using sum() ----------------

# Define a function with *args
def calculate_sum(*numbers):

    # Calculate the sum of all arguments
    total = sum(numbers)

    # Return the total
    return total

# Store the returned result
result = calculate_sum(10, 20, 30, 40, 50)

# Display the result
print("Sum:", result)



# ---------------- Concept 6: Find Maximum Using *args ----------------

# Define a function with *args
def find_maximum(*numbers):

    # Find the maximum value
    maximum = max(numbers)

    # Display the maximum value
    print("Maximum:", maximum)

# Pass multiple numbers
find_maximum(10, 50, 20, 100, 30)



# ---------------- Concept 7: Find Minimum Using *args ----------------

# Define a function with *args
def find_minimum(*numbers):

    # Find the minimum value
    minimum = min(numbers)

    # Display the minimum value
    print("Minimum:", minimum)

# Pass multiple numbers
find_minimum(10, 50, 20, 5, 30)



# ---------------- Concept 8: *args with Normal Parameters ----------------

# Define a function with a normal parameter and *args
def student_info(name, *marks):

    # Display the name
    print("Name:", name)

    # Display all marks
    print("Marks:", marks)

# First argument goes to name
# Remaining arguments go to marks
student_info("Aditya", 80, 90, 75, 95)



# ---------------- Concept 9: Calculate Average Using *args ----------------

# Define a function with *args
def calculate_average(*numbers):

    # Calculate the average
    average = sum(numbers) / len(numbers)

    # Return the average
    return average

# Calculate average of multiple numbers
result = calculate_average(80, 90, 70, 85, 95)

# Display the result
print("Average:", result)



# ---------------- Concept 10: Access Individual *args Values ----------------

# Define a function with *args
def display_values(*values):

    # Access the first value
    print("First Value:", values[0])

    # Access the second value
    print("Second Value:", values[1])

    # Access the last value
    print("Last Value:", values[-1])

# Pass multiple values
display_values(10, 20, 30, 40, 50)



# ---------------- Concept 11: *args with User Input ----------------

# Define a function with *args
def display_names(*names):

    # Display each name
    for name in names:
        print(name)

# Take multiple names from the user
names = input("Enter names separated by spaces: ").split()

# Unpack the List into Positional Arguments
display_names(*names)



# ---------------- Concept 12: *args with Return Statement ----------------

# Define a function with *args
def multiply_numbers(*numbers):

    # Initialize result
    result = 1

    # Multiply all numbers
    for number in numbers:
        result *= number

    # Return the result
    return result

# Store the returned value
result = multiply_numbers(2, 3, 4)

# Display the result
print("Multiplication:", result)



# ---------------- Concept 13: Real-Life Example - Calculate Total Marks ----------------

# Define a function with *args
def calculate_total_marks(student_name, *marks):
    
    # Calculate total marks
    total = sum(marks)

    # Display student name
    print("Student:", student_name)

    # Display marks
    print("Marks:", marks)

    # Display total marks
    print("Total Marks:", total)

# Pass student name and multiple marks
calculate_total_marks("Aditya", 80, 90, 75, 85, 95)