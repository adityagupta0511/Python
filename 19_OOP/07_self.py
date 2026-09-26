# ---------------- self ----------------

"""
Definition:
-----------
self is a reference to the current object of a class.
It is used to access the current object's attributes and methods.

Syntax:
-------
class ClassName:

    def __init__(self, value):
        self.attribute = value

    def method(self):
        self.attribute

object_name = ClassName(value)

Examples:
---------
class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

student1 = Student("Aditya", 20)

print(student1.name)
print(student1.age)

Logic:
------
Step 1: Create an object from a class.
Step 2: Python passes the current object to the method through self.
Step 3: Use self.attribute to access the object's data.
Step 4: Use self.method() to call another method of the same object.
Step 5: Different objects have different self references.

Important Points:
-----------------
1. self refers to the current object.
2. self is used inside instance methods.
3. self is usually the first parameter of an instance method.
4. self.attribute accesses the current object's attribute.
5. self.method() calls another method of the current object.
6. self is not a Python keyword, but it is the standard convention.
7. Each object has its own self reference.
8. self is automatically passed when a method is called using an object.
"""


# ---------------- Concept 1: Basic Use of self ----------------

class Student:

    # self refers to the current object
    def display(self):
        print("Hello Student")

# Create object
student1 = Student()

# Call method using object
student1.display()



# ---------------- Concept 2: self with Attributes ----------------

class Student:

    def __init__(self, name, age):
        # Store data in the current object
        self.name = name
        self.age = age

student1 = Student("Aditya", 20)

# Access object attributes
print(student1.name)
print(student1.age)



# ---------------- Concept 3: self Connects Attributes to Objects ----------------

class Student:

    def __init__(self, name):
        # self.name belongs to the current object
        self.name = name

student1 = Student("Aditya")
student2 = Student("Rahul")

print(student1.name)
print(student2.name)



# ---------------- Concept 4: Different Objects Have Different self ----------------

class Student:

    def __init__(self, name, age):
        # self refers to whichever object is being created
        self.name = name
        self.age = age

student1 = Student("Aditya", 20)
student2 = Student("Rahul", 21)

print(student1.name, student1.age)
print(student2.name, student2.age)



# ---------------- Concept 5: self in Instance Methods ----------------

class Student:

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    # Access current object's attributes
    def display(self):
        print("Name:", self.name)
        print("Marks:", self.marks)

student1 = Student("Aditya", 95)

# self refers to student1 here
student1.display()



# ---------------- Concept 6: self to Modify Attributes ----------------

class Student:

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    # Modify current object's marks
    def update_marks(self, marks):
        self.marks = marks

student1 = Student("Aditya", 80)

print("Before:", student1.marks)

# Update student1's marks
student1.update_marks(95)

print("After:", student1.marks)



# ---------------- Concept 7: self to Call Another Method ----------------

class Calculator:

    def add(self, a, b):
        return a + b

    # Call another method using self
    def calculate(self, a, b):
        return self.add(a, b)

calculator = Calculator()

# Call calculate method
print(calculator.calculate(10, 20))



# ---------------- Concept 8: self vs Local Variable ----------------

class Student:

    def __init__(self, name):
        # Instance attribute
        self.name = name

        # Local variable
        message = "Student created"

        print(message)

student1 = Student("Aditya")

# Access instance attribute
print(student1.name)



# ---------------- Concept 9: self Is Automatically Passed ----------------

class Student:

    def display(self):
        print("Student object:", self)

student1 = Student()

# Python automatically passes student1 as self
student1.display()



# ---------------- Concept 10: self with Multiple Objects ----------------

class Student:

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def display(self):
        print("Name:", self.name)
        print("Marks:", self.marks)

student1 = Student("Aditya", 95)
student2 = Student("Rahul", 85)

# self refers to student1
student1.display()

# self refers to student2
student2.display()