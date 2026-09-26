# ---------------- Python Set Union ----------------
"""
Definition:
-----------
Set Union is used to combine all the unique elements from two or more Sets.

The union of two Sets contains:
1. All elements from the first Set.
2. All elements from the second Set.
3. Duplicate elements are included only once.

Syntax:
-------
set1.union(set2)

set1 | set2

Examples:
---------
set_a = {10, 20, 30}
set_b = {30, 40, 50}

result = set_a.union(set_b)

result = set_a | set_b

Logic:
------
Step 1: Create two or more Sets.
Step 2: Identify all elements present in the Sets.
Step 3: Combine the elements from all Sets.
Step 4: Remove duplicate elements automatically.
Step 5: Store the result in a new Set.

Important Points:
-----------------
1. Union combines elements from two or more Sets.
2. Duplicate elements are included only once.
3. The union() method returns a new Set.
4. The | operator can also be used for Set Union.
5. The original Sets are not changed.
6. union() can be used with multiple Sets.
7. The | operator requires Set operands.
8. Union can be performed using union() or |.
9. The result of Union is always a Set.
10. Union is useful for combining unique elements from multiple collections.
"""


# ---------------- Concept 1: Union Using union() ----------------

# Create two Sets
set_a = {10, 20, 30}
set_b = {30, 40, 50}

# Find the Union
result = set_a.union(set_b)

# Display the result
print(result)



# ---------------- Concept 2: Union Using | Operator ----------------

# Create two Sets
set_a = {10, 20, 30}
set_b = {30, 40, 50}

# Find the Union
result = set_a | set_b

# Display the result
print(result)



# ---------------- Concept 3: Union with Duplicate Elements ----------------

# Create two Sets
set_a = {10, 20, 30}
set_b = {20, 30, 40}

# Find the Union
result = set_a.union(set_b)

# Display the result
print(result)

# Duplicate elements are included only once.



# ---------------- Concept 4: Union of Sets with Strings ----------------

# Create two Sets
fruits_a = {"Apple", "Banana", "Mango"}
fruits_b = {"Mango", "Orange", "Grapes"}

# Find the Union
result = fruits_a.union(fruits_b)

# Display the result
print(result)



# ---------------- Concept 5: Union of Three Sets ----------------

# Create three Sets
set_a = {10, 20, 30}
set_b = {30, 40, 50}
set_c = {50, 60, 70}

# Find the Union
result = set_a.union(set_b, set_c)

# Display the result
print(result)



# ---------------- Concept 6: Union of Multiple Sets Using | Operator ----------------

# Create three Sets
set_a = {10, 20, 30}
set_b = {30, 40, 50}
set_c = {50, 60, 70}

# Find the Union
result = set_a | set_b | set_c

# Display the result
print(result)



# ---------------- Concept 7: Union Does Not Modify the Original Sets ----------------

# Create two Sets
set_a = {10, 20, 30}
set_b = {30, 40, 50}

# Find the Union
result = set_a.union(set_b)

# Display the original Sets
print(set_a)
print(set_b)

# Display the Union
print(result)

# The original Sets remain unchanged.



# ---------------- Concept 8: Union with an Empty Set ----------------

# Create two Sets
set_a = {10, 20, 30}
set_b = set()

# Find the Union
result = set_a.union(set_b)

# Display the result
print(result)



# ---------------- Concept 9: Union of Two Empty Sets ----------------

# Create two Empty Sets
set_a = set()
set_b = set()

# Find the Union
result = set_a.union(set_b)

# Display the result
print(result)

# Output:
# set()



# ---------------- Concept 10: Union with a List ----------------

# Create a Set
numbers = {10, 20, 30}

# Create a List
new_numbers = [30, 40, 50]

# Find the Union
result = numbers.union(new_numbers)

# Display the result
print(result)



# ---------------- Concept 11: Union with a Tuple ----------------

# Create a Set
numbers = {10, 20, 30}

# Create a Tuple
new_numbers = (30, 40, 50)

# Find the Union
result = numbers.union(new_numbers)

# Display the result
print(result)



# ---------------- Concept 12: Union with a String ----------------

# Create a Set
letters = {"A", "B", "C"}

# Find the Union with a String
result = letters.union("CDE")

# Display the result
print(result)

# Each character from the String is treated as an element.



# ---------------- Concept 13: Union Using update() ----------------

# Create two Sets
set_a = {10, 20, 30}
set_b = {30, 40, 50}

# Add all elements of set_b into set_a
set_a.update(set_b)

# Display the Set
print(set_a)

# update() modifies the original Set.



# ---------------- Concept 14: Difference Between union() and update() ----------------

# Create two Sets
set_a = {10, 20, 30}
set_b = {30, 40, 50}

# union() creates a new Set
result = set_a.union(set_b)

# Display the original Set
print(set_a)

# Display the new Set
print(result)

# Create two Sets again
set_c = {10, 20, 30}
set_d = {30, 40, 50}

# update() modifies the original Set
set_c.update(set_d)

# Display the modified Set
print(set_c)



# ---------------- Concept 15: Checking Whether Original Sets Are Unchanged ----------------

# Create two Sets
set_a = {1, 2, 3}
set_b = {3, 4, 5}

# Find Union
result = set_a | set_b

# Display all Sets
print("Set A:", set_a)
print("Set B:", set_b)
print("Union:", result)



# ---------------- Concept 16: Union of Student Subjects ----------------

# Subjects studied by Student A
student_a = {"Python", "Java", "SQL"}

# Subjects studied by Student B
student_b = {"Java", "HTML", "CSS"}

# Find all unique subjects
all_subjects = student_a.union(student_b)

# Display the result
print(all_subjects)



# ---------------- Concept 17: Union of Two Lists Using Sets ----------------

# Create two Lists
list_a = [10, 20, 30, 40]
list_b = [30, 40, 50, 60]

# Convert Lists into Sets
set_a = set(list_a)
set_b = set(list_b)

# Find the Union
result = set_a.union(set_b)

# Display the result
print(result)



# ---------------- Concept 18: Union with User Input ----------------

# Take first Set values from the user
input_a = input("Enter first set values separated by spaces: ")

# Take second Set values from the user
input_b = input("Enter second set values separated by spaces: ")

# Convert input into Sets
set_a = set(input_a.split())
set_b = set(input_b.split())

# Find the Union
result = set_a.union(set_b)

# Display the result
print("Union:", result)