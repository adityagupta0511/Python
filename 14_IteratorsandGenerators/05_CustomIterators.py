# ---------------- Python - Custom Iterators ----------------
"""
Definition:
-----------
A Custom Iterator is a user-defined Iterator created using a class.
It controls how values are produced one by one.

A Custom Iterator must implement:
__iter__() -> returns the Iterator object
__next__() -> returns the next value

Syntax:
-------
class MyIterator:
    def __init__(self):
        self.value = initial_value

    def __iter__(self):
        return self

    def __next__(self):
        if condition:
            value = self.value
            self.value += 1
            return value
        raise StopIteration

Examples:
---------
class Count:
    def __init__(self, limit):
        self.current = 1
        self.limit = limit

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= self.limit:
            value = self.current
            self.current += 1
            return value
        raise StopIteration

counter = Count(5)

for number in counter:
    print(number)

Logic:
------
Step 1: Create a class for the Custom Iterator.
Step 2: Store the current state in __init__().
Step 3: Implement __iter__() and return self.
Step 4: Implement __next__() to return the next value.
Step 5: Raise StopIteration when there are no more values.
Step 6: Use next() or a for loop to consume the Iterator.

Important Points:
-----------------
1. Custom Iterators are created using classes.
2. __iter__() must return the Iterator object.
3. __next__() must return the next value.
4. The Iterator must maintain its current state.
5. StopIteration signals that iteration is complete.
6. A for loop automatically uses the Iterator Protocol.
"""


# ---------------- Concept 1: Basic Custom Iterator ----------------

# Create a Custom Iterator
class Count:
    def __init__(self, limit):
        self.current = 1
        self.limit = limit

    # Return the Iterator object
    def __iter__(self):
        return self

    # Return the next value
    def __next__(self):
        if self.current <= self.limit:
            value = self.current
            self.current += 1
            return value
        raise StopIteration


# Create an Iterator object
counter = Count(5)

# Iterate through the values
for number in counter:
    print(number)



# ---------------- Concept 2: Custom Iterator Using next() ----------------

# Create a Custom Iterator
class Count:
    def __init__(self, limit):
        self.current = 1
        self.limit = limit

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= self.limit:
            value = self.current
            self.current += 1
            return value
        raise StopIteration


# Create an Iterator
counter = Count(3)

# Get values one by one
print(next(counter))
print(next(counter))
print(next(counter))



# ---------------- Concept 3: Custom Iterator for Even Numbers ----------------

# Create an Even Number Iterator
class EvenNumbers:
    def __init__(self, limit):
        self.current = 2
        self.limit = limit

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= self.limit:
            value = self.current
            self.current += 2
            return value
        raise StopIteration


# Create an Iterator
numbers = EvenNumbers(10)

# Display even numbers
for number in numbers:
    print(number)



# ---------------- Concept 4: Custom Iterator for Squares ----------------

# Create a Square Iterator
class Squares:
    def __init__(self, limit):
        self.current = 1
        self.limit = limit

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= self.limit:
            value = self.current * self.current
            self.current += 1
            return value
        raise StopIteration


# Create an Iterator
squares = Squares(5)

# Display squares
for value in squares:
    print(value)



# ---------------- Concept 5: Custom Iterator for a List ----------------

# Create a Custom Iterator
class MyListIterator:
    def __init__(self, data):
        self.data = data
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index < len(self.data):
            value = self.data[self.index]
            self.index += 1
            return value
        raise StopIteration


# Create a List
numbers = [10, 20, 30, 40]

# Create an Iterator
iterator = MyListIterator(numbers)

# Display values
for number in iterator:
    print(number)