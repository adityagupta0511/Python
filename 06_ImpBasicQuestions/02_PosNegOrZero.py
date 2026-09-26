# ---------------- Python Positive, Negative, or Zero ----------------

"""
Definition:
-----------
A number can be classified into three categories:
- Positive Number
- Negative Number
- Zero

A Positive Number is greater than 0.
A Negative Number is less than 0.
Zero is neither Positive nor Negative.

Syntax:
-------
if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")

Logic:
------
Step 1: Take a number.
Step 2: Check whether the number is greater than 0.
Step 3: If True, the number is Positive.
Step 4: Otherwise, check whether the number is less than 0.
Step 5: If True, the number is Negative.
Step 6: Otherwise, the number is Zero.

Important Points:
-----------------
1. Positive numbers are greater than 0.
2. Negative numbers are less than 0.
3. Zero is neither Positive nor Negative.
4. if-elif-else is commonly used for this problem.

"""


# ---------------- Concept 1: Check a Positive Number ----------------

# Store a number
number = 10

# Check whether the number is Positive
if number > 0:

    # Display Positive result
    print("Positive Number")

elif number < 0:
    
    # Display Negative result
    print("Negative Number")

else:
    # Display Zero result
    print("Zero")



# ---------------- Concept 2: Using User Input ----------------

# Take a number from the user
number = float(input("Enter a number: "))

# Check whether the number is Positive
if number > 0:
    print(number, "is a Positive Number")

# Check whether the number is Negative
elif number < 0:
    print(number, "is a Negative Number")

# Handle the Zero case
else:
    print("The number is Zero")



# ---------------- Concept 3: Using Ternary Operator ----------------

# Store a number
number = 25

# Classify the number using Ternary Operator
result = (
    "Positive Number"
    if number > 0
    else "Negative Number"
    if number < 0
    else "Zero"
)

# Display the result
print(result)



# ---------------- Concept 4: Count Positive, Negative, and Zero ----------------

# Create a List of numbers
numbers = [10, -5, 0, 20, -10, 0, 15]

# Initialize the Positive counter
positive_count = 0

# Initialize the Negative counter
negative_count = 0

# Initialize the Zero counter
zero_count = 0

# Check each number
for number in numbers:

    # Check whether the number is Positive
    if number > 0:

        # Increase the Positive counter
        positive_count += 1

    # Check whether the number is Negative
    elif number < 0:

        # Increase the Negative counter
        negative_count += 1

    # Handle the Zero case
    else:

        # Increase the Zero counter
        zero_count += 1

# Display the Positive count
print("Positive Numbers:", positive_count)

# Display the Negative count
print("Negative Numbers:", negative_count)

# Display the Zero count
print("Zero:", zero_count)



# ---------------- Concept 5: Check Numbers in a Range ----------------

# Take starting number from the user
start = int(input("Enter starting number: "))

# Take ending number from the user
end = int(input("Enter ending number: "))

# Check every number in the range
for number in range(start, end + 1):

    # Check whether the number is Positive
    if number > 0:
        print(number, "is Positive")

    # Check whether the number is Negative
    elif number < 0:
        print(number, "is Negative")

    # Handle the Zero case
    else:
        print(number, "is Zero")