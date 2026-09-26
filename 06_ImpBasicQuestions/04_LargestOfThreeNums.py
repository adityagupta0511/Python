# ---------------- Python Largest of Three Numbers ----------------

"""
Definition:
-----------
This program is used to find the largest number among three numbers.

The program compares all three numbers using comparison operators.

The largest number must be greater than or equal to the other two numbers.

Syntax:
-------
if number1 >= number2 and number1 >= number3:
    print("Number 1 is Largest")
elif number2 >= number1 and number2 >= number3:
    print("Number 2 is Largest")
else:
    print("Number 3 is Largest")

Logic:
------
Step 1: Take three numbers.
Step 2: Compare the first number with the other two numbers.
Step 3: If number1 is greater than or equal to both, it is the largest.
Step 4: Otherwise, compare number2 with the other two numbers.
Step 5: If number2 is greater than or equal to both, it is the largest.
Step 6: Otherwise, number3 is the largest.

Important Points:
-----------------
1. Logical operator and is used to compare multiple conditions.
2. >= handles equal values correctly.
3. if-elif-else is commonly used for this problem.
4. max() can also be used to find the largest number.
"""

# ---------------- Concept 1: Basic Largest Number Check ----------------

# Store three numbers
number1 = 10
number2 = 25
number3 = 15

# Check whether number1 is the largest
if number1 >= number2 and number1 >= number3:

    # Display the largest number
    print(number1, "is the Largest Number")

# Check whether number2 is the largest
elif number2 >= number1 and number2 >= number3:

    # Display the largest number
    print(number2, "is the Largest Number")

# Otherwise, number3 is the largest
else:
    # Display the largest number
    print(number3, "is the Largest Number")



# ---------------- Concept 2: First Number is Largest ----------------

# Store three numbers
number1 = 50
number2 = 30
number3 = 40

# Find the largest number
if number1 >= number2 and number1 >= number3:

    # Display the first number
    print(number1, "is the Largest Number")

elif number2 >= number1 and number2 >= number3:

    # Display the second number
    print(number2, "is the Largest Number")

else:
    # Display the third number
    print(number3, "is the Largest Number")



# ---------------- Concept 3: Third Number is Largest ----------------

# Store three numbers
number1 = 20
number2 = 35
number3 = 60

# Find the largest number
if number1 >= number2 and number1 >= number3:

    # Display the first number
    print(number1, "is the Largest Number")

elif number2 >= number1 and number2 >= number3:

    # Display the second number
    print(number2, "is the Largest Number")

else:
    # Display the third number
    print(number3, "is the Largest Number")



# ---------------- Concept 4: Equal Numbers ----------------

# Store three numbers
number1 = 50
number2 = 50
number3 = 30

# Find the largest number
if number1 >= number2 and number1 >= number3:

    # Display the largest number
    print(number1, "is the Largest Number")

elif number2 >= number1 and number2 >= number3:

    # Display the largest number
    print(number2, "is the Largest Number")

else:
    # Display the largest number
    print(number3, "is the Largest Number")



# ---------------- Concept 5: Using User Input ----------------

# Take the first number from the user
number1 = float(input("Enter first number: "))

# Take the second number from the user
number2 = float(input("Enter second number: "))

# Take the third number from the user
number3 = float(input("Enter third number: "))

# Find the largest number
if number1 >= number2 and number1 >= number3:

    # Display the largest number
    print(number1, "is the Largest Number")

elif number2 >= number1 and number2 >= number3:

    # Display the largest number
    print(number2, "is the Largest Number")

else:
    # Display the largest number
    print(number3, "is the Largest Number")



# ---------------- Concept 6: Using max() Function ----------------

# Store three numbers
number1 = 75
number2 = 90
number3 = 85

# Find the largest number using max()
largest = max(number1, number2, number3)

# Display the largest number
print("Largest Number:", largest)



# ---------------- Concept 7: Using Nested if ----------------

# Store three numbers
number1 = 45
number2 = 80
number3 = 65

# Compare the first number with the second number
if number1 >= number2:

    # Compare number1 with number3
    if number1 >= number3:

        # Display number1 as largest
        print(number1, "is the Largest Number")

    else:
        # Display number3 as largest
        print(number3, "is the Largest Number")

else:

    # Compare number2 with number3
    if number2 >= number3:

        # Display number2 as largest
        print(number2, "is the Largest Number")

    else:
        # Display number3 as largest
        print(number3, "is the Largest Number")



# ---------------- Concept 8: Using List ----------------

# Create a List of three numbers
numbers = [45, 90, 70]

# Find the largest number from the List
largest = max(numbers)

# Display the largest number
print("Largest Number:", largest)



# ---------------- Concept 9: Function to Find Largest Number ----------------

# Define a function
def find_largest(number1, number2, number3):

    # Compare all three numbers
    if number1 >= number2 and number1 >= number3:
        return number1
    
    elif number2 >= number1 and number2 >= number3:
        return number2
    
    else:
        # Return number3
        return number3

# Call the function
result = find_largest(100, 250, 150)

# Display the result
print("Largest Number:", result)



# ---------------- Concept 10: Real-Life Example - Highest Marks ----------------

# Store marks of three students
student1_marks = 85
student2_marks = 92
student3_marks = 88

# Find the highest marks
highest_marks = max(student1_marks, student2_marks, student3_marks)

# Display the highest marks
print("Highest Marks:", highest_marks)