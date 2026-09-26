# ---------------- Python Data Types ----------------

"""
Definition:
-----------
Data Types define the type of value stored in a variable.

Python automatically identifies the data type based on the value assigned
to a variable.

Example:
name = "Aditya"
age = 20
marks = 95.5

Python identifies:
name  -> String (str)
age   -> Integer (int)
marks -> Float (float)


Main Python Data Types:
-----------------------

1. Numeric Types
   - int
   - float
   - complex

2. Text Type
   - str

3. Boolean Type
   - bool

4. Sequence Types
   - list
   - tuple
   - range

5. Set Types
   - set
   - frozenset

6. Mapping Type
   - dict

7. Binary Types
   - bytes
   - bytearray

8. None Type
   - NoneType


Logic:
------
Step 1: Create a variable.
Step 2: Assign a value to the variable.
Step 3: Python automatically identifies the data type.
Step 4: Use type() to check the data type.

Example:
age = 20

Python identifies:
age -> int


Syntax:
-------
variable_name = value

Check Data Type:
type(variable_name)


Examples:
---------

age = 20
price = 99.99
name = "Aditya"
is_student = True


Important Points:
-----------------
1. Python is a dynamically typed language.
2. Python automatically identifies the data type of a value.
3. The type() function is used to check the data type.
4. Different variables can store different types of values.
5. Some data types are mutable, while others are immutable.
6. Understanding data types is important for Python programming,
   Data Science, AI, and Machine Learning.

"""


# ---------------- Concept 1: Integer (int) ----------------

# Integer stores whole numbers
age = 20
year = 2026
negative_number = -50

print("Age:", age)
print("Age Type:", type(age))

print("Year:", year)
print("Year Type:", type(year))

print("Negative Number:", negative_number)
print("Negative Number Type:", type(negative_number))



# ---------------- Concept 2: Float (float) ----------------

# Float stores decimal numbers
marks = 95.5
price = 99.99
temperature = -10.5

print("\nMarks:", marks)
print("Marks Type:", type(marks))

print("Price:", price)
print("Price Type:", type(price))

print("Temperature:", temperature)
print("Temperature Type:", type(temperature))



# ---------------- Concept 3: Complex Number (complex) ----------------

# Complex numbers contain a real and imaginary part
number = 5 + 3j

print("\nComplex Number:", number)
print("Complex Number Type:", type(number))



# ---------------- Concept 4: String (str) ----------------

# String stores text
name = "Aditya"
city = 'Lucknow'

print("\nName:", name)
print("Name Type:", type(name))

print("City:", city)
print("City Type:", type(city))



# ---------------- Concept 5: Boolean (bool) ----------------

# Boolean stores True or False values
is_student = True
is_working = False

print("\nIs Student:", is_student)
print("Is Student Type:", type(is_student))

print("Is Working:", is_working)
print("Is Working Type:", type(is_working))



# ---------------- Concept 6: List (list) ----------------

# List stores multiple values and is mutable
numbers = [10, 20, 30, 40]
names = ["Aditya", "Rahul", "Aman"]

print("\nNumbers:", numbers)
print("Numbers Type:", type(numbers))

print("Names:", names)
print("Names Type:", type(names))



# ---------------- Concept 7: Tuple (tuple) ----------------

# Tuple stores multiple values and is immutable
coordinates = (10, 20)
student = ("Aditya", 20, "Lucknow")

print("\nCoordinates:", coordinates)
print("Coordinates Type:", type(coordinates))

print("Student:", student)
print("Student Type:", type(student))



# ---------------- Concept 8: Set (set) ----------------

# Set stores unique values
numbers_set = {10, 20, 30, 40}

print("\nSet:", numbers_set)
print("Set Type:", type(numbers_set))



# ---------------- Concept 9: Dictionary (dict) ----------------

# Dictionary stores data in Key-Value pairs
student_data = {
    "name": "Aditya",
    "age": 20,
    "city": "Lucknow"
}

print("\nStudent Data:", student_data)
print("Student Data Type:", type(student_data))



# ---------------- Concept 10: Range (range) ----------------

# Range represents a sequence of numbers
numbers_range = range(1, 6)

print("\nRange:", numbers_range)
print("Range Type:", type(numbers_range))

print("Range Values:", list(numbers_range))



# ---------------- Concept 11: NoneType ----------------

# None represents the absence of a value
data = None

print("\nData:", data)
print("Data Type:", type(data))



# ---------------- Concept 12: Bytes (bytes) ----------------

# Bytes stores immutable binary data
data_bytes = b"Python"

print("\nBytes:", data_bytes)
print("Bytes Type:", type(data_bytes))



# ---------------- Concept 13: Bytearray (bytearray) ----------------

# Bytearray stores mutable binary data
data_bytearray = bytearray(b"Python")

print("\nBytearray:", data_bytearray)
print("Bytearray Type:", type(data_bytearray))



# ---------------- Concept 14: Frozenset (frozenset) ----------------

# Frozenset is an immutable version of a Set
numbers_frozenset = frozenset({10, 20, 30, 40})

print("\nFrozenset:", numbers_frozenset)
print("Frozenset Type:", type(numbers_frozenset))



# ---------------- Concept 15: Checking Multiple Data Types ----------------

# Store different types of values
name = "Aditya"
age = 20
marks = 95.5
is_student = True
numbers = [10, 20, 30]

print("\nName:", name, type(name))
print("Age:", age, type(age))
print("Marks:", marks, type(marks))
print("Student:", is_student, type(is_student))
print("Numbers:", numbers, type(numbers))

