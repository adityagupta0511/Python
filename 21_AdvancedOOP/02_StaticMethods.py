# ---------------- Static Methods ----------------

"""
Definition:
-----------
A Static Method is a method that belongs to a class but does not depend on
the class or object data.
It is created using the @staticmethod decorator.
A static method does not require self or cls as its first parameter.

Syntax:
-------
class ClassName:
    @staticmethod
    def method_name(parameters):
        # Method body
        pass

Examples:
---------
class Calculator:
    @staticmethod
    def add(a, b):
        return a + b

Logic:
------
Step 1: Create a class.
Step 2: Define a method using @staticmethod.
Step 3: Do not use self or cls as the first parameter.
Step 4: Write logic that does not require object or class data.
Step 5: Call the static method using the class name or an object.

Important Points:
-----------------
1. A static method belongs to the class namespace.
2. It is created using the @staticmethod decorator.
3. It does not require self or cls.
4. It cannot directly access instance variables through self.
5. It can be called using the class name.
6. It can also be called using an object.
7. Static methods are useful for utility or helper operations related to a class.
8. Static methods do not automatically receive an object or class reference.
"""


# ---------------- Concept 1: Creating a Static Method ----------------

class Calculator:

    # Create a static method
    @staticmethod
    def add(a, b):
        return a + b


# Call static method using the class
result = Calculator.add(10, 20)

print("Addition:", result)



# ---------------- Concept 2: Static Method Without self and cls ----------------

class Math:

    # Static method does not need self or cls
    @staticmethod
    def square(number):
        return number * number


print("Square:", Math.square(5))
print("Square:", Math.square(10))



# ---------------- Concept 3: Static Method with Multiple Parameters ----------------

class Calculator:

    # Perform addition
    @staticmethod
    def add(a, b):
        return a + b

    # Perform subtraction
    @staticmethod
    def subtract(a, b):
        return a - b

    # Perform multiplication
    @staticmethod
    def multiply(a, b):
        return a * b


print("Addition:", Calculator.add(10, 5))
print("Subtraction:", Calculator.subtract(10, 5))
print("Multiplication:", Calculator.multiply(10, 5))



# ---------------- Concept 4: Calling Static Method Using an Object ----------------

class Calculator:

    @staticmethod
    def multiply(a, b):
        return a * b


calculator = Calculator()

# Call static method using an object
print("Result:", calculator.multiply(5, 4))

# Call static method using the class
print("Result:", Calculator.multiply(10, 3))



# ---------------- Concept 5: Static Method as a Utility Method ----------------

class Student:

    @staticmethod
    def is_pass(marks):
        # Check whether marks are enough to pass
        return marks >= 40


print("Student Passed:", Student.is_pass(75))
print("Student Passed:", Student.is_pass(30))



# ---------------- Concept 6: Static Method with Class and Instance Data ----------------

class Student:
    school = "ABC School"

    def __init__(self, name, marks):
        # Store student data
        self.name = name
        self.marks = marks

    @staticmethod
    def calculate_percentage(marks, total_marks):
        # Calculate percentage without using object or class data
        return (marks / total_marks) * 100


student = Student("Aditya", 450)

print("Name:", student.name)
print("Percentage:", Student.calculate_percentage(student.marks, 500))



# ---------------- Concept 7: Static Method vs Instance Method ----------------

class Student:
    def __init__(self, name):
        # Store student name
        self.name = name

    # Instance method uses self
    def display_name(self):
        print("Name:", self.name)

    # Static method does not use self or cls
    @staticmethod
    def greet():
        print("Welcome to the Student class")


student = Student("Aditya")

# Instance method needs an object
student.display_name()

# Static method does not need object data
Student.greet()



# ---------------- Concept 8: Static Method vs Class Method vs Instance Method ----------------

class Student:
    school = "ABC School"

    def __init__(self, name):
        # Store instance data
        self.name = name

    # Instance method uses self
    def display_name(self):
        print("Name:", self.name)

    # Class method uses cls
    @classmethod
    def display_school(cls):
        print("School:", cls.school)

    # Static method uses neither self nor cls
    @staticmethod
    def greet():
        print("Welcome to the Student class")


student = Student("Aditya")

# Call instance method
student.display_name()

# Call class method
Student.display_school()

# Call static method
Student.greet()