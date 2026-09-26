# ---------------- Getters and Setters ----------------

"""
Definition:
-----------
Getters and setters are methods used to access and modify an object's attributes.
A getter is used to read a value, while a setter is used to change a value.

They are commonly used with private attributes to provide controlled access to data.

Syntax:
-------
class ClassName:

    def __init__(self, value):
        self.__attribute = value

    def get_attribute(self):
        return self.__attribute

    def set_attribute(self, value):
        self.__attribute = value

Examples:
---------
class Student:

    def __init__(self, marks):
        self.__marks = marks

    def get_marks(self):
        return self.__marks

    def set_marks(self, marks):
        self.__marks = marks

student1 = Student(80)

print(student1.get_marks())
student1.set_marks(95)
print(student1.get_marks())

Logic:
------
Step 1: Create a private attribute using __.
Step 2: Create a getter method to read the private attribute.
Step 3: Create a setter method to modify the private attribute.
Step 4: Use validation inside the setter when required.
Step 5: Access the data through getter and setter methods.

Important Points:
-----------------
1. A getter is used to read an attribute.
2. A setter is used to modify an attribute.
3. Getters and setters are commonly used with private attributes.
4. Setters can validate data before changing an attribute.
5. Getters and setters provide controlled access to object data.
6. Getter methods commonly start with get_.
7. Setter methods commonly start with set_.
8. Python also provides @property as a more Pythonic way to implement getters and setters.
"""


# ---------------- Concept 1: Basic Getter ----------------

class Student:

    def __init__(self, marks):
        # Create private attribute
        self.__marks = marks

    # Getter method
    def get_marks(self):
        return self.__marks

student1 = Student(95)

# Read value using getter
print("Marks:", student1.get_marks())



# ---------------- Concept 2: Basic Setter ----------------

class Student:

    def __init__(self, marks):
        self.__marks = marks

    # Getter method
    def get_marks(self):
        return self.__marks

    # Setter method
    def set_marks(self, marks):
        self.__marks = marks

student1 = Student(80)

print("Before:", student1.get_marks())

# Change value using setter
student1.set_marks(95)

print("After:", student1.get_marks())



# ---------------- Concept 3: Getter and Setter with Validation ----------------

class Student:

    def __init__(self, marks):
        self.__marks = marks

    # Getter method
    def get_marks(self):
        return self.__marks

    # Validate marks before updating
    def set_marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
        else:
            print("Invalid marks")

student1 = Student(80)

print("Marks:", student1.get_marks())

# Set valid value
student1.set_marks(95)

print("Updated Marks:", student1.get_marks())

# Try invalid value
student1.set_marks(120)



# ---------------- Concept 4: Getter and Setter with Multiple Attributes ----------------

class Student:

    def __init__(self, name, age):
        # Create private attributes
        self.__name = name
        self.__age = age

    # Getter for name
    def get_name(self):
        return self.__name

    # Setter for name
    def set_name(self, name):
        self.__name = name

    # Getter for age
    def get_age(self):
        return self.__age

    # Setter for age
    def set_age(self, age):
        if age > 0:
            self.__age = age

student1 = Student("Aditya", 20)

print(student1.get_name())
print(student1.get_age())

# Update attributes
student1.set_name("Rahul")
student1.set_age(21)

print(student1.get_name())
print(student1.get_age())



# ---------------- Concept 5: Setter with Validation ----------------

class BankAccount:

    def __init__(self, balance):
        self.__balance = balance

    # Getter for balance
    def get_balance(self):
        return self.__balance

    # Validate balance before setting
    def set_balance(self, balance):
        if balance >= 0:
            self.__balance = balance
        else:
            print("Balance cannot be negative")

account = BankAccount(1000)

print("Balance:", account.get_balance())

# Set valid balance
account.set_balance(1500)

print("Updated Balance:", account.get_balance())

# Try invalid balance
account.set_balance(-500)



# ---------------- Concept 6: Getter and Setter with Methods ----------------

class Student:

    def __init__(self, marks):
        self.__marks = marks

    # Getter
    def get_marks(self):
        return self.__marks

    # Setter
    def set_marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks

    # Check result
    def is_pass(self):
        return self.__marks >= 40

student1 = Student(80)

print("Marks:", student1.get_marks())
print("Pass:", student1.is_pass())

# Update marks
student1.set_marks(35)

print("Updated Marks:", student1.get_marks())
print("Pass:", student1.is_pass())



# ---------------- Concept 7: @property Getter ----------------

class Student:

    def __init__(self, marks):
        self.__marks = marks

    # Property acts like a getter
    @property
    def marks(self):
        return self.__marks

student1 = Student(95)

# Access property like an attribute
print("Marks:", student1.marks)



# ---------------- Concept 8: @property Getter and Setter ----------------

class Student:

    def __init__(self, marks):
        self.__marks = marks

    # Getter property
    @property
    def marks(self):
        return self.__marks

    # Setter property
    @marks.setter
    def marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
        else:
            print("Invalid marks")

student1 = Student(80)

# Get value through property
print("Before:", student1.marks)

# Set value through property
student1.marks = 95

print("After:", student1.marks)

# Try invalid value
student1.marks = 120



# ---------------- Concept 9: Read-Only Property ----------------

class Student:

    def __init__(self, name):
        self.__name = name

    # Read-only property
    @property
    def name(self):
        return self.__name

student1 = Student("Aditya")

# Read the property
print("Name:", student1.name)

# No setter is defined, so direct assignment is not allowed
# student1.name = "Rahul"



# ---------------- Concept 10: Complete Encapsulation with Getter and Setter ----------------

class BankAccount:

    def __init__(self, owner, balance):
        # Keep data private
        self.__owner = owner
        self.__balance = balance

    # Getter for owner
    def get_owner(self):
        return self.__owner

    # Getter for balance
    def get_balance(self):
        return self.__balance

    # Setter for owner
    def set_owner(self, owner):
        if owner:
            self.__owner = owner

    # Setter for balance
    def set_balance(self, balance):
        if balance >= 0:
            self.__balance = balance

account = BankAccount("Aditya", 1000)

print("Owner:", account.get_owner())
print("Balance:", account.get_balance())

# Update data through setters
account.set_owner("Rahul")
account.set_balance(2000)

print("Updated Owner:", account.get_owner())
print("Updated Balance:", account.get_balance())