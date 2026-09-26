# ---------------- Introduction of Abstraction ----------------

"""
Definition:
-----------
Abstraction is an Object-Oriented Programming concept that hides unnecessary
implementation details and shows only the essential features to the user.
It focuses on what an object does rather than how it does it.

Syntax:
-------
from abc import ABC, abstractmethod

class ClassName(ABC):
    @abstractmethod
    def method_name(self):
        pass

Examples:
---------
A user presses the brake pedal to stop a car without knowing the internal
working of the braking system.

In Python, abstraction is commonly implemented using:
1. Abstract Base Classes (ABC)
2. @abstractmethod

Logic:
------
Step 1: Import ABC and abstractmethod from the abc module.
Step 2: Create an abstract class by inheriting from ABC.
Step 3: Define an abstract method using @abstractmethod.
Step 4: Child classes must provide the implementation of the abstract method.
Step 5: The abstract class defines what must be done, while child classes
        define how it is done.

Important Points:
-----------------
1. Abstraction hides implementation details.
2. Abstraction shows only essential functionality.
3. Python provides ABC and @abstractmethod for implementing abstraction.
4. An abstract class cannot normally be instantiated directly.
5. An abstract method is declared using @abstractmethod.
6. A child class must implement all required abstract methods to be instantiated.
7. Abstraction helps create a common structure for related classes.
8. Abstraction is different from encapsulation: abstraction hides complexity,
   while encapsulation controls access to data and methods.
"""


# ---------------- Concept 1: Real-Life Example of Abstraction ----------------

class Car:
    # Provide the essential functionality
    def start(self):
        print("Car started")

    def stop(self):
        print("Car stopped")


car = Car()

# User only needs to know what the car can do
car.start()
car.stop()



# ---------------- Concept 2: Abstract Class ----------------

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

# Call the implemented method
dog.sound()



# ---------------- Concept 3: Abstract Method ----------------

from abc import ABC, abstractmethod


class Vehicle(ABC):

    # Child classes must implement this method
    @abstractmethod
    def start(self):
        pass


class Car(Vehicle):

    # Provide the actual implementation
    def start(self):
        print("Car starts with a key")


class Bike(Vehicle):

    # Provide a different implementation
    def start(self):
        print("Bike starts with a button")


car = Car()
bike = Bike()

car.start()
bike.start()



# ---------------- Concept 4: Abstract Class Cannot Be Instantiated ----------------

from abc import ABC, abstractmethod


class Animal(ABC):

    # Declare an abstract method
    @abstractmethod
    def sound(self):
        pass


# Animal() cannot be instantiated because sound() is not implemented
try:
    animal = Animal()
except TypeError:
    print("Abstract class cannot be instantiated directly")



# ---------------- Concept 5: Child Class Must Implement Abstract Method ----------------

from abc import ABC, abstractmethod


class Shape(ABC):

    # Force child classes to implement area()
    @abstractmethod
    def area(self):
        pass


class Circle(Shape):

    # Implement the required method
    def area(self):
        print("Calculating Circle area")


circle = Circle()

circle.area()



# ---------------- Concept 6: Abstraction with Multiple Child Classes ----------------

from abc import ABC, abstractmethod


class Payment(ABC):

    # Define the common functionality
    @abstractmethod
    def pay(self, amount):
        pass


class CreditCardPayment(Payment):

    # Implement payment using a credit card
    def pay(self, amount):
        print("Paid ₹", amount, "using Credit Card")


class UPIPayment(Payment):

    # Implement payment using UPI
    def pay(self, amount):
        print("Paid ₹", amount, "using UPI")


credit_card = CreditCardPayment()
upi = UPIPayment()

credit_card.pay(1000)
upi.pay(500)



# ---------------- Concept 7: Abstraction Defines What, Child Class Defines How ----------------

from abc import ABC, abstractmethod


class Notification(ABC):

    # Define what every notification must do
    @abstractmethod
    def send(self):
        pass


class EmailNotification(Notification):

    # Define how email notification works
    def send(self):
        print("Sending notification through Email")


class SMSNotification(Notification):

    # Define how SMS notification works
    def send(self):
        print("Sending notification through SMS")


email = EmailNotification()
sms = SMSNotification()

email.send()
sms.send()



# ---------------- Concept 8: Abstraction with Common Interface ----------------

from abc import ABC, abstractmethod


class Employee(ABC):

    # Define a common interface
    @abstractmethod
    def calculate_salary(self):
        pass


class FullTimeEmployee(Employee):

    # Implement salary calculation
    def calculate_salary(self):
        return 50000


class PartTimeEmployee(Employee):

    # Implement salary calculation differently
    def calculate_salary(self):
        return 25000


full_time = FullTimeEmployee()
part_time = PartTimeEmployee()

print("Full-Time Salary:", full_time.calculate_salary())
print("Part-Time Salary:", part_time.calculate_salary())