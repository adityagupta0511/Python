# ---------------- Removing Elements from Python Sets ----------------
"""
Definition:
-----------
Removing elements from a Set means deleting one or more elements from an existing Set.

Python provides the following methods for removing elements from a Set:
1. remove()
2. discard()
3. pop()
4. clear()

The remove() and discard() methods are used to remove a specific element.

The pop() method removes a random element.

The clear() method removes all elements from the Set.

Syntax:
-------
set_name.remove(element)
set_name.discard(element)
set_name.pop()
set_name.clear()

Examples:
---------
numbers = {10, 20, 30, 40}

numbers.remove(20)
numbers.discard(30)
numbers.pop()
numbers.clear()

Logic:
------
Step 1: Create a Set.
Step 2: Choose the element or elements you want to remove.
Step 3: Use remove() or discard() to remove a specific element.
Step 4: Use pop() to remove one element from the Set.
Step 5: Use clear() to remove all elements from the Set.
Step 6: The Set is modified because Sets are mutable.

Important Points:
-----------------
1. remove() removes a specific element from a Set.
2. discard() removes a specific element from a Set.
3. pop() removes and returns one element from the Set.
4. clear() removes all elements from the Set.
5. remove() raises a KeyError if the element does not exist.
6. discard() does not raise an error if the element does not exist.
7. pop() raises a KeyError if the Set is empty.
8. clear() makes the Set empty.
9. Sets are mutable, so removing elements changes the original Set.
10. The element removed by pop() should not be assumed to have a specific order.
"""


# ---------------- Concept 1: Removing an Element Using remove() ----------------

# Create a Set
numbers = {10, 20, 30, 40, 50}

# Remove an element
numbers.remove(30)

# Display the Set
print(numbers)



# ---------------- Concept 2: Removing a String Using remove() ----------------

# Create a Set
fruits = {"Apple", "Banana", "Mango", "Orange"}

# Remove an element
fruits.remove("Banana")

# Display the Set
print(fruits)



# ---------------- Concept 3: Removing a Non-Existing Element Using remove() ----------------

# Create a Set
numbers = {10, 20, 30, 40}

# Try to remove an element that does not exist
# numbers.remove(50)

# The above code raises:
# KeyError: 50



# ---------------- Concept 4: Removing an Element Using discard() ----------------

# Create a Set
numbers = {10, 20, 30, 40, 50}

# Remove an element
numbers.discard(30)

# Display the Set
print(numbers)



# ---------------- Concept 5: Discarding a Non-Existing Element ----------------

# Create a Set
numbers = {10, 20, 30, 40}

# Try to discard an element that does not exist
numbers.discard(50)

# Display the Set
print(numbers)

# No error is raised.



# ---------------- Concept 6: Difference Between remove() and discard() ----------------

# Create a Set
numbers = {10, 20, 30}

# remove() raises an error if the element does not exist
# numbers.remove(40)

# discard() does not raise an error
numbers.discard(40)

# Display the Set
print(numbers)



# ---------------- Concept 7: Removing an Element Using pop() ----------------

# Create a Set
numbers = {10, 20, 30, 40, 50}

# Remove one element
removed_element = numbers.pop()

# Display the removed element
print(removed_element)

# Display the remaining Set
print(numbers)



# ---------------- Concept 8: Removing Multiple Elements Using pop() ----------------

# Create a Set
numbers = {10, 20, 30, 40, 50}

# Remove one element
numbers.pop()

# Remove another element
numbers.pop()

# Display the Set
print(numbers)

# pop() removes one element at a time.



# ---------------- Concept 9: Removing All Elements Using clear() ----------------

# Create a Set
numbers = {10, 20, 30, 40, 50}

# Remove all elements
numbers.clear()

# Display the Set
print(numbers)

# Output:
# set()



# ---------------- Concept 10: Clearing a Set of Strings ----------------

# Create a Set
fruits = {"Apple", "Banana", "Mango", "Orange"}

# Remove all elements
fruits.clear()

# Display the Set
print(fruits)



# ---------------- Concept 11: Removing Multiple Specific Elements ----------------

# Create a Set
numbers = {10, 20, 30, 40, 50}

# Remove specific elements
numbers.remove(20)
numbers.remove(40)

# Display the Set
print(numbers)



# ---------------- Concept 12: Removing Elements Using discard() Multiple Times ----------------

# Create a Set
numbers = {10, 20, 30, 40, 50}

# Remove multiple elements
numbers.discard(20)
numbers.discard(40)
numbers.discard(60)

# Display the Set
print(numbers)



# ---------------- Concept 13: Removing an Element from a Set Using User Input ----------------

# Create a Set
numbers = {10, 20, 30, 40, 50}

# Take input from the user
value = int(input("Enter a number to remove: "))

# Remove the element safely
numbers.discard(value)

# Display the Set
print(numbers)



# ---------------- Concept 14: Checking the Return Value of remove() ----------------

# Create a Set
numbers = {10, 20, 30}

# Store the return value of remove()
result = numbers.remove(20)

# Display the Set
print(numbers)

# Display the return value
print(result)

# remove() returns None.



# ---------------- Concept 15: Checking the Return Value of discard() ----------------

# Create a Set
numbers = {10, 20, 30}

# Store the return value of discard()
result = numbers.discard(20)

# Display the Set
print(numbers)

# Display the return value
print(result)

# discard() returns None.



# ---------------- Concept 16: Checking the Return Value of pop() ----------------

# Create a Set
numbers = {10, 20, 30, 40}

# Store the removed element
removed_element = numbers.pop()

# Display the removed element
print(removed_element)

# Display the remaining Set
print(numbers)



# ---------------- Concept 17: Removing All Elements One by One ----------------

# Create a Set
numbers = {10, 20, 30, 40, 50}

# Remove elements using pop()
while numbers:
    removed_element = numbers.pop()
    print("Removed:", removed_element)

# Display the empty Set
print(numbers)



# ---------------- Concept 18: Comparing Removing Methods ----------------

# Create a Set
numbers = {10, 20, 30, 40, 50}

# remove() removes a specific existing element
numbers.remove(10)

# discard() safely removes a specific element
numbers.discard(20)

# pop() removes one element
numbers.pop()

# Display the remaining Set
print(numbers)

# clear() can be used to remove all remaining elements
numbers.clear()

# Display the empty Set
print(numbers)