# ---------------- super() ----------------

"""
Definition:
-----------
super() is a built-in function in Python that is used to access methods and
attributes of a parent class from a child class.
It is mainly used in inheritance to reuse the parent class functionality
without directly referring to the parent class name.

Syntax:
-------
super().method_name()
super().__init__(arguments)
super().attribute

Examples:
---------
class Child(Parent):
    def __init__(self):
        super().__init__()

    def display(self):
        super().display()

Logic:
------
Step 1: Create a parent class.
Step 2: Create a child class that inherits from the parent class.
Step 3: Use super() inside the child class.
Step 4: Call the required parent class method or constructor.
Step 5: The parent functionality is reused in the child class.

Important Points:
-----------------
1. super() is mainly used with inheritance.
2. super() allows a child class to access parent class functionality.
3. super().__init__() is commonly used to call the parent constructor.
4. super().method() can call a parent class method.
5. super() avoids directly writing the parent class name.
6. super() follows Python's Method Resolution Order (MRO).
7. super() is especially useful in multiple inheritance.
8. super() helps avoid unnecessary duplication of parent class code.
"""


# ---------------- Concept 1: Calling Parent Constructor Using super() ----------------

class Parent:
    def __init__(self):
        # Initialize parent class
        print("Parent constructor called")


class Child(Parent):
    def __init__(self):
        # Call parent constructor
        super().__init__()

        print("Child constructor called")


child = Child()



# ---------------- Concept 2: Passing Arguments to Parent Constructor ----------------

class Person:
    def __init__(self, name):
        # Store the person's name
        self.name = name


class Student(Person):
    def __init__(self, name, age):
        # Call parent constructor
        super().__init__(name)

        # Store student age
        self.age = age


student = Student("Aditya", 20)

print("Name:", student.name)
print("Age:", student.age)



# ---------------- Concept 3: Calling Parent Method Using super() ----------------

class Parent:
    def display(self):
        print("Parent display method")


class Child(Parent):
    def display(self):
        # Call parent method
        super().display()

        print("Child display method")


child = Child()

child.display()



# ---------------- Concept 4: Extending Parent Method Using super() ----------------

class Animal:
    def sound(self):
        print("Animal makes a sound")


class Dog(Animal):
    def sound(self):
        # Reuse parent behavior
        super().sound()

        print("Dog says: Woof")


dog = Dog()

dog.sound()



# ---------------- Concept 5: super() with Instance Variables ----------------

class Person:
    def __init__(self, name):
        # Store parent class data
        self.name = name


class Student(Person):
    def __init__(self, name, age):
        # Initialize parent class data
        super().__init__(name)

        # Store child class data
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


student = Student("Aditya", 20)

student.display()



# ---------------- Concept 6: super() with Multilevel Inheritance ----------------

class Grandparent:
    def display(self):
        print("Grandparent method")


class Parent(Grandparent):
    def display(self):
        # Call method according to inheritance order
        super().display()

        print("Parent method")


class Child(Parent):
    def display(self):
        # Call Parent's display()
        super().display()

        print("Child method")


child = Child()

child.display()



# ---------------- Concept 7: super() with Multiple Inheritance ----------------

class Father:
    def display(self):
        print("Father method")


class Mother:
    def display(self):
        print("Mother method")


class Child(Father, Mother):
    def display(self):
        # Call the next method according to MRO
        super().display()

        print("Child method")


child = Child()

child.display()



# ---------------- Concept 8: super() and Method Resolution Order (MRO) ----------------

class A:
    def display(self):
        print("A")


class B(A):
    def display(self):
        # Call the next class according to MRO
        super().display()

        print("B")


class C(B):
    def display(self):
        # Call the next class according to MRO
        super().display()

        print("C")


object_c = C()

object_c.display()

# Display the Method Resolution Order
print(C.mro())