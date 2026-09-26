# ---------------- Python else with Loops ----------------

"""
Definition:
-----------
In Python, an else block can be used with both for loops and while loops.

The else block executes when the loop completes normally.

The else block does not execute if the loop is terminated using break.

Syntax:
-------
for variable in sequence:
    statement
else:
    statement

while condition:
    statement
else:
    statement

Example:
for number in range(1, 4):
    print(number)
else:
    print("Loop Completed")

Logic:
------
Step 1: The loop starts.
Step 2: Python executes all iterations.
Step 3: If the loop completes normally, else executes.
Step 4: If break stops the loop, else does not execute.

Important Points:
-----------------
1. else can be used with for and while loops.
2. else executes when the loop completes normally.
3. else does not execute when the loop ends using break.
4. continue does not prevent the else block from executing.
5. else with loops is useful for searching operations.

"""


# ---------------- Concept 1: else with for Loop ----------------

# Iterate from 1 to 5
for number in range(1, 6):

    # Print the current number
    print(number)
else:

    # Execute after normal loop completion
    print("Loop Completed")



# ---------------- Concept 2: else with while Loop ----------------

# Initialize the counter
number = 1

# Run the loop until number reaches 5
while number <= 5:

    # Print the current number
    print(number)

    # Move to the next number
    number += 1
else:

    # Execute after normal loop completion
    print("Loop Completed")



# ---------------- Concept 3: else Does Not Execute with break ----------------

# Iterate from 1 to 5
for number in range(1, 6):

    # Check whether number is 3
    if number == 3:

        # Stop the loop immediately
        break

    # Print numbers before 3
    print(number)
else:

    # This will not execute because of break
    print("Loop Completed")

# Continue after the loop
print("Program Continues")



# ---------------- Concept 4: Searching for a Number ----------------

# Create a List of numbers
numbers = [10, 20, 30, 40, 50]

# Search through each number
for number in numbers:

    # Check whether number 30 is found
    if number == 30:

        # Display the found message
        print("Number Found:", number)

        # Stop searching
        break
else:

    # Execute if the number is not found
    print("Number Not Found")



# ---------------- Concept 5: Searching for a Missing Number ----------------

# Create a List of numbers
numbers = [10, 20, 30, 40, 50]

# Search through each number
for number in numbers:

    # Check whether number 100 is found
    if number == 100:

        # Display the found message
        print("Number Found:", number)

        # Stop searching
        break
else:

    # Execute because no break occurred
    print("Number Not Found")



# ---------------- Concept 6: Searching in a String ----------------

# Store a String
name = "Aditya"

# Search through each character
for character in name:

    # Check whether character z is found
    if character == "z":

        # Display the found character
        print("Character Found:", character)

        # Stop searching
        break
else:

    # Execute if the character is not found
    print("Character Not Found")



# ---------------- Concept 7: else with continue ----------------

# Iterate from 1 to 5
for number in range(1, 6):

    # Skip number 3
    if number == 3:

        # Skip the current iteration
        continue

    # Print remaining numbers
    print(number)
else:

    # Execute because continue does not stop the loop
    print("Loop Completed")



# ---------------- Concept 8: while Loop Search Example ----------------

# Create a List of numbers
numbers = [10, 20, 30, 40]

# Initialize the index
index = 0

# Search while index is within the List
while index < len(numbers):

    # Check whether number 30 is found
    if numbers[index] == 30:

        # Display the found message
        print("Number Found:", numbers[index])

        # Stop searching
        break

    # Move to the next index
    index += 1
else:

    # Execute if no matching number is found
    print("Number Not Found")



# ---------------- Concept 9: while Loop Without break ----------------

# Initialize the counter
number = 1

# Run the loop until number reaches 3
while number <= 3:

    # Print the current number
    print(number)

    # Move to the next number
    number += 1
else:

    # Execute after normal loop completion
    print("Loop Finished Successfully")



# ---------------- Concept 10: User Input Search Example ----------------

# Create a List of students
students = ["Aditya", "Rahul", "Aman", "Rohan"]

# Take a student name from the user
search_student = input("Enter student name: ")

# Search through each student
for student in students:

    # Compare the student names
    if student.lower() == search_student.lower():

        # Display the found message
        print("Student Found:", student)

        # Stop searching
        break
else:

    # Execute if no student matches
    print("Student Not Found")



# ---------------- Concept 11: Checking Prime Number ----------------

# Store a number
number = 17

# Check divisibility from 2 to number - 1
for divisor in range(2, number):

    # Check whether the number is divisible
    if number % divisor == 0:

        # Display non-prime message
        print("Not a Prime Number")

        # Stop checking
        break
else:

    # Execute if no divisor is found
    print("Prime Number")



# ---------------- Concept 12: Checking Non-Prime Number ----------------

# Store a number
number = 12

# Check divisibility from 2 to number - 1
for divisor in range(2, number):

    # Check whether the number is divisible
    if number % divisor == 0:

        # Display divisor information
        print("Not a Prime Number")

        # Stop checking
        break
else:

    # This executes only if no divisor is found
    print("Prime Number")



# ---------------- Concept 13: Real-Life Login Example ----------------

# Store valid usernames
users = ["aditya", "rahul", "aman"]

# Take username from the user
username = input("Enter username: ")

# Search for the username
for user in users:

    # Compare usernames without case sensitivity
    if user.lower() == username.lower():

        # Display successful login message
        print("User Found:", user)

        # Stop searching
        break
else:
    
    # Execute if username is not found
    print("User Not Found")