# ---------------- Class Methods ----------------

"""
Definition:
-----------
A Class Method is a method that belongs to the class rather than to a specific
object.
It uses the @classmethod decorator and takes cls as its first parameter.
The cls parameter refers to the current class.

Syntax:
-------
class ClassName:
    @classmethod
    def method_name(cls, parameters):
        # Method body
        pass

Examples:
---------
class Student:
    school = "ABC School"

    @classmethod
    def change_school(cls, new_school):
        cls.school = new_school

Logic:
------
Step 1: Create a class.
Step 2: Define a method using @classmethod.
Step 3: Use cls as the first parameter.
Step 4: Use cls to access or modify class-level data.
Step 5: Call the class method using the class name or an object.

Important Points:
-----------------
1. A class method belongs to the class.
2. It is created using the @classmethod decorator.
3. cls is the first parameter of a class method.
4. cls refers to the current class.
5. Class methods can access and modify class variables.
6. A class method can be called using the class name.
7. A class method can also be called using an object.
8. Class methods are commonly used for alternative constructors and class-level operations.
"""


# ---------------- Concept 1: Creating a Class Method ----------------

class Student:
    school = "ABC School"

    # Create a class method
    @classmethod
    def display_school(cls):
        # Access the class variable
        print("School:", cls.school)


# Call class method using the class
Student.display_school()



# ---------------- Concept 2: Class Method Using cls ----------------

class Student:
    school = "ABC School"

    @classmethod
    def display(cls):
        # cls refers to the Student class
        print("Class:", cls)
        print("School:", cls.school)


Student.display()



# ---------------- Concept 3: Modifying Class Variable Using Class Method ----------------

class Student:
    school = "ABC School"

    @classmethod
    def change_school(cls, new_school):
        # Modify the class variable
        cls.school = new_school


print("Before:", Student.school)

# Change class-level data
Student.change_school("XYZ School")

print("After:", Student.school)



# ---------------- Concept 4: Class Method Can Be Called Using an Object ----------------

class Student:
    school = "ABC School"

    @classmethod
    def display_school(cls):
        # Access class-level data
        print("School:", cls.school)


student = Student()

# Call class method using object
student.display_school()

# Call class method using class
Student.display_school()



# ---------------- Concept 5: Class Method with Parameters ----------------

class Employee:
    company = "ABC Company"

    @classmethod
    def change_company(cls, company_name):
        # Update the class variable
        cls.company = company_name


print("Company:", Employee.company)

Employee.change_company("XYZ Company")

print("Company:", Employee.company)



# ---------------- Concept 6: Class Method as an Alternative Constructor ----------------

class Student:
    def __init__(self, name, age):
        # Store instance data
        self.name = name
        self.age = age

    @classmethod
    def from_string(cls, data):
        # Split string data into values
        name, age = data.split(",")

        # Create and return a Student object
        return cls(name, int(age))


# Create object using the normal constructor
student1 = Student("Aditya", 20)

# Create object using the class method
student2 = Student.from_string("Rahul,21")

print("Student 1:", student1.name, student1.age)
print("Student 2:", student2.name, student2.age)



# ---------------- Concept 7: Class Method vs Instance Method ----------------

class Student:
    school = "ABC School"

    def __init__(self, name):
        # Store instance data
        self.name = name

    # Instance method uses self
    def display_name(self):
        print("Name:", self.name)

    # Class method uses cls
    @classmethod
    def display_school(cls):
        print("School:", cls.school)


student = Student("Aditya")

# Call instance method
student.display_name()

# Call class method
Student.display_school()



# ---------------- Concept 8: Class Method for Class-Level Operations ----------------

class Employee:
    company = "ABC Company"
    employee_count = 0

    def __init__(self, name):
        # Store employee name
        self.name = name

        # Update shared class data
        Employee.employee_count += 1

    @classmethod
    def display_count(cls):
        # Access class-level data
        print("Total Employees:", cls.employee_count)

    @classmethod
    def change_company(cls, new_company):
        # Change the company for the class
        cls.company = new_company


employee1 = Employee("Aditya")
employee2 = Employee("Rahul")
employee3 = Employee("Aman")

Employee.display_count()

Employee.change_company("XYZ Company")

print("Company:", Employee.company)