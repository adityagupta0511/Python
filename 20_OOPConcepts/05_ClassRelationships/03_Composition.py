# ---------------- Composition ----------------

"""
Definition:
-----------
Composition is an Object-Oriented Programming relationship where one class
contains objects of another class and strongly owns those objects.
It represents a strong "has-a" relationship.
The contained object's lifetime is usually dependent on the container object.

Syntax:
-------
class ClassA:
    def __init__(self):
        self.object_b = ClassB()

class ClassB:
    pass

Examples:
---------
A House has Rooms.
A Car has an Engine.
A Computer has a Processor.
A Library has Books.

Logic:
------
Step 1: Create a class that will be contained.
Step 2: Create the contained object inside the container class.
Step 3: Store the object as an attribute of the container.
Step 4: The container controls the contained object's lifecycle.
Step 5: The relationship represents a strong "has-a" relationship.

Important Points:
-----------------
1. Composition represents a strong "has-a" relationship.
2. The contained object is usually created inside the container class.
3. The container strongly owns the contained object.
4. The contained object is generally dependent on the container.
5. Composition provides strong object ownership.
6. Composition is different from inheritance because it represents "has-a", not "is-a".
7. Composition is stronger than aggregation.
8. A common example is a House has Rooms.
"""


# ---------------- Concept 1: Basic Composition ----------------

class Engine:
    def start(self):
        print("Engine started")


class Car:
    def __init__(self):
        # Create Engine inside Car
        self.engine = Engine()

    def start(self):
        # Use the contained Engine object
        self.engine.start()
        print("Car started")


car = Car()

car.start()



# ---------------- Concept 2: Composition with Constructor ----------------

class Heart:
    def beat(self):
        print("Heart is beating")


class Human:
    def __init__(self):
        # Create Heart inside Human
        self.heart = Heart()

    def live(self):
        # Use the contained Heart object
        self.heart.beat()
        print("Human is alive")


human = Human()

human.live()



# ---------------- Concept 3: House Has Rooms ----------------

class Room:
    def __init__(self, name):
        # Store room name
        self.name = name

    def display(self):
        print("Room:", self.name)


class House:
    def __init__(self):
        # Create Room objects inside House
        self.bedroom = Room("Bedroom")
        self.kitchen = Room("Kitchen")
        self.living_room = Room("Living Room")

    def display_rooms(self):
        self.bedroom.display()
        self.kitchen.display()
        self.living_room.display()


house = House()

house.display_rooms()



# ---------------- Concept 4: Computer Has a Processor ----------------

class Processor:
    def process(self):
        print("Processor is processing data")


class Computer:
    def __init__(self):
        # Create Processor inside Computer
        self.processor = Processor()

    def run(self):
        # Use the contained Processor
        self.processor.process()
        print("Computer is running")


computer = Computer()

computer.run()



# ---------------- Concept 5: Composition with Multiple Objects ----------------

class CPU:
    def start(self):
        print("CPU started")


class RAM:
    def load(self):
        print("RAM loaded")


class Computer:
    def __init__(self):
        # Create components inside Computer
        self.cpu = CPU()
        self.ram = RAM()

    def start(self):
        # Use Computer components
        self.cpu.start()
        self.ram.load()
        print("Computer started")


computer = Computer()

computer.start()



# ---------------- Concept 6: Composition with Multiple Levels ----------------

class Engine:
    def start(self):
        print("Engine started")


class Car:
    def __init__(self):
        # Create Engine inside Car
        self.engine = Engine()

    def start(self):
        self.engine.start()


class Garage:
    def __init__(self):
        # Create Car inside Garage
        self.car = Car()

    def start_car(self):
        # Use the contained Car
        self.car.start()


garage = Garage()

garage.start_car()



# ---------------- Concept 7: Strong Ownership in Composition ----------------

class Battery:
    def charge(self):
        print("Battery is charging")


class Mobile:
    def __init__(self):
        # Mobile creates and owns its Battery
        self.battery = Battery()

    def charge_mobile(self):
        # Use the contained Battery
        self.battery.charge()


mobile = Mobile()

mobile.charge_mobile()

# Battery is accessed through the Mobile object
print("Mobile has its own Battery object")



# ---------------- Concept 8: Aggregation vs Composition ----------------

"""
Aggregation:
------------
The contained object is created outside the container and can exist
independently.

Example:
---------
engine = Engine()
car = Car(engine)

Composition:
------------
The contained object is created inside the container and is strongly owned
by the container.

Example:
---------
class Car:
    def __init__(self):
        self.engine = Engine()

Main Difference:
----------------
Aggregation  -> Weak "has-a" relationship
Composition  -> Strong "has-a" relationship
Aggregation  -> Contained object can exist independently
Composition  -> Contained object is strongly dependent on the container
Aggregation  -> Object is usually passed from outside
Composition  -> Object is usually created inside the container
"""