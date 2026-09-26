# ---------------- Python Set Difference ----------------
"""
Definition:
-----------
Set Difference is used to find the elements that are present in one Set but not present in another Set.

The Difference of two Sets contains:
1. Elements present in the first Set.
2. Elements not present in the second Set.
3. Only the elements unique to the first Set are included.

Syntax:
-------
set1.difference(set2)

set1 - set2

Examples:
---------
set_a = {10, 20, 30}
set_b = {20, 30, 40}

result = set_a.difference(set_b)

result = set_a - set_b

Logic:
------
Step 1: Create two or more Sets.
Step 2: Take the first Set as the main Set.
Step 3: Compare its elements with the second Set.
Step 4: Keep the elements that are not present in the second Set.
Step 5: Return the remaining elements as a new Set.

Important Points:
-----------------
1. Difference finds elements present in one Set but not another.
2. set1.difference(set2) finds elements in set1 but not in set2.
3. The order of Sets is important in Difference.
4. set1.difference(set2) and set2.difference(set1) can produce different results.
5. The difference() method returns a new Set.
6. The - operator can also be used for Set Difference.
7. The original Sets are not changed.
8. Difference can be performed with multiple Sets.
9. If there are no unique elements, the result is an empty Set.
10. The difference() method can work with other iterables such as Lists and Tuples.
"""


# ---------------- Concept 1: Difference Using difference() ----------------

# Create two Sets
set_a = {10, 20, 30}
set_b = {20, 30, 40}

# Find the Difference
result = set_a.difference(set_b)

# Display the result
print(result)



# ---------------- Concept 2: Difference Using - Operator ----------------

# Create two Sets
set_a = {10, 20, 30}
set_b = {20, 30, 40}

# Find the Difference
result = set_a - set_b

# Display the result
print(result)



# ---------------- Concept 3: Difference with Multiple Elements ----------------

# Create two Sets
set_a = {10, 20, 30, 40, 50}
set_b = {30, 40, 60, 70}

# Find the Difference
result = set_a.difference(set_b)

# Display the result
print(result)



# ---------------- Concept 4: Difference in Reverse Direction ----------------

# Create two Sets
set_a = {10, 20, 30}
set_b = {20, 30, 40}

# Find elements in set_a but not in set_b
result_a = set_a.difference(set_b)

# Find elements in set_b but not in set_a
result_b = set_b.difference(set_a)

# Display the results
print("Set A - Set B:", result_a)
print("Set B - Set A:", result_b)



# ---------------- Concept 5: Difference with No Unique Elements ----------------

# Create two Sets
set_a = {10, 20, 30}
set_b = {10, 20, 30}

# Find the Difference
result = set_a.difference(set_b)

# Display the result
print(result)

# Output:
# set()



# ---------------- Concept 6: Difference with No Common Elements ----------------

# Create two Sets
set_a = {10, 20, 30}
set_b = {40, 50, 60}

# Find the Difference
result = set_a.difference(set_b)

# Display the result
print(result)

# All elements of set_a are unique to set_a.



# ---------------- Concept 7: Difference of Sets with Strings ----------------

# Create two Sets
fruits_a = {"Apple", "Banana", "Mango"}
fruits_b = {"Mango", "Orange", "Grapes"}

# Find the Difference
result = fruits_a.difference(fruits_b)

# Display the result
print(result)



# ---------------- Concept 8: Reverse Difference with Strings ----------------

# Create two Sets
fruits_a = {"Apple", "Banana", "Mango"}
fruits_b = {"Mango", "Orange", "Grapes"}

# Find fruits in fruits_b but not in fruits_a
result = fruits_b.difference(fruits_a)

# Display the result
print(result)



# ---------------- Concept 9: Difference of Three Sets ----------------

# Create three Sets
set_a = {10, 20, 30, 40, 50}
set_b = {20, 30, 40}
set_c = {40, 50}

# Find the Difference
result = set_a.difference(set_b, set_c)

# Display the result
print(result)



# ---------------- Concept 10: Difference Using - with Multiple Sets ----------------

# Create three Sets
set_a = {10, 20, 30, 40, 50}
set_b = {20, 30}
set_c = {40, 60}

# Find the Difference
result = set_a - set_b - set_c

# Display the result
print(result)



# ---------------- Concept 11: Difference Does Not Modify the Original Sets ----------------

# Create two Sets
set_a = {10, 20, 30}
set_b = {20, 30, 40}

# Find the Difference
result = set_a.difference(set_b)

# Display the original Sets
print(set_a)
print(set_b)

# Display the Difference
print(result)

# The original Sets remain unchanged.



# ---------------- Concept 12: Difference with an Empty Set ----------------

# Create two Sets
set_a = {10, 20, 30}
set_b = set()

# Find the Difference
result = set_a.difference(set_b)

# Display the result
print(result)



# ---------------- Concept 13: Difference of an Empty Set ----------------

# Create two Sets
set_a = set()
set_b = {10, 20, 30}

# Find the Difference
result = set_a.difference(set_b)

# Display the result
print(result)

# Output:
# set()



# ---------------- Concept 14: Difference with a List ----------------

# Create a Set
numbers = {10, 20, 30, 40, 50}

# Create a List
new_numbers = [20, 30, 40]

# Find the Difference
result = numbers.difference(new_numbers)

# Display the result
print(result)



# ---------------- Concept 15: Difference with a Tuple ----------------

# Create a Set
numbers = {10, 20, 30, 40, 50}

# Create a Tuple
new_numbers = (20, 30, 40)

# Find the Difference
result = numbers.difference(new_numbers)

# Display the result
print(result)



# ---------------- Concept 16: Difference of Student Subjects ----------------

# Subjects studied by Student A
student_a = {"Python", "Java", "SQL", "HTML"}

# Subjects studied by Student B
student_b = {"Java", "HTML", "CSS"}

# Find subjects studied by Student A but not Student B
unique_subjects = student_a.difference(student_b)

# Display the result
print(unique_subjects)



# ---------------- Concept 17: Finding Unique Numbers Between Two Lists ----------------

# Create two Lists
list_a = [10, 20, 30, 40, 50]
list_b = [30, 40, 50, 60, 70]

# Convert Lists into Sets
set_a = set(list_a)
set_b = set(list_b)

# Find numbers present only in the first List
result = set_a.difference(set_b)

# Display the result
print(result)



# ---------------- Concept 18: Difference Using User Input ----------------

# Take first Set values from the user
input_a = input("Enter first set values separated by spaces: ")

# Take second Set values from the user
input_b = input("Enter second set values separated by spaces: ")

# Convert input into Sets
set_a = set(input_a.split())
set_b = set(input_b.split())

# Find the Difference
result = set_a.difference(set_b)

# Display the result
print("Difference:", result)