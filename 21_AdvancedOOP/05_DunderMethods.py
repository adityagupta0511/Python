# ---------------- Dunder Methods ----------------

"""
Definition:
-----------
Dunder Methods are special methods in Python whose names begin and end with
double underscores.
The word "dunder" means "double underscore".
They allow objects to work with built-in Python operations such as object
creation, printing, comparison, arithmetic, length, and iteration.

Syntax:
-------
def __method_name__(self, parameters):
    # Method body
    pass

Examples:
---------
__init__()       -> Initializes an object
__str__()        -> Defines string representation
__repr__()       -> Defines developer-friendly representation
__len__()        -> Defines behavior of len()
__add__()        -> Defines behavior of +
__eq__()         -> Defines behavior of ==
__lt__()         -> Defines behavior of <
__del__()        -> Called when an object is being finalized

Logic:
------
Step 1: Create a class.
Step 2: Define the required dunder method inside the class.
Step 3: Create an object of the class.
Step 4: Perform the related Python operation.
Step 5: Python automatically calls the corresponding dunder method.

Important Points:
-----------------
1. Dunder means double underscore.
2. Dunder methods have names such as __init__() and __str__().
3. Python calls many dunder methods automatically.
4. Dunder methods allow user-defined objects to work with Python syntax.
5. __init__() is commonly used to initialize objects.
6. __str__() defines the user-friendly string representation of an object.
7. __repr__() defines a more detailed representation of an object.
8. Operator overloading uses dunder methods such as __add__() and __eq__().
"""


# ---------------- Concept 1: __init__() Dunder Method ----------------

class Student:
    def __init__(self, name, age):
        # Initialize object data
        self.name = name
        self.age = age


student = Student("Aditya", 20)

print("Name:", student.name)
print("Age:", student.age)



# ---------------- Concept 2: __str__() Dunder Method ----------------

class Student:
    def __init__(self, name, age):
        # Store student details
        self.name = name
        self.age = age

    # Define user-friendly object representation
    def __str__(self):
        return f"Student Name: {self.name}, Age: {self.age}"


student = Student("Aditya", 20)

# Python automatically calls __str__()
print(student)



# ---------------- Concept 3: __repr__() Dunder Method ----------------

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # Define developer-friendly representation
    def __repr__(self):
        return f"Student('{self.name}', {self.age})"


student = Student("Aditya", 20)

# repr() calls __repr__()
print(repr(student))



# ---------------- Concept 4: __len__() Dunder Method ----------------

class Team:
    def __init__(self, players):
        # Store players
        self.players = players

    # Define behavior of len()
    def __len__(self):
        return len(self.players)


team = Team(["Rahul", "Aman", "Vikas"])

# Python automatically calls __len__()
print("Number of Players:", len(team))



# ---------------- Concept 5: __add__() Dunder Method ----------------

class Number:
    def __init__(self, value):
        # Store the number
        self.value = value

    # Define behavior of +
    def __add__(self, other):
        return Number(self.value + other.value)

    def __str__(self):
        return str(self.value)


num1 = Number(10)
num2 = Number(20)

# Python automatically calls __add__()
result = num1 + num2

print("Result:", result)



# ---------------- Concept 6: __eq__() and __lt__() Dunder Methods ----------------

class Student:
    def __init__(self, marks):
        # Store marks
        self.marks = marks

    # Define behavior of ==
    def __eq__(self, other):
        return self.marks == other.marks

    # Define behavior of <
    def __lt__(self, other):
        return self.marks < other.marks


student1 = Student(90)
student2 = Student(90)
student3 = Student(80)

print("Student 1 == Student 2:", student1 == student2)
print("Student 3 < Student 1:", student3 < student1)



# ---------------- Concept 7: __getitem__() Dunder Method ----------------

class Team:
    def __init__(self, players):
        # Store players
        self.players = players

    # Define behavior of indexing
    def __getitem__(self, index):
        return self.players[index]


team = Team(["Rahul", "Aman", "Vikas"])

# Python automatically calls __getitem__()
print("First Player:", team[0])
print("Second Player:", team[1])



# ---------------- Concept 8: __contains__() Dunder Method ----------------

class Team:
    def __init__(self, players):
        # Store players
        self.players = players

    # Define behavior of in
    def __contains__(self, player):
        return player in self.players


team = Team(["Rahul", "Aman", "Vikas"])

# Python automatically calls __contains__()
print("Rahul" in team)
print("Aditya" in team)



# ---------------- Concept 9: Common Dunder Methods ----------------

"""
Common Dunder Methods:
----------------------
__init__()       -> Initialize an object
__str__()        -> User-friendly string representation
__repr__()       -> Developer-friendly representation
__len__()        -> len(object)
__add__()        -> object1 + object2
__sub__()        -> object1 - object2
__mul__()        -> object1 * object2
__truediv__()    -> object1 / object2
__eq__()         -> object1 == object2
__ne__()         -> object1 != object2
__lt__()         -> object1 < object2
__le__()         -> object1 <= object2
__gt__()         -> object1 > object2
__ge__()         -> object1 >= object2
__getitem__()    -> object[index]
__contains__()   -> value in object
__iter__()       -> Make an object iterable
__next__()       -> Get the next item
"""


# ---------------- Concept 10: Dunder Methods Working Together ----------------

class Product:
    def __init__(self, name, price):
        # Store product details
        self.name = name
        self.price = price

    # Define string representation
    def __str__(self):
        return f"{self.name} - ₹{self.price}"

    # Define addition of product prices
    def __add__(self, other):
        return self.price + other.price

    # Define equality based on price
    def __eq__(self, other):
        return self.price == other.price


product1 = Product("Laptop", 50000)
product2 = Product("Mobile", 20000)
product3 = Product("Tablet", 50000)

print(product1)
print(product2)

print("Total Price:", product1 + product2)
print("Product 1 == Product 3:", product1 == product3)