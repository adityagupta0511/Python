# ---------------- Python List Updating Elements ----------------

"""
Definition:
-----------
Updating Elements means changing existing elements in a List.

Since Lists are Mutable, their elements can be changed after
the List is created.

Common Ways to Update Elements:
-------------------------------
1. Update a single element using Index.
2. Update the last element using Negative Index.
3. Update multiple elements using Slice Assignment.
4. Update elements using a Loop.
5. Update elements based on a Condition.

Important Points:
-----------------
1. Lists are Mutable.
2. Index Assignment changes one element.
3. Slice Assignment can change multiple elements.
4. The original List is modified.
5. Invalid Indexes cause an IndexError.

"""


# ---------------- Concept 1: Update a Single Element ----------------

# Create a List
fruits = ["Apple", "Banana", "Mango"]

# Change the element at Index 1
fruits[1] = "Orange"

# Display the updated List
print(fruits)



# ---------------- Concept 2: Update First Element ----------------

# Create a List
numbers = [10, 20, 30]

# Change the first element
numbers[0] = 100

# Display the updated List
print(numbers)



# ---------------- Concept 3: Update Last Element ----------------

# Create a List
numbers = [10, 20, 30]

# Change the last element using Negative Index
numbers[-1] = 300

# Display the updated List
print(numbers)



# ---------------- Concept 4: Update Multiple Elements Using Slice ----------------

# Create a List
numbers = [10, 20, 30, 40, 50]

# Replace elements from Index 1 to 3
numbers[1:4] = [200, 300, 400]

# Display the updated List
print(numbers)



# ---------------- Concept 5: Replace Multiple Elements with Fewer Elements ----------------

# Create a List
numbers = [10, 20, 30, 40, 50]

# Replace three elements with two elements
numbers[1:4] = [200, 300]

# Display the updated List
print(numbers)



# ---------------- Concept 6: Replace Multiple Elements with More Elements ----------------

# Create a List
numbers = [10, 20, 30, 40]

# Replace two elements with three elements
numbers[1:3] = [200, 300, 350]

# Display the updated List
print(numbers)



# ---------------- Concept 7: Update Elements Using a Loop ----------------

# Create a List
numbers = [10, 20, 30, 40]

# Loop through List Indexes
for index in range(len(numbers)):

    # Multiply each element by 2
    numbers[index] = numbers[index] * 2

# Display the updated List
print(numbers)



# ---------------- Concept 8: Update Even Numbers ----------------

# Create a List
numbers = [1, 2, 3, 4, 5, 6]

# Loop through List Indexes
for index in range(len(numbers)):

    # Check whether the number is Even
    if numbers[index] % 2 == 0:

        # Multiply Even Number by 10
        numbers[index] = numbers[index] * 10

# Display the updated List
print(numbers)



# ---------------- Concept 9: Update Odd Numbers ----------------

# Create a List
numbers = [1, 2, 3, 4, 5, 6]

# Loop through List Indexes
for index in range(len(numbers)):

    # Check whether the number is Odd
    if numbers[index] % 2 != 0:

        # Multiply Odd Number by 10
        numbers[index] = numbers[index] * 10

# Display the updated List
print(numbers)



# ---------------- Concept 10: Update String Elements ----------------

# Create a List
names = ["aditya", "rahul", "aman"]

# Loop through each Index
for index in range(len(names)):

    # Convert each name to Title Case
    names[index] = names[index].title()

# Display the updated List
print(names)



# ---------------- Concept 11: Update Using List Comprehension ----------------

# Create a List
numbers = [10, 20, 30, 40]

# Create updated values
numbers = [number * 2 for number in numbers]

# Display the updated List
print(numbers)



# ---------------- Concept 12: Update Elements Based on Condition ----------------

# Create a List
numbers = [10, 25, 30, 15, 40]

# Loop through List Indexes
for index in range(len(numbers)):

    # Check whether value is less than 20
    if numbers[index] < 20:

        # Replace the value with 0
        numbers[index] = 0

# Display the updated List
print(numbers)



# ---------------- Concept 13: Update Nested List Element ----------------

# Create a Nested List
students = [
    ["Aditya", 90],
    ["Rahul", 85],
    ["Aman", 95]
]

# Update Rahul's marks
students[1][1] = 92

# Display the updated Nested List
print(students)



# ---------------- Concept 14: Update Multiple Nested List Elements ----------------

# Create a Nested List
matrix = [
    [1, 2],
    [3, 4]
]

# Update the first row
matrix[0] = [10, 20]

# Update one element in the second row
matrix[1][1] = 40

# Display the updated Matrix
print(matrix)



# ---------------- Concept 15: Update Element Using User Input ----------------

# Create a List
fruits = ["Apple", "Banana", "Mango"]

# Take Index from the user
index = int(input("Enter Index to update: "))

# Take new value from the user
new_fruit = input("Enter new fruit: ")

# Check whether Index is valid
if -len(fruits) <= index < len(fruits):

    # Update the element
    fruits[index] = new_fruit

    # Display success message
    print("Element Updated")
else:
    print("Invalid Index")

# Display the updated List
print(fruits)



# ---------------- Concept 16: Update All Elements Using User Value ----------------

# Create a List
numbers = [10, 20, 30, 40]

# Take multiplication value
value = int(input("Enter multiplication value: "))

# Loop through List Indexes
for index in range(len(numbers)):

    # Multiply each element
    numbers[index] *= value

# Display the updated List
print(numbers)



# ---------------- Concept 17: Swap Two Elements ----------------

# Create a List
numbers = [10, 20, 30, 40]

# Swap elements at Index 0 and Index 2
numbers[0], numbers[2] = numbers[2], numbers[0]

# Display the updated List
print(numbers)


# ---------------- Concept 18: Convert Negative Numbers to Positive ----------------

# Create a List
numbers = [-10, 20, -30, 40, -50]

# Loop through List Indexes
for index in range(len(numbers)):

    # Convert negative values to positive
    if numbers[index] < 0:
        numbers[index] = abs(numbers[index])

# Display the updated List
print(numbers)



# ---------------- Concept 19: Real-Life Example - Update Student Marks ----------------

# Create a List of student marks
marks = [75, 80, 65, 90]

# Add bonus marks to every student
for index in range(len(marks)):
    marks[index] += 5

# Display updated marks
print("Updated Marks:", marks)



# ---------------- Concept 20: Real-Life Example - Update Product Prices ----------------

# Create a List of product prices
prices = [100, 200, 300]

# Apply a 10 percent discount
for index in range(len(prices)):
    prices[index] = prices[index] * 0.90

# Display updated prices
print("Discounted Prices:", prices)