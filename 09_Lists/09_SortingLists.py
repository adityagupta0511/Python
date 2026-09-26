# ---------------- Python List Sorting ----------------

"""
Definition:
-----------
Sorting means arranging List elements in a specific order.

Python provides two main ways to sort Lists:

1. sort()     -> Sorts the original List.
2. sorted()   -> Returns a new sorted List.

Sorting Orders:
---------------
1. Ascending Order
2. Descending Order

Important Points:
-----------------
1. sort() modifies the original List.
2. sorted() creates a new sorted List.
3. Numbers are sorted from smallest to largest by default.
4. Strings are sorted alphabetically by default.
5. reverse=True sorts in descending order.
6. key can be used for custom sorting.

"""


# ---------------- Concept 1: Basic Sorting ----------------

# Create a List
numbers = [50, 20, 40, 10, 30]

# Sort numbers in ascending order
numbers.sort()

# Display the sorted List
print(numbers)



# ---------------- Concept 2: Sorting in Descending Order ----------------

# Create a List
numbers = [50, 20, 40, 10, 30]

# Sort numbers from largest to smallest
numbers.sort(reverse=True)

# Display the sorted List
print(numbers)



# ---------------- Concept 3: sort() Modifies Original List ----------------

# Create a List
numbers = [30, 10, 20]

# Sort the original List
numbers.sort()

# Original List is now sorted
print(numbers)



# ---------------- Concept 4: Basic sorted() ----------------

# Create a List
numbers = [50, 20, 40, 10, 30]

# Create a new sorted List
sorted_numbers = sorted(numbers)

# Display original List
print("Original:", numbers)

# Display sorted List
print("Sorted:", sorted_numbers)



# ---------------- Concept 5: sorted() in Descending Order ----------------

# Create a List
numbers = [50, 20, 40, 10, 30]

# Create a new List in descending order
sorted_numbers = sorted(numbers, reverse=True)

# Display the result
print(sorted_numbers)



# ---------------- Concept 6: Sort Positive Numbers ----------------

# Create a List
numbers = [5, 2, 8, 1, 9]

# Sort in ascending order
numbers.sort()

# Display sorted numbers
print(numbers)



# ---------------- Concept 7: Sort Negative Numbers ----------------

# Create a List
numbers = [-10, 5, -2, 8, 0]

# Sort from smallest to largest
numbers.sort()

# Display sorted numbers
print(numbers)



# ---------------- Concept 8: Sort Float Numbers ----------------

# Create a List
prices = [99.5, 20.75, 150.0, 50.25]

# Sort prices
prices.sort()

# Display sorted prices
print(prices)



# ---------------- Concept 9: Sort Strings Alphabetically ----------------

# Create a List
fruits = ["Mango", "Apple", "Banana", "Orange"]

# Sort alphabetically
fruits.sort()

# Display sorted List
print(fruits)



# ---------------- Concept 10: Sort Strings in Reverse Alphabetical Order ----------------

# Create a List
fruits = ["Mango", "Apple", "Banana", "Orange"]

# Sort in descending alphabetical order
fruits.sort(reverse=True)

# Display sorted List
print(fruits)



# ---------------- Concept 11: Case-Sensitive Sorting ----------------

# Create a List with uppercase and lowercase words
names = ["banana", "Apple", "mango", "Orange"]

# Default sorting is case-sensitive
names.sort()

# Display sorted List
print(names)



# ---------------- Concept 12: Case-Insensitive Sorting ----------------

# Create a List with mixed cases
names = ["banana", "Apple", "mango", "Orange"]

# Sort without considering uppercase or lowercase
names.sort(key=str.lower)

# Display sorted List
print(names)



# ---------------- Concept 13: Sort by String Length ----------------

# Create a List of words
words = ["Python", "C", "JavaScript", "Java"]

# Sort based on word length
words.sort(key=len)

# Display sorted List
print(words)



# ---------------- Concept 14: Sort Numbers by Absolute Value ----------------

# Create a List
numbers = [-10, 5, -2, 8, 1]

# Sort based on absolute value
numbers.sort(key=abs)

# Display sorted List
print(numbers)



# ---------------- Concept 15: Sort Using Custom Function ----------------

# Define a function to get the last digit
def last_digit(number):
    return number % 10


# Create a List
numbers = [25, 13, 48, 32, 19]

# Sort based on the last digit
numbers.sort(key=last_digit)

# Display sorted List
print(numbers)



# ---------------- Concept 16: Sort List of Tuples ----------------

# Create a List of Tuples
students = [
    ("Rahul", 85),
    ("Aditya", 95),
    ("Aman", 75)
]

# Sort by the first value of each Tuple
students.sort()

# Display sorted List
print(students)



# ---------------- Concept 17: Sort Tuples by Marks ----------------

# Create a List of Tuples
students = [
    ("Rahul", 85),
    ("Aditya", 95),
    ("Aman", 75)
]

# Sort using marks
students.sort(key=lambda student: student[1])

# Display sorted List
print(students)



# ---------------- Concept 18: Sort Students by Marks Descending ----------------

# Create a List of Tuples
students = [
    ("Rahul", 85),
    ("Aditya", 95),
    ("Aman", 75)
]

# Sort marks from highest to lowest
students.sort(key=lambda student: student[1], reverse=True)

# Display sorted List
print(students)



# ---------------- Concept 19: Sort Nested List ----------------

# Create a Nested List
students = [
    ["Rahul", 85],
    ["Aditya", 95],
    ["Aman", 75]
]

# Sort based on student names
students.sort()

# Display sorted List
print(students)



# ---------------- Concept 20: Sort Nested List by Marks ----------------

# Create a Nested List
students = [
    ["Rahul", 85],
    ["Aditya", 95],
    ["Aman", 75]
]

# Sort using marks
students.sort(key=lambda student: student[1])

# Display sorted List
print(students)



# ---------------- Concept 21: sort() vs sorted() ----------------

# Create a List
numbers = [30, 10, 20]

# sorted() creates a new sorted List
new_numbers = sorted(numbers)

# Original List remains unchanged
print("Original:", numbers)

# Display new sorted List
print("New Sorted List:", new_numbers)


# Sort the original List
numbers.sort()

# Original List is modified
print("After sort():", numbers)



# ---------------- Concept 22: Reverse After Sorting ----------------

# Create a List
numbers = [30, 10, 50, 20]

# Sort the List first
numbers.sort()

# Reverse the sorted List
numbers.reverse()

# Display descending order
print(numbers)



# ---------------- Concept 23: Better Way Using reverse=True ----------------

# Create a List
numbers = [30, 10, 50, 20]

# Sort directly in descending order
numbers.sort(reverse=True)

# Display result
print(numbers)



# ---------------- Concept 24: Sort User Input Numbers ----------------

# Take numbers separated by spaces
values = input("Enter numbers separated by spaces: ").split()

# Convert values to Integers
numbers = list(map(int, values))

# Sort numbers in ascending order
numbers.sort()

# Display sorted List
print("Ascending Order:", numbers)



# ---------------- Concept 25: Sort Student Marks ----------------

# Create a List of marks
marks = [75, 90, 60, 85, 95]

# Sort marks from lowest to highest
marks.sort()

# Display sorted marks
print("Ascending Marks:", marks)



# ---------------- Concept 26: Sort Student Marks by Rank ----------------

# Create a List of marks
marks = [75, 90, 60, 85, 95]

# Sort marks from highest to lowest
marks.sort(reverse=True)

# Display ranking order
print("Ranking:", marks)



# ---------------- Concept 27: Sort Product Prices ----------------

# Create a List of prices
prices = [1500, 500, 2500, 1000, 750]

# Sort prices from low to high
prices.sort()

# Display sorted prices
print("Prices:", prices)



# ---------------- Concept 28: Sort Products by Price ----------------

# Create a List of product information
products = [
    ["Laptop", 50000],
    ["Mouse", 500],
    ["Keyboard", 1500]
]

# Sort products based on price
products.sort(key=lambda product: product[1])

# Display sorted products
print(products)



# ---------------- Concept 29: Sort Names Alphabetically ----------------

# Create a List of names
names = ["Rahul", "Aditya", "Aman", "Priya"]

# Sort names alphabetically
names.sort()

# Display sorted names
print("Sorted Names:", names)



# ---------------- Concept 30: Sort Names by Length ----------------

# Create a List of names
names = ["Rahul", "Aditya", "Aman", "Priya"]

# Sort names based on length
names.sort(key=len)

# Display sorted names
print("Names by Length:", names)