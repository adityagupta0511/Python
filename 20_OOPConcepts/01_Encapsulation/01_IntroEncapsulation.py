# ---------------- Introduction of Encapsulation ----------------

"""
Definition:
-----------
Encapsulation is an Object-Oriented Programming (OOP) concept that combines data
(attributes) and methods into a single class and controls how the data is accessed.

In Python, encapsulation is commonly implemented using public, protected, and private
attributes.

Syntax:
-------
class ClassName:

    def __init__(self):
        self.public_variable = value
        self._protected_variable = value
        self.__private_variable = value

Examples:
---------
class Student:

    def __init__(self, name, marks):
        self.name = name
        self.__marks = marks

student1 = Student("Aditya", 95)

print(student1.name)
print(student1.get_marks())

Logic:
------
Step 1: Create a class to combine data and methods.
Step 2: Define attributes inside the class.
Step 3: Use naming conventions to control access to data.
Step 4: Keep sensitive data private when direct access should be restricted.
Step 5: Provide methods to safely access or modify private data.

Important Points:
-----------------
1. Encapsulation bundles data and methods inside a class.
2. It helps control access to object data.
3. Public attributes can be accessed directly.
4. Protected attributes use a single underscore (_) by convention.
5. Private attributes use a double underscore (__).
6. Private attributes are name-mangled by Python.
7. Methods can be used to access or modify private data.
8. Encapsulation helps protect and manage an object's internal state.
"""


# ---------------- Concept 1: Basic Encapsulation ----------------

class Student:

    # Store student data and behavior together
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    # Display student information
    def display(self):
        print("Name:", self.name)
        print("Marks:", self.marks)

# Create object
student1 = Student("Aditya", 95)

# Access data and behavior through object
print(student1.name)
print(student1.marks)
student1.display()



# ---------------- Concept 2: Public Attributes ----------------

class Student:

    # Public attributes
    def __init__(self, name, age):
        self.name = name
        self.age = age

student1 = Student("Aditya", 20)

# Public attributes can be accessed directly
print(student1.name)
print(student1.age)



# ---------------- Concept 3: Protected Attributes ----------------

class Student:

    def __init__(self, name, age):
        self.name = name

        # Protected attribute by convention
        self._age = age

student1 = Student("Aditya", 20)

# Can be accessed, but should be treated as internal
print(student1.name)
print(student1._age)



# ---------------- Concept 4: Private Attributes ----------------

class Student:

    def __init__(self, name, marks):
        self.name = name

        # Private attribute
        self.__marks = marks

student1 = Student("Aditya", 95)

print(student1.name)

# Access private data through a method
def get_marks(student):
    return student._Student__marks

print(get_marks(student1))



# ---------------- Concept 5: Private Attribute with Getter Method ----------------

class Student:

    def __init__(self, name, marks):
        self.name = name
        self.__marks = marks

    # Get private attribute
    def get_marks(self):
        return self.__marks

student1 = Student("Aditya", 95)

# Access private data through method
print(student1.get_marks())



# ---------------- Concept 6: Private Attribute with Getter and Setter ----------------

class Student:

    def __init__(self, name, marks):
        self.name = name
        self.__marks = marks

    # Getter method
    def get_marks(self):
        return self.__marks

    # Setter method
    def set_marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks

student1 = Student("Aditya", 80)

print("Before:", student1.get_marks())

# Update private data through setter
student1.set_marks(95)

print("After:", student1.get_marks())



# ---------------- Concept 7: Encapsulation with Validation ----------------

class BankAccount:

    def __init__(self, balance):
        # Keep balance private
        self.__balance = balance

    # Safely add money
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    # Safely view balance
    def get_balance(self):
        return self.__balance

account = BankAccount(1000)

print("Balance:", account.get_balance())

# Update balance through method
account.deposit(500)

print("Updated Balance:", account.get_balance())



# ---------------- Concept 8: Private Data Cannot Be Accessed Directly ----------------

class Student:

    def __init__(self, marks):
        # Private attribute
        self.__marks = marks

student1 = Student(95)

# Direct access causes AttributeError
# print(student1.__marks)

# Use a method instead
print(student1._Student__marks)