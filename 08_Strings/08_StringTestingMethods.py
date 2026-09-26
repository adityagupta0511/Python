# ---------------- Python String Testing Methods ----------------

"""
Definition:
-----------
String Testing Methods are used to check the type or content of characters
inside a String.

These methods return either:
True  -> Condition is satisfied
False -> Condition is not satisfied

Common String Testing Methods:
------------------------------
1. isalpha()
2. isdigit()
3. isalnum()
4. isspace()
5. islower()
6. isupper()
7. istitle()
8. isdecimal()
9. isnumeric()
10. isidentifier()

"""

# ---------------- Concept 1: isalpha() ----------------

# Create a String containing only letters
text = "Python"

# Check whether all characters are letters
print(text.isalpha())



# ---------------- Concept 2: isalpha() with Numbers ----------------

# Create a String with letters and numbers
text = "Python123"

# Returns False because numbers are present
print(text.isalpha())



# ---------------- Concept 3: isdigit() ----------------

# Create a String containing digits
text = "12345"

# Check whether all characters are digits
print(text.isdigit())



# ---------------- Concept 4: isdigit() with Letters ----------------

# Create a String with letters and digits
text = "123Python"

# Returns False because letters are present
print(text.isdigit())



# ---------------- Concept 5: isalnum() ----------------

# Create a String with letters and numbers
text = "Python123"

# Check whether all characters are alphanumeric
print(text.isalnum())



# ---------------- Concept 6: isalnum() with Special Character ----------------

# Create a String with a special character
text = "Python@123"

# Returns False because @ is not alphanumeric
print(text.isalnum())



# ---------------- Concept 7: isspace() ----------------

# Create a String containing only spaces
text = "   "

# Check whether all characters are whitespace
print(text.isspace())



# ---------------- Concept 8: isspace() with Text ----------------

# Create a String containing spaces and letters
text = "Hello World"

# Returns False because letters are present
print(text.isspace())



# ---------------- Concept 9: islower() ----------------

# Create a lowercase String
text = "python"

# Check whether all letters are lowercase
print(text.islower())



# ---------------- Concept 10: islower() with Mixed Case ----------------

# Create a mixed-case String
text = "Python"

# Returns False because P is uppercase
print(text.islower())



# ---------------- Concept 11: isupper() ----------------

# Create an uppercase String
text = "PYTHON"

# Check whether all letters are uppercase
print(text.isupper())



# ---------------- Concept 12: isupper() with Mixed Case ----------------

# Create a mixed-case String
text = "Python"

# Returns False because remaining letters are lowercase
print(text.isupper())



# ---------------- Concept 13: istitle() ----------------

# Create a Title Case String
text = "Python Programming"

# Check whether each word follows Title Case
print(text.istitle())



# ---------------- Concept 14: istitle() with Lowercase ----------------

# Create a lowercase String
text = "python programming"

# Returns False because words are not Title Case
print(text.istitle())



# ---------------- Concept 15: isdecimal() ----------------

# Create a String containing decimal digits
text = "12345"

# Check whether all characters are decimal digits
print(text.isdecimal())



# ---------------- Concept 16: isdecimal() with Decimal Point ----------------

# Create a String with a decimal point
text = "12.5"

# Returns False because . is not a decimal digit
print(text.isdecimal())



# ---------------- Concept 17: isnumeric() ----------------

# Create a String containing numeric characters
text = "12345"

# Check whether all characters are numeric
print(text.isnumeric())



# ---------------- Concept 18: Difference Between isdigit() and isnumeric() ----------------

# Create a String containing a numeric symbol
text = "²"

# Check digit method
print("isdigit():", text.isdigit())

# Check numeric method
print("isnumeric():", text.isnumeric())



# ---------------- Concept 19: isidentifier() ----------------

# Create a valid variable name
text = "student_name"

# Check whether it is a valid identifier
print(text.isidentifier())



# ---------------- Concept 20: Invalid Identifier ----------------

# Create an invalid variable name
text = "student-name"

# Returns False because - is not allowed
print(text.isidentifier())



# ---------------- Concept 21: Identifier Starting with Number ----------------

# Create an invalid identifier
text = "123student"

# Returns False because identifiers cannot start with a number
print(text.isidentifier())



# ---------------- Concept 22: Check Empty String ----------------

# Create an Empty String
text = ""

# Check whether the String is empty
print(text == "")



# ---------------- Concept 23: Check Whether Input Contains Only Letters ----------------

# Take input from the user
name = input("Enter your name: ")

# Check whether input contains only letters
if name.isalpha():
    print("Valid Name")
else:
    print("Name should contain only letters")



# ---------------- Concept 24: Check Whether Input Contains Only Digits ----------------

# Take input from the user
number = input("Enter a number: ")

# Check whether input contains only digits
if number.isdigit():
    print("Valid Number")
else:
    print("Invalid Number")



# ---------------- Concept 25: Check Username ----------------

# Take username from the user
username = input("Enter username: ")

# Check whether username contains only letters and numbers
if username.isalnum():
    print("Valid Username")
else:
    print("Username should contain only letters and numbers")



# ---------------- Concept 26: Password Case Testing ----------------

# Store a password
password = "PYTHON123"

# Check whether password is completely uppercase
if password.isupper():
    print("Password is Uppercase")



# ---------------- Concept 27: Real-Life Example - Validate Student Name ----------------

# Take student name from the user
name = input("Enter student name: ")

# Remove extra spaces
name = name.strip()

# Check whether the name contains only letters
if name.isalpha():
    print("Valid Student Name")
else:
    print("Invalid Student Name")