# ---------------- Python Set Symmetric Difference ----------------
"""
Definition:
-----------
Set Symmetric Difference is used to find the elements that are present in either of two Sets, but not present in both Sets.

The Symmetric Difference of two Sets contains:
1. Elements that are present only in the first Set.
2. Elements that are present only in the second Set.
3. Common elements are excluded.

Syntax:
-------
set1.symmetric_difference(set2)

set1 ^ set2

Examples:
---------
set_a = {10, 20, 30}
set_b = {20, 30, 40}

result = set_a.symmetric_difference(set_b)

result = set_a ^ set_b

Logic:
------
Step 1: Create two Sets.
Step 2: Find the elements that are unique to the first Set.
Step 3: Find the elements that are unique to the second Set.
Step 4: Exclude the elements that are common to both Sets.
Step 5: Combine the unique elements from both Sets.
Step 6: Return the result as a new Set.

Important Points:
-----------------
1. Symmetric Difference finds elements that are present in either Set but not in both.
2. Common elements are excluded from the result.
3. The symmetric_difference() method returns a new Set.
4. The ^ operator can also be used for Symmetric Difference.
5. The original Sets are not changed.
6. The order of Sets does not affect the result.
7. Symmetric Difference can be performed between two Sets.
8. The result of Symmetric Difference is always a Set.
9. If two Sets are identical, the result is an empty Set.
10. Symmetric Difference is equivalent to (A - B) union (B - A).
"""


# ---------------- Concept 1: Symmetric Difference Using symmetric_difference() ----------------

# Create two Sets
set_a = {10, 20, 30}
set_b = {20, 30, 40}

# Find the Symmetric Difference
result = set_a.symmetric_difference(set_b)

# Display the result
print(result)



# ---------------- Concept 2: Symmetric Difference Using ^ Operator ----------------

# Create two Sets
set_a = {10, 20, 30}
set_b = {20, 30, 40}

# Find the Symmetric Difference
result = set_a ^ set_b

# Display the result
print(result)



# ---------------- Concept 3: Symmetric Difference with Common Elements ----------------

# Create two Sets
set_a = {10, 20, 30, 40}
set_b = {30, 40, 50, 60}

# Find the Symmetric Difference
result = set_a.symmetric_difference(set_b)

# Display the result
print(result)

# Common elements 30 and 40 are excluded.



# ---------------- Concept 4: Symmetric Difference with No Common Elements ----------------

# Create two Sets
set_a = {10, 20, 30}
set_b = {40, 50, 60}

# Find the Symmetric Difference
result = set_a.symmetric_difference(set_b)

# Display the result
print(result)

# There are no common elements, so all elements are included.



# ---------------- Concept 5: Symmetric Difference with Identical Sets ----------------

# Create two identical Sets
set_a = {10, 20, 30}
set_b = {10, 20, 30}

# Find the Symmetric Difference
result = set_a.symmetric_difference(set_b)

# Display the result
print(result)

# Output:
# set()



# ---------------- Concept 6: Symmetric Difference with Strings ----------------

# Create two Sets
fruits_a = {"Apple", "Banana", "Mango"}
fruits_b = {"Mango", "Orange", "Grapes"}

# Find the Symmetric Difference
result = fruits_a.symmetric_difference(fruits_b)

# Display the result
print(result)

# Mango is common, so it is excluded.



# ---------------- Concept 7: Symmetric Difference Is Commutative ----------------

# Create two Sets
set_a = {10, 20, 30}
set_b = {20, 30, 40}

# Find A ^ B
result_a = set_a ^ set_b

# Find B ^ A
result_b = set_b ^ set_a

# Display the results
print("A ^ B:", result_a)
print("B ^ A:", result_b)

# Both results are the same.



# ---------------- Concept 8: Symmetric Difference Does Not Modify Original Sets ----------------

# Create two Sets
set_a = {10, 20, 30}
set_b = {20, 30, 40}

# Find the Symmetric Difference
result = set_a.symmetric_difference(set_b)

# Display the original Sets
print("Set A:", set_a)
print("Set B:", set_b)

# Display the result
print("Symmetric Difference:", result)

# The original Sets remain unchanged.



# ---------------- Concept 9: Symmetric Difference with an Empty Set ----------------

# Create a Set
set_a = {10, 20, 30}

# Create an Empty Set
set_b = set()

# Find the Symmetric Difference
result = set_a.symmetric_difference(set_b)

# Display the result
print(result)

# The result contains all elements of set_a.



# ---------------- Concept 10: Symmetric Difference of Two Empty Sets ----------------

# Create two Empty Sets
set_a = set()
set_b = set()

# Find the Symmetric Difference
result = set_a.symmetric_difference(set_b)

# Display the result
print(result)

# Output:
# set()



# ---------------- Concept 11: Symmetric Difference with a List ----------------

# Create a Set
numbers = {10, 20, 30, 40}

# Create a List
new_numbers = [30, 40, 50, 60]

# Find the Symmetric Difference
result = numbers.symmetric_difference(new_numbers)

# Display the result
print(result)



# ---------------- Concept 12: Symmetric Difference with a Tuple ----------------

# Create a Set
numbers = {10, 20, 30, 40}

# Create a Tuple
new_numbers = (30, 40, 50, 60)

# Find the Symmetric Difference
result = numbers.symmetric_difference(new_numbers)

# Display the result
print(result)



# ---------------- Concept 13: Symmetric Difference of Student Subjects ----------------

# Subjects studied by Student A
student_a = {"Python", "Java", "SQL"}

# Subjects studied by Student B
student_b = {"Java", "HTML", "CSS"}

# Find subjects studied by only one student
unique_subjects = student_a.symmetric_difference(student_b)

# Display the result
print(unique_subjects)

# Java is common, so it is excluded.



# ---------------- Concept 14: Symmetric Difference of Two Lists ----------------

# Create two Lists
list_a = [10, 20, 30, 40]
list_b = [30, 40, 50, 60]

# Convert Lists into Sets
set_a = set(list_a)
set_b = set(list_b)

# Find the Symmetric Difference
result = set_a ^ set_b

# Display the result
print(result)



# ---------------- Concept 15: Symmetric Difference Using Difference and Union ----------------

# Create two Sets
set_a = {10, 20, 30}
set_b = {20, 30, 40}

# Find elements only in set_a
difference_a = set_a - set_b

# Find elements only in set_b
difference_b = set_b - set_a

# Combine both differences
result = difference_a.union(difference_b)

# Display the result
print(result)



# ---------------- Concept 16: Symmetric Difference Using XOR Logic ----------------

# Create two Sets
set_a = {10, 20, 30, 40}
set_b = {30, 40, 50, 60}

# Find elements that are not common
result = set_a ^ set_b

# Display the result
print(result)

# 10 and 20 are only in set_a.
# 50 and 60 are only in set_b.
# 30 and 40 are common, so they are excluded.



# ---------------- Concept 17: Symmetric Difference with User Input ----------------

# Take first Set values from the user
input_a = input("Enter first set values separated by spaces: ")

# Take second Set values from the user
input_b = input("Enter second set values separated by spaces: ")

# Convert input into Sets
set_a = set(input_a.split())
set_b = set(input_b.split())

# Find the Symmetric Difference
result = set_a.symmetric_difference(set_b)

# Display the result
print("Symmetric Difference:", result)



# ---------------- Concept 18: Comparing Set Operations ----------------

# Create two Sets
set_a = {10, 20, 30, 40}
set_b = {30, 40, 50, 60}

# Find Union
union_result = set_a | set_b

# Find Intersection
intersection_result = set_a & set_b

# Find Difference
difference_result = set_a - set_b

# Find Symmetric Difference
symmetric_difference_result = set_a ^ set_b

# Display all results
print("Union:", union_result)
print("Intersection:", intersection_result)
print("Difference:", difference_result)
print("Symmetric Difference:", symmetric_difference_result)