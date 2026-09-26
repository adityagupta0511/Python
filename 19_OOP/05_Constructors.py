# ---------------- Constructors ----------------

"""
Definition:
-----------
A constructor is a special method that is automatically called when an object is created.
In Python, __init__() is commonly used as the constructor to initialize an object's attributes.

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
Step 3: Pass self as the first parameter.
Step 4: Initialize object attributes inside __init__().
Step 5: Create an object.
Step 6: Python automatically calls __init__() during object creation.

Important Points:
-----------------
1. __init__() is automatically called when an object is created.
2. self refers to the current object.
3. __init__() is mainly used to initialize instance attributes.
4. A constructor can accept parameters.
5. Different objects can receive different values.
6. __init__() does not need to be called manually in normal usage.
7. A class can have default parameter values in its constructor.
8. Constructors are important for initializing objects.
"""


# ---------------- Concept 1: Basic Constructor ----------------

class Student:

    # Constructor
    def __init__(self):
        print("Student object created")

# Create object
student1 = Student()



# ---------------- Concept 2: Constructor with Parameters ----------------

class Student:

    # Initialize object data
    def __init__(self, name, age):
        self.name = name
        self.age = age

# Create object with values
student1 = Student("Aditya", 20)

print(student1.name)
print(student1.age)



# ---------------- Concept 3: Constructor with Multiple Attributes ----------------

class Student:

    # Initialize multiple attributes
    def __init__(self, name, age, marks):
        self.name = name
        self.age = age
        self.marks = marks

student1 = Student("Aditya", 20, 95.5)

print("Name:", student1.name)
print("Age:", student1.age)
print("Marks:", student1.marks)



# ---------------- Concept 4: Different Objects with Different Values ----------------

class Student:

    # Initialize object attributes
    def __init__(self, name, age):
        self.name = name
        self.age = age

# Create objects with different data
student1 = Student("Aditya", 20)
student2 = Student("Rahul", 21)

print(student1.name, student1.age)
print(student2.name, student2.age)



# ---------------- Concept 5: Constructor with Default Values ----------------

class Student:

    # Use default values
    def __init__(self, name="Unknown", age=0):
        self.name = name
        self.age = age

# Use default values
student1 = Student()

# Provide custom values
student2 = Student("Aditya", 20)

print(student1.name, student1.age)
print(student2.name, student2.age)



# ---------------- Concept 6: Constructor with Methods ----------------

class Student:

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

# Constructor initializes the object
student1 = Student("Aditya", 95)

# Call methods
student1.display()
print("Pass:", student1.is_pass())



# ---------------- Concept 7: Constructor Initializes Object State ----------------

class BankAccount:

    # Initialize account state
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    # Add money to account
    def deposit(self, amount):
        self.balance += amount

account = BankAccount("Aditya", 1000)

print("Owner:", account.owner)
print("Balance:", account.balance)

account.deposit(500)

print("Updated Balance:", account.balance)



# ---------------- Concept 8: Constructor and self ----------------

class Student:

    # self represents the current object
    def __init__(self, name):
        self.name = name

student1 = Student("Aditya")
student2 = Student("Rahul")

print(student1.name)
print(student2.name)



# ---------------- Concept 9: Constructor with Input ----------------

class Student:

    # Initialize student data
    def __init__(self, name, age):
        self.name = name
        self.age = age

# Take input from user
name = input("Enter student name: ")
age = int(input("Enter student age: "))

# Create object using input
student1 = Student(name, age)

print("Name:", student1.name)
print("Age:", student1.age)



# ---------------- Concept 10: Constructor with Validation ----------------

class Student:

    # Validate marks during initialization
    def __init__(self, name, marks):
        self.name = name

        if 0 <= marks <= 100:
            self.marks = marks
        else:
            self.marks = 0

student1 = Student("Aditya", 95)
student2 = Student("Rahul", 120)

print(student1.name, student1.marks)
print(student2.name, student2.marks)