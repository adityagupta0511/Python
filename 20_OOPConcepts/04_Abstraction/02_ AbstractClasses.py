# ---------------- Abstract Classes ----------------

"""
Definition:
-----------
An Abstract Class is a class that is designed to be a blueprint for other
classes. It can contain abstract methods that must be implemented by its
child classes.
In Python, abstract classes are created using ABC (Abstract Base Class) from
the abc module.

Syntax:
-------
from abc import ABC, abstractmethod

class ClassName(ABC):
    @abstractmethod
    def method_name(self):
        pass

Examples:
---------
class Animal(ABC):
    @abstractmethod
    def sound(self):
        pass

class Dog(Animal):
    def sound(self):
        print("Woof")

Logic:
------
Step 1: Import ABC and abstractmethod from the abc module.
Step 2: Create a class that inherits from ABC.
Step 3: Define abstract methods using @abstractmethod.
Step 4: Create child classes that inherit from the abstract class.
Step 5: Implement the abstract methods in the child classes.
Step 6: Create objects of the concrete child classes.

Important Points:
-----------------
1. An abstract class is used as a blueprint for child classes.
2. An abstract class inherits from ABC.
3. Abstract methods are created using @abstractmethod.
4. An abstract class cannot be instantiated directly when it has abstract methods.
5. A child class must implement all inherited abstract methods to be instantiated.
6. An abstract class can contain both abstract and normal methods.
7. Abstract classes help enforce a common structure among related classes.
8. The abc module is used to implement abstract classes in Python.
"""


# ---------------- Concept 1: Creating an Abstract Class ----------------

from abc import ABC, abstractmethod


# Create an abstract class
class Animal(ABC):

    # Define an abstract method
    @abstractmethod
    def sound(self):
        pass


# Create a child class
class Dog(Animal):

    # Implement the abstract method
    def sound(self):
        print("Dog says: Woof")


dog = Dog()

dog.sound()



# ---------------- Concept 2: Abstract Class Cannot Be Instantiated ----------------

from abc import ABC, abstractmethod


class Vehicle(ABC):

    # Define an abstract method
    @abstractmethod
    def start(self):
        pass


# Vehicle cannot be instantiated directly
try:
    vehicle = Vehicle()
except TypeError:
    print("Abstract class cannot be instantiated")



# ---------------- Concept 3: Child Class Must Implement Abstract Method ----------------

from abc import ABC, abstractmethod


class Animal(ABC):

    # Force child classes to implement sound()
    @abstractmethod
    def sound(self):
        pass


class Dog(Animal):

    # Implement the required method
    def sound(self):
        print("Dog says: Woof")


class Cat(Animal):

    # Implement the required method
    def sound(self):
        print("Cat says: Meow")


dog = Dog()
cat = Cat()

dog.sound()
cat.sound()



# ---------------- Concept 4: Abstract Class with Normal Method ----------------

from abc import ABC, abstractmethod


class Animal(ABC):

    # Define an abstract method
    @abstractmethod
    def sound(self):
        pass

    # Define a normal method
    def sleep(self):
        print("Animal is sleeping")


class Dog(Animal):

    # Implement the abstract method
    def sound(self):
        print("Dog says: Woof")


dog = Dog()

dog.sound()
dog.sleep()



# ---------------- Concept 5: Abstract Class with Multiple Abstract Methods ----------------

from abc import ABC, abstractmethod


class Shape(ABC):

    # Define the first abstract method
    @abstractmethod
    def area(self):
        pass

    # Define the second abstract method
    @abstractmethod
    def perimeter(self):
        pass


class Rectangle(Shape):

    def __init__(self, length, width):
        # Store rectangle dimensions
        self.length = length
        self.width = width

    # Implement area()
    def area(self):
        return self.length * self.width

    # Implement perimeter()
    def perimeter(self):
        return 2 * (self.length + self.width)


rectangle = Rectangle(10, 5)

print("Area:", rectangle.area())
print("Perimeter:", rectangle.perimeter())



# ---------------- Concept 6: Incomplete Child Class ----------------

from abc import ABC, abstractmethod


class Animal(ABC):

    # Define an abstract method
    @abstractmethod
    def sound(self):
        pass

    # Define another abstract method
    @abstractmethod
    def move(self):
        pass


class Dog(Animal):

    # Implement only sound()
    def sound(self):
        print("Dog says: Woof")


# Dog cannot be instantiated because move() is not implemented
try:
    dog = Dog()
except TypeError:
    print("Child class must implement all abstract methods")



# ---------------- Concept 7: Abstract Class with Different Implementations ----------------

from abc import ABC, abstractmethod


class Payment(ABC):

    # Define the common requirement
    @abstractmethod
    def pay(self, amount):
        pass


class UPI(Payment):

    # Implement payment using UPI
    def pay(self, amount):
        print("Paid ₹", amount, "using UPI")


class CreditCard(Payment):

    # Implement payment using Credit Card
    def pay(self, amount):
        print("Paid ₹", amount, "using Credit Card")


class Cash(Payment):

    # Implement payment using Cash
    def pay(self, amount):
        print("Paid ₹", amount, "using Cash")


upi = UPI()
credit_card = CreditCard()
cash = Cash()

upi.pay(500)
credit_card.pay(1000)
cash.pay(300)



# ---------------- Concept 8: Abstract Class as a Common Blueprint ----------------

from abc import ABC, abstractmethod


class Employee(ABC):

    # Define what every employee must provide
    @abstractmethod
    def calculate_salary(self):
        pass

    # Define common behavior
    def display_role(self):
        print("This is an employee")


class FullTimeEmployee(Employee):

    # Implement salary calculation
    def calculate_salary(self):
        return 50000


class PartTimeEmployee(Employee):

    # Implement salary calculation
    def calculate_salary(self):
        return 25000


full_time = FullTimeEmployee()
part_time = PartTimeEmployee()

full_time.display_role()
print("Full-Time Salary:", full_time.calculate_salary())

part_time.display_role()
print("Part-Time Salary:", part_time.calculate_salary())