# ---------------- Hybrid Inheritance ----------------

"""
Definition:
-----------
Hybrid inheritance is a combination of two or more types of inheritance in a single
program.

For example, a program can combine multiple inheritance and multilevel inheritance.
It creates a more complex inheritance structure.

Syntax:
-------
class Parent:
    # Parent members

class Child1(Parent):
    # Child1 members

class Child2(Parent):
    # Child2 members

class GrandChild(Child1, Child2):
    # GrandChild members

Examples:
---------
class A:
    def show_a(self):
        print("Class A")

class B(A):
    def show_b(self):
        print("Class B")

class C(A):
    def show_c(self):
        print("Class C")

class D(B, C):
    def show_d(self):
        print("Class D")

object1 = D()

object1.show_a()
object1.show_b()
object1.show_c()
object1.show_d()

Logic:
------
Step 1: Create a parent class.
Step 2: Create multiple child classes from the parent.
Step 3: Create another class that inherits from multiple child classes.
Step 4: The final class can access members from the complete inheritance structure.
Step 5: Python uses Method Resolution Order (MRO) to resolve method calls.

Important Points:
-----------------
1. Hybrid inheritance combines two or more types of inheritance.
2. It can combine single, multiple, multilevel, or hierarchical inheritance.
3. Hybrid inheritance can create complex class relationships.
4. Method Resolution Order (MRO) determines the order in which methods are searched.
5. super() follows the MRO.
6. The diamond problem can occur in hybrid inheritance.
7. Python uses C3 linearization to determine MRO.
8. Hybrid inheritance should be designed carefully to avoid unnecessary complexity.
"""


# ---------------- Concept 1: Basic Hybrid Inheritance ----------------

class A:

    # Parent class method
    def show_a(self):
        print("Class A")


class B(A):

    # Child class method
    def show_b(self):
        print("Class B")


class C(A):

    # Another child class method
    def show_c(self):
        print("Class C")


class D(B, C):

    # Final child method
    def show_d(self):
        print("Class D")

# Create object of final class
object1 = D()

# Access methods from all classes
object1.show_a()
object1.show_b()
object1.show_c()
object1.show_d()



# ---------------- Concept 2: Hybrid Inheritance Structure ----------------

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


class Puppy(Dog, Cat):

    # Puppy-specific method
    def play(self):
        print("Puppy is playing")

puppy1 = Puppy()

# Access inherited methods
puppy1.eat()
puppy1.bark()
puppy1.meow()
puppy1.play()



# ---------------- Concept 3: Hybrid Inheritance with Multiple Levels ----------------

class Person:

    # Parent method
    def introduce(self):
        print("Person introduces themselves")


class Student(Person):

    # Student method
    def study(self):
        print("Student is studying")


class Employee(Person):

    # Employee method
    def work(self):
        print("Employee is working")


class WorkingStudent(Student, Employee):

    # Child-specific method
    def attend_class(self):
        print("Working student attends class")

student1 = WorkingStudent()

# Access methods from all levels
student1.introduce()
student1.study()
student1.work()
student1.attend_class()



# ---------------- Concept 4: Hybrid Inheritance with Constructors ----------------

class Person:

    def __init__(self, name):
        # Initialize common data
        self.name = name


class Student(Person):

    def __init__(self, name, course):
        # Initialize parent data
        super().__init__(name)

        # Student-specific data
        self.course = course


class Employee(Person):

    def __init__(self, name, salary):
        # Initialize parent data
        super().__init__(name)

        # Employee-specific data
        self.salary = salary


class WorkingStudent(Student, Employee):

    def __init__(self, name, course, salary):
        # Initialize student data
        Student.__init__(self, name, course)

        # Initialize employee data
        Employee.__init__(self, name, salary)

working_student = WorkingStudent("Aditya", "Computer Science", 50000)

print("Name:", working_student.name)
print("Course:", working_student.course)
print("Salary:", working_student.salary)



# ---------------- Concept 5: Method Overriding in Hybrid Inheritance ----------------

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


class Puppy(Dog, Cat):

    # Override inherited methods
    def sound(self):
        print("Puppy makes a sound")

puppy1 = Puppy()

# Child method gets priority
puppy1.sound()



# ---------------- Concept 6: Method Resolution Order (MRO) ----------------

class A:

    def show(self):
        print("Class A")


class B(A):

    def show(self):
        print("Class B")


class C(A):

    def show(self):
        print("Class C")


class D(B, C):
    pass

object1 = D()

# Python follows MRO
object1.show()

# Display MRO
print(D.mro())



# ---------------- Concept 7: super() in Hybrid Inheritance ----------------

class A:

    def show(self):
        print("Class A")


class B(A):

    def show(self):
        print("Class B")

        # Follow MRO
        super().show()


class C(A):

    def show(self):
        print("Class C")

        # Follow MRO
        super().show()


class D(B, C):

    def show(self):
        print("Class D")

        # Follow MRO
        super().show()

object1 = D()

# super() follows the MRO
object1.show()



# ---------------- Concept 8: Diamond Structure ----------------

class A:

    def show(self):
        print("Class A")


class B(A):

    def show(self):
        print("Class B")
        super().show()


class C(A):

    def show(self):
        print("Class C")
        super().show()


class D(B, C):

    def show(self):
        print("Class D")
        super().show()

object1 = D()

# Call method through diamond structure
object1.show()



# ---------------- Concept 9: Checking Hybrid Inheritance ----------------

class A:
    pass


class B(A):
    pass


class C(A):
    pass


class D(B, C):
    pass

object1 = D()

# Check inheritance relationships
print(issubclass(B, A))
print(issubclass(C, A))
print(issubclass(D, B))
print(issubclass(D, C))
print(issubclass(D, A))

# Check object relationships
print(isinstance(object1, D))
print(isinstance(object1, B))
print(isinstance(object1, C))
print(isinstance(object1, A))



# ---------------- Concept 10: Complete Real-World Example ----------------

class Person:

    def __init__(self, name):
        # Common person data
        self.name = name

    def display_name(self):
        print("Name:", self.name)


class Student(Person):

    def study(self):
        print(self.name, "is studying")


class Employee(Person):

    def work(self):
        print(self.name, "is working")


class TeachingAssistant(Student, Employee):

    def assist(self):
        print(self.name, "is assisting the teacher")

# Create object
assistant = TeachingAssistant("Aditya")

# Access common parent method
assistant.display_name()

# Access Student method
assistant.study()

# Access Employee method
assistant.work()

# Access child method
assistant.assist()

# Display inheritance order
print(TeachingAssistant.mro())