# ---------------- Class Variables ----------------

"""
Definition:
-----------
Class variables are variables that belong to the class itself.
They are shared by all objects created from that class.

A class variable is defined directly inside the class, outside methods.

Syntax:
-------
class ClassName:
    class_variable = value

object_name = ClassName()

Examples:
---------
class Student:
    school = "ABC School"

student1 = Student()
student2 = Student()

print(student1.school)
print(student2.school)

Logic:
------
Step 1: Define a variable directly inside the class.
Step 2: The variable becomes a class variable.
Step 3: All objects can access the same class variable.
Step 4: Access it using ClassName.variable or object.variable.
Step 5: Changing the class variable through the class affects the value seen by objects that do not have their own attribute with the same name.

Important Points:
-----------------
1. Class variables belong to the class.
2. They are shared by objects of the class.
3. They are defined directly inside the class.
4. They are usually accessed using ClassName.variable.
5. Objects can also access class variables using object.variable.
6. Changing ClassName.variable changes the shared class-level value.
7. A class variable is different from an instance variable.
8. Use class variables for data that should be common to all objects.
"""


# ---------------- Concept 1: Creating a Class Variable ----------------

class Student:

    # Create a class variable
    school = "ABC School"

# Create object
student1 = Student()

# Access class variable
print(student1.school)



# ---------------- Concept 2: Accessing Class Variable Using Class ----------------

class Student:

    # Create a class variable
    school = "ABC School"

# Access using class name
print(Student.school)



# ---------------- Concept 3: Class Variable Shared by Multiple Objects ----------------

class Student:

    # Shared class variable
    school = "ABC School"

student1 = Student()
student2 = Student()
student3 = Student()

# All objects access the same class variable
print(student1.school)
print(student2.school)
print(student3.school)



# ---------------- Concept 4: Class Variable with Instance Variables ----------------

class Student:

    # Class variable
    school = "ABC School"

    def __init__(self, name, age):
        # Instance variables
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



# ---------------- Concept 5: Changing a Class Variable ----------------

class Student:

    # Shared class variable
    school = "ABC School"

student1 = Student()
student2 = Student()

print(student1.school)
print(student2.school)

# Change class variable
Student.school = "XYZ School"

print(student1.school)
print(student2.school)



# ---------------- Concept 6: Class Variable Can Be Shared Across Objects ----------------

class Employee:

    # Shared company name
    company = "ABC Technologies"

    def __init__(self, name):
        self.name = name

employee1 = Employee("Aditya")
employee2 = Employee("Rahul")

print(employee1.name, employee1.company)
print(employee2.name, employee2.company)



# ---------------- Concept 7: Changing Class Variable Through Class ----------------

class Employee:

    # Class variable
    company = "ABC Technologies"

employee1 = Employee("Aditya") if False else Employee()

# Display original value
print(Employee.company)

# Change shared value
Employee.company = "XYZ Technologies"

print(Employee.company)



# ---------------- Concept 8: Object Can Override a Class Variable ----------------

class Student:

    # Class variable
    school = "ABC School"

student1 = Student()
student2 = Student()

print(student1.school)
print(student2.school)

# Create an instance variable with the same name
student1.school = "XYZ School"

print(student1.school)
print(student2.school)

# Class variable remains unchanged
print(Student.school)



# ---------------- Concept 9: Class Variable with a Counter ----------------

class Student:

    # Shared counter
    student_count = 0

    def __init__(self, name):
        self.name = name

        # Increase shared counter
        Student.student_count += 1

student1 = Student("Aditya")
student2 = Student("Rahul")
student3 = Student("Priya")

print("Total Students:", Student.student_count)



# ---------------- Concept 10: Class Variable with Class Method ----------------

class Student:

    # Class variable
    school = "ABC School"

    # Class method
    @classmethod
    def change_school(cls, new_school):
        # Change class variable
        cls.school = new_school

print(Student.school)

# Change class variable
Student.change_school("XYZ School")

print(Student.school)



# ---------------- Concept 11: Class Variable vs Instance Variable ----------------

class Student:

    # Class variable
    school = "ABC School"

    def __init__(self, name, age):
        # Instance variables
        self.name = name
        self.age = age

student1 = Student("Aditya", 20)
student2 = Student("Rahul", 21)

print("Student 1:", student1.name, student1.age, student1.school)
print("Student 2:", student2.name, student2.age, student2.school)



# ---------------- Concept 12: Viewing Class and Instance Variables ----------------

class Student:

    # Class variable
    school = "ABC School"

    def __init__(self, name, age):
        # Instance variables
        self.name = name
        self.age = age

student1 = Student("Aditya", 20)

# Show instance variables
print(student1.__dict__)

# Show class variables
print(Student.__dict__["school"])