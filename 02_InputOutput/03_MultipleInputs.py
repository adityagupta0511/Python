# ---------------- Python Multiple Inputs ----------------

"""
Definition:
-----------
Multiple Inputs means taking more than one value from the user.

We can take multiple inputs in two main ways:
1. Using multiple input() functions.
2. Using split() to take multiple values in a single line.

By default, input() returns values as Strings.

Syntax:
-------

# Multiple input() functions
value1 = input("Enter first value: ")
value2 = input("Enter second value: ")

# Multiple values in one line
value1, value2 = input().split()

Logic:
------
Step 1: Take input from the user.
Step 2: Store the entered values in variables.
Step 3: Use split() when multiple values are entered in one line.
Step 4: Use Type Casting when numerical values are required.

Important Points:
-----------------
1. Multiple inputs can be taken using multiple input() functions.
2. split() separates values based on spaces by default.
3. input().split() returns values as Strings.
4. map() can be used to convert multiple inputs into another data type.
5. The number of variables should match the number of entered values.

"""

# ----------Concept 1: Multiple Inputs Using Multiple input() Functions ----------

# Take name input
name = input("Enter your name: ")

# Take age input
age = input("Enter your age: ")

# Display both values
print("Name:", name)
print("Age:", age)



# ---------------- Concept 2: Multiple Inputs in One Line ----------------

# Take two values separated by space
name, city = input("Enter name and city: ").split()

# Display both values
print("Name:", name)
print("City:", city)



# ---------------- Concept 3: Taking Multiple Integer Inputs ----------------

# Take two numbers and convert them into Integers
number1, number2 = map(int, input("Enter two numbers: ").split())

# Add both numbers
result = number1 + number2

# Display the result
print("Addition:", result)



# ---------------- Concept 4: Taking Multiple Float Inputs ----------------

# Take two numbers and convert them into Floats
number1, number2 = map(float, input("Enter two decimal numbers: ").split())

# Add both numbers
result = number1 + number2

# Display the result
print("Addition:", result)



# ---------------- Concept 5: Taking Three Integer Inputs ----------------

# Take three Integer values in one line
number1, number2, number3 = map(int, input("Enter three numbers: ").split())

# Calculate the sum
total = number1 + number2 + number3

# Display the total
print("Total:", total)



# ---------------- Concept 6: Taking Multiple String Inputs ----------------

# Take three names in one line
name1, name2, name3 = input("Enter three names: ").split()

# Display all names
print("Name 1:", name1)
print("Name 2:", name2)
print("Name 3:", name3)



# ---------------- Concept 7: Taking Multiple Values Using List ----------------

# Take multiple Integer values and store them in a List
numbers = list(map(int, input("Enter numbers: ").split()))

# Display the List
print("Numbers:", numbers)



# ---------------- Concept 8: Calculating Sum of Multiple Inputs ----------------

# Take multiple Integer values
numbers = list(map(int, input("Enter numbers: ").split()))

# Calculate the sum
total = sum(numbers)

# Display the total
print("Sum:", total)



# ---------------- Concept 9: Taking Student Information ----------------

# Take multiple values in one line
name, age, city = input("Enter name age city: ").split()

# Display student information
print("Name:", name)
print("Age:", age)
print("City:", city)



# ---------Concept 10: Taking Multiple Inputs with Different Data Types ------------

# Take all values as Strings first
name, age, marks = input("Enter name age marks: ").split()

# Convert age into Integer
age = int(age)

# Convert marks into Float
marks = float(marks)

# Display values
print("Name:", name)
print("Age:", age)
print("Marks:", marks)