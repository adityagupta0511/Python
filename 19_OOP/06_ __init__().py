# ---------------- __init__() ----------------

"""
Definition:
-----------
__init__() is a special method in Python classes.
It is automatically called when an object is created.
It is mainly used to initialize the object's instance attributes.

Syntax:
-------
class ClassName:

    def __init__(self, parameters):
        self.attribute = value

object_name = ClassName(arguments)

Examples:
---------
class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

student1 = Student("Aditya", 20)

Logic:
------
Step 1: Define a class.
Step 2: Define the __init__() method inside the class.
Step 3: Use self as the first parameter.
Step 4: Initialize instance attributes using self.
Step 5: Create an object.
Step 6: Python automatically calls __init__().

Important Points:
-----------------
1. __init__() is automatically called when an object is created.
2. self refers to the current object.
3. __init__() is mainly used to initialize instance attributes.
4. It can accept parameters.
5. Different objects can have different attribute values.
6. __init__() is commonly called the constructor in Python.
7. It is not normally called manually.
8. __init__() must be written with double underscores on both sides.
"""


# ---------------- Concept 1: Basic __init__() ----------------

class Student:

    # Initialize the object
    def __init__(self):
        print("Student object created")

# Create object
student1 = Student()



# ---------------- Concept 2: __init__() with Parameters ----------------

class Student:

    # Initialize student data
    def __init__(self, name, age):
        self.name = name
        self.age = age

# Create object
student1 = Student("Aditya", 20)

print(student1.name)
print(student1.age)



# ---------------- Concept 3: __init__() with Multiple Attributes ----------------

class Student:

    # Initialize multiple attributes
    def __init__(self, name, age, marks):
        self.name = name
        self.age = age
        self.marks = marks

# Create object
student1 = Student("Aditya", 20, 95.5)

print("Name:", student1.name)
print("Age:", student1.age)
print("Marks:", student1.marks)



# ---------------- Concept 4: __init__() Runs Automatically ----------------

class Student:

    # This runs automatically
    def __init__(self):
        print("__init__() was called")

print("Before object creation")

# Creating object automatically calls __init__()
student1 = Student()

print("After object creation")



# ---------------- Concept 5: self in __init__() ----------------

class Student:

    # self represents the current object
    def __init__(self, name):
        self.name = name

student1 = Student("Aditya")
student2 = Student("Rahul")

print(student1.name)
print(student2.name)



# ---------------- Concept 6: Different Objects, Different Values ----------------

class Student:

    # Initialize object-specific data
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

# Create objects with different values
student1 = Student("Aditya", 95)
student2 = Student("Rahul", 85)

print(student1.name, student1.marks)
print(student2.name, student2.marks)



# ---------------- Concept 7: __init__() with Default Values ----------------

class Student:

    # Set default values
    def __init__(self, name="Unknown", age=0):
        self.name = name
        self.age = age

# Use default values
student1 = Student()

# Provide custom values
student2 = Student("Aditya", 20)

print(student1.name, student1.age)
print(student2.name, student2.age)



# ---------------- Concept 8: __init__() with Methods ----------------

class Student:

    # Initialize student data
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    # Display student information
    def display(self):
        print("Name:", self.name)
        print("Marks:", self.marks)

    # Check passing status
    def is_pass(self):
        return self.marks >= 40

# __init__() initializes the object
student1 = Student("Aditya", 95)

# Call methods
student1.display()

print("Pass:", student1.is_pass())



# ---------------- Concept 9: __init__() with User Input ----------------

class Student:

    # Initialize data from input
    def __init__(self, name, age):
        self.name = name
        self.age = age

# Take input
name = input("Enter student name: ")
age = int(input("Enter student age: "))

# Create object
student1 = Student(name, age)

print("Name:", student1.name)
print("Age:", student1.age)



# ---------------- Concept 10: __init__() Initializes Object State ----------------

class BankAccount:

    # Initialize account state
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    # Add money to account
    def deposit(self, amount):
        self.balance += amount

# Create account object
account = BankAccount("Aditya", 1000)

print("Owner:", account.owner)
print("Balance:", account.balance)

# Change object state
account.deposit(500)

print("Updated Balance:", account.balance)