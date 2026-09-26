# ---------------- Python String Indexing ----------------

"""
Definition:
-----------
Indexing is used to access individual characters of a String.

Each character in a String has a position called an Index.

Python uses two types of Indexing:
1. Positive Indexing
2. Negative Indexing

Positive Indexing:
------------------
Starts from 0 and moves from left to right.

Example:
Python
012345

Negative Indexing:
------------------
Starts from -1 and moves from right to left.

Example:
Python
-6-5-4-3-2-1

Logic:
------
Step 1: Create a String.
Step 2: Every character gets an Index position.
Step 3: Use square brackets [] with an Index.
Step 4: Python returns the character at that position.

Syntax:
-------
string[index]

Important Points:
-----------------
1. String Indexing starts from 0.
2. Positive Indexing starts from the left.
3. Negative Indexing starts from the right.
4. The first character has Index 0.
5. The last character has Index -1.
6. Accessing an invalid Index causes an IndexError.

"""

# ---------------- Concept 1: Basic Positive Indexing ----------------

# Create a String
text = "Python"

# Access the first character
print(text[0])

# Access the second character
print(text[1])

# Access the last character using Positive Index
print(text[5])



# ---------------- Concept 2: Display All Characters Using Indexing ----------------

# Create a String
text = "Python"

# Access characters using Positive Indexes
print(text[0])
print(text[1])
print(text[2])
print(text[3])
print(text[4])
print(text[5])



# ---------------- Concept 3: Basic Negative Indexing ----------------

# Create a String
text = "Python"

# Access the last character
print(text[-1])

# Access the second last character
print(text[-2])

# Access the first character using Negative Index
print(text[-6])



# ---------------- Concept 4: Access Middle Characters ----------------

# Create a String
text = "Python"

# Access the middle characters
print(text[2])
print(text[3])



# ---------------- Concept 5: Indexing String with Spaces ----------------

# Create a String with spaces
text = "Hello World"

# Access the first character
print(text[0])

# Access the space character
print(text[5])

# Access the last character
print(text[-1])



# ---------------- Concept 6: Indexing String with Numbers ----------------

# Numbers inside quotes are characters
text = "Python123"

# Access a letter
print(text[0])

# Access a number
print(text[6])

# Access the last number
print(text[-1])



# ---------------- Concept 7: Store Indexed Character in Variable ----------------

# Create a String
text = "Python"

# Store the first character
first_character = text[0]

# Store the last character
last_character = text[-1]

# Display the characters
print("First Character:", first_character)
print("Last Character:", last_character)



# ---------------- Concept 8: Indexing with User Input ----------------

# Take String input from the user
text = input("Enter a word: ")

# Access the first character
print("First Character:", text[0])

# Access the last character
print("Last Character:", text[-1])



# ---------------- Concept 9: Find String Length Before Indexing ----------------

# Create a String
text = "Python"

# Find the total number of characters
length = len(text)

# Display the length
print("Length:", length)

# Access the last character safely
print("Last Character:", text[length - 1])



# ---------------- Concept 10: IndexError Example ----------------

# Create a String
text = "Python"

# Incorrect example
"""
print(text[10])

This produces an IndexError because Index 10
does not exist in the String.
"""



# ---------------- Concept 11: Strings Are Immutable ----------------

# Create a String
text = "Python"

# Incorrect example
"""
text[0] = "J"

This produces a TypeError because individual
characters of a String cannot be changed.
"""



# ---------------- Concept 12: Indexing Inside a Loop ----------------

# Create a String
text = "Python"

# Loop through all Index positions
for index in range(len(text)):

    # Access character using Index
    print("Index:", index, "Character:", text[index])



# ---------------- Concept 13: Reverse Access Using Negative Indexing ----------------

# Create a String
text = "Python"

# Access characters from right to left
for index in range(-1, -len(text) - 1, -1):

    # Display character using Negative Index
    print(text[index])



# ---------------- Concept 14: Real-Life Example - Username Characters ----------------

# Store a username
username = "Aditya123"

# Access the first character
print("First Character:", username[0])

# Access the last character
print("Last Character:", username[-1])

# Access a specific character
print("Fourth Character:", username[3])