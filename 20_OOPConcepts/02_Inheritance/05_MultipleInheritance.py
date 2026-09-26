# ---------------- Multiple Inheritance ----------------

"""
Definition:
-----------
Multiple inheritance is a type of inheritance in which one child class inherits
from two or more parent classes.

The child class can access attributes and methods from all of its parent classes.

Syntax:
-------
class Parent1:
    # Parent1 members

class Parent2:
    # Parent2 members

class Child(Parent1, Parent2):
    # Child members

Examples:
---------
class Father:

    def skills(self):
        print("Father knows driving")

class Mother:

    def hobbies(self):
        print("Mother likes painting")

class Child(Father, Mother):
    pass

child1 = Child()

child1.skills()
child1.hobbies()

Logic:
------
Step 1: Create two or more parent classes.
Step 2: Define attributes and methods in the parent classes.
Step 3: Create a child class and inherit from multiple parent classes.
Step 4: Create an object of the child class.
Step 5: The child object can access members from all parent classes.

Important Points:
-----------------
1. Multiple inheritance means one child class inherits from multiple parent classes.
2. A child class can inherit from two or more classes.
3. The child can use members from all parent classes.
4. The child can also define its own attributes and methods.
5. Method overriding can be used in the child class.
6. Python uses Method Resolution Order (MRO) to decide which method to call.
7. super() follows the MRO when calling parent-level methods.
8. Syntax: class Child(Parent1, Parent2):
"""


# ---------------- Concept 1: Basic Multiple Inheritance ----------------

class Father:

    # Parent 1 method
    def skills(self):
        print("Father knows driving")


class Mother:

    # Parent 2 method
    def hobbies(self):
        print("Mother likes painting")


class Child(Father, Mother):
    pass

# Create child object
child1 = Child()

# Access methods from both parents
child1.skills()
child1.hobbies()



# ---------------- Concept 2: Multiple Inheritance with Three Parents ----------------

class Father:

    def driving(self):
        print("Father knows driving")


class Mother:

    def cooking(self):
        print("Mother knows cooking")


class Teacher:

    def teaching(self):
        print("Teacher knows teaching")


class Child(Father, Mother, Teacher):
    pass

child1 = Child()

# Access methods from all parents
child1.driving()
child1.cooking()
child1.teaching()



# ---------------- Concept 3: Child Class with Its Own Method ----------------

class Father:

    def driving(self):
        print("Father knows driving")


class Mother:

    def cooking(self):
        print("Mother knows cooking")


class Child(Father, Mother):

    # Child-specific method
    def playing(self):
        print("Child is playing")

child1 = Child()

# Access parent methods
child1.driving()
child1.cooking()

# Access child method
child1.playing()



# ---------------- Concept 4: Multiple Inheritance with Attributes ----------------

class Father:

    def __init__(self, father_name):
        # Parent attribute
        self.father_name = father_name


class Mother:

    def __init__(self, mother_name):
        # Parent attribute
        self.mother_name = mother_name


class Child(Father, Mother):

    def __init__(self, father_name, mother_name, child_name):
        # Initialize parent attributes
        Father.__init__(self, father_name)
        Mother.__init__(self, mother_name)

        # Child attribute
        self.child_name = child_name

child1 = Child("Raj", "Priya", "Aditya")

print("Father:", child1.father_name)
print("Mother:", child1.mother_name)
print("Child:", child1.child_name)



# ---------------- Concept 5: Calling Methods from Multiple Parents ----------------

class Father:

    def show_father(self):
        print("This is Father's method")


class Mother:

    def show_mother(self):
        print("This is Mother's method")


class Child(Father, Mother):

    def show_child(self):
        print("This is Child's method")

child1 = Child()

# Call methods from all classes
child1.show_father()
child1.show_mother()
child1.show_child()



# ---------------- Concept 6: Method Overriding in Multiple Inheritance ----------------

class Father:

    def show(self):
        print("Father's method")


class Mother:

    def show(self):
        print("Mother's method")


class Child(Father, Mother):

    # Override parent methods
    def show(self):
        print("Child's method")

child1 = Child()

# Child method gets priority
child1.show()



# ---------------- Concept 7: Method Resolution Order (MRO) ----------------

class Father:

    def show(self):
        print("Father's method")


class Mother:

    def show(self):
        print("Mother's method")


class Child(Father, Mother):
    pass

child1 = Child()

# Python follows MRO
child1.show()

# Display method resolution order
print(Child.mro())



# ---------------- Concept 8: Using super() in Multiple Inheritance ----------------

class Father:

    def show(self):
        print("Father's method")


class Mother:

    def show(self):
        print("Mother's method")


class Child(Father, Mother):

    def show(self):
        print("Child's method")

        # Follow MRO
        super().show()

child1 = Child()

child1.show()



# ---------------- Concept 9: Multiple Inheritance with super() and MRO ----------------

class Father:

    def show(self):
        print("Father's method")
        super().show()


class Mother:

    def show(self):
        print("Mother's method")
        super().show()


class Child(Father, Mother):

    def show(self):
        print("Child's method")
        super().show()

child1 = Child()

# super() follows the MRO
child1.show()



# ---------------- Concept 10: Complete Real-World Example ----------------

class Employee:

    def work(self):
        print("Employee is working")


class Developer:

    def code(self):
        print("Developer is writing code")


class Designer:

    def design(self):
        print("Designer is designing")


class SoftwareEngineer(Employee, Developer, Designer):

    # Child-specific method
    def develop_product(self):
        print("Software Engineer is developing a product")

engineer1 = SoftwareEngineer()

# Access methods from all parent classes
engineer1.work()
engineer1.code()
engineer1.design()

# Access child method
engineer1.develop_product()