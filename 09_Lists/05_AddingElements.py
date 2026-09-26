# ---------------- Python List Adding Elements ----------------

"""
Definition:
-----------
Adding Elements means inserting new values into a List.

Common Methods:
---------------
1. append()  -> Adds one element at the end.
2. insert()  -> Adds one element at a specific Index.
3. extend()  -> Adds multiple elements from another iterable.
4. +         -> Creates a new List by combining Lists.

Important Points:
-----------------
1. append() adds one element at the end.
2. insert() adds an element at a specific position.
3. extend() adds multiple elements individually.
4. Lists are mutable, so these methods modify the original List.

"""


# ---------------- Concept 1: Adding Element Using append() ----------------

# Create a List
fruits = ["Apple", "Banana"]

# Add one element at the end
fruits.append("Mango")

# Display the updated List
print(fruits)



# ---------------- Concept 2: append() Adds Only One Element ----------------

# Create a List
numbers = [10, 20, 30]

# Add one number at the end
numbers.append(40)

# Display the updated List
print(numbers)



# ---------------- Concept 3: Adding Different Data Types ----------------

# Create a List
data = ["Python", 10]

# Add a Float value
data.append(99.5)

# Add a Boolean value
data.append(True)

# Display the updated List
print(data)



# ---------------- Concept 4: append() with Another List ----------------

# Create a List
numbers = [1, 2, 3]

# Add another List as a single element
numbers.append([4, 5])

# Display the updated List
print(numbers)



# ---------------- Concept 5: Difference Between append() and extend() ----------------

# Create a List
numbers = [1, 2, 3]

# append() adds the entire List as one element
numbers.append([4, 5])

# Display the result
print("Using append():", numbers)



# ---------------- Concept 6: Adding Element Using insert() ----------------

# Create a List
fruits = ["Apple", "Mango"]

# Insert Banana at Index 1
fruits.insert(1, "Banana")

# Display the updated List
print(fruits)



# ---------------- Concept 7: Insert Element at the Beginning ----------------

# Create a List
numbers = [20, 30, 40]

# Insert value at Index 0
numbers.insert(0, 10)

# Display the updated List
print(numbers)



# ---------------- Concept 8: Insert Element at the End ----------------

# Create a List
numbers = [10, 20, 30]

# Insert value at a large Index
numbers.insert(100, 40)

# Display the updated List
print(numbers)



# ---------------- Concept 9: Insert Element Using Negative Index ----------------

# Create a List
numbers = [10, 20, 40]

# Insert 30 before the last element
numbers.insert(-1, 30)

# Display the updated List
print(numbers)



# ---------------- Concept 10: Adding Multiple Elements Using extend() ----------------

# Create a List
numbers = [1, 2, 3]

# Add multiple elements individually
numbers.extend([4, 5, 6])

# Display the updated List
print(numbers)



# ---------------- Concept 11: extend() with Tuple ----------------

# Create a List
numbers = [1, 2, 3]

# Add elements from a Tuple
numbers.extend((4, 5, 6))

# Display the updated List
print(numbers)



# ---------------- Concept 12: extend() with String ----------------

# Create a List
characters = ["A", "B"]

# Add each character from the String
characters.extend("CD")

# Display the updated List
print(characters)



# ---------------- Concept 13: Difference Between append() and extend() ----------------

# Create first List
list1 = [1, 2, 3]

# Add another List as one element
list1.append([4, 5])

# Display append result
print("append():", list1)


# Create second List
list2 = [1, 2, 3]

# Add elements individually
list2.extend([4, 5])

# Display extend result
print("extend():", list2)



# ---------------- Concept 14: Adding Lists Using + Operator ----------------

# Create two Lists
list1 = [1, 2, 3]
list2 = [4, 5, 6]

# Create a new combined List
result = list1 + list2

# Display the result
print(result)



# ---------------- Concept 15: + Operator Does Not Modify Original Lists ----------------

# Create two Lists
list1 = [10, 20]
list2 = [30, 40]

# Combine Lists into a new List
result = list1 + list2

# Display original Lists
print("List 1:", list1)
print("List 2:", list2)

# Display new List
print("Result:", result)



# ---------------- Concept 16: Adding Element Using += ----------------

# Create a List
numbers = [10, 20, 30]

# Add multiple elements using +=
numbers += [40, 50]

# Display the updated List
print(numbers)



# ---------------- Concept 17: Add Multiple Elements Using a Loop ----------------

# Create an Empty List
numbers = []

# Add numbers from 1 to 5
for number in range(1, 6):
    # Add current number
    numbers.append(number)

# Display the List
print(numbers)



# ---------------- Concept 18: Add User Input to List ----------------

# Create an Empty List
names = []

# Take name from the user
name = input("Enter a name: ")

# Add the name to the List
names.append(name)

# Display the List
print(names)



# ---------------- Concept 19: Add Multiple User Inputs ----------------

# Create an Empty List
names = []

# Take the number of names
count = int(input("How many names do you want to add? "))

# Repeat based on user input
for index in range(count):

    # Take a name from the user
    name = input("Enter name: ")

    # Add the name to the List
    names.append(name)

# Display all names
print("Names:", names)



# ---------------- Concept 20: Insert User Input at Specific Position ----------------

# Create a List
fruits = ["Apple", "Banana", "Mango"]

# Take Index from the user
index = int(input("Enter Index: "))

# Take new fruit from the user
fruit = input("Enter fruit: ")

# Insert fruit at the given Index
fruits.insert(index, fruit)

# Display the updated List
print(fruits)



# ---------------- Concept 21: Real-Life Example - Shopping Cart ----------------

# Create a Shopping Cart
cart = ["Laptop", "Mouse"]

# Add a Keyboard to the cart
cart.append("Keyboard")

# Add multiple accessories
cart.extend(["Headphones", "USB Cable"])

# Display the Shopping Cart
print("Shopping Cart:", cart)



# ---------------- Concept 22: Real-Life Example - Student Names ----------------

# Create a List of students
students = ["Rahul", "Aman"]

# Add a student at the end
students.append("Aditya")

# Insert a student at the beginning
students.insert(0, "Priya")

# Display the updated List
print("Students:", students)