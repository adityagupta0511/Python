# ---------------- Python Keywords ----------------

"""
Definition:
-----------
Keywords are reserved words in Python that have special meanings and purposes.
They cannot be used as variable names, function names, class names, or identifiers.

Python keywords are used to define the syntax and structure of Python programs.


Examples:
---------
Some commonly used Python keywords are:

if        else       elif       for        while
break     continue   pass       def        return
class     import     from       try        except
True      False      None       and        or
not       in         is         lambda     yield

Example:

if age >= 18:
    print("Eligible to Vote")

In the above example:
if is a Python keyword.


Logic:
------
Python keywords have predefined meanings.

When Python sees a keyword, it performs a specific operation based
on the purpose of that keyword.


Important Points:
-----------------
1. Keywords are reserved words in Python.
2. Keywords have predefined meanings.
3. Keywords cannot be used as variable names.
4. Keywords cannot be used as function names.
5. Python keywords are case-sensitive.
6. True, False, and None are keywords.
7. The number of keywords may change between Python versions.
8. The keyword module can be used to view Python keywords.

"""


# ---------------- Concept 1: View All Python Keywords ----------------

# Import the keyword module.
import keyword

# Display all Python keywords.
print("Python Keywords:")
print(keyword.kwlist)



# ---------------- Concept 2: if and else Keywords ----------------

age = 20

# Check whether age is greater than or equal to 18.
if age >= 18:
    print("Eligible to Vote")
else:
    print("Not Eligible to Vote")



# ---------------- Concept 3: for Keyword ----------------

# Repeat the loop for numbers from 1 to 3.
for number in range(1, 4):
    print("Number:", number)



# ---------------- Concept 4: True and False Keywords ----------------

is_student = True

# Check the Boolean value.
if is_student:
    print("The person is a Student")



# ---------------- Concept 5: None Keyword ----------------

# Store an empty value.
data = None

# Check whether data contains None.
if data is None:
    print("Data is Empty")

    

# ---------------- Concept 6: Keyword Cannot Be a Variable Name ----------------

"""
The following code is invalid:

if = 10

Python will produce a SyntaxError because if is a keyword.
"""

