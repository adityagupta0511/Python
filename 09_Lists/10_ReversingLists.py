# ---------------- Python List Reversing ----------------

"""
Definition:
-----------
Reversing a List means changing the order of its elements
from last to first.

Example:
--------
Original List:
[10, 20, 30, 40]

Reversed List:
[40, 30, 20, 10]

Common Ways to Reverse a List:
------------------------------
1. reverse()      -> Reverses the original List.
2. Slicing [::-1] -> Creates a new reversed List.
3. reversed()     -> Returns a reverse iterator.
4. Loop           -> Manually reverse a List.

Important Points:
-----------------
1. reverse() modifies the original List.
2. reverse() returns None.
3. [::-1] creates a new reversed List.
4. reversed() does not directly return a List.
5. list(reversed(list_name)) converts the result into a List.

"""


# ---------------- Concept 1: Basic reverse() ----------------

# Create a List
numbers = [10, 20, 30, 40, 50]

# Reverse the original List
numbers.reverse()

# Display the reversed List
print(numbers)



# ---------------- Concept 2: reverse() Modifies Original List ----------------

# Create a List
fruits = ["Apple", "Banana", "Mango"]

# Display original List
print("Original:", fruits)

# Reverse the List
fruits.reverse()

# Display updated List
print("Reversed:", fruits)



# ---------------- Concept 3: reverse() Returns None ----------------

# Create a List
numbers = [10, 20, 30]

# Store the return value of reverse()
result = numbers.reverse()

# reverse() returns None
print("Return Value:", result)

# The original List is reversed
print("List:", numbers)



# ---------------- Concept 4: Basic Slicing Reverse ----------------

# Create a List
numbers = [10, 20, 30, 40, 50]

# Create a new reversed List
reversed_numbers = numbers[::-1]

# Display the reversed List
print(reversed_numbers)



# ---------------- Concept 5: Original List Remains Unchanged ----------------

# Create a List
numbers = [10, 20, 30, 40]

# Create a reversed copy
reversed_numbers = numbers[::-1]

# Display original List
print("Original:", numbers)

# Display reversed List
print("Reversed:", reversed_numbers)



# ---------------- Concept 6: Reverse a List of Strings ----------------

# Create a List
fruits = ["Apple", "Banana", "Mango", "Orange"]

# Reverse using slicing
reversed_fruits = fruits[::-1]

# Display reversed List
print(reversed_fruits)



# ---------------- Concept 7: Basic reversed() ----------------

# Create a List
numbers = [10, 20, 30, 40]

# Create a reverse iterator
result = reversed(numbers)

# Convert iterator into a List
reversed_numbers = list(result)

# Display the reversed List
print(reversed_numbers)



# ---------------- Concept 8: reversed() Without Modifying Original List ----------------

# Create a List
numbers = [10, 20, 30, 40]

# Create a new reversed List
reversed_numbers = list(reversed(numbers))

# Display original List
print("Original:", numbers)

# Display reversed List
print("Reversed:", reversed_numbers)



# ---------------- Concept 9: Reverse Using for Loop ----------------

# Create a List
numbers = [10, 20, 30, 40]

# Create an Empty List
reversed_numbers = []

# Loop from last Index to first Index
for index in range(len(numbers) - 1, -1, -1):

    # Add element to the new List
    reversed_numbers.append(numbers[index])

# Display the reversed List
print(reversed_numbers)



# ---------------- Concept 10: Reverse Using insert() ----------------

# Create a List
numbers = [10, 20, 30, 40]

# Create an Empty List
reversed_numbers = []

# Loop through every element
for number in numbers:

    # Insert element at the beginning
    reversed_numbers.insert(0, number)

# Display the reversed List
print(reversed_numbers)



# ---------------- Concept 11: Reverse Integer List ----------------

# Create a List
numbers = [1, 2, 3, 4, 5]

# Reverse the List
numbers.reverse()

# Display result
print(numbers)



# ---------------- Concept 12: Reverse String List ----------------

# Create a List
names = ["Aditya", "Rahul", "Aman", "Priya"]

# Reverse the List
names.reverse()

# Display result
print(names)



# ---------------- Concept 13: Reverse Mixed Data Type List ----------------

# Create a List
data = ["Python", 10, True, 99.5]

# Reverse the List
data.reverse()

# Display result
print(data)



# ---------------- Concept 14: Reverse Part of a List ----------------

# Create a List
numbers = [10, 20, 30, 40, 50]

# Reverse elements from Index 1 to 3
numbers[1:4] = numbers[1:4][::-1]

# Display the updated List
print(numbers)



# ---------------- Concept 15: Reverse First Three Elements ----------------

# Create a List
numbers = [10, 20, 30, 40, 50]

# Reverse only the first three elements
numbers[:3] = numbers[:3][::-1]

# Display the updated List
print(numbers)



# ---------------- Concept 16: Reverse Last Three Elements ----------------

# Create a List
numbers = [10, 20, 30, 40, 50]

# Reverse only the last three elements
numbers[-3:] = numbers[-3:][::-1]

# Display the updated List
print(numbers)



# ---------------- Concept 17: reverse() vs sort(reverse=True) ----------------

# Create a List
numbers = [30, 10, 40, 20]

# Reverse the current order
numbers.reverse()

# Display result
print("Reverse:", numbers)


# Create another List
numbers = [30, 10, 40, 20]

# Sort from largest to smallest
numbers.sort(reverse=True)

# Display result
print("Sort Descending:", numbers)



# ---------------- Concept 18: Reverse User Input List ----------------

# Take values from the user
items = input("Enter items separated by spaces: ").split()

# Reverse the List
items.reverse()

# Display reversed List
print("Reversed List:", items)



# ---------------- Concept 19: Recent Messages ----------------

# Create a List of messages
messages = [
    "Message 1",
    "Message 2",
    "Message 3",
    "Message 4"
]

# Reverse to show newest messages first
messages.reverse()

# Display messages
print("Latest Messages:", messages)



# ---------------- Concept 20: Reverse Student Ranking ----------------

# Create a List of students
students = ["Aditya", "Rahul", "Aman", "Priya"]

# Reverse the current ranking
students.reverse()

# Display reversed ranking
print("Reversed Ranking:", students)



# ---------------- Concept 21: Undo History ----------------

# Create a List representing action history
actions = ["Open File", "Edit File", "Save File"]

# Reverse actions to process the latest action first
latest_first = actions[::-1]

# Display actions
print("Latest Actions First:", latest_first)