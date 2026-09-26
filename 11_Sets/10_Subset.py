# ---------------- Python Set Subset ----------------
"""
Definition:
-----------
A Set is called a Subset of another Set if every element of the first Set is also present in the second Set.

If Set A is a Subset of Set B, then all elements of A must be present in B.

Syntax:
-------
set1.issubset(set2)

set1 <= set2

set1 < set2

Examples:
---------
set_a = {10, 20}
set_b = {10, 20, 30, 40}

result = set_a.issubset(set_b)

result = set_a <= set_b

Logic:
------
Step 1: Create two Sets.
Step 2: Take the first Set as the Set to be checked.
Step 3: Take the second Set as the Set that may contain the first Set.
Step 4: Check whether every element of the first Set exists in the second Set.
Step 5: If every element exists, the first Set is a Subset of the second Set.
Step 6: The result is True if it is a Subset; otherwise, the result is False.

Important Points:
-----------------
1. A Set is a Subset if all its elements are present in another Set.
2. The issubset() method is used to check whether a Set is a Subset.
3. The <= operator can also be used to check Subset.
4. The < operator checks for a Proper Subset.
5. Every Set is a Subset of itself.
6. An Empty Set is a Subset of every Set.
7. If even one element is not present in the other Set, the result is False.
8. The order of elements does not matter when checking a Subset.
9. The original Sets are not changed.
10. The result of a Subset check is either True or False.
"""


# ---------------- Concept 1: Checking Subset Using issubset() ----------------

# Create two Sets
set_a = {10, 20}
set_b = {10, 20, 30, 40}

# Check whether set_a is a Subset of set_b
result = set_a.issubset(set_b)

# Display the result
print(result)



# ---------------- Concept 2: Checking Subset Using <= Operator ----------------

# Create two Sets
set_a = {10, 20}
set_b = {10, 20, 30, 40}

# Check whether set_a is a Subset of set_b
result = set_a <= set_b

# Display the result
print(result)



# ---------------- Concept 3: Checking Proper Subset Using < Operator ----------------

# Create two Sets
set_a = {10, 20}
set_b = {10, 20, 30, 40}

# Check whether set_a is a Proper Subset of set_b
result = set_a < set_b

# Display the result
print(result)

# set_a has fewer elements than set_b.



# ---------------- Concept 4: Set is a Subset of Itself ----------------

# Create a Set
set_a = {10, 20, 30}

# Check whether the Set is a Subset of itself
result = set_a.issubset(set_a)

# Display the result
print(result)

# Output:
# True



# ---------------- Concept 5: Empty Set is a Subset ----------------

# Create an Empty Set
set_a = set()

# Create another Set
set_b = {10, 20, 30}

# Check whether the Empty Set is a Subset
result = set_a.issubset(set_b)

# Display the result
print(result)

# Output:
# True



# ---------------- Concept 6: Set is Not a Subset ----------------

# Create two Sets
set_a = {10, 20, 50}
set_b = {10, 20, 30, 40}

# Check whether set_a is a Subset of set_b
result = set_a.issubset(set_b)

# Display the result
print(result)

# 50 is not present in set_b.



# ---------------- Concept 7: Checking Subset with Strings ----------------

# Create two Sets
set_a = {"Apple", "Banana"}
set_b = {"Apple", "Banana", "Mango", "Orange"}

# Check whether set_a is a Subset
result = set_a.issubset(set_b)

# Display the result
print(result)



# ---------------- Concept 8: Checking Proper Subset with Strings ----------------

# Create two Sets
set_a = {"Python", "Java"}
set_b = {"Python", "Java", "C++"}

# Check whether set_a is a Proper Subset
result = set_a < set_b

# Display the result
print(result)



# ---------------- Concept 9: Comparing Subset in Reverse Direction ----------------

# Create two Sets
set_a = {10, 20}
set_b = {10, 20, 30, 40}

# Check set_a inside set_b
result_a = set_a.issubset(set_b)

# Check set_b inside set_a
result_b = set_b.issubset(set_a)

# Display the results
print("A is Subset of B:", result_a)
print("B is Subset of A:", result_b)



# ---------------- Concept 10: Equal Sets and Subset ----------------

# Create two equal Sets
set_a = {10, 20, 30}
set_b = {10, 20, 30}

# Check Subset
result = set_a.issubset(set_b)

# Check Proper Subset
proper_result = set_a < set_b

# Display the results
print("Subset:", result)
print("Proper Subset:", proper_result)

# Equal Sets are Subsets of each other.
# Equal Sets are not Proper Subsets of each other.



# ---------------- Concept 11: Checking Subset Using <= and < ----------------

# Create two Sets
set_a = {10, 20}
set_b = {10, 20, 30}

# <= checks Subset
print(set_a <= set_b)

# < checks Proper Subset
print(set_a < set_b)



# ---------------- Concept 12: Checking Non-Subset Using <= Operator ----------------

# Create two Sets
set_a = {10, 20, 50}
set_b = {10, 20, 30, 40}

# Check Subset
result = set_a <= set_b

# Display the result
print(result)



# ---------------- Concept 13: Subset with Multiple Sets ----------------

# Create three Sets
set_a = {10, 20}
set_b = {10, 20, 30}
set_c = {10, 20, 30, 40}

# Check whether set_a is a Subset of set_b
result_a = set_a.issubset(set_b)

# Check whether set_b is a Subset of set_c
result_b = set_b.issubset(set_c)

# Display the results
print("A is Subset of B:", result_a)
print("B is Subset of C:", result_b)



# ---------------- Concept 14: Subset of Student Subjects ----------------

# Subjects studied by Student A
student_a = {"Python", "Java"}

# Subjects studied by Student B
student_b = {"Python", "Java", "SQL", "HTML"}

# Check whether all subjects of Student A are studied by Student B
result = student_a.issubset(student_b)

# Display the result
print(result)



# ---------------- Concept 15: Checking Subset of Numbers ----------------

# Create two Sets
small_numbers = {1, 2, 3}
large_numbers = {1, 2, 3, 4, 5, 6}

# Check Subset
result = small_numbers <= large_numbers

# Display the result
print(result)



# ---------------- Concept 16: Checking Subset from a List ----------------

# Create a Set
numbers = {10, 20, 30, 40}

# Create a List
values = [10, 20, 30]

# Check whether the List values are contained in the Set
result = set(values).issubset(numbers)

# Display the result
print(result)



# ---------------- Concept 17: Checking Subset Using User Input ----------------

# Take first Set values from the user
input_a = input("Enter first set values separated by spaces: ")

# Take second Set values from the user
input_b = input("Enter second set values separated by spaces: ")

# Convert input into Sets
set_a = set(input_a.split())
set_b = set(input_b.split())

# Check whether set_a is a Subset of set_b
result = set_a.issubset(set_b)

# Display the result
print("Is Set A a Subset of Set B:", result)



# ---------------- Concept 18: Difference Between Subset and Proper Subset ----------------

# Create two Sets
set_a = {10, 20, 30}
set_b = {10, 20, 30}

# Check Subset
subset_result = set_a <= set_b

# Check Proper Subset
proper_subset_result = set_a < set_b

# Display the results
print("Subset:", subset_result)
print("Proper Subset:", proper_subset_result)

# Equal Sets are Subsets.
# Equal Sets are not Proper Subsets.