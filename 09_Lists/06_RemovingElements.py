# ---------------- Python List Removing Elements ----------------

"""
Definition:
-----------
Removing Elements means deleting one or more elements from a List.

Common Methods:
---------------
1. remove() -> Removes an element by value.
2. pop()    -> Removes an element by Index.
3. del      -> Deletes elements using Index or Slice.
4. clear()  -> Removes all elements from the List.

Important Points:
-----------------
1. remove() removes the first matching value.
2. pop() removes and returns an element.
3. pop() without an Index removes the last element.
4. del can remove a single element or multiple elements.
5. clear() removes all elements but keeps the List variable.
6. Removing a non-existing value using remove() raises ValueError.

"""


# ---------------- Concept 1: Remove Element Using remove() ----------------

# Create a List
fruits = ["Apple", "Banana", "Mango"]

# Remove Banana by value
fruits.remove("Banana")

# Display the updated List
print(fruits)



# ---------------- Concept 2: remove() Removes First Occurrence ----------------

# Create a List with duplicate values
numbers = [10, 20, 10, 30, 10]

# Remove the first occurrence of 10
numbers.remove(10)

# Display the updated List
print(numbers)



# ---------------- Concept 3: remove() with Non-Existing Value ----------------

# Create a List
fruits = ["Apple", "Banana", "Mango"]

# Incorrect example
"""
fruits.remove("Orange")

This raises ValueError because Orange
does not exist in the List.
"""



# ---------------- Concept 4: Safely Use remove() ----------------

# Create a List
fruits = ["Apple", "Banana", "Mango"]

# Check whether Orange exists
if "Orange" in fruits:
    fruits.remove("Orange")
else:
    print("Orange Not Found")



# ---------------- Concept 5: Remove Element Using pop() ----------------

# Create a List
fruits = ["Apple", "Banana", "Mango"]

# Remove and return the last element
removed_item = fruits.pop()

# Display removed element
print("Removed:", removed_item)

# Display the updated List
print(fruits)



# ---------------- Concept 6: pop() Using an Index ----------------

# Create a List
numbers = [10, 20, 30, 40]

# Remove element at Index 1
removed_item = numbers.pop(1)

# Display removed element
print("Removed:", removed_item)

# Display the updated List
print(numbers)



# ---------------- Concept 7: pop() Using Negative Index ----------------

# Create a List
numbers = [10, 20, 30, 40]

# Remove the second-last element
removed_item = numbers.pop(-2)

# Display removed element
print("Removed:", removed_item)

# Display the updated List
print(numbers)



# ---------------- Concept 8: Difference Between remove() and pop() ----------------

# Create a List
numbers = [10, 20, 30]

# remove() deletes using value
numbers.remove(20)

# Display the result
print("After remove():", numbers)


# Create another List
numbers = [10, 20, 30]

# pop() deletes using Index and returns the value
removed = numbers.pop(1)

# Display the result
print("After pop():", numbers)

# Display removed value
print("Removed Value:", removed)



# ---------------- Concept 9: Delete Element Using del ----------------

# Create a List
fruits = ["Apple", "Banana", "Mango"]

# Delete element at Index 1
del fruits[1]

# Display the updated List
print(fruits)



# ---------------- Concept 10: Delete Last Element Using del ----------------

# Create a List
numbers = [10, 20, 30, 40]

# Delete the last element
del numbers[-1]

# Display the updated List
print(numbers)



# ---------------- Concept 11: Delete Multiple Elements Using Slice ----------------

# Create a List
numbers = [10, 20, 30, 40, 50]

# Delete elements from Index 1 to 3
del numbers[1:4]

# Display the updated List
print(numbers)



# ---------------- Concept 12: Delete Entire List ----------------

# Create a List
numbers = [10, 20, 30]

# Delete the List variable completely
del numbers

# numbers cannot be used after this point



# ---------------- Concept 13: Remove All Elements Using clear() ----------------

# Create a List
fruits = ["Apple", "Banana", "Mango"]

# Remove all elements
fruits.clear()

# Display the Empty List
print(fruits)



# ---------------- Concept 14: Difference Between clear() and del ----------------

# Create a List
numbers = [10, 20, 30]

# clear() keeps the variable but removes elements
numbers.clear()

# Display the Empty List
print(numbers)



# ---------------- Concept 15: Remove Elements Using a Loop ----------------

# Create a List
numbers = [10, 20, 30, 40, 50]

# Remove all elements one by one
while numbers:

    # Remove the last element
    removed = numbers.pop()

    # Display removed element
    print("Removed:", removed)



# ---------------- Concept 16: Remove All Matching Elements ----------------

# Create a List with duplicate values
numbers = [10, 20, 10, 30, 10]

# Remove every occurrence of 10
numbers = [number for number in numbers if number != 10]

# Display the updated List
print(numbers)



# ---------------- Concept 17: Remove Even Numbers ----------------

# Create a List
numbers = [1, 2, 3, 4, 5, 6]

# Keep only Odd Numbers
numbers = [number for number in numbers if number % 2 != 0]

# Display the updated List
print(numbers)



# ---------------- Concept 18: Remove Using Index from User Input ----------------

# Create a List
fruits = ["Apple", "Banana", "Mango", "Orange"]

# Take Index from the user
index = int(input("Enter Index to remove: "))

# Check whether Index is valid
if -len(fruits) <= index < len(fruits):

    # Remove element at the given Index
    removed = fruits.pop(index)

    # Display removed element
    print("Removed:", removed)

# Display the updated List
print("Updated List:", fruits)



# ---------------- Concept 19: Remove Value from User Input ----------------

# Create a List
fruits = ["Apple", "Banana", "Mango"]

# Take fruit name from the user
fruit = input("Enter fruit to remove: ")

# Check whether the fruit exists
if fruit in fruits:

    # Remove the fruit
    fruits.remove(fruit)

    # Display success message
    print("Fruit Removed")
else:
    print("Fruit Not Found")

# Display the updated List
print(fruits)



# ---------------- Concept 20: Real-Life Example - Remove Item from Cart ----------------

# Create a Shopping Cart
cart = ["Laptop", "Mouse", "Keyboard", "Headphones"]

# Remove an item by value
cart.remove("Mouse")

# Remove the last item
removed_item = cart.pop()

# Display removed item
print("Removed from Cart:", removed_item)

# Display remaining items
print("Cart:", cart)



# ---------------- Concept 21: Real-Life Example - Remove Failed Students ----------------

# Create a List of student marks
marks = [85, 30, 90, 25, 75]

# Keep only students with passing marks
passed_marks = [mark for mark in marks if mark >= 40]

# Display passing marks
print("Passed Students Marks:", passed_marks)