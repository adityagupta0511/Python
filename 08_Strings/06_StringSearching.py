# ---------------- Python String Searching ----------------

"""
Definition:
-----------
String Searching means finding a character, word, or substring inside
a String.

Python provides several methods for searching:

1. find()
2. index()
3. rfind()
4. rindex()
5. count()
6. in operator
7. not in operator

Important Points:
-----------------
1. find() returns the index or -1 if not found.
2. index() returns the index but raises ValueError if not found.
3. rfind() searches from the right side.
4. rindex() searches from the right side but raises ValueError if missing.
5. count() counts occurrences.
6. in and not in return True or False.

"""


# ---------------- Concept 1: find() ----------------

# Create a String
text = "Python Programming"

# Find the starting index of Programming
position = text.find("Programming")

# Display the position
print("Position:", position)



# ---------------- Concept 2: find() When Value Is Not Found ----------------

# Create a String
text = "Python Programming"

# Returns -1 when Java is not found
position = text.find("Java")

# Display the result
print("Position:", position)



# ---------------- Concept 3: find() with Starting Position ----------------

# Create a String
text = "Python Python Programming"

# Search starting from index 7
position = text.find("Python", 7)

# Display the position
print("Position:", position)



# ---------------- Concept 4: find() with Start and End Position ----------------

# Create a String
text = "Python Java Python C++"

# Search only within the given range
position = text.find("Python", 7, 20)

# Display the position
print("Position:", position)



# ---------------- Concept 5: index() ----------------

# Create a String
text = "Python Programming"

# Find the starting index
position = text.index("Programming")

# Display the position
print("Position:", position)



# ---------------- Concept 6: index() When Value Is Not Found ----------------

# Create a String
text = "Python Programming"

# Incorrect example
"""
position = text.index("Java")

index() raises ValueError because Java does not exist.
"""



# ---------------- Concept 7: Difference Between find() and index() ----------------

# Create a String
text = "Python Programming"

# find() returns -1 when value is missing
print("find():", text.find("Java"))

# index() example is kept commented
"""
print(text.index("Java"))
"""



# ---------------- Concept 8: rfind() ----------------

# Create a String
text = "Python Java Python C++ Python"

# Find the last occurrence from the right
position = text.rfind("Python")

# Display the position
print("Last Position:", position)



# ---------------- Concept 9: rindex() ----------------

# Create a String
text = "Python Java Python C++ Python"

# Find the last occurrence from the right
position = text.rindex("Python")

# Display the position
print("Last Position:", position)



# ---------------- Concept 10: rfind() When Value Is Not Found ----------------

# Create a String
text = "Python Programming"

# rfind() returns -1 when value is missing
position = text.rfind("Java")

# Display the result
print("Position:", position)



# ---------------- Concept 11: count() ----------------

# Create a String
text = "Python Java Python C++ Python"

# Count occurrences of Python
total = text.count("Python")

# Display the count
print("Python Count:", total)



# ---------------- Concept 12: count() with Substring ----------------

# Create a String
text = "banana"

# Count occurrences of ana
total = text.count("ana")

# Display the count
print("Count:", total)



# ---------------- Concept 13: Search Using in Operator ----------------

# Create a String
text = "Python Programming"

# Check whether Python exists
if "Python" in text:
    print("Python Found")
else:
    print("Python Not Found")



# ---------------- Concept 14: Search Using not in Operator ----------------

# Create a String
text = "Python Programming"

# Check whether Java does not exist
if "Java" not in text:
    print("Java Not Found")
else:
    print("Java Found")



# ---------------- Concept 15: Search for a Single Character ----------------

# Create a String
text = "Python"

# Find character o
position = text.find("o")

# Display the position
print("Position of o:", position)



# ---------------- Concept 16: Search Is Case-Sensitive ----------------

# Create a String
text = "Python Programming"

# Search lowercase python
position = text.find("python")

# Returns -1 because case is different
print("Position:", position)



# ---------------- Concept 17: Case-Insensitive Search ----------------

# Create a String
text = "Python Programming"

# Convert String to lowercase before searching
if "python" in text.lower():
    print("Python Found")



# ---------------- Concept 18: Find All Occurrences Using Loop ----------------

# Create a String
text = "Python Java Python C++ Python"

# Start searching from the beginning
start = 0

# Find the first occurrence
position = text.find("Python", start)

# Continue until no occurrence is found
while position != -1:

    # Display current position
    print("Found at Index:", position)

    # Move start after current occurrence
    start = position + 1

    # Find the next occurrence
    position = text.find("Python", start)



# ---------------- Concept 19: Check Username ----------------

# Store a username
username = "aditya123"

# Check whether aditya exists
if "aditya" in username:
    print("Username contains aditya")



# ---------------- Concept 20: Search Domain in Email ----------------

# Store an Email Address
email = "aditya@gmail.com"

# Check whether gmail exists in Email
if "gmail" in email:
    print("Gmail Account")



# ---------------- Concept 21: Search Word Using User Input ----------------

# Take a sentence from the user
text = input("Enter a sentence: ")

# Take the word to search
word = input("Enter a word to search: ")

# Find the word
position = text.find(word)

# Check whether the word exists
if position != -1:
    print("Word Found at Index:", position)
else:
    print("Word Not Found")



# ---------------- Concept 22: Real-Life Example - Password Check ----------------

# Store a password
password = "Python@123"

# Check for special character
if "@" in password:
    print("Password contains @")

# Check whether password contains a number
if any(character.isdigit() for character in password):
    print("Password contains a digit")