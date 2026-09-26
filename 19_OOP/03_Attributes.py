# ---------------- Attributes ----------------

"""
Definition:
-----------
Attributes are variables that store data associated with a class or object.
They represent the properties or characteristics of an object.

Syntax:
-------
class ClassName:
    class_attribute = value

    def __init__(self, value):
        self.instance_attribute = value

Examples:
---------
class Student:
    school = "ABC School"

    def __init__(self, name, age):
        self.name = name
        self.age = age

student1 = Student("Aditya", 20)

Logic:
------
Step 1: Define attributes inside a class or object.
Step 2: Class attributes are shared by objects.
Step 3: Instance attributes belong to individual objects.
Step 4: Use self.attribute to create or access instance attributes.
Step 5: Use object.attribute to access an object's attributes.

Important Points:
-----------------
1. Attributes store data related to a class or object.
2. Class attributes are shared by all objects of the class.
3. Instance attributes belong to individual objects.
4. Instance attributes are usually created inside __init__().
5. self refers to the current object.
6. Attributes are accessed using the dot (.) operator.
7. Different objects can have different instance attribute values.
"""


# ---------------- Concept 1: Creating an Attribute ----------------

class Student:
    name = "Aditya"  # Class attribute

# Create object
student1 = Student()

# Access attribute
print(student1.name)



# ---------------- Concept 2: Instance Attributes ----------------

class Student:

    # Create instance attributes
    def __init__(self, name, age):
        self.name = name
        self.age = age

# Create object
student1 = Student("Aditya", 20)

print(student1.name)
print(student1.age)



# ---------------- Concept 3: Multiple Objects with Different Attributes ----------------

class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

# Create different objects
student1 = Student("Aditya", 20)
student2 = Student("Rahul", 21)

print(student1.name, student1.age)
print(student2.name, student2.age)



# ---------------- Concept 4: Class Attributes ----------------

class Student:

    # Shared class attribute
    school = "ABC School"

student1 = Student()
student2 = Student()

print(student1.school)
print(student2.school)



# ---------------- Concept 5: Class Attribute Shared by Objects ----------------

class Student:

    # Shared by all objects
    school = "ABC School"

student1 = Student()
student2 = Student()

# Change class attribute
Student.school = "XYZ School"

print(student1.school)
print(student2.school)



# ---------------- Concept 6: Instance Attribute vs Class Attribute ----------------

class Student:

    # Class attribute
    school = "ABC School"

    def __init__(self, name, age):
        # Instance attributes
        self.name = name
        self.age = age

student1 = Student("Aditya", 20)
student2 = Student("Rahul", 21)

print(student1.name)
print(student1.age)
print(student1.school)

print(student2.name)
print(student2.age)
print(student2.school)



# ---------------- Concept 7: Accessing Attributes Using Dot Operator ----------------

class Student:

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

student1 = Student("Aditya", 95)

# Access attributes using dot operator
print(student1.name)
print(student1.marks)



# ---------------- Concept 8: Modifying Instance Attributes ----------------

class Student:

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

student1 = Student("Aditya", 80)

print(student1.marks)

# Change attribute value
student1.marks = 95

print(student1.marks)



# ---------------- Concept 9: Adding a New Attribute to an Object ----------------

class Student:

    def __init__(self, name):
        self.name = name

student1 = Student("Aditya")

# Add new attribute to this object
student1.age = 20

print(student1.name)
print(student1.age)



# ---------------- Concept 10: Deleting an Attribute ----------------

class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

student1 = Student("Aditya", 20)

print(student1.name)
print(student1.age)

# Delete an attribute
del student1.age

print(student1.name)



# ---------------- Concept 11: Checking Whether an Attribute Exists ----------------

class Student:

    def __init__(self, name):
        self.name = name

student1 = Student("Aditya")

# Check whether attribute exists
print(hasattr(student1, "name"))
print(hasattr(student1, "age"))



# ---------------- Concept 12: Getting an Attribute Safely ----------------

class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

student1 = Student("Aditya", 20)

# Get existing attribute
print(getattr(student1, "name"))

# Get missing attribute with default value
print(getattr(student1, "marks", 0))