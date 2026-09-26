# ---------------- Python Nested Lists ----------------

"""
Definition:
-----------
A Nested List is a List that contains one or more Lists as its elements.

Example:
--------
matrix = [
    [1, 2, 3],
    [4, 5, 6]
]

Important Points:
-----------------
1. A Nested List contains Lists inside another List.
2. Use multiple Indexes to access Nested List elements.
3. outer_list[row][column] accesses a specific element.
4. Nested Lists are commonly used for Matrices and Tables.
5. Nested Loops are useful for iterating through Nested Lists.

"""


# ---------------- Concept 1: Basic Nested List ----------------

# Create a Nested List
numbers = [
    [1, 2, 3],
    [4, 5, 6]
]

# Display the complete Nested List
print(numbers)



# ---------------- Concept 2: Nested List with Different Data ----------------

# Create student information using Nested Lists
students = [
    ["Aditya", 90],
    ["Rahul", 85],
    ["Aman", 95]
]

# Display student data
print(students)



# ---------------- Concept 3: Access an Inner List ----------------

# Create a Nested List
numbers = [
    [10, 20, 30],
    [40, 50, 60]
]

# Access the first Inner List
print(numbers[0])

# Access the second Inner List
print(numbers[1])



# ---------------- Concept 4: Access Individual Elements ----------------

# Create a Nested List
numbers = [
    [10, 20, 30],
    [40, 50, 60]
]

# Access the first element of the first List
print(numbers[0][0])

# Access the third element of the first List
print(numbers[0][2])

# Access the second element of the second List
print(numbers[1][1])



# ---------------- Concept 5: Access Using Negative Index ----------------

# Create a Nested List
numbers = [
    [10, 20, 30],
    [40, 50, 60]
]

# Access the last element of the last List
print(numbers[-1][-1])

# Access the first element of the last List
print(numbers[-1][0])



# ---------------- Concept 6: Update an Element ----------------

# Create a Nested List
numbers = [
    [10, 20, 30],
    [40, 50, 60]
]

# Update the second element of the first List
numbers[0][1] = 200

# Display updated Nested List
print(numbers)



# ---------------- Concept 7: Update an Entire Inner List ----------------

# Create a Nested List
numbers = [
    [10, 20],
    [30, 40]
]

# Replace the first Inner List
numbers[0] = [100, 200]

# Display updated Nested List
print(numbers)



# ---------------- Concept 8: Add an Element to an Inner List ----------------

# Create a Nested List
numbers = [
    [1, 2],
    [3, 4]
]

# Add an element to the first Inner List
numbers[0].append(5)

# Display updated Nested List
print(numbers)



# ---------------- Concept 9: Add a New Inner List ----------------

# Create a Nested List
numbers = [
    [1, 2],
    [3, 4]
]

# Add a new Inner List
numbers.append([5, 6])

# Display updated Nested List
print(numbers)



# ---------------- Concept 10: Insert a New Inner List ----------------

# Create a Nested List
numbers = [
    [1, 2],
    [5, 6]
]

# Insert a new List at Index 1
numbers.insert(1, [3, 4])

# Display updated Nested List
print(numbers)



# ---------------- Concept 11: Remove Element from Inner List ----------------

# Create a Nested List
numbers = [
    [1, 2, 3],
    [4, 5, 6]
]

# Remove value 2 from the first Inner List
numbers[0].remove(2)

# Display updated Nested List
print(numbers)



# ---------------- Concept 12: Remove an Inner List ----------------

# Create a Nested List
numbers = [
    [1, 2],
    [3, 4],
    [5, 6]
]

# Remove the second Inner List
numbers.pop(1)

# Display updated Nested List
print(numbers)



# ---------------- Concept 13: Delete Nested List Element ----------------

# Create a Nested List
numbers = [
    [1, 2, 3],
    [4, 5, 6]
]

# Delete the third element from the first List
del numbers[0][2]

# Display updated Nested List
print(numbers)



# ---------------- Concept 14: Iterate Through Nested List ----------------

# Create a Nested List
numbers = [
    [1, 2, 3],
    [4, 5, 6]
]

# Loop through each Inner List
for row in numbers:

    # Loop through each element
    for value in row:

        # Display the current value
        print(value)



# ---------------- Concept 15: Print Rows ----------------

# Create a Nested List
matrix = [
    [1, 2, 3],
    [4, 5, 6]
]

# Loop through each row
for row in matrix:

    # Display the complete row
    print(row)



# ---------------- Concept 16: Print Matrix Format ----------------

# Create a Matrix
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Loop through each row
for row in matrix:

    # Loop through each value
    for value in row:

        # Print values on the same line
        print(value, end=" ")

    # Move to the next line
    print()



# ---------------- Concept 17: Iterate Using Indexes ----------------

# Create a Matrix
matrix = [
    [1, 2],
    [3, 4]
]

# Loop through row Indexes
for row in range(len(matrix)):

    # Loop through column Indexes
    for column in range(len(matrix[row])):

        # Display position and value
        print(
            "Row:", row,
            "Column:", column,
            "Value:", matrix[row][column]
        )



# ---------------- Concept 18: Slice Outer List ----------------

# Create a Nested List
students = [
    ["Aditya", 90],
    ["Rahul", 85],
    ["Aman", 95],
    ["Priya", 88]
]

# Get the first two student records
result = students[:2]

# Display result
print(result)



# ---------------- Concept 19: Slice an Inner List ----------------

# Create a Nested List
numbers = [
    [10, 20, 30],
    [40, 50, 60]
]

# Slice the first Inner List
result = numbers[0][1:]

# Display result
print(result)



# ---------------- Concept 20: Shallow Copy Problem ----------------

# Create a Nested List
list1 = [
    [1, 2],
    [3, 4]
]

# Create a shallow copy
list2 = list1.copy()

# Modify an Inner List
list2[0][0] = 100

# Both Lists are affected
print("List 1:", list1)
print("List 2:", list2)



# ---------------- Concept 21: Deep Copy for Nested Lists ----------------

# Import the copy module
import copy

# Create a Nested List
list1 = [
    [1, 2],
    [3, 4]
]

# Create a completely independent copy
list2 = copy.deepcopy(list1)

# Modify an Inner List
list2[0][0] = 100

# Original List remains unchanged
print("List 1:", list1)
print("List 2:", list2)



# ---------------- Concept 22: Flatten a Nested List ----------------

# Create a Nested List
numbers = [
    [1, 2, 3],
    [4, 5, 6]
]

# Convert Nested List into a single List
flat_list = [value for row in numbers for value in row]

# Display flattened List
print(flat_list)



# ---------------- Concept 23: Create a Matrix Using List Comprehension ----------------

# Create a 3 x 3 Matrix containing zeros
matrix = [[0 for column in range(3)] for row in range(3)]

# Display Matrix
print(matrix)



# ---------------- Concept 24: Sum of All Matrix Elements ----------------

# Create a Matrix
matrix = [
    [1, 2, 3],
    [4, 5, 6]
]

# Initialize total
total = 0

# Loop through each row
for row in matrix:

    # Loop through each value
    for value in row:

        # Add current value
        total += value

# Display total
print("Sum:", total)



# ---------------- Concept 25: Find Maximum Value ----------------

# Create a Matrix
matrix = [
    [10, 20, 30],
    [40, 50, 60]
]

# Initialize maximum value
maximum = matrix[0][0]

# Loop through each row
for row in matrix:

    # Loop through each value
    for value in row:

        # Update maximum value
        if value > maximum:
            maximum = value

# Display maximum value
print("Maximum:", maximum)



# ---------------- Concept 26: Student Marks ----------------

# Create student records
students = [
    ["Aditya", 90],
    ["Rahul", 85],
    ["Aman", 95]
]

# Loop through each student
for student in students:

    # Display student name and marks
    print("Name:", student[0], "Marks:", student[1])



# ---------------- Concept 27: Employee Information ----------------

# Create employee records
employees = [
    ["Aditya", "Developer", 50000],
    ["Rahul", "Designer", 45000],
    ["Aman", "Manager", 70000]
]

# Display employee information
for employee in employees:

    # Access each value using Indexes
    print(
        "Name:", employee[0],
        "| Role:", employee[1],
        "| Salary:", employee[2]
    )



# ---------------- Concept 28: Shopping Orders ----------------

# Create customer orders
orders = [
    ["Laptop", 50000],
    ["Mouse", 500],
    ["Keyboard", 1500]
]

# Calculate total price
total_price = 0

# Loop through each order
for order in orders:

    # Add product price
    total_price += order[1]

# Display total price
print("Total Price:", total_price)