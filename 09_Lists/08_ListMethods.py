# ---------------- Python List Methods ----------------

"""
Definition:
-----------
List Methods are built-in functions that are used to add, remove,
search, sort, copy, and modify elements in a List.

Important List Methods:
-----------------------
1. append()
2. extend()
3. insert()
4. remove()
5. pop()
6. clear()
7. index()
8. count()
9. sort()
10. reverse()
11. copy()

Important Points:
-----------------
1. Most List Methods modify the original List.
2. append(), extend(), insert(), remove(), and clear() return None.
3. pop() returns the removed element.
4. index() returns the position of an element.
5. count() returns the number of occurrences.
6. sort() modifies the original List.
7. copy() creates a shallow copy of the List.

"""


# ---------------- Concept 1: append() ----------------

# Create a List
fruits = ["Apple", "Banana"]

# Add one element at the end
fruits.append("Mango")

# Display the updated List
print(fruits)



# ---------------- Concept 2: append() with Different Data Type ----------------

# Create a List
data = ["Python", 10]

# Add a Boolean value
data.append(True)

# Display the updated List
print(data)



# ---------------- Concept 3: extend() ----------------

# Create a List
numbers = [1, 2, 3]

# Add multiple elements
numbers.extend([4, 5, 6])

# Display the updated List
print(numbers)



# ---------------- Concept 4: extend() with Tuple ----------------

# Create a List
numbers = [1, 2, 3]

# Add elements from a Tuple
numbers.extend((4, 5))

# Display the updated List
print(numbers)



# ---------------- Concept 5: insert() ----------------

# Create a List
fruits = ["Apple", "Mango"]

# Insert Banana at Index 1
fruits.insert(1, "Banana")

# Display the updated List
print(fruits)



# ---------------- Concept 6: Insert at Beginning ----------------

# Create a List
numbers = [20, 30, 40]

# Insert value at Index 0
numbers.insert(0, 10)

# Display the updated List
print(numbers)



# ---------------- Concept 7: remove() ----------------

# Create a List
fruits = ["Apple", "Banana", "Mango"]

# Remove Banana by value
fruits.remove("Banana")

# Display the updated List
print(fruits)



# ---------------- Concept 8: remove() Removes First Occurrence ----------------

# Create a List with duplicates
numbers = [10, 20, 10, 30]

# Remove the first occurrence of 10
numbers.remove(10)

# Display the updated List
print(numbers)



# ---------------- Concept 9: pop() ----------------

# Create a List
fruits = ["Apple", "Banana", "Mango"]

# Remove and return the last element
removed_item = fruits.pop()

# Display removed element
print("Removed:", removed_item)

# Display updated List
print(fruits)



# ---------------- Concept 10: pop() with Index ----------------

# Create a List
numbers = [10, 20, 30, 40]

# Remove element at Index 1
removed_item = numbers.pop(1)

# Display removed element
print("Removed:", removed_item)

# Display updated List
print(numbers)



# ---------------- Concept 11: clear() ----------------

# Create a List
fruits = ["Apple", "Banana", "Mango"]

# Remove all elements
fruits.clear()

# Display the Empty List
print(fruits)



# ---------------- Concept 12: index() ----------------

# Create a List
fruits = ["Apple", "Banana", "Mango"]

# Find the Index of Banana
position = fruits.index("Banana")

# Display the Index
print("Index:", position)



# ---------------- Concept 13: index() with Duplicate Values ----------------

# Create a List with duplicates
numbers = [10, 20, 10, 30]

# Returns the first occurrence
position = numbers.index(10)

# Display the Index
print("Index:", position)



# ---------------- Concept 14: index() with Start Position ----------------

# Create a List
numbers = [10, 20, 10, 30]

# Search for 10 starting from Index 1
position = numbers.index(10, 1)

# Display the Index
print("Index:", position)



# ---------------- Concept 15: count() ----------------

# Create a List
numbers = [10, 20, 10, 30, 10]

# Count occurrences of 10
total = numbers.count(10)

# Display the count
print("Count:", total)



# ---------------- Concept 16: count() for String Elements ----------------

# Create a List
fruits = ["Apple", "Banana", "Apple", "Mango"]

# Count Apple occurrences
total = fruits.count("Apple")

# Display the count
print("Apple Count:", total)



# ---------------- Concept 17: sort() in Ascending Order ----------------

# Create a List
numbers = [50, 20, 40, 10, 30]

# Sort the List in ascending order
numbers.sort()

# Display the sorted List
print(numbers)



# ---------------- Concept 18: sort() in Descending Order ----------------

# Create a List
numbers = [50, 20, 40, 10, 30]

# Sort the List in descending order
numbers.sort(reverse=True)

# Display the sorted List
print(numbers)



# ---------------- Concept 19: Sort String List Alphabetically ----------------

# Create a List
fruits = ["Mango", "Apple", "Banana"]

# Sort alphabetically
fruits.sort()

# Display the sorted List
print(fruits)



# ---------------- Concept 20: Sort Using key=len ----------------

# Create a List of words
words = ["Python", "C", "JavaScript", "Java"]

# Sort words based on their length
words.sort(key=len)

# Display the sorted List
print(words)



# ---------------- Concept 21: reverse() ----------------

# Create a List
numbers = [10, 20, 30, 40]

# Reverse the original List
numbers.reverse()

# Display the reversed List
print(numbers)



# ---------------- Concept 22: Difference Between reverse() and sort() ----------------

# Create a List
numbers = [30, 10, 40, 20]

# Reverse the current order
numbers.reverse()

# Display the reversed List
print("Reverse:", numbers)


# Create another List
numbers = [30, 10, 40, 20]

# Sort the List in descending order
numbers.sort(reverse=True)

# Display the sorted List
print("Sorted Descending:", numbers)



# ---------------- Concept 23: copy() ----------------

# Create the original List
numbers = [10, 20, 30]

# Create a shallow copy
new_numbers = numbers.copy()

# Display the copied List
print(new_numbers)



# ---------------- Concept 24: Why copy() Is Important ----------------

# Create the original List
list1 = [10, 20, 30]

# Create a reference (not a copy)
list2 = list1

# Modify list2
list2.append(40)

# Both variables refer to the same List
print("List 1:", list1)
print("List 2:", list2)



# ---------------- Concept 25: Using copy() to Create Independent List ----------------

# Create the original List
list1 = [10, 20, 30]

# Create an independent copy
list2 = list1.copy()

# Modify the copied List
list2.append(40)

# Original List remains unchanged
print("List 1:", list1)
print("List 2:", list2)



# ---------------- Concept 26: Add, Remove, and Sort ----------------

# Create a List
numbers = [30, 10, 20]

# Add a new element
numbers.append(40)

# Remove an element
numbers.remove(10)

# Sort the List
numbers.sort()

# Display the final List
print(numbers)



# ---------------- Concept 27: Shopping Cart Example ----------------

# Create a Shopping Cart
cart = ["Laptop", "Mouse"]

# Add Keyboard
cart.append("Keyboard")

# Add multiple items
cart.extend(["Headphones", "USB Cable"])

# Remove Mouse
cart.remove("Mouse")

# Display the cart
print("Cart:", cart)



# ---------------- Concept 28: Student Marks Example ----------------

# Create a List of marks
marks = [85, 90, 75, 90, 60]

# Count how many students scored 90
count_90 = marks.count(90)

# Find the position of 75
position_75 = marks.index(75)

# Sort marks
marks.sort()

# Display results
print("Sorted Marks:", marks)
print("Count of 90:", count_90)
print("Index of 75:", position_75)



# ---------------- Concept 29: Remove All Elements ----------------

# Create a List
items = ["Book", "Pen", "Laptop"]

# Remove all items
items.clear()

# Check the Empty List
print("Items:", items)



# ---------------- Concept 30: Real-Life Example - To-Do List ----------------

# Create a To-Do List
tasks = ["Study Python", "Exercise", "Read Book"]

# Add a new task
tasks.append("Practice Coding")

# Insert an urgent task
tasks.insert(0, "Complete Assignment")

# Remove completed task
tasks.remove("Exercise")

# Display all tasks
print("To-Do List:", tasks)