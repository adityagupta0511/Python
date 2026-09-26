# ---------------- Dataclasses ----------------

"""
Definition:
-----------
Dataclasses are a feature in Python that makes it easier to create classes
mainly used for storing data.
The @dataclass decorator automatically generates common methods such as
__init__(), __repr__(), and __eq__() based on the fields defined in the class.

Syntax:
-------
from dataclasses import dataclass

@dataclass
class ClassName:
    variable1: data_type
    variable2: data_type

Examples:
---------
@dataclass
class Student:
    name: str
    age: int

student = Student("Aditya", 20)

Logic:
------
Step 1: Import dataclass from the dataclasses module.
Step 2: Add the @dataclass decorator to the class.
Step 3: Define attributes with type annotations.
Step 4: Python automatically creates useful methods such as __init__().
Step 5: Create objects by passing values to the generated constructor.

Important Points:
-----------------
1. Dataclasses are mainly used to store and manage data.
2. Use the @dataclass decorator to create a dataclass.
3. Type annotations are normally used to define fields.
4. __init__(), __repr__(), and __eq__() are generated automatically by default.
5. Dataclasses reduce repetitive boilerplate code.
6. Dataclasses are useful for models, records, configurations, and structured data.
7. Fields can have default values.
8. Dataclasses can also contain normal methods.
"""


# ---------------- Concept 1: Creating a Basic Dataclass ----------------

from dataclasses import dataclass


# Define a dataclass
@dataclass
class Student:
    name: str
    age: int


# __init__() is generated automatically
student = Student("Aditya", 20)

print(student.name)
print(student.age)



# ---------------- Concept 2: Automatic __init__() Method ----------------

from dataclasses import dataclass


@dataclass
class Product:
    name: str
    price: float


# Dataclass automatically creates __init__()
product = Product("Laptop", 50000.0)

print("Name:", product.name)
print("Price:", product.price)



# ---------------- Concept 3: Automatic __repr__() Method ----------------

from dataclasses import dataclass


@dataclass
class Student:
    name: str
    age: int


student = Student("Aditya", 20)

# Dataclass automatically provides a useful representation
print(student)



# ---------------- Concept 4: Automatic __eq__() Method ----------------

from dataclasses import dataclass


@dataclass
class Student:
    name: str
    age: int


student1 = Student("Aditya", 20)
student2 = Student("Aditya", 20)
student3 = Student("Rahul", 21)

# Dataclass compares field values
print(student1 == student2)
print(student1 == student3)



# ---------------- Concept 5: Default Values in Dataclass ----------------

from dataclasses import dataclass


@dataclass
class Student:
    name: str
    age: int
    course: str = "Python"


# course uses the default value
student1 = Student("Aditya", 20)

# Provide a different course
student2 = Student("Rahul", 21, "Java")

print(student1)
print(student2)



# ---------------- Concept 6: Dataclass with Multiple Fields ----------------

from dataclasses import dataclass


@dataclass
class Employee:
    name: str
    age: int
    department: str
    salary: float


employee = Employee(
    "Aditya",
    25,
    "IT",
    60000.0
)

print("Name:", employee.name)
print("Age:", employee.age)
print("Department:", employee.department)
print("Salary:", employee.salary)



# ---------------- Concept 7: Dataclass with Normal Methods ----------------

from dataclasses import dataclass


@dataclass
class Rectangle:
    length: float
    width: float

    # Define a normal method
    def area(self):
        return self.length * self.width


rectangle = Rectangle(10, 5)

print("Length:", rectangle.length)
print("Width:", rectangle.width)
print("Area:", rectangle.area())



# ---------------- Concept 8: Dataclass with field() ----------------

from dataclasses import dataclass, field


@dataclass
class Student:
    name: str
    age: int
    subjects: list = field(default_factory=list)


# Each object gets its own list
student1 = Student("Aditya", 20)
student2 = Student("Rahul", 21)

student1.subjects.append("Python")

print("Student 1:", student1)
print("Student 2:", student2)



# ---------------- Concept 9: Frozen Dataclass ----------------

from dataclasses import dataclass


# frozen=True prevents changing field values
@dataclass(frozen=True)
class Point:
    x: int
    y: int


point = Point(10, 20)

print("X:", point.x)
print("Y:", point.y)

# This would raise FrozenInstanceError:
# point.x = 50



# ---------------- Concept 10: Dataclass vs Normal Class ----------------

"""
Normal Class:
-------------
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

Dataclass:
----------
@dataclass
class Student:
    name: str
    age: int

Main Advantage:
---------------
Dataclasses automatically generate common data-handling methods and reduce
the amount of repetitive code required for simple data-oriented classes.
"""