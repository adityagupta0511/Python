# ---------------- Python String Methods ----------------

"""
Definition:
-----------
String Methods are built-in functions used to perform operations on Strings.

Most String Methods return a new String because Strings are Immutable.

Common String Methods:
----------------------
1. upper()
2. lower()
3. title()
4. capitalize()
5. swapcase()
6. strip()
7. lstrip()
8. rstrip()
9. replace()
10. split()
11. join()
12. find()
13. index()
14. count()
15. startswith()
16. endswith()

Important Points:
-----------------
1. Strings are Immutable.
2. Most methods return a new String.
3. Some methods return Boolean values.
4. Some methods return numbers or Lists.
5. Method names are case-sensitive.

"""

# ---------------- Concept 1: upper() ----------------

# Create a String
text = "python programming"

# Convert all characters to uppercase
result = text.upper()

# Display results
print("Original:", text)
print("Uppercase:", result)



# ---------------- Concept 2: lower() ----------------

# Create a String
text = "PYTHON PROGRAMMING"

# Convert all characters to lowercase
result = text.lower()

# Display results
print("Original:", text)
print("Lowercase:", result)



# ---------------- Concept 3: title() ----------------

# Create a String
text = "python programming language"

# Capitalize the first letter of every word
result = text.title()

# Display the result
print(result)



# ---------------- Concept 4: capitalize() ----------------

# Create a String
text = "python programming"

# Capitalize only the first character
result = text.capitalize()

# Display the result
print(result)



# ---------------- Concept 5: swapcase() ----------------

# Create a String
text = "PyThOn"

# Swap uppercase and lowercase characters
result = text.swapcase()

# Display the result
print(result)



# ---------------- Concept 6: strip() ----------------

# Create a String with extra spaces
text = "   Python   "

# Remove spaces from both sides
result = text.strip()

# Display results
print("Original:", text)
print("Stripped:", result)



# ---------------- Concept 7: lstrip() ----------------

# Create a String with leading spaces
text = "   Python"

# Remove spaces from the left side
result = text.lstrip()

# Display the result
print(result)



# ---------------- Concept 8: rstrip() ----------------

# Create a String with trailing spaces
text = "Python   "

# Remove spaces from the right side
result = text.rstrip()

# Display the result
print(result)



# ---------------- Concept 9: replace() ----------------

# Create a String
text = "I like Java"

# Replace Java with Python
result = text.replace("Java", "Python")

# Display the result
print(result)



# ---------------- Concept 10: replace() with Multiple Occurrences ----------------

# Create a String
text = "apple apple apple"

# Replace all occurrences
result = text.replace("apple", "orange")

# Display the result
print(result)



# ---------------- Concept 11: split() ----------------

# Create a String
text = "Python Java C++"

# Split String into a List
result = text.split()

# Display the List
print(result)



# ---------------- Concept 12: split() Using Separator ----------------

# Create a String
text = "Python,Java,C++"

# Split using comma
result = text.split(",")

# Display the List
print(result)



# ---------------- Concept 13: join() ----------------

# Create a List
languages = ["Python", "Java", "C++"]

# Join List elements using a comma
result = ", ".join(languages)

# Display the String
print(result)



# ---------------- Concept 14: find() ----------------

# Create a String
text = "Python Programming"

# Find the position of Programming
position = text.find("Programming")

# Display the position
print(position)



# ---------------- Concept 15: find() When Value Does Not Exist ----------------

# Create a String
text = "Python Programming"

# Returns -1 if value is not found
position = text.find("Java")

# Display the result
print(position)



# ---------------- Concept 16: index() ----------------

# Create a String
text = "Python Programming"

# Find the position of Programming
position = text.index("Programming")

# Display the position
print(position)



# ---------------- Concept 17: Difference Between find() and index() ----------------

# Create a String
text = "Python Programming"

# find() returns -1 when value is missing
print(text.find("Java"))

# Incorrect index() example
"""
print(text.index("Java"))

index() raises ValueError if the value is not found.
"""



# ---------------- Concept 18: count() ----------------

# Create a String
text = "Python Python Java Python"

# Count occurrences of Python
result = text.count("Python")

# Display the count
print(result)



# ---------------- Concept 19: startswith() ----------------

# Create a String
text = "Python Programming"

# Check starting text
result = text.startswith("Python")

# Display Boolean result
print(result)



# ---------------- Concept 20: endswith() ----------------

# Create a String
text = "Python Programming"

# Check ending text
result = text.endswith("Programming")

# Display Boolean result
print(result)
