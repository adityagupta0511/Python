# ---------------- Abstract Methods ----------------

"""
Definition:
-----------
An Abstract Method is a method that is declared in an abstract class but does
not provide its complete implementation.
It defines what a child class must do, while the child class defines how to do it.
In Python, abstract methods are created using the @abstractmethod decorator
from the abc module.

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
        print("Dog says: Woof")

Logic:
------
Step 1: Import ABC and abstractmethod from the abc module.
Step 2: Create an abstract class by inheriting from ABC.
Step 3: Use @abstractmethod to declare an abstract method.
Step 4: Define the required method in the child class.
Step 5: Create the child class object after implementing the method.
Step 6: Call the implemented method using the child object.

Important Points:
-----------------
1. An abstract method defines a required method for child classes.
2. It is declared using the @abstractmethod decorator.
3. Abstract methods are normally defined inside an abstract class.
4. A child class must implement all inherited abstract methods to be instantiated.
5. An abstract method can contain only pass or can have a default implementation.
6. An abstract class containing unimplemented abstract methods cannot be instantiated.
7. Abstract methods help enforce a common interface among child classes.
8. Abstract methods are commonly used with ABC from the abc module.
"""


# ---------------- Concept 1: Creating an Abstract Method ----------------

from abc import ABC, abstractmethod


# Create an abstract class
class Animal(ABC):

    # Declare an abstract method
    @abstractmethod
    def sound(self):
        pass


class Dog(Animal):

    # Implement the abstract method
    def sound(self):
        print("Dog says: Woof")


dog = Dog()

dog.sound()



# ---------------- Concept 2: Abstract Method Must Be Implemented ----------------

from abc import ABC, abstractmethod


class Vehicle(ABC):

    # Define the required behavior
    @abstractmethod
    def start(self):
        pass


class Car(Vehicle):

    # Implement start()
    def start(self):
        print("Car is starting")


car = Car()

car.start()



# ---------------- Concept 3: Error When Abstract Method Is Not Implemented ----------------

from abc import ABC, abstractmethod


class Animal(ABC):

    # Declare an abstract method
    @abstractmethod
    def sound(self):
        pass


class Dog(Animal):

    # sound() is not implemented
    pass


# Dog cannot be instantiated because sound() is missing
try:
    dog = Dog()
except TypeError:
    print("Abstract method must be implemented")



# ---------------- Concept 4: Multiple Abstract Methods ----------------

from abc import ABC, abstractmethod


class Shape(ABC):

    # Define the first required method
    @abstractmethod
    def area(self):
        pass

    # Define the second required method
    @abstractmethod
    def perimeter(self):
        pass


class Rectangle(Shape):

    def __init__(self, length, width):
        # Store dimensions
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



# ---------------- Concept 5: Different Implementations of the Same Abstract Method ----------------

from abc import ABC, abstractmethod


class Payment(ABC):

    # Define the common payment method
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



# ---------------- Concept 6: Abstract Method with Parameters ----------------

from abc import ABC, abstractmethod


class Employee(ABC):

    # Define an abstract method with parameters
    @abstractmethod
    def calculate_salary(self, hours):
        pass


class PartTimeEmployee(Employee):

    # Implement salary calculation
    def calculate_salary(self, hours):
        return hours * 500


employee = PartTimeEmployee()

print("Salary:", employee.calculate_salary(20))



# ---------------- Concept 7: Abstract Method with Return Value ----------------

from abc import ABC, abstractmethod


class Calculator(ABC):

    # Define an abstract method that returns a value
    @abstractmethod
    def calculate(self, a, b):
        pass


class Addition(Calculator):

    # Return the addition result
    def calculate(self, a, b):
        return a + b


class Multiplication(Calculator):

    # Return the multiplication result
    def calculate(self, a, b):
        return a * b


addition = Addition()
multiplication = Multiplication()

print("Addition:", addition.calculate(10, 20))
print("Multiplication:", multiplication.calculate(10, 20))



# ---------------- Concept 8: Abstract Method and Polymorphism ----------------

from abc import ABC, abstractmethod


class Animal(ABC):

    # Define a common interface
    @abstractmethod
    def sound(self):
        pass


class Dog(Animal):

    # Provide Dog's implementation
    def sound(self):
        print("Dog says: Woof")


class Cat(Animal):

    # Provide Cat's implementation
    def sound(self):
        print("Cat says: Meow")


# Create different child objects
animals = [Dog(), Cat()]

# Same method call gives different behavior
for animal in animals:
    animal.sound()