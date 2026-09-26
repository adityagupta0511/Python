# ---------------- Aggregation ----------------

"""
Definition:
-----------
Aggregation is an Object-Oriented Programming relationship where one class
contains or uses objects of another class, but both objects can exist
independently.
It represents a weak "has-a" relationship.

Syntax:
-------
class ClassA:
    def __init__(self, object_b):
        self.object_b = object_b

class ClassB:
    pass

object_b = ClassB()
object_a = ClassA(object_b)

Examples:
---------
A Department has Teachers.
A Library has Books.
A Team has Players.
A University has Departments.

Logic:
------
Step 1: Create the independent class.
Step 2: Create objects of that class outside the container class.
Step 3: Pass those objects to another class.
Step 4: Store the objects as attributes.
Step 5: Both objects can exist independently.
Step 6: If the container object is deleted, the contained objects can still exist.

Important Points:
-----------------
1. Aggregation represents a weak "has-a" relationship.
2. The contained objects can exist independently of the container object.
3. Objects are usually created outside the container class.
4. The container class receives existing objects.
5. Aggregation promotes code reuse and flexible object relationships.
6. Aggregation is different from inheritance because it represents "has-a", not "is-a".
7. Aggregation is weaker than composition because object lifetimes are independent.
8. A common example is Department has Teachers.
"""


# ---------------- Concept 1: Basic Aggregation ----------------

class Student:
    def __init__(self, name):
        # Store student name
        self.name = name


class College:
    def __init__(self, student):
        # Store an existing Student object
        self.student = student

    def display_student(self):
        print("Student:", self.student.name)


# Create Student independently
student = Student("Aditya")

# Pass the existing Student object to College
college = College(student)

college.display_student()



# ---------------- Concept 2: Department Has Teachers ----------------

class Teacher:
    def __init__(self, name):
        # Store teacher name
        self.name = name


class Department:
    def __init__(self, teachers):
        # Store existing Teacher objects
        self.teachers = teachers

    def display_teachers(self):
        for teacher in self.teachers:
            print("Teacher:", teacher.name)


# Create teachers independently
teacher1 = Teacher("Mr. Sharma")
teacher2 = Teacher("Mr. Verma")

teachers = [teacher1, teacher2]

# Pass existing teachers to Department
department = Department(teachers)

department.display_teachers()



# ---------------- Concept 3: Objects Can Exist Independently ----------------

class Engine:
    def __init__(self, model):
        # Store engine model
        self.model = model


class Car:
    def __init__(self, engine):
        # Store an existing Engine object
        self.engine = engine

    def show_engine(self):
        print("Engine Model:", self.engine.model)


# Create Engine independently
engine = Engine("E100")

# Create Car using the existing Engine
car = Car(engine)

car.show_engine()

# Car can be deleted without deleting the Engine
del car

print("Engine still exists:", engine.model)



# ---------------- Concept 4: Library Has Books ----------------

class Book:
    def __init__(self, title):
        # Store book title
        self.title = title


class Library:
    def __init__(self, books):
        # Store existing Book objects
        self.books = books

    def display_books(self):
        for book in self.books:
            print("Book:", book.title)


# Create books independently
book1 = Book("Python Programming")
book2 = Book("Data Structures")
book3 = Book("Java Programming")

books = [book1, book2, book3]

# Pass existing books to Library
library = Library(books)

library.display_books()



# ---------------- Concept 5: Team Has Players ----------------

class Player:
    def __init__(self, name):
        # Store player name
        self.name = name


class Team:
    def __init__(self, players):
        # Store existing Player objects
        self.players = players

    def display_players(self):
        for player in self.players:
            print("Player:", player.name)


# Create players independently
player1 = Player("Rahul")
player2 = Player("Aman")
player3 = Player("Vikas")

players = [player1, player2, player3]

# Pass players to Team
team = Team(players)

team.display_players()



# ---------------- Concept 6: University Has Departments ----------------

class Department:
    def __init__(self, name):
        # Store department name
        self.name = name


class University:
    def __init__(self, departments):
        # Store existing Department objects
        self.departments = departments

    def display_departments(self):
        for department in self.departments:
            print("Department:", department.name)


# Create departments independently
cs = Department("Computer Science")
management = Department("Management")
commerce = Department("Commerce")

departments = [cs, management, commerce]

# Pass departments to University
university = University(departments)

university.display_departments()



# ---------------- Concept 7: Aggregation Through Constructor ----------------

class Address:
    def __init__(self, city):
        # Store city name
        self.city = city


class Person:
    def __init__(self, name, address):
        # Store person name
        self.name = name

        # Store an existing Address object
        self.address = address

    def display(self):
        print("Name:", self.name)
        print("City:", self.address.city)


# Create Address independently
address = Address("Delhi")

# Pass Address to Person
person = Person("Aditya", address)

person.display()



# ---------------- Concept 8: Aggregation vs Composition ----------------

"""
Aggregation:
------------
The contained object is created independently and can exist without the
container object.

Example:
---------
teacher = Teacher("Mr. Sharma")
department = Department([teacher])

Composition:
------------
The contained object is usually created and controlled by the container.
Its lifetime is strongly connected to the container.

Example:
---------
class House:
    def __init__(self):
        self.room = Room()

Main Difference:
----------------
Aggregation  -> Weak "has-a" relationship
Composition  -> Strong "has-a" relationship
Aggregation  -> Objects can exist independently
Composition  -> Objects are strongly owned by the container
"""