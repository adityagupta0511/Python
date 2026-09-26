# ---------------- enumerate() Function ----------------

"""
Definition:
-----------
The `enumerate()` function adds an index to each element of an iterable.
It returns an enumerate object containing pairs of index and value.

Syntax:
-------
enumerate(iterable)
enumerate(iterable, start)

Examples:
---------
names = ["Aditya", "Rahul", "Aman"]
result = enumerate(names)
result = list(result)

Logic:
------
Step 1: Provide an iterable to `enumerate()`.
Step 2: `enumerate()` adds an index to each element.
Step 3: The default starting index is `0`.
Step 4: Use `start` to choose a different starting index.
Step 5: Use a `for` loop to access the index and value.

Important Points:
-----------------
1. `enumerate()` provides both index and value while looping.
2. The default index starts from `0`.
3. The `start` argument can change the starting index.
4. It returns an enumerate object.
5. `enumerate()` is commonly used instead of manually maintaining a counter.
6. It works with lists, tuples, strings, and other iterables.
7. It is especially useful when both the position and value are needed.
"""


# ---------------- Concept 1: Basic enumerate() ----------------

names = ["Aditya", "Rahul", "Aman"]

# Add an index to each name
result = enumerate(names)

# Convert enumerate object into a list
result = list(result)

print("Result:", result)



# ---------------- Concept 2: enumerate() with for Loop ----------------

names = ["Aditya", "Rahul", "Aman"]

# Get index and value together
for index, name in enumerate(names):
    print(index, name)



# ---------------- Concept 3: enumerate() with Custom Start Index ----------------

names = ["Aditya", "Rahul", "Aman"]

# Start indexing from 1
for index, name in enumerate(names, start=1):
    print(index, name)



# ---------------- Concept 4: enumerate() with String ----------------

word = "Python"

# Get index and character together
for index, character in enumerate(word):
    print(index, character)



# ---------------- Concept 5: enumerate() with Tuple ----------------

numbers = (10, 20, 30, 40)

# Get index and value together
for index, number in enumerate(numbers, start=1):
    print(index, number)



# ---------------- Concept 6: enumerate() vs Manual Counter ----------------

names = ["Aditya", "Rahul", "Aman"]

# Using enumerate() is simpler
for index, name in enumerate(names):
    print(index, name)


# Manual counter requires an extra variable
index = 0

for name in names:
    print(index, name)
    index += 1