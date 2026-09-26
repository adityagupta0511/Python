# ---------------- Objects ----------------

"""
Definition:
-----------
An object is an instance of a class.
It is created from a class and represents a real entity with its own data and behavior.

Syntax:
-------
object_name = ClassName()

Examples:
---------
class Student:
    pass

student1 = Student()
student2 = Student()

Logic:
------
Step 1: Define a class.
Step 2: Create an object using the class.
Step 3: Store data in the object.
Step 4: Access the object's data and methods.

Important Points:
-----------------
1. An object is an instance of a class.
2. Objects are created using the class name.
3. Each object can have its own attributes.
4. Objects can access methods defined inside the class.
5. Multiple objects can be created from one class.
6. self refers to the current object.
7. Objects are the main building blocks of Object-Oriented Programming (OOP).
"""


# ---------------- Concept 1: Creating an Object ----------------

class Student:
    pass

# Create an object
student1 = Student()

print(student1)



# ---------------- Concept 2: Creating Multiple Objects ----------------

class Student:
    pass

# Create multiple objects
student1 = Student()
student2 = Student()
student3 = Student()

print(student1)
print(student2)
print(student3)



# ---------------- Concept 3: Object with Attributes ----------------

class Student:
    pass

# Create object
student1 = Student()

# Add data to the object
student1.name = "Aditya"
student1.age = 20
student1.marks = 95.5

print(student1.name)
print(student1.age)
print(student1.marks)



# ---------------- Concept 4: Different Objects Have Different Data ----------------

class Student:
    pass

# Create two objects
student1 = Student()
student2 = Student()

# Store data in first object
student1.name = "Aditya"
student1.age = 20

# Store data in second object
student2.name = "Rahul"
student2.age = 21

print(student1.name, student1.age)
print(student2.name, student2.age)



# ---------------- Concept 5: Object Using __init__() ----------------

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



# ---------------- Concept 6: Accessing Object Attributes ----------------

class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

student1 = Student("Aditya", 20)

# Access object attributes
print(student1.name)
print(student1.age)



# ---------------- Concept 7: Calling Object Methods ----------------

class Student:

    def __init__(self, name):
        self.name = name

    # Define object method
    def display(self):
        print("Student Name:", self.name)

student1 = Student("Aditya")

# Call method using object
student1.display()



# ---------------- Concept 8: Object Identity ----------------

class Student:
    pass

student1 = Student()
student2 = Student()

# Each object has a different identity
print(id(student1))
print(id(student2))

print(student1 is student2)



# ---------------- Concept 9: Object State Can Be Changed ----------------

class Student:

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

student1 = Student("Aditya", 80)

print(student1.name)
print(student1.marks)

# Change object data
student1.marks = 95

print(student1.marks)



# ---------------- Concept 10: Objects as Arguments ----------------

class Student:

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

# Create object
student1 = Student("Aditya", 95)

# Function receives an object
def display_student(student):
    print("Name:", student.name)
    print("Marks:", student.marks)

# Pass object to function
display_student(student1)