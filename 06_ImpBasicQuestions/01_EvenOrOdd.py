# ---------------- Python Even or Odd Number ----------------

"""
Definition:
-----------
An Even Number is a number that is completely divisible by 2.
An Odd Number is a number that is not completely divisible by 2.

The modulus operator (%) is used to find the remainder.

If:
number % 2 == 0

Then the number is Even.

Otherwise, the number is Odd.

Syntax:
-------
if number % 2 == 0:
    print("Even")
else:
    print("Odd")

Logic:
------
Step 1: Take a number.
Step 2: Divide the number by 2 using the modulus operator.
Step 3: Check the remainder.
Step 4: If remainder is 0, the number is Even.
Step 5: Otherwise, the number is Odd.

Important Points:
-----------------
1. Even numbers are divisible by 2.
2. Odd numbers are not divisible by 2.
3. The modulus operator (%) gives the remainder.
4. number % 2 == 0 checks whether a number is Even.

"""


# ---------------- Concept 1: Basic Even or Odd Check ----------------

# Store a number
number = 10

# Check whether the number is divisible by 2
if number % 2 == 0:

    # Display Even when remainder is 0
    print("Even Number")
else:
    # Display Odd when remainder is not 0
    print("Odd Number")



# ---------------- Concept 2: Using User Input ----------------

# Take a number from the user
number = int(input("Enter a number: "))

# Check whether the entered number is Even
if number % 2 == 0:

    # Display the result
    print(number, "is an Even Number")
else:
    # Display the result
    print(number, "is an Odd Number")



# ---------------- Concept 3: Using Ternary Operator ----------------

# Store a number
number = 25

# Check Even or Odd using Ternary Operator
result = "Even Number" if number % 2 == 0 else "Odd Number"

# Display the result
print(result)



# ---------------- Concept 4: Check Numbers in a Range ----------------

# Take starting number from the user
start = int(input("Enter starting number: "))

# Take ending number from the user
end = int(input("Enter ending number: "))

# Check every number in the given range
for number in range(start, end + 1):

    # Check whether the number is Even
    if number % 2 == 0:
        print(number, "is Even")

    else:
        print(number, "is Odd")