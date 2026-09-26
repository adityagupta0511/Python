# ---------------- Python Membership Operators ----------------

"""
Definition:
-----------
Membership Operators are used to check whether a value exists in a sequence
or collection.

Python provides two Membership Operators:

in      -> Returns True if the value exists.
not in  -> Returns True if the value does not exist.

Membership Operators can be used with:
- Strings
- Lists
- Tuples
- Sets
- Dictionaries

Syntax:
-------
value in collection
value not in collection

Example:
name = "Aditya"
print("A" in name)

Logic:
------
Step 1: Create a collection or sequence.
Step 2: Select a value to search.
Step 3: Use in or not in.
Step 4: Python returns True or False.

Important Points:
-----------------
1. in checks whether a value exists in a collection.
2. not in checks whether a value does not exist.
3. The result is always True or False.
4. Membership Operators work with Strings, Lists, Tuples, Sets, and Dictionaries.
5. For Dictionaries, membership checks Keys by default.

"""

# ---------------- Concept 1: Using in with String ----------------

# Store a String
name = "Aditya"

# Check whether A exists in the String
print("A" in name)

# Check whether Python exists in the String
print("Python" in name)



# ---------------- Concept 2: Using not in with String ----------------

# Store a String
name = "Aditya"

# Check whether Python does not exist
print("Python" not in name)

# Check whether A does not exist
print("A" not in name)



# ---------------- Concept 3: Using in with List ----------------

# Create a List
numbers = [10, 20, 30, 40, 50]

# Check whether 30 exists
print(30 in numbers)

# Check whether 100 exists
print(100 in numbers)



# ---------------- Concept 4: Using not in with List ----------------

# Create a List
numbers = [10, 20, 30, 40, 50]

# Check whether 100 does not exist
print(100 not in numbers)

# Check whether 20 does not exist
print(20 not in numbers)



# ---------------- Concept 5: Using in with Tuple ----------------

# Create a Tuple
colors = ("Red", "Green", "Blue")

# Check whether Green exists
print("Green" in colors)

# Check whether Yellow exists
print("Yellow" in colors)



# ---------------- Concept 6: Using in with Set ----------------

# Create a Set
numbers = {10, 20, 30, 40}

# Check whether 20 exists
print(20 in numbers)

# Check whether 100 exists
print(100 in numbers)



# ---------------- Concept 7: Using in with Dictionary ----------------

# Create a Dictionary
student = {
    "name": "Aditya",
    "age": 20,
    "city": "Lucknow"
}

# Check whether name exists as a Key
print("name" in student)

# Check whether marks exists as a Key
print("marks" in student)



# ---------------- Concept 8: Checking Dictionary Values ----------------

# Create a Dictionary
student = {
    "name": "Aditya",
    "age": 20
}

# Check whether Aditya exists in Dictionary Values
print("Aditya" in student.values())

# Check whether Lucknow exists in Dictionary Values
print("Lucknow" in student.values())



# ---------------- Concept 9: Checking Dictionary Keys ----------------

# Create a Dictionary
student = {
    "name": "Aditya",
    "age": 20
}

# Check whether name exists in Dictionary Keys
print("name" in student.keys())

# Check whether city does not exist in Dictionary Keys
print("city" not in student.keys())



# ---------------- Concept 10: Membership Operator with User Input ----------------

# Create a List
languages = ["Python", "Java", "C++", "JavaScript"]

# Take language input from the user
language = input("Enter a programming language: ")

# Check whether the language exists
print("Language Available:", language in languages)



# ---------------- Concept 11: Real-Life Example ----------------

# Create a List of allowed users
allowed_users = ["Aditya", "Rahul", "Aman"]

# Store current user
user = "Aditya"

# Check whether user is allowed
print("Access Allowed:", user in allowed_users)



# ---------------- Concept 12: Using not in for Access Check ----------------

# Create a List of blocked users
blocked_users = ["User1", "User2", "User3"]

# Store current user
user = "Aditya"

# Check whether user is not blocked
print("Access Allowed:", user not in blocked_users)