# ---------------- Introduction of Polymorphism ----------------

"""
Definition:
-----------
Polymorphism means "many forms".
In Object-Oriented Programming, polymorphism allows the same method, function,
or operator to behave differently depending on the object or data being used.

In Python, polymorphism is commonly achieved through method overriding,
duck typing, and built-in functions that work with different data types.

Syntax:
-------
class Parent:
    def method(self):
        # Parent behavior

class Child(Parent):
    def method(self):
        # Different behavior

object_name.method()

Examples:
---------
class Dog:

    def sound(self):
        print("Dog barks")

class Cat:

    def sound(self):
        print("Cat meows")

dog = Dog()
cat = Cat()

dog.sound()
cat.sound()

Logic:
------
Step 1: Define a common method or interface.
Step 2: Different classes provide their own implementation.
Step 3: Create objects of those classes.
Step 4: Call the same method on different objects.
Step 5: Each object performs the behavior appropriate to its class.

Important Points:
-----------------
1. Polymorphism means one interface with many forms of behavior.
2. The same method name can perform different actions for different objects.
3. Method overriding is a common example of polymorphism.
4. Python supports polymorphism through its dynamic and flexible object model.
5. Duck typing allows objects to be used based on their behavior.
6. Built-in functions such as len() work with different types of objects.
7. Operators such as + can behave differently for different data types.
8. Polymorphism improves flexibility and code reusability.
"""


# ---------------- Concept 1: Basic Polymorphism ----------------

class Dog:

    # Define common method
    def sound(self):
        print("Dog barks")


class Cat:

    # Define the same method differently
    def sound(self):
        print("Cat meows")

dog = Dog()
cat = Cat()

# Same method name, different behavior
dog.sound()
cat.sound()



# ---------------- Concept 2: Polymorphism Using Method Overriding ----------------

class Animal:

    # Parent method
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

dog = Dog()
cat = Cat()

# Same method call gives different behavior
dog.sound()
cat.sound()



# ---------------- Concept 3: Same Function with Different Objects ----------------

class Dog:

    def sound(self):
        print("Dog barks")


class Cat:

    def sound(self):
        print("Cat meows")


# Function accepts any object with sound()
def make_sound(animal):
    animal.sound()

dog = Dog()
cat = Cat()

# Same function works with different objects
make_sound(dog)
make_sound(cat)



# ---------------- Concept 4: Polymorphism with Multiple Classes ----------------

class Dog:

    def sound(self):
        print("Dog barks")


class Cat:

    def sound(self):
        print("Cat meows")


class Cow:

    def sound(self):
        print("Cow moos")


# Store different objects together
animals = [Dog(), Cat(), Cow()]

# Same method works for every object
for animal in animals:
    animal.sound()



# ---------------- Concept 5: Duck Typing ----------------

class Duck:

    def swim(self):
        print("Duck is swimming")


class Person:

    def swim(self):
        print("Person is swimming")


# Function depends on behavior, not class
def start_swimming(obj):
    obj.swim()

duck = Duck()
person = Person()

# Both objects provide swim()
start_swimming(duck)
start_swimming(person)



# ---------------- Concept 6: Polymorphism with len() ----------------

# len() works with different types
name = "Aditya"
numbers = [10, 20, 30, 40]
student = {"name": "Aditya", "age": 20}

# Same function, different objects
print(len(name))
print(len(numbers))
print(len(student))



# ---------------- Concept 7: Polymorphism with + Operator ----------------

# + performs addition with numbers
print(10 + 20)

# + performs concatenation with strings
print("Hello " + "World")

# + combines lists
print([1, 2] + [3, 4])



# ---------------- Concept 8: Polymorphism with Built-in Functions ----------------

numbers = [10, 20, 30, 40]

# Same built-in functions work with different data
print("Length:", len(numbers))
print("Maximum:", max(numbers))
print("Minimum:", min(numbers))
print("Sum:", sum(numbers))



# ---------------- Concept 9: Polymorphism with a Common Method ----------------

class Circle:

    def __init__(self, radius):
        self.radius = radius

    # Calculate circle area
    def area(self):
        return 3.14 * self.radius * self.radius


class Rectangle:

    def __init__(self, length, width):
        self.length = length
        self.width = width

    # Calculate rectangle area
    def area(self):
        return self.length * self.width


# Same method name
circle = Circle(5)
rectangle = Rectangle(10, 5)

print("Circle Area:", circle.area())
print("Rectangle Area:", rectangle.area())



# ---------------- Concept 10: Complete Real-World Example ----------------

class Employee:

    def work(self):
        print("Employee is working")


class Developer(Employee):

    # Override work method
    def work(self):
        print("Developer is writing code")


class Designer(Employee):

    # Override work method
    def work(self):
        print("Designer is designing")


class Manager(Employee):

    # Override work method
    def work(self):
        print("Manager is managing the team")


# Store different employee objects
employees = [Developer(), Designer(), Manager()]

# Same method call, different behavior
for employee in employees:
    employee.work()