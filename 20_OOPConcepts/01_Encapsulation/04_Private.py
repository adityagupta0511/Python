# ---------------- Private ----------------

"""
Definition:
-----------
A private attribute or method is a member intended to be accessed only from
inside the class.

In Python, a private member is created by using double underscores (__) before
its name. Python applies name mangling to private attributes and methods.

Syntax:
-------
class ClassName:

    def __init__(self, value):
        self.__attribute = value

    def __method(self):
        # method body

object_name = ClassName(value)

Examples:
---------
class Student:

    def __init__(self, marks):
        self.__marks = marks

    def get_marks(self):
        return self.__marks

student1 = Student(95)

print(student1.get_marks())

Logic:
------
Step 1: Define an attribute or method with double underscores (__).
Step 2: Python applies name mangling to the private member.
Step 3: The private member can be accessed directly inside the class.
Step 4: Use public methods to access or modify private data.
Step 5: Outside direct access using the original name is not allowed.

Important Points:
-----------------
1. Private members use double underscores (__).
2. Private members are intended for internal use within the class.
3. Private attributes can be accessed directly inside the class.
4. Private members are name-mangled by Python.
5. Direct access using object.__attribute is not normally possible.
6. Public getter and setter methods can be used to access private data.
7. Private methods can be called by other methods inside the class.
8. Python's private mechanism is based on name mangling, not strict security.
"""


# ---------------- Concept 1: Creating a Private Attribute ----------------

class Student:

    def __init__(self, marks):
        # Create a private attribute
        self.__marks = marks

student1 = Student(95)

# Direct access is not allowed
# print(student1.__marks)



# ---------------- Concept 2: Accessing Private Attribute Inside Class ----------------

class Student:

    def __init__(self, marks):
        self.__marks = marks

    # Access private attribute inside class
    def display(self):
        print("Marks:", self.__marks)

student1 = Student(95)

# Call public method
student1.display()



# ---------------- Concept 3: Private Attribute with Getter Method ----------------

class Student:

    def __init__(self, marks):
        self.__marks = marks

    # Return private attribute
    def get_marks(self):
        return self.__marks

student1 = Student(95)

# Access private data through method
print("Marks:", student1.get_marks())



# ---------------- Concept 4: Private Attribute with Setter Method ----------------

class Student:

    def __init__(self, marks):
        self.__marks = marks

    # Get private attribute
    def get_marks(self):
        return self.__marks

    # Change private attribute
    def set_marks(self, marks):
        self.__marks = marks

student1 = Student(80)

print("Before:", student1.get_marks())

# Update private data
student1.set_marks(95)

print("After:", student1.get_marks())



# ---------------- Concept 5: Private Attribute with Validation ----------------

class Student:

    def __init__(self, marks):
        self.__marks = marks

    # Validate before changing marks
    def set_marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks

    # Return current marks
    def get_marks(self):
        return self.__marks

student1 = Student(80)

print("Before:", student1.get_marks())

# Valid value
student1.set_marks(95)

print("After:", student1.get_marks())

# Invalid value is ignored
student1.set_marks(120)

print("Final:", student1.get_marks())



# ---------------- Concept 6: Private Method ----------------

class Student:

    def __init__(self, name):
        self.name = name

    # Create a private method
    def __display(self):
        print("Student Name:", self.name)

    # Call private method inside class
    def show(self):
        self.__display()

student1 = Student("Aditya")

# Call public method
student1.show()



# ---------------- Concept 7: Private Method with Another Method ----------------

class Calculator:

    # Private calculation method
    def __add(self, a, b):
        return a + b

    # Public method
    def calculate(self, a, b):
        return self.__add(a, b)

calculator = Calculator()

# Use public method
print(calculator.calculate(10, 20))



# ---------------- Concept 8: Private Attributes with Multiple Objects ----------------

class Student:

    def __init__(self, name, marks):
        self.name = name

        # Each object has its own private attribute
        self.__marks = marks

    def get_marks(self):
        return self.__marks

student1 = Student("Aditya", 95)
student2 = Student("Rahul", 85)

# Each object has different private data
print(student1.name, student1.get_marks())
print(student2.name, student2.get_marks())



# ---------------- Concept 9: Name Mangling ----------------

class Student:

    def __init__(self, marks):
        # Private attribute
        self.__marks = marks

student1 = Student(95)

# Python changes __marks to _Student__marks internally
print(student1._Student__marks)



# ---------------- Concept 10: Encapsulation Using Private Data ----------------

class BankAccount:

    def __init__(self, balance):
        # Keep balance private
        self.__balance = balance

    # Safely read balance
    def get_balance(self):
        return self.__balance

    # Safely update balance
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

account = BankAccount(1000)

print("Balance:", account.get_balance())

# Update private data through method
account.deposit(500)

print("Updated Balance:", account.get_balance())