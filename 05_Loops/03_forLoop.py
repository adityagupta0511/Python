# ---------------- Python for Loop ----------------

"""
Definition:
-----------
The for loop is used to iterate over a sequence or collection.

A for loop can be used with:
- Strings
- Lists
- Tuples
- Sets
- Dictionaries
- range()

Syntax:
-------
for variable in sequence:
    statement

Example:
for number in range(1, 6):
    print(number)

Logic:
------
Step 1: Select a sequence or collection.
Step 2: The for loop takes one value at a time.
Step 3: Execute the loop body for that value.
Step 4: Move to the next value.
Step 5: Stop when all values are processed.

Important Points:
-----------------
1. for loop is used to iterate over a sequence.
2. It automatically moves to the next item.
3. range() is commonly used with for loops.
4. for loop can iterate over Strings, Lists, Tuples, Sets, and Dictionaries.
5. break can stop the loop immediately.
6. continue can skip the current iteration.

"""


# ---------------- Concept 1: Basic for Loop ----------------

# Iterate from 1 to 5
for number in range(1, 6):

    # Print the current number
    print(number)



# ---------------- Concept 2: Printing Numbers from 1 to 10 ----------------

# Generate numbers from 1 to 10
for number in range(1, 11):

    # Print the current number
    print(number)



# ---------------- Concept 3: Printing Numbers in Reverse ----------------

# Generate numbers from 5 to 1
for number in range(5, 0, -1):

    # Print the current number
    print(number)



# ---------------- Concept 4: Printing Even Numbers ----------------

# Generate even numbers from 2 to 10
for number in range(2, 11, 2):

    # Print the current even number
    print(number)



# ---------------- Concept 5: Printing Odd Numbers ----------------

# Generate odd numbers from 1 to 10
for number in range(1, 11, 2):

    # Print the current odd number
    print(number)



# ---------------- Concept 6: Iterating Through a String ----------------

# Store a String
name = "Aditya"

# Iterate through each character
for character in name:

    # Print the current character
    print(character)



# ---------------- Concept 7: Iterating Through a List ----------------

# Create a List
languages = ["Python", "Java", "C++"]

# Iterate through each List item
for language in languages:

    # Print the current language
    print(language)



# ---------------- Concept 8: Iterating Through a Tuple ----------------

# Create a Tuple
colors = ("Red", "Green", "Blue")

# Iterate through each Tuple item
for color in colors:

    # Print the current color
    print(color)



# ---------------- Concept 9: Iterating Through a Set ----------------

# Create a Set
numbers = {10, 20, 30, 40}

# Iterate through each Set item
for number in numbers:

    # Print the current number
    print(number)



# ---------------- Concept 10: Iterating Through Dictionary Keys ----------------

# Create a Dictionary
student = {
    "name": "Aditya",
    "age": 20,
    "city": "Lucknow"
}

# Iterate through Dictionary keys
for key in student:

    # Print the current key
    print(key)



# ---------------- Concept 11: Iterating Through Dictionary Values ----------------

# Create a Dictionary
student = {
    "name": "Aditya",
    "age": 20,
    "city": "Lucknow"
}

# Iterate through Dictionary values
for value in student.values():

    # Print the current value
    print(value)



# ---------------- Concept 12: Iterating Through Dictionary Items ----------------

# Create a Dictionary
student = {
    "name": "Aditya",
    "age": 20,
    "city": "Lucknow"
}

# Iterate through keys and values
for key, value in student.items():

    # Print the key and its value
    print(key, ":", value)



# ---------------- Concept 13: Sum of Numbers ----------------

# Initialize the total
total = 0

# Iterate from 1 to 5
for number in range(1, 6):

    # Add the current number to total
    total += number

# Display the final sum
print("Sum:", total)



# ---------------- Concept 14: Multiplication Table ----------------

# Store the number for the table
number = 5

# Iterate from 1 to 10
for count in range(1, 11):

    # Calculate and display the multiplication result
    print(number, "x", count, "=", number * count)



# ---------------- Concept 15: Counting Characters ----------------

# Store a String
name = "Aditya"

# Initialize the counter
count = 0

# Iterate through each character
for character in name:

    # Increase the character count
    count += 1

# Display the total characters
print("Total Characters:", count)



# ---------------- Concept 16: Finding Even Numbers ----------------

# Create a List
numbers = [10, 15, 20, 25, 30]

# Iterate through each number
for number in numbers:

    # Check whether the number is even
    if number % 2 == 0:

        # Print the even number
        print(number)



# ---------------- Concept 17: User Input with for Loop ----------------

# Take the number from the user
number = int(input("Enter a number: "))

# Generate the multiplication table
for count in range(1, 11):

    # Print the multiplication result
    print(number, "x", count, "=", number * count)



# ---------------- Concept 18: Real-Life Example ----------------

# Create a List of students
students = ["Aditya", "Rahul", "Aman", "Rohan"]

# Iterate through each student
for student in students:
    # Display the student name
    print("Student:", student)