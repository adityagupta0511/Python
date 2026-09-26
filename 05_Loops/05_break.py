# ---------------- Python break Statement ----------------

"""
Definition:
-----------
The break statement is used to immediately exit a loop.

When Python encounters break, the loop stops completely and the program
continues executing the code after the loop.

The break statement can be used inside:
- for loops
- while loops
- Nested Loops

Syntax:
-------
for variable in sequence:
    if condition:
        break

Example:
for number in range(1, 11):
    if number == 5:
        break
    print(number)

Logic:
------
Step 1: The loop starts.
Step 2: Python checks each iteration.
Step 3: If the break condition becomes True, break executes.
Step 4: The loop stops immediately.
Step 5: The program continues after the loop.

Important Points:
-----------------
1. break immediately stops the entire loop.
2. Code after break inside that iteration does not execute.
3. break can be used with for and while loops.
4. In Nested Loops, break exits only the nearest loop.
5. break is commonly used to stop a loop when a condition is met.

"""

# ---------------- Concept 1: Basic break Statement ----------------

# Iterate from 1 to 10
for number in range(1, 11):

    # Stop the loop when number becomes 5
    if number == 5:
        break

    # Print numbers before 5
    print(number)



# ---------------- Concept 2: break in while Loop ----------------

# Initialize the counter
number = 1

# Run the loop continuously
while True:

    # Print the current number
    print(number)

    # Stop the loop when number reaches 5
    if number == 5:
        break

    # Increase the number
    number += 1



# ---------------- Concept 3: break After a Condition ----------------

# Iterate from 1 to 10
for number in range(1, 11):

    # Print the current number
    print(number)

    # Stop after printing 5
    if number == 5:
        break



# ---------------- Concept 4: Finding a Number ----------------

# Create a List
numbers = [10, 20, 30, 40, 50]

# Search for the number 30
for number in numbers:

    # Check whether the number is found
    if number == 30:

        # Display the found message
        print("Number Found:", number)

        # Stop searching
        break



# ---------------- Concept 5: Searching in a String ----------------

# Store a String
name = "Aditya"

# Search through each character
for character in name:

    # Check whether character is t
    if character == "t":

        # Display the found character
        print("Character Found:", character)

        # Stop the loop
        break



# ---------------- Concept 6: User Input with break ----------------

# Run the loop continuously
while True:

    # Take input from the user
    number = int(input("Enter a number: "))

    # Stop when user enters 0
    if number == 0:
        break

    # Display the entered number
    print("You entered:", number)

# Display message after loop ends
print("Loop Ended")



# ---------------- Concept 7: Password Check ----------------

# Store the correct password
correct_password = "python123"

# Run the loop continuously
while True:

    # Take password from the user
    password = input("Enter password: ")

    # Check whether password is correct
    if password == correct_password:

        # Display success message
        print("Login Successful")

        # Stop the loop
        break

    # Display error message
    print("Incorrect Password")



# ---------------- Concept 8: Stop at First Even Number ----------------

# Create a List
numbers = [1, 3, 5, 8, 10]

# Check each number
for number in numbers:

    # Check whether the number is even
    if number % 2 == 0:

        # Display the first even number
        print("First Even Number:", number)

        # Stop after finding the first even number
        break



# ---------------- Concept 9: break in Nested Loops ----------------

# Run the outer loop
for i in range(1, 4):

    # Run the inner loop
    for j in range(1, 4):

        # Stop the inner loop when j becomes 2
        if j == 2:
            break

        # Print the current values
        print(i, j)



# ---------------- Concept 10: Finding a Matching Value ----------------

# Create the first List
list1 = [1, 2, 3]

# Create the second List
list2 = [4, 5, 2]

# Check each value in the first List
for value1 in list1:

    # Check each value in the second List
    for value2 in list2:

        # Check whether values match
        if value1 == value2:

            # Display the matching value
            print("Match Found:", value1)

            # Exit the inner loop
            break



# ---------------- Concept 11: Menu Exit Example ----------------

# Run the menu continuously
while True:
    # Display menu options
    print("1. Start")
    print("2. Settings")
    print("3. Exit")

    # Take menu choice from the user
    choice = input("Enter your choice: ")

    # Check whether user wants to exit
    if choice == "3":

        # Display exit message
        print("Exiting Program")

        # Stop the loop
        break

    # Display selected option
    print("Selected Option:", choice)



# ---------------- Concept 12: Searching for a Student ----------------

# Create a List of students
students = ["Aditya", "Rahul", "Aman", "Rohan"]

# Store the student to search
search_student = "Aman"

# Search through each student
for student in students:

    # Check whether the student matches
    if student == search_student:
        
        # Display the found message
        print("Student Found:", student)

        # Stop searching
        break