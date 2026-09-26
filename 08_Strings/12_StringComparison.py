# ---------------- Python String Comparison ----------------

"""
Definition:
-----------
String Comparison is used to compare two or more Strings.

Python compares Strings using comparison operators:

1. ==  Equal to
2. !=  Not equal to
3. <   Less than
4. >   Greater than
5. <=  Less than or equal to
6. >=  Greater than or equal to

String comparison is case-sensitive and is generally based on the
Unicode values of characters.

Important Points:
-----------------
1. == checks whether String values are equal.
2. != checks whether String values are different.
3. String comparison is case-sensitive.
4. Uppercase and lowercase letters have different Unicode values.
5. < and > compare Strings lexicographically.
6. Use lower() or casefold() for case-insensitive comparisons.

"""


# ---------------- Concept 1: Equal Strings Using == ----------------

# Create two Strings
text1 = "Python"
text2 = "Python"

# Compare both Strings
print(text1 == text2)



# ---------------- Concept 2: Different Strings Using == ----------------

# Create two Strings
text1 = "Python"
text2 = "Java"

# Compare both Strings
print(text1 == text2)



# ---------------- Concept 3: Not Equal Using != ----------------

# Create two Strings
text1 = "Python"
text2 = "Java"

# Check whether Strings are different
print(text1 != text2)



# ---------------- Concept 4: Case-Sensitive Comparison ----------------

# Create two Strings with different cases
text1 = "Python"
text2 = "python"

# Strings are different because comparison is case-sensitive
print(text1 == text2)



# ---------------- Concept 5: Case-Insensitive Comparison Using lower() ----------------

# Create two Strings
text1 = "Python"
text2 = "python"

# Convert both Strings to lowercase before comparing
print(text1.lower() == text2.lower())



# ---------------- Concept 6: Case-Insensitive Comparison Using casefold() ----------------

# Create two Strings
text1 = "PYTHON"
text2 = "python"

# casefold() provides stronger case-insensitive comparison
print(text1.casefold() == text2.casefold())



# ---------------- Concept 7: Less Than Comparison ----------------

# Create two Strings
text1 = "Apple"
text2 = "Banana"

# Compare Strings alphabetically
print(text1 < text2)



# ---------------- Concept 8: Greater Than Comparison ----------------

# Create two Strings
text1 = "Python"
text2 = "Java"

# Compare Strings lexicographically
print(text1 > text2)



# ---------------- Concept 9: Less Than or Equal To ----------------

# Create two Strings
text1 = "Python"
text2 = "Python"

# Compare Strings
print(text1 <= text2)



# ---------------- Concept 10: Greater Than or Equal To ----------------

# Create two Strings
text1 = "Python"
text2 = "Python"

# Compare Strings
print(text1 >= text2)



# ---------------- Concept 11: Compare Based on First Different Character ----------------

# Create two Strings
text1 = "Apple"
text2 = "Application"

# Compare Strings character by character
print(text1 < text2)



# ---------------- Concept 12: Compare Strings of Different Lengths ----------------

# Create two Strings
text1 = "Python"
text2 = "PythonProgramming"

# The shorter matching prefix comes first
print(text1 < text2)



# ---------------- Concept 13: Compare Uppercase and Lowercase ----------------

# Create two Strings
text1 = "apple"
text2 = "Apple"

# Unicode values affect the comparison
print(text1 > text2)



# ---------------- Concept 14: Compare User Input ----------------

# Take first input from the user
password = input("Enter password: ")

# Store the correct password
correct_password = "Python123"

# Compare passwords
if password == correct_password:
    print("Login Successful")
else:
    print("Incorrect Password")



# ---------------- Concept 15: Compare Names ----------------

# Store two names
name1 = "Aditya"
name2 = "Aditya"

# Check whether names are equal
if name1 == name2:
    print("Names are Same")
else:
    print("Names are Different")



# ---------------- Concept 16: Check Username Ignoring Case ----------------

# Take username input
username = input("Enter username: ")

# Store the correct username
correct_username = "Aditya"

# Compare usernames ignoring case
if username.lower() == correct_username.lower():
    print("Username Matched")
else:
    print("Username Does Not Match")



# ---------------- Concept 17: Compare Email Addresses ----------------

# Store two Email addresses
email1 = "Aditya@gmail.com"
email2 = "aditya@gmail.com"

# Convert both Emails to lowercase before comparison
if email1.lower() == email2.lower():
    print("Email Addresses Match")
else:
    print("Email Addresses Do Not Match")



# ---------------- Concept 18: Compare Strings Using in ----------------

# Create a String
text = "Python Programming"

# Check whether Python exists in the String
if "Python" in text:
    print("Python Found")



# ---------------- Concept 19: Real-Life Example - Confirm Password ----------------

# Take password input
password = input("Enter password: ")

# Take confirmation password
confirm_password = input("Confirm password: ")

# Compare both passwords
if password == confirm_password:
    print("Passwords Match")
else:
    print("Passwords Do Not Match")



# ---------------- Concept 20: Real-Life Example - Compare Answers ----------------

# Store the correct answer
correct_answer = "Python"

# Take answer from the user
user_answer = input("What is your favorite programming language? ")

# Compare answers ignoring uppercase and lowercase
if user_answer.strip().casefold() == correct_answer.casefold():
    print("Correct Answer")
else:
    print("Different Answer")