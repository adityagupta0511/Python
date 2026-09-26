# ---------------- Introduction of Inheritance ----------------

"""
Definition:
-----------
Inheritance is an Object-Oriented Programming (OOP) concept in which one class
inherits attributes and methods from another class.

The class being inherited from is called the parent class (base class).
The class that inherits from it is called the child class (derived class).

Syntax:
-------
class Parent:
    # Parent class members

class Child(Parent):
    # Child class members

Examples:
---------
class Animal:

    def eat(self):
        print("Animal is eating")

class Dog(Animal):
    pass

dog1 = Dog()
dog1.eat()

Logic:
------
Step 1: Create a parent class.
Step 2: Define common attributes and methods in the parent class.
Step 3: Create a child class and place the parent class inside parentheses.
Step 4: The child class inherits the parent's accessible members.
Step 5: Create an object of the child class.
Step 6: Use the inherited members through the child object.

Important Points:
-----------------
1. Inheritance allows one class to inherit from another class.
2. The parent class is also called the base or superclass.
3. The child class is also called the derived or subclass.
4. A child class can use methods and attributes inherited from its parent.
5. A child class can add its own attributes and methods.
6. A child class can override inherited methods.
7. Inheritance promotes code reusability.
8. Python supports single, multiple, multilevel, hierarchical, and hybrid inheritance.
"""


# ---------------- Concept 1: Basic Inheritance ----------------

class Animal:

    # Parent class method
    def eat(self):
        print("Animal is eating")


class Dog(Animal):
    pass

# Create child class object
dog1 = Dog()

# Use inherited method
dog1.eat()



# ---------------- Concept 2: Parent and Child Classes ----------------

class Animal:

    def eat(self):
        print("Animal is eating")

    def sleep(self):
        print("Animal is sleeping")


class Dog(Animal):
    pass

# Create child object
dog1 = Dog()

# Access inherited methods
dog1.eat()
dog1.sleep()



# ---------------- Concept 3: Child Class with Its Own Method ----------------

class Animal:

    # Parent method
    def eat(self):
        print("Animal is eating")


class Dog(Animal):

    # Child-specific method
    def bark(self):
        print("Dog is barking")

dog1 = Dog()

# Use inherited method
dog1.eat()

# Use child method
dog1.bark()



# ---------------- Concept 4: Inheriting Parent Attributes ----------------

class Animal:

    def __init__(self, name):
        # Create parent attribute
        self.name = name


class Dog(Animal):
    pass

# Initialize inherited attribute
dog1 = Dog("Tommy")

# Access inherited attribute
print("Name:", dog1.name)



# ---------------- Concept 5: Child Class with Its Own Attribute ----------------

class Animal:

    def __init__(self, name):
        # Parent attribute
        self.name = name


class Dog(Animal):

    def __init__(self, name, breed):
        # Initialize parent data
        super().__init__(name)

        # Create child attribute
        self.breed = breed

dog1 = Dog("Tommy", "Labrador")

print("Name:", dog1.name)
print("Breed:", dog1.breed)



# ---------------- Concept 6: Inheritance Promotes Code Reusability ----------------

class Vehicle:

    # Common method for vehicles
    def start(self):
        print("Vehicle started")

    def stop(self):
        print("Vehicle stopped")


class Car(Vehicle):
    pass


class Bike(Vehicle):
    pass

car = Car()
bike = Bike()

# Both classes reuse parent methods
car.start()
car.stop()

bike.start()
bike.stop()



# ---------------- Concept 7: Method Overriding ----------------

class Animal:

    def sound(self):
        print("Animal makes a sound")


class Dog(Animal):

    # Override parent method
    def sound(self):
        print("Dog barks")

dog1 = Dog()

# Child version is called
dog1.sound()



# ---------------- Concept 8: super() with Inheritance ----------------

class Animal:

    def __init__(self, name):
        # Initialize parent attribute
        self.name = name


class Dog(Animal):

    def __init__(self, name, breed):
        # Call parent constructor
        super().__init__(name)

        # Initialize child attribute
        self.breed = breed

dog1 = Dog("Tommy", "Labrador")

print("Name:", dog1.name)
print("Breed:", dog1.breed)



# ---------------- Concept 9: Checking Inheritance ----------------

class Animal:
    pass


class Dog(Animal):
    pass

dog1 = Dog()

# Check whether Dog inherits from Animal
print(issubclass(Dog, Animal))

# Check whether object is an instance of Dog
print(isinstance(dog1, Dog))

# Check whether object is also an instance of Animal
print(isinstance(dog1, Animal))



# ---------------- Concept 10: Real-World Example of Inheritance ----------------

class Employee:

    def __init__(self, name, salary):
        # Common employee data
        self.name = name
        self.salary = salary

    # Common employee method
    def display(self):
        print("Name:", self.name)
        print("Salary:", self.salary)


class Manager(Employee):

    def manage_team(self):
        print(self.name, "is managing the team")


manager1 = Manager("Aditya", 50000)

# Use inherited method
manager1.display()

# Use child-specific method
manager1.manage_team()