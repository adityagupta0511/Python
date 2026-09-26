# ---------------- @property ----------------

"""
Definition:
-----------
@property is a built-in Python decorator used to define a method that can be
accessed like an attribute.

It is commonly used to create getters and setters while keeping the simple
object.attribute syntax.

Syntax:
-------
class ClassName:

    def __init__(self, value):
        self.__attribute = value

    @property
    def attribute(self):
        return self.__attribute

Examples:
---------
class Student:

    def __init__(self, marks):
        self.__marks = marks

    @property
    def marks(self):
        return self.__marks

student1 = Student(95)

print(student1.marks)

Logic:
------
Step 1: Create a private attribute using __.
Step 2: Use @property above a method to create a getter.
Step 3: Return the private attribute from the getter.
Step 4: Access the property like a normal attribute.
Step 5: Use @property_name.setter when controlled modification is required.

Important Points:
-----------------
1. @property converts a method into a property.
2. A property can be accessed without using parentheses.
3. It is commonly used with private attributes.
4. @property is commonly used to create getters.
5. @property_name.setter is used to create a setter.
6. Validation can be performed inside a setter.
7. It provides controlled access to object data.
8. @property is a more Pythonic approach to getters and setters.
"""


# ---------------- Concept 1: Basic @property ----------------

class Student:

    def __init__(self, name):
        self.__name = name

    # Create a property
    @property
    def name(self):
        return self.__name

student1 = Student("Aditya")

# Access property like an attribute
print(student1.name)



# ---------------- Concept 2: @property as a Getter ----------------

class Student:

    def __init__(self, marks):
        self.__marks = marks

    # Getter using @property
    @property
    def marks(self):
        return self.__marks

student1 = Student(95)

# Get value without parentheses
print("Marks:", student1.marks)



# ---------------- Concept 3: @property with Multiple Attributes ----------------

class Student:

    def __init__(self, name, age, marks):
        self.__name = name
        self.__age = age
        self.__marks = marks

    # Property for name
    @property
    def name(self):
        return self.__name

    # Property for age
    @property
    def age(self):
        return self.__age

    # Property for marks
    @property
    def marks(self):
        return self.__marks

student1 = Student("Aditya", 20, 95)

print("Name:", student1.name)
print("Age:", student1.age)
print("Marks:", student1.marks)



# ---------------- Concept 4: @property with Setter ----------------

class Student:

    def __init__(self, marks):
        self.__marks = marks

    # Getter
    @property
    def marks(self):
        return self.__marks

    # Setter
    @marks.setter
    def marks(self, marks):
        self.__marks = marks

student1 = Student(80)

print("Before:", student1.marks)

# Set value like an attribute
student1.marks = 95

print("After:", student1.marks)



# ---------------- Concept 5: @property Setter with Validation ----------------

class Student:

    def __init__(self, marks):
        self.__marks = marks

    # Getter
    @property
    def marks(self):
        return self.__marks

    # Validate marks before updating
    @marks.setter
    def marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
        else:
            print("Invalid marks")

student1 = Student(80)

print("Marks:", student1.marks)

# Set valid value
student1.marks = 95

print("Updated Marks:", student1.marks)

# Try invalid value
student1.marks = 120



# ---------------- Concept 6: Read-Only Property ----------------

class Student:

    def __init__(self, name):
        self.__name = name

    # Create read-only property
    @property
    def name(self):
        return self.__name

student1 = Student("Aditya")

# Read property
print("Name:", student1.name)

# No setter is defined
# student1.name = "Rahul"



# ---------------- Concept 7: @property for Calculated Value ----------------

class Rectangle:

    def __init__(self, length, width):
        self.length = length
        self.width = width

    # Calculate area automatically
    @property
    def area(self):
        return self.length * self.width

rectangle = Rectangle(10, 5)

# Access calculated value like an attribute
print("Area:", rectangle.area)



# ---------------- Concept 8: @property with Computed Result ----------------

class Student:

    def __init__(self, marks):
        self.marks = marks

    # Calculate result from marks
    @property
    def result(self):
        if self.marks >= 40:
            return "Pass"
        return "Fail"

student1 = Student(75)
student2 = Student(30)

print("Student 1:", student1.result)
print("Student 2:", student2.result)



# ---------------- Concept 9: @property with Getter and Setter ----------------

class BankAccount:

    def __init__(self, balance):
        self.__balance = balance

    # Getter
    @property
    def balance(self):
        return self.__balance

    # Setter with validation
    @balance.setter
    def balance(self, balance):
        if balance >= 0:
            self.__balance = balance
        else:
            print("Balance cannot be negative")

account = BankAccount(1000)

print("Balance:", account.balance)

# Update balance
account.balance = 1500

print("Updated Balance:", account.balance)

# Try invalid value
account.balance = -500



# ---------------- Concept 10: @property vs Normal Method ----------------

class Student:

    def __init__(self, name):
        self.__name = name

    # Property
    @property
    def name(self):
        return self.__name

    # Normal method
    def get_name(self):
        return self.__name

student1 = Student("Aditya")

# Property does not require parentheses
print(student1.name)

# Normal method requires parentheses
print(student1.get_name())