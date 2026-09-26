# ---------------- Operator Overloading ----------------

"""
Definition:
-----------
Operator Overloading allows operators such as +, -, *, ==, <, >, etc. to
perform different operations when they are used with objects of a class.
In Python, operator overloading is implemented using special methods
(also called magic or dunder methods).

Syntax:
-------
def __add__(self, other):
    # Define behavior of +

def __sub__(self, other):
    # Define behavior of -

def __mul__(self, other):
    # Define behavior of *

def __eq__(self, other):
    # Define behavior of ==

Examples:
---------
a + b       -> a.__add__(b)
a - b       -> a.__sub__(b)
a * b       -> a.__mul__(b)
a == b      -> a.__eq__(b)
a < b       -> a.__lt__(b)
a > b       -> a.__gt__(b)

Logic:
------
Step 1: Create a class.
Step 2: Define the required special method inside the class.
Step 3: Create objects of the class.
Step 4: Use the operator with those objects.
Step 5: Python internally calls the corresponding special method.

Important Points:
-----------------
1. Operator overloading allows operators to work with user-defined objects.
2. Special methods such as __add__(), __sub__(), and __eq__() are used.
3. Operators can have different behavior for different data types.
4. Operator overloading is an important part of polymorphism in Python.
5. __add__() is used for +, __sub__() for -, and __mul__() for *.
6. __eq__() is used for ==, __lt__() for <, and __gt__() for >.
7. The special method should normally return the result of the operation.
"""


# ---------------- Concept 1: Addition Operator Overloading ----------------

class Number:
    def __init__(self, value):
        # Store the number
        self.value = value

    # Define the behavior of +
    def __add__(self, other):
        return self.value + other.value


num1 = Number(10)
num2 = Number(20)

# Python internally calls num1.__add__(num2)
result = num1 + num2

print("Addition:", result)



# ---------------- Concept 2: Subtraction Operator Overloading ----------------

class Number:
    def __init__(self, value):
        # Store the number
        self.value = value

    # Define the behavior of -
    def __sub__(self, other):
        return self.value - other.value


num1 = Number(50)
num2 = Number(20)

result = num1 - num2

print("Subtraction:", result)



# ---------------- Concept 3: Multiplication Operator Overloading ----------------

class Number:
    def __init__(self, value):
        # Store the number
        self.value = value

    # Define the behavior of *
    def __mul__(self, other):
        return self.value * other.value


num1 = Number(5)
num2 = Number(4)

result = num1 * num2

print("Multiplication:", result)



# ---------------- Concept 4: Equality Operator Overloading ----------------

class Student:
    def __init__(self, name, marks):
        # Store student details
        self.name = name
        self.marks = marks

    # Define the behavior of ==
    def __eq__(self, other):
        return self.marks == other.marks


student1 = Student("Aditya", 90)
student2 = Student("Rahul", 90)
student3 = Student("Aman", 80)

print("Student 1 == Student 2:", student1 == student2)
print("Student 1 == Student 3:", student1 == student3)



# ---------------- Concept 5: Comparison Operator Overloading ----------------

class Student:
    def __init__(self, name, marks):
        # Store student details
        self.name = name
        self.marks = marks

    # Define the behavior of >
    def __gt__(self, other):
        return self.marks > other.marks

    # Define the behavior of <
    def __lt__(self, other):
        return self.marks < other.marks


student1 = Student("Aditya", 90)
student2 = Student("Rahul", 80)

print("Student 1 > Student 2:", student1 > student2)
print("Student 1 < Student 2:", student1 < student2)



# ---------------- Concept 6: Multiple Operators in One Class ----------------

class Calculator:
    def __init__(self, value):
        # Store the value
        self.value = value

    # Define +
    def __add__(self, other):
        return self.value + other.value

    # Define -
    def __sub__(self, other):
        return self.value - other.value

    # Define *
    def __mul__(self, other):
        return self.value * other.value

    # Define /
    def __truediv__(self, other):
        return self.value / other.value


num1 = Calculator(20)
num2 = Calculator(5)

print("Addition:", num1 + num2)
print("Subtraction:", num1 - num2)
print("Multiplication:", num1 * num2)
print("Division:", num1 / num2)



# ---------------- Concept 7: Operator Overloading with Strings ----------------

class Message:
    def __init__(self, text):
        # Store the message
        self.text = text

    # Define + for combining messages
    def __add__(self, other):
        return Message(self.text + " " + other.text)


message1 = Message("Hello")
message2 = Message("World")

# Combine two Message objects
result = message1 + message2

print(result.text)



# ---------------- Concept 8: Common Operator Overloading Methods ----------------

"""
Common Operators:
-----------------
+       -> __add__()
-       -> __sub__()
*       -> __mul__()
/       -> __truediv__()
//      -> __floordiv__()
%       -> __mod__()
**      -> __pow__()
==      -> __eq__()
!=      -> __ne__()
<       -> __lt__()
<=      -> __le__()
>       -> __gt__()
>=      -> __ge__()
"""


class Number:
    def __init__(self, value):
        # Store the number
        self.value = value

    # Define +
    def __add__(self, other):
        return self.value + other.value

    # Define ==
    def __eq__(self, other):
        return self.value == other.value

    # Define >
    def __gt__(self, other):
        return self.value > other.value


num1 = Number(10)
num2 = Number(20)

print("Addition:", num1 + num2)
print("Equal:", num1 == num2)
print("Greater:", num1 > num2)