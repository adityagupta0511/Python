# ---------------- Method Overriding ----------------

"""
Definition:
-----------
Method overriding occurs when a child class provides its own implementation of a
method that is already defined in the parent class.

The child class method replaces the inherited behavior when called through a
child object.

Syntax:
-------
class Parent:

    def method(self):
        # Parent implementation

class Child(Parent):

    def method(self):
        # Child implementation

object_name = Child()
object_name.method()

Examples:
---------
class Animal:

    def sound(self):
        print("Animal makes a sound")

class Dog(Animal):

    def sound(self):
        print("Dog barks")

dog1 = Dog()
dog1.sound()

Logic:
------
Step 1: Create a parent class with a method.
Step 2: Create a child class that inherits from the parent.
Step 3: Define a method in the child with the same name.
Step 4: Create an object of the child class.
Step 5: When the method is called, the child implementation is executed.

Important Points:
-----------------
1. Method overriding requires inheritance.
2. The child class defines a method with the same name as the parent method.
3. The child method provides different or specialized behavior.
4. The child method takes priority over the inherited parent method.
5. Method overriding is an important form of runtime polymorphism.
6. super() can be used to call the overridden parent method.
7. Different child classes can override the same parent method differently.
8. Method overriding is different from method overloading.
"""


# ---------------- Concept 1: Basic Method Overriding ----------------

class Animal:

    # Parent method
    def sound(self):
        print("Animal makes a sound")


class Dog(Animal):

    # Override parent method
    def sound(self):
        print("Dog barks")

dog1 = Dog()

# Child method is called
dog1.sound()



# ---------------- Concept 2: Parent and Child Method Behavior ----------------

class Animal:

    def eat(self):
        print("Animal is eating")

    # Parent method
    def sound(self):
        print("Animal makes a sound")


class Dog(Animal):

    # Override only sound()
    def sound(self):
        print("Dog barks")

dog1 = Dog()

# Inherited method
dog1.eat()

# Overridden method
dog1.sound()



# ---------------- Concept 3: Overriding with Different Child Classes ----------------

class Animal:

    # Common parent method
    def sound(self):
        print("Animal makes a sound")


class Dog(Animal):

    # Dog implementation
    def sound(self):
        print("Dog barks")


class Cat(Animal):

    # Cat implementation
    def sound(self):
        print("Cat meows")


class Cow(Animal):

    # Cow implementation
    def sound(self):
        print("Cow moos")

dog = Dog()
cat = Cat()
cow = Cow()

# Each child overrides sound()
dog.sound()
cat.sound()
cow.sound()



# ---------------- Concept 4: Method Overriding with Parameters ----------------

class Animal:

    def introduce(self, name):
        print("Animal:", name)


class Dog(Animal):

    # Override parent method
    def introduce(self, name):
        print("Dog:", name)

dog1 = Dog()

# Call overridden method
dog1.introduce("Tommy")



# ---------------- Concept 5: Method Overriding with Object Attributes ----------------

class Animal:

    def __init__(self, name):
        self.name = name

    def sound(self):
        print(self.name, "makes a sound")


class Dog(Animal):

    # Override parent method
    def sound(self):
        print(self.name, "barks")

dog1 = Dog("Tommy")

# Use child implementation
dog1.sound()



# ---------------- Concept 6: Using super() with Method Overriding ----------------

class Animal:

    def sound(self):
        print("Animal makes a sound")


class Dog(Animal):

    # Override parent method
    def sound(self):
        print("Dog barks")

        # Call parent implementation
        super().sound()

dog1 = Dog()

dog1.sound()



# ---------------- Concept 7: Calling Parent Method First with super() ----------------

class Animal:

    def sound(self):
        print("Animal makes a sound")


class Dog(Animal):

    def sound(self):
        # Call parent method first
        super().sound()

        # Add child behavior
        print("Dog barks")

dog1 = Dog()

dog1.sound()



# ---------------- Concept 8: Method Overriding with Polymorphism ----------------

class Animal:

    def sound(self):
        print("Animal makes a sound")


class Dog(Animal):

    def sound(self):
        print("Dog barks")


class Cat(Animal):

    def sound(self):
        print("Cat meows")


# Function works with different child objects
def make_sound(animal):
    animal.sound()

dog = Dog()
cat = Cat()

# Same function, different behavior
make_sound(dog)
make_sound(cat)



# ---------------- Concept 9: Method Overriding with Constructors ----------------

class Person:

    def __init__(self, name):
        # Initialize parent attribute
        self.name = name

    def display(self):
        print("Name:", self.name)


class Student(Person):

    def __init__(self, name, course):
        # Call parent constructor
        super().__init__(name)

        # Initialize child attribute
        self.course = course

    # Override parent method
    def display(self):
        print("Name:", self.name)
        print("Course:", self.course)

student1 = Student("Aditya", "Python")

# Call overridden method
student1.display()



# ---------------- Concept 10: Complete Real-World Example ----------------

class Employee:

    def __init__(self, name):
        self.name = name

    # Common parent method
    def work(self):
        print(self.name, "is working")


class Developer(Employee):

    # Override work()
    def work(self):
        print(self.name, "is writing code")


class Designer(Employee):

    # Override work()
    def work(self):
        print(self.name, "is designing")


class Manager(Employee):

    # Override work()
    def work(self):
        print(self.name, "is managing the team")

# Create different objects
developer = Developer("Aditya")
designer = Designer("Rahul")
manager = Manager("Priya")

# Each child provides different behavior
developer.work()
designer.work()
manager.work()