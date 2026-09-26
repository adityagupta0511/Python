# ---------------- Python List Slicing ----------------

"""
Definition:
-----------
List Slicing is used to extract a portion (multiple elements) of a List.

Syntax:
-------
list_name[start : stop : step]

Where:
------
start -> Starting Index (included)
stop  -> Ending Index (excluded)
step  -> Number of positions to move

Example:
--------
numbers = [10, 20, 30, 40, 50]

numbers[1:4]
Output: [20, 30, 40]

Important Points:
-----------------
1. The start Index is included.
2. The stop Index is excluded.
3. Slicing returns a new List.
4. Positive and Negative Indexes can be used.
5. Step can be used to skip elements.
6. Invalid slicing Indexes usually do not cause an IndexError.

"""


# ---------------- Concept 1: Basic List Slicing ----------------

# Create a List
numbers = [10, 20, 30, 40, 50]

# Extract elements from Index 1 to 3
result = numbers[1:4]

# Display the result
print(result)



# ---------------- Concept 2: Slicing from Beginning ----------------

# Create a List
numbers = [10, 20, 30, 40, 50]

# Extract elements from beginning to Index 2
result = numbers[:3]

# Display the result
print(result)



# ---------------- Concept 3: Slicing Until the End ----------------

# Create a List
numbers = [10, 20, 30, 40, 50]

# Extract elements from Index 2 until the end
result = numbers[2:]

# Display the result
print(result)



# ---------------- Concept 4: Copy Entire List Using Slicing ----------------

# Create a List
numbers = [10, 20, 30, 40, 50]

# Create a shallow copy of the List
copied_numbers = numbers[:]

# Display the copied List
print(copied_numbers)



# ---------------- Concept 5: Slicing with Step ----------------

# Create a List
numbers = [10, 20, 30, 40, 50, 60]

# Extract every second element
result = numbers[::2]

# Display the result
print(result)



# ---------------- Concept 6: Slicing with Different Step ----------------

# Create a List
numbers = [10, 20, 30, 40, 50, 60, 70]

# Extract every third element
result = numbers[::3]

# Display the result
print(result)



# ---------------- Concept 7: Negative Index Slicing ----------------

# Create a List
numbers = [10, 20, 30, 40, 50]

# Extract elements using Negative Indexes
result = numbers[-4:-1]

# Display the result
print(result)



# ---------------- Concept 8: Get Last Three Elements ----------------

# Create a List
numbers = [10, 20, 30, 40, 50]

# Extract the last three elements
result = numbers[-3:]

# Display the result
print(result)



# ---------------- Concept 9: Get All Elements Except Last Two ----------------

# Create a List
numbers = [10, 20, 30, 40, 50]

# Extract all elements except the last two
result = numbers[:-2]

# Display the result
print(result)



# ---------------- Concept 10: Reverse a List Using Slicing ----------------

# Create a List
numbers = [10, 20, 30, 40, 50]

# Reverse the List using a negative step
result = numbers[::-1]

# Display the reversed List
print(result)



# ---------------- Concept 11: Reverse Part of a List ----------------

# Create a List
numbers = [10, 20, 30, 40, 50]

# Extract and reverse elements from Index 3 to Index 1
result = numbers[3:0:-1]

# Display the result
print(result)



# ---------------- Concept 12: Negative Step ----------------

# Create a List
numbers = [10, 20, 30, 40, 50]

# Move backward through the List
result = numbers[4:1:-1]

# Display the result
print(result)



# ---------------- Concept 13: Slice a List of Strings ----------------

# Create a List
fruits = ["Apple", "Banana", "Mango", "Orange", "Grapes"]

# Extract selected fruits
result = fruits[1:4]

# Display the result
print(result)



# ---------------- Concept 14: Slice with Negative Indexes ----------------

# Create a List
fruits = ["Apple", "Banana", "Mango", "Orange", "Grapes"]

# Extract elements using Negative Indexes
result = fruits[-4:-1]

# Display the result
print(result)



# ---------------- Concept 15: Modify Elements Using Slice Assignment ----------------

# Create a List
numbers = [10, 20, 30, 40, 50]

# Replace elements from Index 1 to 3
numbers[1:4] = [200, 300, 400]

# Display the updated List
print(numbers)



# ---------------- Concept 16: Insert Elements Using Slice Assignment ----------------

# Create a List
numbers = [10, 20, 30]

# Insert values at Index 1
numbers[1:1] = [15, 18]

# Display the updated List
print(numbers)



# ---------------- Concept 17: Delete Elements Using Slice Assignment ----------------

# Create a List
numbers = [10, 20, 30, 40, 50]

# Delete elements from Index 1 to 3
numbers[1:4] = []

# Display the updated List
print(numbers)



# ---------------- Concept 18: Slice a Nested List ----------------

# Create a Nested List
students = [
    ["Aditya", 90],
    ["Rahul", 85],
    ["Aman", 95],
    ["Rohan", 88]
]

# Extract selected student records
result = students[1:3]

# Display the result
print(result)



# ---------------- Concept 19: Slicing Does Not Modify Original List ----------------

# Create the original List
numbers = [10, 20, 30, 40, 50]

# Create a sliced List
result = numbers[1:4]

# Display the original List
print("Original:", numbers)

# Display the new sliced List
print("Sliced:", result)



# ---------------- Concept 20: Slicing User Input ----------------

# Take items from the user
items = input("Enter items separated by spaces: ").split()

# Extract the first three items
first_three = items[:3]

# Display the result
print("First Three Items:", first_three)



# ---------------- Concept 21: Real-Life Example - Recent Transactions ----------------

# Create a List of transactions
transactions = [500, 1200, 750, 3000, 900, 1500]

# Get the last three transactions
recent_transactions = transactions[-3:]

# Display recent transactions
print("Recent Transactions:", recent_transactions)



# ---------------- Concept 22: Real-Life Example - Top Students ----------------

# Create a List of students
students = ["Aditya", "Rahul", "Aman", "Rohan", "Priya"]

# Select the first three students
top_students = students[:3]

# Display selected students
print("Top Students:", top_students)