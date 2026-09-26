# ---------------- Public ----------------

"""
Definition:
-----------
A public attribute or method is accessible directly from outside the class.
In Python, attributes and methods are public by default.

Public members can be accessed, modified, and called using the object and dot (.) operator.

Syntax:
-------
class ClassName:

    def __init__(self, value):
        self.attribute = value

    def method(self):
        # method body

object_name = ClassName(value)
object_name.attribute
object_name.method()

Examples:
---------
class Student:

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def display(self):
        print(self.name, self.marks)

student1 = Student("Aditya", 95)

print(student1.name)
student1.marks = 90
student1.display()

Logic:
------
Step 1: Define an attribute or method inside a class.
Step 2: Do not use an underscore prefix for a public member.
Step 3: Create an object of the class.
Step 4: Access the public member directly using the object.
Step 5: Public attributes can be modified directly from outside the class.

Important Points:
-----------------
1. Public members are accessible from anywhere.
2. Python members are public by default.
3. Public attributes do not use an underscore prefix.
4. Public attributes can be accessed using object.attribute.
5. Public methods can be called using object.method().
6. Public attributes can be modified directly.
7. Public members are commonly used when direct access is acceptable.
8. Public is different from protected (_) and private (__).
"""


# ---------------- Concept 1: Public Attribute ----------------

class Student:

    def __init__(self, name):
        # Create a public attribute
        self.name = name

# Create object
student1 = Student("Aditya")

# Access public attribute directly
print(student1.name)



# ---------------- Concept 2: Multiple Public Attributes ----------------

class Student:

    def __init__(self, name, age, marks):
        # Create public attributes
        self.name = name
        self.age = age
        self.marks = marks

student1 = Student("Aditya", 20, 95)

# Access public attributes
print(student1.name)
print(student1.age)
print(student1.marks)



# ---------------- Concept 3: Modifying Public Attributes ----------------

class Student:

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

student1 = Student("Aditya", 80)

print("Before:", student1.marks)

# Modify public attribute directly
student1.marks = 95

print("After:", student1.marks)



# ---------------- Concept 4: Public Methods ----------------

class Student:

    def __init__(self, name):
        self.name = name

    # Create a public method
    def display(self):
        print("Student Name:", self.name)

student1 = Student("Aditya")

# Call public method directly
student1.display()



# ---------------- Concept 5: Public Method with Parameters ----------------

class Calculator:

    # Create a public method
    def add(self, a, b):
        return a + b

calculator = Calculator()

# Call public method
result = calculator.add(10, 20)

print("Result:", result)



# ---------------- Concept 6: Public Attributes and Methods Together ----------------

class Student:

    def __init__(self, name, marks):
        # Public attributes
        self.name = name
        self.marks = marks

    # Public method
    def display(self):
        print("Name:", self.name)
        print("Marks:", self.marks)

student1 = Student("Aditya", 95)

# Access public members
print(student1.name)
print(student1.marks)

# Call public method
student1.display()



# ---------------- Concept 7: Different Objects Have Different Public Data ----------------

class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

# Create objects
student1 = Student("Aditya", 20)
student2 = Student("Rahul", 21)

# Access each object's public attributes
print(student1.name, student1.age)
print(student2.name, student2.age)



# ---------------- Concept 8: Public Attribute with Validation Method ----------------

class BankAccount:

    def __init__(self, balance):
        # Public attribute
        self.balance = balance

    # Public method
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount

account = BankAccount(1000)

print("Balance:", account.balance)

# Call public method
account.deposit(500)

print("Updated Balance:", account.balance)



# ---------------- Concept 9: Public Attribute Can Be Added Later ----------------

class Student:

    def __init__(self, name):
        self.name = name

student1 = Student("Aditya")

# Add a public attribute
student1.age = 20

# Access newly added attribute
print(student1.name)
print(student1.age)



# ---------------- Concept 10: Public Members Are Accessible Outside the Class ----------------

class Student:

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

student1 = Student("Aditya", 95)

# Access public attributes outside the class
print("Name:", student1.name)
print("Marks:", student1.marks)

# Modify public attribute outside the class
student1.marks = 98

print("Updated Marks:", student1.marks)