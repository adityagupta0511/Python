# ---------------- Python Set Intersection ----------------
"""
Definition:
-----------
Set Intersection is used to find the common elements between two or more Sets.

The Intersection of two Sets contains:
1. Elements that are present in the first Set.
2. Elements that are also present in the second Set.
3. Only common elements are included.

Syntax:
-------
set1.intersection(set2)

set1 & set2

Examples:
---------
set_a = {10, 20, 30}
set_b = {20, 30, 40}

result = set_a.intersection(set_b)

result = set_a & set_b

Logic:
------
Step 1: Create two or more Sets.
Step 2: Compare the elements of the Sets.
Step 3: Find the elements that are present in all Sets.
Step 4: Store only the common elements.
Step 5: Return the common elements as a new Set.

Important Points:
-----------------
1. Intersection finds common elements between Sets.
2. Only elements present in all Sets are included.
3. The intersection() method returns a new Set.
4. The & operator can also be used for Set Intersection.
5. The original Sets are not changed.
6. Intersection can be performed on two or more Sets.
7. The result of Intersection is always a Set.
8. If there are no common elements, the result is an empty Set.
9. intersection() can work with other iterables such as Lists and Tuples.
10. The & operator requires Set operands.
"""


# ---------------- Concept 1: Intersection Using intersection() ----------------

# Create two Sets
set_a = {10, 20, 30}
set_b = {20, 30, 40}

# Find the Intersection
result = set_a.intersection(set_b)

# Display the result
print(result)



# ---------------- Concept 2: Intersection Using & Operator ----------------

# Create two Sets
set_a = {10, 20, 30}
set_b = {20, 30, 40}

# Find the Intersection
result = set_a & set_b

# Display the result
print(result)



# ---------------- Concept 3: Intersection with Multiple Common Elements ----------------

# Create two Sets
set_a = {10, 20, 30, 40, 50}
set_b = {20, 30, 40, 60, 70}

# Find the Intersection
result = set_a.intersection(set_b)

# Display the result
print(result)



# ---------------- Concept 4: Intersection with No Common Elements ----------------

# Create two Sets
set_a = {10, 20, 30}
set_b = {40, 50, 60}

# Find the Intersection
result = set_a.intersection(set_b)

# Display the result
print(result)

# Output:
# set()



# ---------------- Concept 5: Intersection of Sets with Strings ----------------

# Create two Sets
fruits_a = {"Apple", "Banana", "Mango"}
fruits_b = {"Mango", "Orange", "Grapes"}

# Find the Intersection
result = fruits_a.intersection(fruits_b)

# Display the result
print(result)



# ---------------- Concept 6: Intersection of Three Sets ----------------

# Create three Sets
set_a = {10, 20, 30, 40}
set_b = {20, 30, 40, 50}
set_c = {30, 40, 60}

# Find the Intersection
result = set_a.intersection(set_b, set_c)

# Display the result
print(result)



# ---------------- Concept 7: Intersection of Multiple Sets Using & Operator ----------------

# Create three Sets
set_a = {10, 20, 30, 40}
set_b = {20, 30, 40, 50}
set_c = {30, 40, 60}

# Find the Intersection
result = set_a & set_b & set_c

# Display the result
print(result)



# ---------------- Concept 8: Intersection Does Not Modify the Original Sets ----------------

# Create two Sets
set_a = {10, 20, 30}
set_b = {20, 30, 40}

# Find the Intersection
result = set_a.intersection(set_b)

# Display the original Sets
print(set_a)
print(set_b)

# Display the Intersection
print(result)

# The original Sets remain unchanged.



# ---------------- Concept 9: Intersection with an Empty Set ----------------

# Create two Sets
set_a = {10, 20, 30}
set_b = set()

# Find the Intersection
result = set_a.intersection(set_b)

# Display the result
print(result)

# Output:
# set()



# ---------------- Concept 10: Intersection of Two Empty Sets ----------------

# Create two Empty Sets
set_a = set()
set_b = set()

# Find the Intersection
result = set_a.intersection(set_b)

# Display the result
print(result)

# Output:
# set()



# ---------------- Concept 11: Intersection with a List ----------------

# Create a Set
numbers = {10, 20, 30, 40}

# Create a List
new_numbers = [20, 30, 50]

# Find the Intersection
result = numbers.intersection(new_numbers)

# Display the result
print(result)



# ---------------- Concept 12: Intersection with a Tuple ----------------

# Create a Set
numbers = {10, 20, 30, 40}

# Create a Tuple
new_numbers = (20, 30, 50)

# Find the Intersection
result = numbers.intersection(new_numbers)

# Display the result
print(result)



# ---------------- Concept 13: Intersection of Student Subjects ----------------

# Subjects studied by Student A
student_a = {"Python", "Java", "SQL", "HTML"}

# Subjects studied by Student B
student_b = {"Java", "HTML", "CSS", "JavaScript"}

# Find common subjects
common_subjects = student_a.intersection(student_b)

# Display the common subjects
print(common_subjects)



# ---------------- Concept 14: Intersection of Common Numbers ----------------

# Numbers in the first Set
set_a = {1, 2, 3, 4, 5, 6}

# Numbers in the second Set
set_b = {4, 5, 6, 7, 8, 9}

# Find common numbers
common_numbers = set_a & set_b

# Display the common numbers
print(common_numbers)



# ---------------- Concept 15: Intersection of Three Students' Subjects ----------------

# Subjects studied by Student A
student_a = {"Python", "Java", "SQL", "HTML"}

# Subjects studied by Student B
student_b = {"Java", "SQL", "CSS", "HTML"}

# Subjects studied by Student C
student_c = {"Python", "SQL", "HTML", "JavaScript"}

# Find subjects studied by all three students
common_subjects = student_a.intersection(student_b, student_c)

# Display the common subjects
print(common_subjects)



# ---------------- Concept 16: Finding Common Elements Using User Input ----------------

# Take first Set values from the user
input_a = input("Enter first set values separated by spaces: ")

# Take second Set values from the user
input_b = input("Enter second set values separated by spaces: ")

# Convert input into Sets
set_a = set(input_a.split())
set_b = set(input_b.split())

# Find the Intersection
result = set_a.intersection(set_b)

# Display the result
print("Intersection:", result)



# ---------------- Concept 17: Difference Between Union and Intersection ----------------

# Create two Sets
set_a = {10, 20, 30, 40}
set_b = {30, 40, 50, 60}

# Find Union
union_result = set_a.union(set_b)

# Find Intersection
intersection_result = set_a.intersection(set_b)

# Display the results
print("Union:", union_result)
print("Intersection:", intersection_result)



# ---------------- Concept 18: Finding Common Elements Between Two Lists ----------------

# Create two Lists
list_a = [10, 20, 30, 40, 50]
list_b = [30, 40, 50, 60, 70]

# Convert Lists into Sets
set_a = set(list_a)
set_b = set(list_b)

# Find the Intersection
result = set_a.intersection(set_b)

# Display the common elements
print(result)