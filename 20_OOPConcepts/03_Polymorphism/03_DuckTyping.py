# ---------------- Duck Typing ----------------

"""
Definition:
-----------
Duck Typing is a concept in Python where the type of an object is determined by
what it can do rather than by what its class is.
Python focuses on the behavior or methods of an object instead of checking its
exact type.

Syntax:
-------
def function(object):
    object.method()

Examples:
---------
class Dog:
    def sound(self):
        print("Dog says: Woof")

class Cat:
    def sound(self):
        print("Cat says: Meow")

def make_sound(animal):
    animal.sound()

Logic:
------
Step 1: Create different classes with the same method.
Step 2: Create a function that calls that method.
Step 3: Pass objects of different classes to the function.
Step 4: Python does not care about the class type.
Step 5: Python only checks whether the required method is available.

Important Points:
-----------------
1. Duck Typing focuses on behavior, not object type.
2. Different classes can be used with the same function if they provide the required method.
3. Explicit inheritance is not required for Duck Typing.
4. Duck Typing is commonly used in Python's dynamic and flexible programming style.
5. If the required method does not exist, Python raises AttributeError.
6. Duck Typing is closely related to polymorphism.
"""


# ---------------- Concept 1: Basic Duck Typing ----------------

class Dog:
    # Define the behavior required by the function
    def sound(self):
        print("Dog says: Woof")


class Cat:
    # Define the same behavior in another class
    def sound(self):
        print("Cat says: Meow")


# This function does not check the object's class
def make_sound(animal):
    # Call the method expected from the object
    animal.sound()


dog = Dog()
cat = Cat()

make_sound(dog)
make_sound(cat)



# ---------------- Concept 2: Duck Typing Without Inheritance ----------------

class Car:
    # Provide a start() method
    def start(self):
        print("Car is starting")


class Computer:
    # Provide the same start() method
    def start(self):
        print("Computer is starting")


# This function only needs an object with start()
def start_device(device):
    # Python cares about the available behavior
    device.start()


car = Car()
computer = Computer()

start_device(car)
start_device(computer)



# ---------------- Concept 3: Different Classes, Same Method ----------------

class Student:
    # Define the required method
    def show(self):
        print("Student information")


class Teacher:
    # Define the same method
    def show(self):
        print("Teacher information")


class Employee:
    # Define the same method
    def show(self):
        print("Employee information")


# The function can work with all three objects
def display(person):
    # Call the common behavior
    person.show()


student = Student()
teacher = Teacher()
employee = Employee()

display(student)
display(teacher)
display(employee)



# ---------------- Concept 4: Duck Typing with Built-in Objects ----------------

# The function only requires an object that supports len()
def get_length(value):
    # Use the object's supported behavior
    print("Length:", len(value))


name = "Aditya"
numbers = [10, 20, 30, 40]
items = (1, 2, 3)

get_length(name)
get_length(numbers)
get_length(items)



# ---------------- Concept 5: Duck Typing with a Custom Method ----------------

class PDF:
    # Define read() behavior
    def read(self):
        print("Reading PDF file")


class WordFile:
    # Define the same read() behavior
    def read(self):
        print("Reading Word file")


class TextFile:
    # Define the same read() behavior
    def read(self):
        print("Reading text file")


# This function accepts any object with read()
def read_file(file):
    # Call the expected behavior
    file.read()


pdf = PDF()
word_file = WordFile()
text_file = TextFile()

read_file(pdf)
read_file(word_file)
read_file(text_file)



# ---------------- Concept 6: Duck Typing and Polymorphism ----------------

class Circle:
    # Define the common area() interface
    def area(self):
        print("Calculating Circle area")


class Rectangle:
    # Define the same interface
    def area(self):
        print("Calculating Rectangle area")


# Same function works with different object types
def calculate_area(shape):
    # Call the common method
    shape.area()


circle = Circle()
rectangle = Rectangle()

calculate_area(circle)
calculate_area(rectangle)



# ---------------- Concept 7: Duck Typing Error ----------------

class Dog:
    def sound(self):
        print("Woof")


class Person:
    def speak(self):
        print("Hello")


def make_sound(animal):
    # The object must provide sound()
    animal.sound()


dog = Dog()
person = Person()

make_sound(dog)

# Person does not have sound(), so this causes AttributeError
try:
    make_sound(person)
except AttributeError:
    print("Object does not have the required sound() method")



# ---------------- Concept 8: Practical Example ----------------

class Email:
    # Define send() behavior
    def send(self):
        print("Sending Email")


class SMS:
    # Define the same send() behavior
    def send(self):
        print("Sending SMS")


class Notification:
    # Define the same send() behavior
    def send(self):
        print("Sending Notification")


# The function works with any object that has send()
def send_message(message):
    # Call the common behavior
    message.send()


email = Email()
sms = SMS()
notification = Notification()

send_message(email)
send_message(sms)
send_message(notification)