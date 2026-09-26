# ---------------- Method Resolution Order (MRO) ----------------

"""
Definition:
-----------
Method Resolution Order (MRO) is the order in which Python searches for a
method or attribute in a class and its parent classes.
MRO is especially important in inheritance and multiple inheritance.
Python uses the C3 Linearization algorithm to determine the MRO.

Syntax:
-------
ClassName.mro()
ClassName.__mro__

Examples:
---------
class A:
    def show(self):
        print("A")

class B(A):
    pass

class C(B):
    pass

print(C.mro())
print(C.__mro__)

Logic:
------
Step 1: Python starts searching from the current class.
Step 2: If the method is not found, Python searches the parent classes.
Step 3: In multiple inheritance, Python follows the MRO order.
Step 4: super() uses the MRO to find the next class.
Step 5: The search continues until the required method is found.

Important Points:
-----------------
1. MRO defines the order in which Python searches classes.
2. MRO is important for inheritance and especially multiple inheritance.
3. mro() returns the Method Resolution Order as a list.
4. __mro__ returns the MRO as a tuple.
5. Python uses C3 Linearization to calculate MRO.
6. super() follows the MRO instead of simply calling the immediate parent.
7. MRO prevents ambiguous method lookup in multiple inheritance.
8. The order of parent classes can affect the MRO.
"""


# ---------------- Concept 1: Basic MRO ----------------

class A:
    def show(self):
        print("Class A")


class B(A):
    pass


class C(B):
    pass


# Display the MRO
print(C.mro())

# Create object
obj = C()

# Python searches C -> B -> A
obj.show()



# ---------------- Concept 2: MRO Using __mro__ ----------------

class A:
    pass


class B(A):
    pass


class C(B):
    pass


# Display MRO using __mro__
print(C.__mro__)



# ---------------- Concept 3: MRO in Multilevel Inheritance ----------------

class Grandparent:
    def show(self):
        print("Grandparent")


class Parent(Grandparent):
    pass


class Child(Parent):
    pass


# Display the MRO
print(Child.mro())

child = Child()

# Method is found in Grandparent
child.show()



# ---------------- Concept 4: MRO with Method Overriding ----------------

class Parent:
    def show(self):
        print("Parent method")


class Child(Parent):
    def show(self):
        print("Child method")


child = Child()

# Python finds show() in Child first
child.show()

# Display the MRO
print(Child.mro())



# ---------------- Concept 5: MRO in Multiple Inheritance ----------------

class Father:
    def show(self):
        print("Father method")


class Mother:
    def show(self):
        print("Mother method")


class Child(Father, Mother):
    pass


# Display the MRO
print(Child.mro())

child = Child()

# Father appears before Mother in the MRO
child.show()



# ---------------- Concept 6: Changing Parent Order Changes MRO ----------------

class Father:
    def show(self):
        print("Father method")


class Mother:
    def show(self):
        print("Mother method")


class Child(Mother, Father):
    pass


# Display the MRO
print(Child.mro())

child = Child()

# Mother appears before Father in the MRO
child.show()



# ---------------- Concept 7: MRO with super() ----------------

class A:
    def show(self):
        print("A")
        super().show()


class B(A):
    def show(self):
        print("B")
        super().show()


class C(B):
    def show(self):
        print("C")
        super().show()


class D(C):
    def show(self):
        print("D")
        super().show()


# Display the MRO
print(D.mro())

d = D()

# super() follows the MRO
d.show()



# ---------------- Concept 8: MRO in Diamond Inheritance ----------------

class A:
    def show(self):
        print("A")


class B(A):
    def show(self):
        print("B")
        super().show()


class C(A):
    def show(self):
        print("C")
        super().show()


class D(B, C):
    def show(self):
        print("D")
        super().show()


# Display the Diamond Inheritance MRO
print(D.mro())

d = D()

# MRO: D -> B -> C -> A
d.show()



# ---------------- Concept 9: Practical MRO Example ----------------

class Animal:
    def eat(self):
        print("Animal eats")


class Mammal(Animal):
    def eat(self):
        print("Mammal eats")
        super().eat()


class Dog(Mammal):
    def eat(self):
        print("Dog eats")
        super().eat()


dog = Dog()

# Display the MRO
print(Dog.mro())

# super() follows Dog -> Mammal -> Animal
dog.eat()