# ---------------- Python String Slicing ----------------

"""
Definition:
-----------
Slicing is used to extract a part (substring) of a String.

Syntax:
-------
string[start:stop:step]

start:
------
Starting index (included).

stop:
-----
Ending index (not included).

step:
-----
Number of positions to move (default is 1).

Example:
--------
text = "Python"

text[0:3]  -> "Pyt"
text[2:5]  -> "tho"

Important Points:
-----------------
1. The start index is included.
2. The stop index is excluded.
3. Default start is 0.
4. Default stop is the end of the String.
5. Default step is 1.
6. Negative indexes can also be used.
7. A negative step can reverse a String.

"""


# ---------------- Concept 1: Basic Slicing ----------------

# Create a String
text = "Python"

# Extract characters from index 0 to 2
print(text[0:3])



# ---------------- Concept 2: Start and Stop Index ----------------

# Create a String
text = "Programming"

# Start from index 0 and stop before index 7
print(text[0:7])

# Start from index 3 and stop before index 8
print(text[3:8])



# ---------------- Concept 3: Default Start Index ----------------

# Create a String
text = "Python"

# Start automatically from index 0
print(text[:3])



# ---------------- Concept 4: Default Stop Index ----------------

# Create a String
text = "Python"

# Continue from index 2 until the end
print(text[2:])



# ---------------- Concept 5: Copy Entire String ----------------

# Create a String
text = "Python"

# Slice the complete String
print(text[:])



# ---------------- Concept 6: Slicing with Step ----------------

# Create a String
text = "Python"

# Select every second character
print(text[::2])



# ---------------- Concept 7: Slicing with Different Step ----------------

# Create a String
text = "Programming"

# Select every third character
print(text[::3])



# ---------------- Concept 8: Start, Stop, and Step ----------------

# Create a String
text = "Programming"

# Start at index 1, stop before 10, move by 2
print(text[1:10:2])



# ---------------- Concept 9: Negative Index Slicing ----------------

# Create a String
text = "Python"

# Extract characters using Negative Indexes
print(text[-4:-1])



# ---------------- Concept 10: Slice from Beginning Using Negative Index ----------------

# Create a String
text = "Python"

# Extract all characters except the last two
print(text[:-2])



# ---------------- Concept 11: Slice Until End Using Negative Index ----------------

# Create a String
text = "Python"

# Extract the last three characters
print(text[-3:])



# ---------------- Concept 12: Reverse a String ----------------

# Create a String
text = "Python"

# Use -1 step to reverse the String
print(text[::-1])



# ---------------- Concept 13: Reverse Part of a String ----------------

# Create a String
text = "Programming"

# Extract and reverse selected characters
print(text[8:2:-1])



# ---------------- Concept 14: Slicing with User Input ----------------

# Take a String from the user
text = input("Enter a word: ")

# Extract the first three characters
print("First Three:", text[:3])

# Extract the last three characters
print("Last Three:", text[-3:])



# ---------------- Concept 15: Remove First Character ----------------

# Create a String
text = "Python"

# Extract everything except the first character
print(text[1:])



# ---------------- Concept 16: Remove Last Character ----------------

# Create a String
text = "Python"

# Extract everything except the last character
print(text[:-1])



# ---------------- Concept 17: Extract First Half ----------------

# Create a String
text = "Python"

# Calculate the middle index
middle = len(text) // 2

# Extract the first half
print(text[:middle])



# ---------------- Concept 18: Extract Second Half ----------------

# Create a String
text = "Python"

# Calculate the middle index
middle = len(text) // 2

# Extract the second half
print(text[middle:])



# ---------------- Concept 19: Extract Username from Email ----------------

# Store an Email Address
email = "aditya@gmail.com"

# Find the position of @
at_index = email.index("@")

# Extract username before @
username = email[:at_index]

# Display username
print("Username:", username)



# ---------------- Concept 20: Real-Life Example - Mask Phone Number ----------------

# Store a phone number
phone = "9876543210"

# Keep first two digits
first_part = phone[:2]

# Keep last two digits
last_part = phone[-2:]

# Create masked number
masked_phone = first_part + "******" + last_part

# Display masked phone number
print("Masked Phone:", masked_phone)