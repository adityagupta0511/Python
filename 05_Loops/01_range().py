# ---------------- Python range() Function ----------------

"""
Definition:
-----------
The range() function is used to generate a sequence of numbers.

It is commonly used with for loops.

The range() function does not include the stop value.

Syntax:
-------
range(stop)
range(start, stop)
range(start, stop, step)

Examples:
range(5)
range(1, 6)
range(1, 11, 2)

Logic:
------
Step 1: Provide the start value if required.
Step 2: Provide the stop value.
Step 3: Optionally provide the step value.
Step 4: range() generates numbers in the specified sequence.
Step 5: The stop value is not included.

Important Points:
-----------------
1. range() generates a sequence of numbers.
2. The stop value is always excluded.
3. The default start value is 0.
4. The default step value is 1.
5. A negative step can be used for reverse counting.
6. range() is commonly used with for loops.

"""

# ---------------- Concept 1: range(stop) ----------------

# Generate numbers from 0 to 4
for number in range(5):

    # Print the current number
    print(number)



# ---------------- Concept 2: range(start, stop) ----------------

# Generate numbers from 1 to 5
for number in range(1, 6):

    # Print the current number
    print(number)



# ---------------- Concept 3: range(start, stop, step) ----------------

# Generate numbers with a step of 2
for number in range(1, 11, 2):

    # Print the current number
    print(number)



# ---------------- Concept 4: Understanding Stop Value ----------------

# Stop value 5 is not included
for number in range(1, 5):

    # Print numbers from 1 to 4
    print(number)



# ---------------- Concept 5: Default Start Value ----------------

# Start automatically begins from 0
for number in range(5):

    # Print numbers from 0 to 4
    print(number)



# ---------------- Concept 6: Default Step Value ----------------

# Step automatically increases by 1
for number in range(1, 6):

    # Print numbers from 1 to 5
    print(number)



# ---------------- Concept 7: Printing Even Numbers ----------------

# Generate even numbers from 2 to 10
for number in range(2, 11, 2):

    # Print the current even number
    print(number)



# ---------------- Concept 8: Printing Odd Numbers ----------------

# Generate odd numbers from 1 to 9
for number in range(1, 10, 2):

    # Print the current odd number
    print(number)



# ---------------- Concept 9: Reverse Counting ----------------

# Generate numbers from 10 to 1
for number in range(10, 0, -1):

    # Print the current number
    print(number)



# ---------------- Concept 10: Reverse Counting with Step ----------------

# Generate numbers from 20 to 0 with a step of -5
for number in range(20, -1, -5):

    # Print the current number
    print(number)



# ---------------- Concept 11: Using range() with List ----------------

# Convert range into a List
numbers = list(range(1, 6))

# Display the List
print(numbers)



# ---------------- Concept 12: Finding Sum of Numbers ----------------

# Initialize total with zero
total = 0

# Generate numbers from 1 to 5
for number in range(1, 6):

    # Add the current number to total
    total += number

# Display the final sum
print("Sum:", total)



# ---------------- Concept 13: Multiplication Table ----------------

# Store the number
number = 5

# Generate multipliers from 1 to 10
for count in range(1, 11):

    # Calculate and print the result
    print(number, "x", count, "=", number * count)



# ---------------- Concept 14: Using range() with Index ----------------

# Create a List
languages = ["Python", "Java", "C++"]

# Generate indexes of the List
for index in range(len(languages)):

    # Print index and List value
    print(index, languages[index])



# ---------------- Concept 15: User Input Example ----------------

# Take the starting number
start = int(input("Enter start number: "))

# Take the ending number
stop = int(input("Enter stop number: "))

# Generate numbers from start to stop
for number in range(start, stop + 1):

    # Print the current number
    print(number)



# ---------------- Concept 16: Step Value Example ----------------

# Generate numbers with a custom step
for number in range(0, 21, 5):

    # Print the current number
    print(number)



# ---------------- Concept 17: Real-Life Example ----------------

# Store the total number of students
total_students = 5

# Generate student numbers
for student_number in range(1, total_students + 1):
    
    # Display the student number
    print("Student Number:", student_number)