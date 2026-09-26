# ---------------- zip() Function ----------------

"""
Definition:
-----------
The `zip()` function combines elements from two or more iterables based on their positions.
It returns a zip object containing tuples of corresponding elements.

Syntax:
-------
zip(iterable1, iterable2)
zip(iterable1, iterable2, iterable3, ...)

Examples:
---------
names = ["Aditya", "Rahul", "Aman"]
marks = [85, 90, 78]
result = zip(names, marks)

Logic:
------
Step 1: Provide two or more iterables to `zip()`.
Step 2: `zip()` takes the first element from each iterable and combines them.
Step 3: It then combines the second elements, third elements, and so on.
Step 4: The result is a zip object containing tuples.
Step 5: Use `list()` or a `for` loop to access the pairs.

Important Points:
-----------------
1. `zip()` combines corresponding elements from multiple iterables.
2. It returns a zip object.
3. Each combined group is stored as a tuple.
4. `list()` can convert the zip object into a list of tuples.
5. `zip()` stops when the shortest iterable is exhausted.
6. `zip()` is commonly used to work with related lists together.
7. `zip()` is useful for creating dictionaries from two lists.
"""


# ---------------- Concept 1: Basic zip() ----------------

names = ["Aditya", "Rahul", "Aman"]
marks = [85, 90, 78]

# Combine corresponding elements
result = zip(names, marks)

# Convert zip object into a list
result = list(result)

print("Result:", result)



# ---------------- Concept 2: zip() with for Loop ----------------

names = ["Aditya", "Rahul", "Aman"]
marks = [85, 90, 78]

# Combine names and marks
result = zip(names, marks)

# Access each pair
for name, mark in result:
    print(name, mark)



# ---------------- Concept 3: zip() with Three Iterables ----------------

names = ["Aditya", "Rahul", "Aman"]
ages = [20, 21, 19]
marks = [85, 90, 78]

# Combine three corresponding values
result = zip(names, ages, marks)

for name, age, mark in result:
    print(name, age, mark)



# ---------------- Concept 4: zip() with Different Lengths ----------------

names = ["Aditya", "Rahul", "Aman"]
marks = [85, 90]

# zip() stops at the shortest iterable
result = list(zip(names, marks))

print("Result:", result)



# ---------------- Concept 5: zip() with Dictionary ----------------

names = ["Aditya", "Rahul", "Aman"]
marks = [85, 90, 78]

# Combine names and marks into key-value pairs
students = dict(zip(names, marks))

print("Students:", students)



# ---------------- Concept 6: Unzipping with zip() ----------------

names = ["Aditya", "Rahul", "Aman"]
marks = [85, 90, 78]

# Create pairs
students = list(zip(names, marks))

# Separate the pairs
names, marks = zip(*students)

print("Names:", names)
print("Marks:", marks)



# ---------------- Concept 7: zip() with enumerate() ----------------

names = ["Aditya", "Rahul", "Aman"]
marks = [85, 90, 78]

# Combine names and marks
students = zip(names, marks)

# Add index to each pair
for index, (name, mark) in enumerate(students):
    print(index, name, mark)