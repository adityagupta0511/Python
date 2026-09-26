# ---------------- Single Inheritance ----------------

"""
Definition:
-----------
Single inheritance is a type of inheritance in which one child class inherits
from one parent class.

The child class can access the attributes and methods of its single parent class.
It can also have its own attributes and methods.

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
Step 1: Create one parent class.
Step 2: Define common attributes and methods in the parent class.
Step 3: Create one child class that inherits from the parent.
Step 4: Create an object of the child class.
Step 5: Access the inherited members using the child object.

Important Points:
-----------------
1. Single inheritance has one parent class and one child class.
2. The child class inherits from one parent class.
3. The child can use inherited attributes and methods.
4. The child can add its own attributes and methods.
5. The child can override inherited methods.
6. super() can be used to access parent class members.
7. Single inheritance promotes code reusability.
8. Syntax: class Child(Parent):
"""


# ---------------- Concept 1: Basic Single Inheritance ----------------

class Animal:

    # Parent class method
    def eat(self):
        print("Animal is eating")


class Dog(Animal):
    pass

# Create child object
dog1 = Dog()

# Access inherited method
dog1.eat()



# ---------------- Concept 2: Child Class with Its Own Method ----------------

class Animal:

    # Parent method
    def eat(self):
        print("Animal is eating")


class Dog(Animal):

    # Child method
    def bark(self):
        print("Dog is barking")

dog1 = Dog()

# Use inherited method
dog1.eat()

# Use child method
dog1.bark()



# ---------------- Concept 3: Inheriting Parent Attributes ----------------

class Animal:

    def __init__(self, name):
        # Create parent attribute
        self.name = name


class Dog(Animal):
    pass

# Create child object
dog1 = Dog("Tommy")

# Access inherited attribute
print("Name:", dog1.name)



# ---------------- Concept 4: Child Class with Its Own Attributes ----------------

class Animal:

    def __init__(self, name):
        # Parent attribute
        self.name = name


class Dog(Animal):

    def __init__(self, name, breed):
        # Call parent constructor
        super().__init__(name)

        # Child attribute
        self.breed = breed

dog1 = Dog("Tommy", "Labrador")

print("Name:", dog1.name)
print("Breed:", dog1.breed)



# ---------------- Concept 5: Method Overriding in Single Inheritance ----------------

class Animal:

    def sound(self):
        print("Animal makes a sound")


class Dog(Animal):

    # Override parent method
    def sound(self):
        print("Dog barks")

dog1 = Dog()

# Child method is called
dog1.sound()



# ---------------- Concept 6: Using super() to Call Parent Method ----------------

class Animal:

    def sound(self):
        print("Animal makes a sound")


class Dog(Animal):

    def sound(self):
        # Call parent method
        super().sound()

        # Add child behavior
        print("Dog barks")

dog1 = Dog()

dog1.sound()



# ---------------- Concept 7: Using super() in Constructor ----------------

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



# ---------------- Concept 8: Single Inheritance with Methods ----------------

class Employee:

    def __init__(self, name, salary):
        # Parent attributes
        self.name = name
        self.salary = salary

    # Parent method
    def display(self):
        print("Name:", self.name)
        print("Salary:", self.salary)


class Manager(Employee):

    # Child method
    def manage_team(self):
        print(self.name, "is managing the team")

manager1 = Manager("Aditya", 50000)

# Access inherited method
manager1.display()

# Access child method
manager1.manage_team()



# ---------------- Concept 9: Checking Single Inheritance ----------------

class Animal:
    pass


class Dog(Animal):
    pass

dog1 = Dog()

# Check class relationship
print(issubclass(Dog, Animal))

# Check object relationship
print(isinstance(dog1, Dog))
print(isinstance(dog1, Animal))



# ---------------- Concept 10: Real-World Example of Single Inheritance ----------------

class Vehicle:

    def __init__(self, brand):
        # Parent attribute
        self.brand = brand

    # Parent method
    def start(self):
        print(self.brand, "vehicle started")


class Car(Vehicle):

    def __init__(self, brand, model):
        # Initialize parent data
        super().__init__(brand)

        # Child attribute
        self.model = model

    # Child method
    def drive(self):
        print(self.brand, self.model, "is driving")

car1 = Car("Toyota", "Camry")

# Use inherited method
car1.start()

# Use child method
car1.drive()