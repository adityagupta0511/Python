# ---------------- Methods ----------------

"""
Definition:
-----------
A method is a function defined inside a class.
Methods define the behavior or actions that an object can perform.

Syntax:
-------
class ClassName:

    def method_name(self):
        # method body

object_name = ClassName()
object_name.method_name()

Examples:
---------
class Student:

    def display(self):
        print("Hello")

student1 = Student()
student1.display()

Logic:
------
Step 1: Define a method inside a class using def.
Step 2: Use self as the first parameter for an instance method.
Step 3: Create an object of the class.
Step 4: Call the method using the object and dot (.) operator.

Important Points:
-----------------
1. A method is a function defined inside a class.
2. Instance methods usually have self as the first parameter.
3. self refers to the current object.
4. Methods can access and modify object attributes.
5. Methods can accept additional parameters.
6. Methods can return values using return.
7. A method is called using object.method().
8. Methods define the behavior of objects.
"""


# ---------------- Concept 1: Creating a Method ----------------

class Student:

    # Define a method
    def display(self):
        print("Hello Student")

# Create object
student1 = Student()

# Call the method
student1.display()



# ---------------- Concept 2: Method Using Object Attributes ----------------

class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    # Access object attributes
    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)

student1 = Student("Aditya", 20)

# Call method
student1.display()



# ---------------- Concept 3: Method with Parameters ----------------

class Student:

    def display(self, name, age):
        print("Name:", name)
        print("Age:", age)

student1 = Student()

# Pass arguments to method
student1.display("Aditya", 20)



# ---------------- Concept 4: Method Returning a Value ----------------

class Calculator:

    # Return addition result
    def add(self, a, b):
        return a + b

calculator = Calculator()

# Store returned value
result = calculator.add(10, 20)

print("Result:", result)



# ---------------- Concept 5: Method Modifying an Attribute ----------------

class Student:

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    # Update marks
    def update_marks(self, marks):
        self.marks = marks

student1 = Student("Aditya", 80)

print("Before:", student1.marks)

# Modify object attribute
student1.update_marks(95)

print("After:", student1.marks)



# ---------------- Concept 6: Multiple Methods in a Class ----------------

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

student1 = Student("Aditya", 95)

# Call first method
student1.display()

# Call second method
print("Pass:", student1.is_pass())



# ---------------- Concept 7: Method Calling Another Method ----------------

class Calculator:

    def add(self, a, b):
        return a + b

    # Use another method
    def calculate(self, a, b):
        result = self.add(a, b)
        return result

calculator = Calculator()

print(calculator.calculate(10, 20))



# ---------------- Concept 8: Instance Method ----------------

class Student:

    def __init__(self, name):
        self.name = name

    # Instance method
    def display(self):
        print("Student:", self.name)

student1 = Student("Aditya")
student2 = Student("Rahul")

# Each object calls the same method
student1.display()
student2.display()



# ---------------- Concept 9: Class Method ----------------

class Student:

    school = "ABC School"

    # Define class method
    @classmethod
    def display_school(cls):
        print("School:", cls.school)

# Call class method using class
Student.display_school()



# ---------------- Concept 10: Static Method ----------------

class Calculator:

    # Static method does not need self or cls
    @staticmethod
    def add(a, b):
        return a + b

# Call static method using class
print(Calculator.add(10, 20))

# Static method can also be called using object
calculator = Calculator()
print(calculator.add(30, 40))