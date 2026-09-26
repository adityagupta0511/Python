# ---------------- Association ----------------

"""
Definition:
-----------
Association is an Object-Oriented Programming relationship where two or more
independent classes are connected because their objects interact with each other.
The objects can exist independently of each other.
Association represents a "uses-a" or "works-with" relationship.

Syntax:
-------
class ClassA:
    def method(self):
        object_b.method()

class ClassB:
    def method(self):
        pass

Examples:
---------
A Teacher teaches a Student.
A Doctor treats a Patient.
A Customer places an Order.
A Driver drives a Car.

Logic:
------
Step 1: Create two or more independent classes.
Step 2: Create objects of those classes.
Step 3: Pass or use one object inside another class.
Step 4: Allow the objects to interact with each other.
Step 5: Both objects can exist independently.

Important Points:
-----------------
1. Association represents a relationship between independent objects.
2. The associated objects can exist independently.
3. Association is commonly described as a "uses-a" relationship.
4. One class can use an object of another class without inheriting from it.
5. Association can be one-to-one, one-to-many, or many-to-many.
6. Association is different from inheritance because there is no "is-a" relationship.
7. Association is different from composition because the objects do not depend on each other for their lifetime.
8. Association is commonly implemented by passing objects as parameters or storing object references.
"""


# ---------------- Concept 1: Basic Association ----------------

class Student:
    def study(self):
        print("Student is studying")


class Teacher:
    def teach(self, student):
        # Use the Student object
        student.study()


student = Student()
teacher = Teacher()

teacher.teach(student)



# ---------------- Concept 2: Association Between Teacher and Student ----------------

class Student:
    def __init__(self, name):
        # Store student name
        self.name = name


class Teacher:
    def __init__(self, name):
        # Store teacher name
        self.name = name

    def teach(self, student):
        # Use the Student object
        print(self.name, "teaches", student.name)


student = Student("Aditya")
teacher = Teacher("Mr. Sharma")

teacher.teach(student)



# ---------------- Concept 3: Association Through Object Reference ----------------

class Engine:
    def start(self):
        print("Engine started")


class Car:
    def drive(self, engine):
        # Use the Engine object
        engine.start()
        print("Car is driving")


engine = Engine()
car = Car()

car.drive(engine)



# ---------------- Concept 4: One-to-One Association ----------------

class Doctor:
    def __init__(self, name):
        # Store doctor name
        self.name = name

    def treat(self, patient):
        # Use the Patient object
        print(self.name, "is treating", patient.name)


class Patient:
    def __init__(self, name):
        # Store patient name
        self.name = name


doctor = Doctor("Dr. Sharma")
patient = Patient("Rahul")

doctor.treat(patient)



# ---------------- Concept 5: One-to-Many Association ----------------

class Teacher:
    def __init__(self, name):
        # Store teacher name
        self.name = name

    def teach_students(self, students):
        # Work with multiple Student objects
        for student in students:
            print(self.name, "teaches", student.name)


class Student:
    def __init__(self, name):
        # Store student name
        self.name = name


student1 = Student("Aditya")
student2 = Student("Rahul")
student3 = Student("Aman")

students = [student1, student2, student3]

teacher = Teacher("Mr. Sharma")

teacher.teach_students(students)



# ---------------- Concept 6: Association Where Objects Exist Independently ----------------

class Employee:
    def __init__(self, name):
        # Store employee name
        self.name = name


class Company:
    def __init__(self, name):
        # Store company name
        self.name = name

    def employ(self, employee):
        # Associate the Employee with the Company
        print(employee.name, "works at", self.name)


employee = Employee("Aditya")
company = Company("ABC Company")

company.employ(employee)

# Employee can still exist independently
print("Employee:", employee.name)



# ---------------- Concept 7: Association vs Inheritance ----------------

class Student:
    def study(self):
        print("Student is studying")


class Teacher:
    def teach(self, student):
        # Teacher uses Student
        student.study()


student = Student()
teacher = Teacher()

teacher.teach(student)

# Student and Teacher are separate classes
# This is "uses-a", not "is-a"



# ---------------- Concept 8: Practical Association Example ----------------

class Customer:
    def __init__(self, name):
        # Store customer name
        self.name = name


class Order:
    def __init__(self, order_id):
        # Store order ID
        self.order_id = order_id

    def place_order(self, customer):
        # Associate Order with Customer
        print("Order", self.order_id, "placed by", customer.name)


customer = Customer("Aditya")
order = Order(101)

order.place_order(customer)

# Both objects can exist independently
print("Customer:", customer.name)
print("Order ID:", order.order_id)