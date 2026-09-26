# ---------------- Python Bitwise Operators ----------------

"""
Definition:
-----------
Bitwise Operators are used to perform operations on binary values (bits).

A bit can have only two values:
0 or 1

Python provides the following Bitwise Operators:

&   -> Bitwise AND
|   -> Bitwise OR
^   -> Bitwise XOR
~   -> Bitwise NOT
<<  -> Left Shift
>>  -> Right Shift

Binary Example:
---------------
10 = 1010
6  = 0110

10 & 6 = 0010 = 2

Syntax:
-------
number1 operator number2

Example:
10 & 6

Logic:
------
Step 1: Convert numbers into binary internally.
Step 2: Perform the Bitwise operation on each bit.
Step 3: Convert the binary result back into a decimal number.

Important Points:
-----------------
1. Bitwise Operators work on binary values.
2. & returns 1 when both bits are 1.
3. | returns 1 when at least one bit is 1.
4. ^ returns 1 when both bits are different.
5. ~ inverts all bits.
6. << shifts bits to the left.
7. >> shifts bits to the right.

"""


# ---------------- Concept 1: Bitwise AND (&) ----------------

# Store two numbers
number1 = 10
number2 = 6

# Perform Bitwise AND
result = number1 & number2

print("10 & 6 =", result)



# ---------------- Concept 2: Binary Representation for AND ----------------

# Convert numbers into binary
print("10 in Binary:", bin(10))
print("6 in Binary:", bin(6))

# Perform Bitwise AND
print("10 & 6 =", 10 & 6)



# ---------------- Concept 3: Bitwise OR (|) ----------------

# Store two numbers
number1 = 10
number2 = 6

# Perform Bitwise OR
result = number1 | number2

print("10 | 6 =", result)



# ---------------- Concept 4: Bitwise XOR (^) ----------------

# Store two numbers
number1 = 10
number2 = 6

# Perform Bitwise XOR
result = number1 ^ number2

print("10 ^ 6 =", result)



# ---------------- Concept 5: Bitwise NOT (~) ----------------

# Store a number
number = 10

# Invert all bits
result = ~number

print("~10 =", result)



# ---------------- Concept 6: Understanding Bitwise NOT ----------------

# Store a number
number = 5

# Bitwise NOT follows the formula -(number + 1)
result = ~number

print("~5 =", result)



# ---------------- Concept 7: Left Shift (<<) ----------------

# Store a number
number = 10

# Shift bits two positions to the left
result = number << 2

print("10 << 2 =", result)



# ---------------- Concept 8: Right Shift (>>) ----------------

# Store a number
number = 10

# Shift bits one position to the right
result = number >> 1

print("10 >> 1 =", result)



# ---------------- Concept 9: Bitwise Operators with Binary Output ----------------

# Store two numbers
number1 = 10
number2 = 6

# Display original binary values
print("Number 1:", bin(number1))
print("Number 2:", bin(number2))

# Display Bitwise AND in binary
print("AND:", bin(number1 & number2))

# Display Bitwise OR in binary
print("OR:", bin(number1 | number2))

# Display Bitwise XOR in binary
print("XOR:", bin(number1 ^ number2))



# ---------------- Concept 10: Bitwise AND Truth Table ----------------

# AND returns 1 only when both bits are 1
print("0 & 0 =", 0 & 0)
print("0 & 1 =", 0 & 1)
print("1 & 0 =", 1 & 0)
print("1 & 1 =", 1 & 1)



# ---------------- Concept 11: Bitwise OR Truth Table ----------------

# OR returns 1 when at least one bit is 1
print("0 | 0 =", 0 | 0)
print("0 | 1 =", 0 | 1)
print("1 | 0 =", 1 | 0)
print("1 | 1 =", 1 | 1)




# ---------------- Concept 12: Bitwise XOR Truth Table ----------------

# XOR returns 1 when both bits are different
print("0 ^ 0 =", 0 ^ 0)
print("0 ^ 1 =", 0 ^ 1)
print("1 ^ 0 =", 1 ^ 0)
print("1 ^ 1 =", 1 ^ 1)



# ---------------- Concept 13: Left Shift Pattern ----------------

# Store a number
number = 5

# Shift one position to the left
print("5 << 1 =", number << 1)

# Shift two positions to the left
print("5 << 2 =", number << 2)



# ---------------- Concept 14: Right Shift Pattern ----------------

# Store a number
number = 20

# Shift one position to the right
print("20 >> 1 =", number >> 1)

# Shift two positions to the right
print("20 >> 2 =", number >> 2)