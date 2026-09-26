# ---------------- Instance Variables ----------------

"""
Definition:
-----------
Instance variables are variables that belong to a specific object.
Each object has its own copy of instance variables and can store different values.

Instance variables are usually created inside the __init__() method using self.

Syntax:
-------
class ClassName:

    def __init__(self, value):
        self.variable = value

object1 = ClassName(value1)
object2 = ClassName(value2)

Examples:
---------
class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

student1 = Student("Aditya", 20)
student2 = Student("Rahul", 21)

Logic:
------
Step 1: Define a class.
Step 2: Create instance variables using self inside __init__().
Step 3: Create objects from the class.
Step 4: Each object gets its own instance variables.
Step 5: Access instance variables using the object and dot (.) operator.
Step 6: Changing one object's instance variable does not normally change another object's variable.

Important Points:
-----------------
1. Instance variables belong to individual objects.
2. They are usually created using self.
3. They are commonly initialized inside __init__().
4. Every object can have different values.
5. They are accessed using object.attribute.
6. Changing one object's instance variable does not change another object's instance variable.
7. Instance variables represent the state or properties of an object.
8. They are different from class variables, which are shared at the class level.
"""


# ---------------- Concept 1: Creating Instance Variables ----------------

class Student:

    def __init__(self, name, age):
        # Create instance variables
        self.name = name
        self.age = age

# Create object
student1 = Student("Aditya", 20)

print(student1.name)
print(student1.age)



# ---------------- Concept 2: Multiple Instance Variables ----------------

class Student:

    def __init__(self, name, age, marks):
        # Store student information
        self.name = name
        self.age = age
        self.marks = marks

student1 = Student("Aditya", 20, 95.5)

print("Name:", student1.name)
print("Age:", student1.age)
print("Marks:", student1.marks)



# ---------------- Concept 3: Different Objects Have Different Values ----------------

class Student:

    def __init__(self, name, age):
        # Create object-specific variables
        self.name = name
        self.age = age

student1 = Student("Aditya", 20)
student2 = Student("Rahul", 21)

print(student1.name, student1.age)
print(student2.name, student2.age)



# ---------------- Concept 4: Instance Variables Belong to Objects ----------------

class Student:

    def __init__(self, name):
        self.name = name

student1 = Student("Aditya")
student2 = Student("Rahul")

# Each object has its own name
print(student1.name)
print(student2.name)



# ---------------- Concept 5: Modifying Instance Variables ----------------

class Student:

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

student1 = Student("Aditya", 80)

print("Before:", student1.marks)

# Change instance variable
student1.marks = 95

print("After:", student1.marks)



# ---------------- Concept 6: Changing One Object Does Not Affect Another ----------------

class Student:

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

student1 = Student("Aditya", 80)
student2 = Student("Rahul", 90)

# Change only student1's marks
student1.marks = 95

print("Student 1:", student1.marks)
print("Student 2:", student2.marks)



# ---------------- Concept 7: Adding an Instance Variable After Object Creation ----------------

class Student:

    def __init__(self, name):
        self.name = name

student1 = Student("Aditya")

# Add a new variable to this object
student1.age = 20

print(student1.name)
print(student1.age)



# ---------------- Concept 8: Instance Variables with Methods ----------------

class Student:

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    # Use instance variables
    def display(self):
        print("Name:", self.name)
        print("Marks:", self.marks)

student1 = Student("Aditya", 95)

# Call method
student1.display()



# ---------------- Concept 9: Instance Variables Can Be Modified by Methods ----------------

class BankAccount:

    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    # Modify instance variable
    def deposit(self, amount):
        self.balance += amount

account = BankAccount("Aditya", 1000)

print("Before:", account.balance)

# Update balance
account.deposit(500)

print("After:", account.balance)



# ---------------- Concept 10: Checking Instance Variables ----------------

class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

student1 = Student("Aditya", 20)

# Check whether an attribute exists
print(hasattr(student1, "name"))
print(hasattr(student1, "marks"))

# Get all instance variables
print(student1.__dict__)