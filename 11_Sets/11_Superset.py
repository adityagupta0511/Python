# ---------------- Python Set Superset ----------------
"""
Definition:
-----------
A Set is called a Superset of another Set if it contains every element of the other Set.

If Set A is a Superset of Set B, then all elements of B must be present in A.

Syntax:
-------
set1.issuperset(set2)

set1 >= set2

set1 > set2

Examples:
---------
set_a = {10, 20, 30, 40}
set_b = {10, 20}

result = set_a.issuperset(set_b)

result = set_a >= set_b

Logic:
------
Step 1: Create two Sets.
Step 2: Take the first Set as the Set that may contain the second Set.
Step 3: Take the second Set as the Set to be checked.
Step 4: Check whether every element of the second Set exists in the first Set.
Step 5: If every element exists, the first Set is a Superset of the second Set.
Step 6: The result is True if it is a Superset; otherwise, the result is False.

Important Points:
-----------------
1. A Set is a Superset if it contains all elements of another Set.
2. The issuperset() method is used to check whether a Set is a Superset.
3. The >= operator can also be used to check Superset.
4. The > operator checks for a Proper Superset.
5. Every Set is a Superset of itself.
6. Every Set is a Superset of an Empty Set.
7. If even one element of the second Set is missing from the first Set, the result is False.
8. The order of elements does not matter when checking a Superset.
9. The original Sets are not changed.
10. The result of a Superset check is either True or False.
"""


# ---------------- Concept 1: Checking Superset Using issuperset() ----------------

# Create two Sets
set_a = {10, 20, 30, 40}
set_b = {10, 20}

# Check whether set_a is a Superset of set_b
result = set_a.issuperset(set_b)

# Display the result
print(result)



# ---------------- Concept 2: Checking Superset Using >= Operator ----------------

# Create two Sets
set_a = {10, 20, 30, 40}
set_b = {10, 20}

# Check whether set_a is a Superset of set_b
result = set_a >= set_b

# Display the result
print(result)



# ---------------- Concept 3: Checking Proper Superset Using > Operator ----------------

# Create two Sets
set_a = {10, 20, 30, 40}
set_b = {10, 20}

# Check whether set_a is a Proper Superset of set_b
result = set_a > set_b

# Display the result
print(result)

# set_a contains all elements of set_b
# and has additional elements.



# ---------------- Concept 4: Set is a Superset of Itself ----------------

# Create a Set
set_a = {10, 20, 30}

# Check whether the Set is a Superset of itself
result = set_a.issuperset(set_a)

# Display the result
print(result)

# Output:
# True



# ---------------- Concept 5: Every Set is a Superset of an Empty Set ----------------

# Create a Set
set_a = {10, 20, 30}

# Create an Empty Set
set_b = set()

# Check whether set_a is a Superset of set_b
result = set_a.issuperset(set_b)

# Display the result
print(result)

# Output:
# True



# ---------------- Concept 6: Set is Not a Superset ----------------

# Create two Sets
set_a = {10, 20, 30}
set_b = {10, 20, 50}

# Check whether set_a is a Superset of set_b
result = set_a.issuperset(set_b)

# Display the result
print(result)

# 50 is not present in set_a.



# ---------------- Concept 7: Checking Superset with Strings ----------------

# Create two Sets
set_a = {"Apple", "Banana", "Mango", "Orange"}
set_b = {"Apple", "Banana"}

# Check whether set_a is a Superset
result = set_a.issuperset(set_b)

# Display the result
print(result)



# ---------------- Concept 8: Checking Proper Superset with Strings ----------------

# Create two Sets
set_a = {"Python", "Java", "C++"}
set_b = {"Python", "Java"}

# Check whether set_a is a Proper Superset
result = set_a > set_b

# Display the result
print(result)



# ---------------- Concept 9: Comparing Superset in Reverse Direction ----------------

# Create two Sets
set_a = {10, 20, 30, 40}
set_b = {10, 20}

# Check set_a as a Superset of set_b
result_a = set_a.issuperset(set_b)

# Check set_b as a Superset of set_a
result_b = set_b.issuperset(set_a)

# Display the results
print("A is Superset of B:", result_a)
print("B is Superset of A:", result_b)



# ---------------- Concept 10: Equal Sets and Superset ----------------

# Create two equal Sets
set_a = {10, 20, 30}
set_b = {10, 20, 30}

# Check Superset
result = set_a.issuperset(set_b)

# Check Proper Superset
proper_result = set_a > set_b

# Display the results
print("Superset:", result)
print("Proper Superset:", proper_result)

# Equal Sets are Supersets of each other.
# Equal Sets are not Proper Supersets of each other.



# ---------------- Concept 11: Checking Superset Using >= and > ----------------

# Create two Sets
set_a = {10, 20, 30}
set_b = {10, 20}

# >= checks Superset
print(set_a >= set_b)

# > checks Proper Superset
print(set_a > set_b)



# ---------------- Concept 12: Checking Non-Superset Using >= Operator ----------------

# Create two Sets
set_a = {10, 20}
set_b = {10, 20, 30, 40}

# Check Superset
result = set_a >= set_b

# Display the result
print(result)



# ---------------- Concept 13: Superset with Multiple Sets ----------------

# Create three Sets
set_a = {10, 20, 30, 40}
set_b = {10, 20, 30}
set_c = {10, 20}

# Check whether set_a is a Superset of set_b
result_a = set_a.issuperset(set_b)

# Check whether set_b is a Superset of set_c
result_b = set_b.issuperset(set_c)

# Display the results
print("A is Superset of B:", result_a)
print("B is Superset of C:", result_b)



# ---------------- Concept 14: Superset of Student Subjects ----------------

# Subjects studied by Student A
student_a = {"Python", "Java", "SQL", "HTML"}

# Subjects studied by Student B
student_b = {"Python", "Java"}

# Check whether Student A has all subjects studied by Student B
result = student_a.issuperset(student_b)

# Display the result
print(result)



# ---------------- Concept 15: Checking Superset of Numbers ----------------

# Create two Sets
small_numbers = {1, 2, 3}
large_numbers = {1, 2, 3, 4, 5, 6}

# Check whether large_numbers is a Superset
result = large_numbers >= small_numbers

# Display the result
print(result)



# ---------------- Concept 16: Checking Superset from a List ----------------

# Create a Set
numbers = {10, 20, 30, 40}

# Create a List
values = [10, 20, 30]

# Check whether the Set contains all List values
result = numbers.issuperset(values)

# Display the result
print(result)



# ---------------- Concept 17: Checking Superset Using User Input ----------------

# Take first Set values from the user
input_a = input("Enter first set values separated by spaces: ")

# Take second Set values from the user
input_b = input("Enter second set values separated by spaces: ")

# Convert input into Sets
set_a = set(input_a.split())
set_b = set(input_b.split())

# Check whether set_a is a Superset of set_b
result = set_a.issuperset(set_b)

# Display the result
print("Is Set A a Superset of Set B:", result)



# ---------------- Concept 18: Difference Between Subset and Superset ----------------

# Create two Sets
set_a = {10, 20, 30, 40}
set_b = {10, 20}

# Check whether A is a Superset of B
superset_result = set_a >= set_b

# Check whether B is a Subset of A
subset_result = set_b <= set_a

# Display the results
print("A is Superset of B:", superset_result)
print("B is Subset of A:", subset_result)

# If A is a Superset of B,
# then B is a Subset of A.