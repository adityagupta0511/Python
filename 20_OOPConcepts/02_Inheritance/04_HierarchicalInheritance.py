# ---------------- Hierarchical Inheritance ----------------

"""
Definition:
-----------
Hierarchical inheritance is a type of inheritance in which multiple child classes
inherit from the same parent class.

It creates a structure such as:
             Parent
            /      \
        Child 1   Child 2

Each child class can use the common attributes and methods of the parent class.
Each child can also have its own attributes and methods.

Syntax:
-------
class Parent:
    # Parent members

class Child1(Parent):
    # Child1 members

class Child2(Parent):
    # Child2 members

Examples:
---------
class Animal:

    def eat(self):
        print("Animal is eating")

class Dog(Animal):

    def bark(self):
        print("Dog is barking")

class Cat(Animal):

    def meow(self):
        print("Cat is meowing")

dog1 = Dog()
cat1 = Cat()

dog1.eat()
dog1.bark()

cat1.eat()
cat1.meow()

Logic:
------
Step 1: Create one parent class.
Step 2: Define common attributes and methods in the parent class.
Step 3: Create multiple child classes that inherit from the same parent.
Step 4: Create objects of the child classes.
Step 5: Each child object can access the inherited parent members.
Step 6: Each child class can also define its own unique members.

Important Points:
-----------------
1. Hierarchical inheritance has one parent class and multiple child classes.
2. All child classes inherit from the same parent class.
3. Common functionality can be placed in the parent class.
4. Each child class can have its own attributes and methods.
5. Changes in the parent class can affect all child classes.
6. Child classes can override parent methods independently.
7. It promotes code reusability.
8. Syntax: class Child(Parent):
"""


# ---------------- Concept 1: Basic Hierarchical Inheritance ----------------

class Animal:

    # Common parent method
    def eat(self):
        print("Animal is eating")


class Dog(Animal):

    # Dog-specific method
    def bark(self):
        print("Dog is barking")


class Cat(Animal):

    # Cat-specific method
    def meow(self):
        print("Cat is meowing")

# Create objects
dog1 = Dog()
cat1 = Cat()

# Dog uses parent method
dog1.eat()

# Cat uses parent method
cat1.eat()

# Use child-specific methods
dog1.bark()
cat1.meow()



# ---------------- Concept 2: Multiple Child Classes from One Parent ----------------

class Vehicle:

    # Common parent method
    def start(self):
        print("Vehicle started")


class Car(Vehicle):

    def drive(self):
        print("Car is driving")


class Bike(Vehicle):

    def ride(self):
        print("Bike is riding")


class Bus(Vehicle):

    def transport(self):
        print("Bus is transporting passengers")

# Create child objects
car1 = Car()
bike1 = Bike()
bus1 = Bus()

# All children use parent method
car1.start()
bike1.start()
bus1.start()

# Use child-specific methods
car1.drive()
bike1.ride()
bus1.transport()



# ---------------- Concept 3: Hierarchical Inheritance with Attributes ----------------

class Animal:

    def __init__(self, name):
        # Common parent attribute
        self.name = name

    def display_name(self):
        print("Name:", self.name)


class Dog(Animal):

    def bark(self):
        print(self.name, "is barking")


class Cat(Animal):

    def meow(self):
        print(self.name, "is meowing")

# Create objects
dog1 = Dog("Tommy")
cat1 = Cat("Kitty")

# Use inherited attribute and method
dog1.display_name()
cat1.display_name()

# Use child methods
dog1.bark()
cat1.meow()



# ---------------- Concept 4: Child Classes with Different Methods ----------------

class Animal:

    def eat(self):
        print("Animal is eating")


class Dog(Animal):

    def bark(self):
        print("Dog is barking")


class Cat(Animal):

    def meow(self):
        print("Cat is meowing")


class Cow(Animal):

    def moo(self):
        print("Cow is mooing")

# Create objects
dog1 = Dog()
cat1 = Cat()
cow1 = Cow()

# Common inherited behavior
dog1.eat()
cat1.eat()
cow1.eat()

# Different child behaviors
dog1.bark()
cat1.meow()
cow1.moo()



# ---------------- Concept 5: Method Overriding in Hierarchical Inheritance ----------------

class Animal:

    def sound(self):
        print("Animal makes a sound")


class Dog(Animal):

    # Override parent method
    def sound(self):
        print("Dog barks")


class Cat(Animal):

    # Override parent method
    def sound(self):
        print("Cat meows")

dog1 = Dog()
cat1 = Cat()

# Each child has its own version
dog1.sound()
cat1.sound()



# ---------------- Concept 6: Parent Method with super() ----------------

class Animal:

    def sound(self):
        print("Animal makes a sound")


class Dog(Animal):

    def sound(self):
        # Call parent method
        super().sound()

        print("Dog barks")


class Cat(Animal):

    def sound(self):
        # Call parent method
        super().sound()

        print("Cat meows")

dog1 = Dog()
cat1 = Cat()

dog1.sound()
cat1.sound()



# ---------------- Concept 7: Hierarchical Inheritance with Constructors ----------------

class Employee:

    def __init__(self, name):
        # Common employee data
        self.name = name


class Manager(Employee):

    def __init__(self, name, team_size):
        # Initialize parent data
        super().__init__(name)

        # Manager-specific data
        self.team_size = team_size

    def display(self):
        print("Manager:", self.name)
        print("Team Size:", self.team_size)


class Developer(Employee):

    def __init__(self, name, language):
        # Initialize parent data
        super().__init__(name)

        # Developer-specific data
        self.language = language

    def display(self):
        print("Developer:", self.name)
        print("Language:", self.language)

# Create objects
manager1 = Manager("Aditya", 10)
developer1 = Developer("Rahul", "Python")

# Use child methods
manager1.display()
developer1.display()



# ---------------- Concept 8: Common Parent Behavior and Child-Specific Behavior ----------------

class Person:

    def __init__(self, name):
        # Common attribute
        self.name = name

    def introduce(self):
        print("Name:", self.name)


class Student(Person):

    def study(self):
        print(self.name, "is studying")


class Teacher(Person):

    def teach(self):
        print(self.name, "is teaching")

# Create objects
student1 = Student("Aditya")
teacher1 = Teacher("Rahul")

# Common inherited method
student1.introduce()
teacher1.introduce()

# Child-specific methods
student1.study()
teacher1.teach()



# ---------------- Concept 9: Checking Hierarchical Inheritance ----------------

class Animal:
    pass


class Dog(Animal):
    pass


class Cat(Animal):
    pass

dog1 = Dog()
cat1 = Cat()

# Check parent-child relationships
print(issubclass(Dog, Animal))
print(issubclass(Cat, Animal))

# Check object relationships
print(isinstance(dog1, Animal))
print(isinstance(cat1, Animal))

# Dog and Cat are separate child classes
print(issubclass(Dog, Cat))
print(issubclass(Cat, Dog))



# ---------------- Concept 10: Complete Real-World Example ----------------

class Employee:

    def __init__(self, name, salary):
        # Common employee data
        self.name = name
        self.salary = salary

    def display(self):
        print("Name:", self.name)
        print("Salary:", self.salary)


class Manager(Employee):

    def manage(self):
        print(self.name, "is managing the team")


class Developer(Employee):

    def code(self):
        print(self.name, "is writing code")


class Designer(Employee):

    def design(self):
        print(self.name, "is designing the interface")

# Create objects of different child classes
manager1 = Manager("Aditya", 60000)
developer1 = Developer("Rahul", 50000)
designer1 = Designer("Priya", 45000)

# Use common inherited method
manager1.display()
developer1.display()
designer1.display()

# Use child-specific methods
manager1.manage()
developer1.code()
designer1.design()