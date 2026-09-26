# ---------------- Classes ----------------

"""
Definition:
-----------
A class is a blueprint or template used to create objects.
It defines the data (attributes) and behavior (methods) that objects can have.

Syntax:
-------
class ClassName:
    # attributes and methods

object_name = ClassName()

Examples:
---------
class Student:
    pass

student1 = Student()

Logic:
------
Step 1: Define a class using the 'class' keyword.
Step 2: Define attributes and methods inside the class.
Step 3: Create an object from the class.
Step 4: Access the object's attributes and methods.

Important Points:
-----------------
1. A class is a blueprint for creating objects.
2. An object is an instance of a class.
3. Classes group related data and functions together.
4. Multiple objects can be created from the same class.
5. Each object can have its own data.
6. Class names are conventionally written in PascalCase.
7. Classes are a fundamental concept of Object-Oriented Programming (OOP).
"""


# ---------------- Concept 1: Creating a Class ----------------

class Student:
    pass  # Empty class

student1 = Student()

print(student1)



# ---------------- Concept 2: Creating Multiple Objects ----------------

class Student:
    pass

# Create the first object
student1 = Student()

# Create the second object
student2 = Student()

print(student1)
print(student2)



# ---------------- Concept 3: Class with Attributes ----------------

class Student:

    # Define class attributes
    name = "Aditya"
    age = 20
    marks = 95.5

# Create object
student1 = Student()

print(student1.name)
print(student1.age)
print(student1.marks)



# ---------------- Concept 4: Different Objects from Same Class ----------------

class Student:

    name = "Unknown"
    age = 0

# Create two objects
student1 = Student()
student2 = Student()

# Set data for first object
student1.name = "Aditya"
student1.age = 20

# Set data for second object
student2.name = "Rahul"
student2.age = 21

print(student1.name, student1.age)
print(student2.name, student2.age)



# ---------------- Concept 5: Class with Methods ----------------

class Student:

    name = "Aditya"

    # Define a method
    def display(self):
        print("Student Name:", self.name)

# Create object
student1 = Student()

# Call the method
student1.display()



# ---------------- Concept 6: __init__() Constructor ----------------

class Student:

    # Initialize object data
    def __init__(self, name, age):
        self.name = name
        self.age = age

# Create objects with different data
student1 = Student("Aditya", 20)
student2 = Student("Rahul", 21)

print(student1.name, student1.age)
print(student2.name, student2.age)



# ---------------- Concept 7: Instance Attributes vs Class Attributes ----------------

class Student:

    # Class attribute shared by objects
    school = "ABC School"

    # Instance attributes
    def __init__(self, name, age):
        self.name = name
        self.age = age

student1 = Student("Aditya", 20)
student2 = Student("Rahul", 21)

print(student1.name)
print(student2.name)

print(student1.school)
print(student2.school)



# ---------------- Concept 8: Instance Methods ----------------

class Student:

    # Initialize instance attributes
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    # Display student information
    def display(self):
        print("Name:", self.name)
        print("Marks:", self.marks)

    # Check whether student passed
    def is_pass(self):
        return self.marks >= 40

# Create object
student1 = Student("Aditya", 95)

# Call methods
student1.display()

print("Pass:", student1.is_pass())