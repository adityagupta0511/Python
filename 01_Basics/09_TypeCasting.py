# ---------------- Python Type Casting ----------------

"""
Definition:
-----------
Type Casting means converting a value from one data type to another data type.
Python provides built-in functions to perform type conversion.

Main Type Casting Functions:
----------------------------

int()   -> Converts a value into an Integer
float() -> Converts a value into a Float
str()   -> Converts a value into a String
bool()  -> Converts a value into a Boolean
list()  -> Converts a value into a List
tuple() -> Converts a value into a Tuple
set()   -> Converts a value into a Set


Types of Type Casting:
----------------------

1. Implicit Type Casting
   Python automatically converts one data type into another data type.

2. Explicit Type Casting
   The programmer manually converts one data type into another data type.


Logic:
------
Step 1: Create a variable with a value.
Step 2: Check its current data type.
Step 3: Use a type casting function.
Step 4: The value is converted into another data type.
Step 5: Check the new data type.


Syntax:
-------

# Convert to Integer
int(value)

# Convert to Float
float(value)

# Convert to String
str(value)

# Convert to Boolean
bool(value)


int   ─────► float ─────► str
  │                       │
  └──────────► bool ◄─────┘


list  ◄──────►  tuple
  ▲                ▲
  │                │
  └──────> set <───┘

Examples:
---------

age = "20"
new_age = int(age)

Important Points:
-----------------
1. Type Casting converts one data type into another data type.
2. Python supports both Implicit and Explicit Type Casting.
3. int(), float(), str(), and bool() are commonly used functions.
4. Not every data type can be converted into another data type.
5. Invalid conversions can produce a ValueError.
6. Type Casting is commonly used when taking input from users.

"""


# ---------------- Concept 1: Implicit Type Casting ----------------

# Integer value
number1 = 10

# Float value
number2 = 20.5

# Python automatically converts the result into Float
result = number1 + number2

print("Number 1:", number1, type(number1))
print("Number 2:", number2, type(number2))
print("Result:", result, type(result))



# ---------------- Concept 2: Converting Integer to Float ----------------

number = 10

# Convert Integer into Float
converted_number = float(number)

print("\nOriginal Value:", number, type(number))
print("Converted Value:", converted_number, type(converted_number))



# ---------------- Concept 3: Converting Float to Integer ----------------

price = 99.99

# Convert Float into Integer
converted_price = int(price)

print("\nOriginal Value:", price, type(price))
print("Converted Value:", converted_price, type(converted_price))



# ---------------- Concept 4: Converting String to Integer ----------------

age = "20"

# Convert String into Integer
converted_age = int(age)

print("\nOriginal Value:", age, type(age))
print("Converted Value:", converted_age, type(converted_age))



# ---------------- Concept 5: Converting String to Float ----------------

marks = "95.5"

# Convert String into Float
converted_marks = float(marks)

print("\nOriginal Value:", marks, type(marks))
print("Converted Value:", converted_marks, type(converted_marks))



# ---------------- Concept 6: Converting Integer to String ----------------

number = 100

# Convert Integer into String
converted_number = str(number)

print("\nOriginal Value:", number, type(number))
print("Converted Value:", converted_number, type(converted_number))



# ---------------- Concept 7: Converting Float to String ----------------

price = 99.99

# Convert Float into String
converted_price = str(price)

print("\nOriginal Value:", price, type(price))
print("Converted Value:", converted_price, type(converted_price))



# ---------------- Concept 8: Converting Values to Boolean ----------------

number = 10
zero = 0
text = "Python"
empty_text = ""

print("\nNumber:", number, "Boolean:", bool(number))
print("Zero:", zero, "Boolean:", bool(zero))
print("Text:", text, "Boolean:", bool(text))
print("Empty Text:", empty_text, "Boolean:", bool(empty_text))



# ---------------- Concept 9: Converting List to Tuple ----------------

numbers = [10, 20, 30]

# Convert List into Tuple
converted_numbers = tuple(numbers)

print("\nOriginal List:", numbers, type(numbers))
print("Converted Tuple:", converted_numbers, type(converted_numbers))



# ---------------- Concept 10: Converting Tuple to List ----------------

numbers = (10, 20, 30)

# Convert Tuple into List
converted_numbers = list(numbers)

print("\nOriginal Tuple:", numbers, type(numbers))
print("Converted List:", converted_numbers, type(converted_numbers))



# ---------------- Concept 11: Converting List to Set ----------------

numbers = [10, 20, 20, 30, 30, 40]

# Convert List into Set
converted_numbers = set(numbers)

print("\nOriginal List:", numbers, type(numbers))
print("Converted Set:", converted_numbers, type(converted_numbers))



# ---------------- Concept 12: Type Casting User Input ----------------

# input() always returns data as a String

age = "20"

print("\nBefore Type Casting:")
print("Age:", age, type(age))

# Convert String input into Integer
age = int(age)

print("After Type Casting:")
print("Age:", age, type(age))



# ---------------- Concept 13: Float to Integer Removes Decimal Part ----------------

number = 99.99

converted_number = int(number)

print("\nOriginal Number:", number)
print("Converted Integer:", converted_number)




# -------- Concept 14: Checking Data Types Before and After Type Casting ----------------

value = "100"

print("\nBefore Conversion:")
print("Value:", value, type(value))

value = int(value)

print("After Conversion:")
print("Value:", value, type(value))

