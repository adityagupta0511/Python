# ---------------- Protected ----------------

"""
Definition:
-----------
A protected attribute or method is a member intended for use inside the class
and its subclasses.

In Python, a protected member is created by using a single underscore (_) before
its name. This is a naming convention, not strict access restriction.

Syntax:
-------
class ClassName:

    def __init__(self, value):
        self._attribute = value

    def _method(self):
        # method body

object_name = ClassName(value)
object_name._attribute
object_name._method()

Examples:
---------
class Student:

    def __init__(self, name, marks):
        self.name = name
        self._marks = marks

student1 = Student("Aditya", 95)

print(student1._marks)

Logic:
------
Step 1: Define an attribute or method with a single underscore (_).
Step 2: The underscore indicates that the member is intended for internal use.
Step 3: The protected member can be accessed inside the class.
Step 4: Subclasses can also use the protected member.
Step 5: Python does not strictly prevent outside access to protected members.

Important Points:
-----------------
1. Protected members use a single underscore (_).
2. They are intended for internal use.
3. Protected members can be accessed inside the class.
4. Subclasses can access protected members.
5. Python does not provide strict protected access control.
6. Outside access is technically possible but generally discouraged.
7. _name is a convention that communicates "internal use".
8. Protected is different from private, which uses double underscores (__).
"""


# ---------------- Concept 1: Creating a Protected Attribute ----------------

class Student:

    def __init__(self, name, marks):
        self.name = name

        # Create a protected attribute
        self._marks = marks

student1 = Student("Aditya", 95)

# Access protected attribute
print(student1._marks)



# ---------------- Concept 2: Protected Attribute Inside the Class ----------------

class Student:

    def __init__(self, name, marks):
        self.name = name
        self._marks = marks

    # Access protected attribute inside class
    def display_marks(self):
        print("Marks:", self._marks)

student1 = Student("Aditya", 95)

# Call method
student1.display_marks()



# ---------------- Concept 3: Protected Method ----------------

class Student:

    def __init__(self, name):
        self.name = name

    # Create protected method
    def _display_name(self):
        print("Name:", self.name)

student1 = Student("Aditya")

# Call protected method
student1._display_name()



# ---------------- Concept 4: Protected Attribute in a Subclass ----------------

class Student:

    def __init__(self, name, marks):
        self.name = name
        self._marks = marks


class GraduateStudent(Student):

    # Access protected attribute from parent class
    def display_marks(self):
        print("Marks:", self._marks)

student1 = GraduateStudent("Aditya", 95)

# Call subclass method
student1.display_marks()



# ---------------- Concept 5: Protected Method in a Subclass ----------------

class Student:

    def _display(self):
        print("Student display method")


class GraduateStudent(Student):

    def show(self):
        # Call protected method from parent class
        self._display()

student1 = GraduateStudent()

# Call public method
student1.show()



# ---------------- Concept 6: Protected Attribute Can Be Modified ----------------

class Student:

    def __init__(self, marks):
        self._marks = marks

student1 = Student(80)

print("Before:", student1._marks)

# Modify protected attribute
student1._marks = 95

print("After:", student1._marks)



# ---------------- Concept 7: Protected Attribute with Public Methods ----------------

class BankAccount:

    def __init__(self, balance):
        # Keep balance intended for internal use
        self._balance = balance

    # Public method
    def deposit(self, amount):
        if amount > 0:
            self._balance += amount

    # Public method
    def get_balance(self):
        return self._balance

account = BankAccount(1000)

print("Balance:", account.get_balance())

# Update balance through public method
account.deposit(500)

print("Updated Balance:", account.get_balance())



# ---------------- Concept 8: Protected vs Public ----------------

class Student:

    def __init__(self, name, marks):
        # Public attribute
        self.name = name

        # Protected attribute
        self._marks = marks

student1 = Student("Aditya", 95)

# Access public attribute
print(student1.name)

# Protected access is possible but discouraged
print(student1._marks)



# ---------------- Concept 9: Protected vs Private ----------------

class Student:

    def __init__(self, name, marks):
        # Protected attribute
        self._marks = marks

        # Private attribute
        self.__age = 20

student1 = Student("Aditya", 95)

# Protected attribute can be accessed directly
print(student1._marks)

# Private attribute cannot be accessed using its original name
# print(student1.__age)



# ---------------- Concept 10: Naming Convention of Protected Members ----------------

class Student:

    def __init__(self):
        # Single underscore indicates protected intent
        self._name = "Aditya"
        self._marks = 95

    # Protected method
    def _display(self):
        print("Name:", self._name)
        print("Marks:", self._marks)

student1 = Student()

# Public method can use protected method
student1._display()