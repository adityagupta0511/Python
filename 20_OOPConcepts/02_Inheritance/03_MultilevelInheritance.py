# ---------------- Multilevel Inheritance ----------------

"""
Definition:
-----------
Multilevel inheritance is a type of inheritance in which a class inherits from another
class, and a third class inherits from the second class.

It creates a chain of inheritance such as:
Grandparent → Parent → Child

The child class can access members inherited through the entire inheritance chain.

Syntax:
-------
class Grandparent:
    # Grandparent members

class Parent(Grandparent):
    # Parent members

class Child(Parent):
    # Child members

Examples:
---------
class Animal:

    def eat(self):
        print("Animal is eating")

class Dog(Animal):

    def bark(self):
        print("Dog is barking")

class Puppy(Dog):

    def play(self):
        print("Puppy is playing")

puppy1 = Puppy()

puppy1.eat()
puppy1.bark()
puppy1.play()

Logic:
------
Step 1: Create the first class (Grandparent).
Step 2: Create a second class that inherits from the first class.
Step 3: Create a third class that inherits from the second class.
Step 4: Create an object of the third class.
Step 5: The third class can access members from its own class and inherited classes.

Important Points:
-----------------
1. Multilevel inheritance creates an inheritance chain.
2. It involves at least three classes.
3. A child inherits from its immediate parent.
4. The next-level child can access inherited members from earlier levels.
5. Each class can have its own attributes and methods.
6. Method overriding can be used at any level.
7. super() can be used to call parent class methods or constructors.
8. Multilevel inheritance promotes code reusability.
"""


# ---------------- Concept 1: Basic Multilevel Inheritance ----------------

class Animal:

    # Grandparent method
    def eat(self):
        print("Animal is eating")


class Dog(Animal):

    # Parent method
    def bark(self):
        print("Dog is barking")


class Puppy(Dog):

    # Child method
    def play(self):
        print("Puppy is playing")

# Create object of the last class
puppy1 = Puppy()

# Access methods from all levels
puppy1.eat()
puppy1.bark()
puppy1.play()



# ---------------- Concept 2: Multilevel Inheritance with Attributes ----------------

class Animal:

    def __init__(self, name):
        # Grandparent attribute
        self.name = name


class Dog(Animal):

    def __init__(self, name, breed):
        # Initialize parent data
        super().__init__(name)

        # Parent attribute
        self.breed = breed


class Puppy(Dog):

    def __init__(self, name, breed, age):
        # Initialize parent data
        super().__init__(name, breed)

        # Child attribute
        self.age = age

puppy1 = Puppy("Tommy", "Labrador", 2)

print("Name:", puppy1.name)
print("Breed:", puppy1.breed)
print("Age:", puppy1.age)



# ---------------- Concept 3: Accessing Methods from All Levels ----------------

class Grandparent:

    def method1(self):
        print("Method from Grandparent")


class Parent(Grandparent):

    def method2(self):
        print("Method from Parent")


class Child(Parent):

    def method3(self):
        print("Method from Child")

child1 = Child()

# Access methods from the complete chain
child1.method1()
child1.method2()
child1.method3()



# ---------------- Concept 4: Constructor Chaining Using super() ----------------

class Animal:

    def __init__(self, name):
        # Initialize animal name
        self.name = name


class Dog(Animal):

    def __init__(self, name, breed):
        # Call Animal constructor
        super().__init__(name)

        # Initialize dog data
        self.breed = breed


class Puppy(Dog):

    def __init__(self, name, breed, age):
        # Call Dog constructor
        super().__init__(name, breed)

        # Initialize puppy data
        self.age = age

puppy1 = Puppy("Tommy", "Labrador", 2)

print(puppy1.name)
print(puppy1.breed)
print(puppy1.age)



# ---------------- Concept 5: Method Overriding at Different Levels ----------------

class Animal:

    def sound(self):
        print("Animal makes a sound")


class Dog(Animal):

    # Override parent method
    def sound(self):
        print("Dog barks")


class Puppy(Dog):

    # Override parent method again
    def sound(self):
        print("Puppy makes a small sound")

puppy1 = Puppy()

# Most specific method is called
puppy1.sound()



# ---------------- Concept 6: Using super() with Overridden Methods ----------------

class Animal:

    def sound(self):
        print("Animal makes a sound")


class Dog(Animal):

    def sound(self):
        # Call Animal method
        super().sound()

        print("Dog barks")


class Puppy(Dog):

    def sound(self):
        # Call Dog method
        super().sound()

        print("Puppy makes a small sound")

puppy1 = Puppy()

puppy1.sound()



# ---------------- Concept 7: Multilevel Inheritance with Shared Behavior ----------------

class Vehicle:

    def start(self):
        print("Vehicle started")


class Car(Vehicle):

    def drive(self):
        print("Car is driving")


class SportsCar(Car):

    def race(self):
        print("Sports car is racing")

car1 = SportsCar()

# Access methods from every level
car1.start()
car1.drive()
car1.race()



# ---------------- Concept 8: Multilevel Inheritance with Real-World Example ----------------

class Employee:

    def __init__(self, name):
        # Common employee attribute
        self.name = name

    def display_name(self):
        print("Name:", self.name)


class Manager(Employee):

    def manage_team(self):
        print(self.name, "is managing the team")


class Director(Manager):

    def make_decision(self):
        print(self.name, "is making a decision")

director1 = Director("Aditya")

# Access methods from all levels
director1.display_name()
director1.manage_team()
director1.make_decision()



# ---------------- Concept 9: Checking Multilevel Inheritance ----------------

class Animal:
    pass


class Dog(Animal):
    pass


class Puppy(Dog):
    pass

puppy1 = Puppy()

# Check direct inheritance
print(issubclass(Puppy, Dog))

# Check indirect inheritance
print(issubclass(Puppy, Animal))

# Check object relationships
print(isinstance(puppy1, Puppy))
print(isinstance(puppy1, Dog))
print(isinstance(puppy1, Animal))



# ---------------- Concept 10: Complete Multilevel Inheritance Example ----------------

class Person:

    def __init__(self, name):
        # Initialize common data
        self.name = name

    def introduce(self):
        print("Name:", self.name)


class Student(Person):

    def __init__(self, name, course):
        # Initialize parent data
        super().__init__(name)

        # Initialize student data
        self.course = course

    def study(self):
        print(self.name, "is studying", self.course)


class CollegeStudent(Student):

    def __init__(self, name, course, college):
        # Initialize parent data
        super().__init__(name, course)

        # Initialize college data
        self.college = college

    def attend_college(self):
        print(self.name, "attends", self.college)

student1 = CollegeStudent("Aditya", "Computer Science", "ABC College")

# Use methods from all inheritance levels
student1.introduce()
student1.study()
student1.attend_college()