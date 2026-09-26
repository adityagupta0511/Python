# ---------------- Python Operator Precedence ----------------

"""
Definition:
-----------
Operator Precedence determines the order in which Python evaluates
operators in an expression.

Operators with higher precedence are evaluated first.

Parentheses () have the highest priority and can be used to change
the normal order of evaluation.

Common Operator Precedence:
---------------------------

1. Parentheses
   ()

2. Exponentiation
   **

3. Unary Operators
   +x, -x, ~x

4. Multiplication, Division, Floor Division, Modulus
   *, /, //, %

5. Addition and Subtraction
   +, -

6. Comparison Operators
   ==, !=, >, <, >=, <=

7. not

8. and

9. or

Syntax:
-------
value1 operator value2 operator value3

Example:
result = 10 + 5 * 2

Logic:
------
Step 1: Check the operators in the expression.
Step 2: Identify the operator with higher precedence.
Step 3: Evaluate higher precedence operations first.
Step 4: Continue until the complete expression is evaluated.

Important Points:
-----------------
1. Operator Precedence determines the evaluation order.
2. Higher precedence operators are evaluated first.
3. Parentheses () can change the evaluation order.
4. Operators with the same precedence usually follow left-to-right associativity.
5. Exponentiation (**) is evaluated from right to left.

"""


# ---------------- Concept 1: Multiplication Before Addition ----------------

# Multiplication has higher precedence than Addition
result = 10 + 5 * 2

print("Result:", result)



# ---------------- Concept 2: Using Parentheses ----------------

# Parentheses change the evaluation order
result = (10 + 5) * 2

print("Result:", result)



# ---------------- Concept 3: Division Before Addition ----------------

# Division is evaluated before Addition
result = 10 + 20 / 4

print("Result:", result)



# ---------------- Concept 4: Multiple Arithmetic Operators ----------------

# Multiplication and Division are evaluated before Addition and Subtraction
result = 10 + 20 * 2 - 10 / 5

print("Result:", result)



# ---------------- Concept 5: Parentheses with Multiple Operators ----------------

# Parentheses are evaluated first
result = (10 + 20) * (5 - 2)

print("Result:", result)



# ---------------- Concept 6: Exponentiation Precedence ----------------

# Exponentiation is evaluated before Multiplication
result = 2 * 3 ** 2

print("Result:", result)



# ---------------- Concept 7: Exponentiation Associativity ----------------

# Exponentiation is evaluated from right to left
result = 2 ** 3 ** 2

print("Result:", result)



# ---------------- Concept 8: Unary Minus and Exponentiation ----------------

# Exponentiation is evaluated before Unary Minus
result = -2 ** 2

print("Result:", result)



# ---------------- Concept 9: Using Parentheses with Unary Minus ----------------

# Parentheses change the evaluation order
result = (-2) ** 2

print("Result:", result)



# ---------------- Concept 10: Modulus and Multiplication ----------------

# Operators with the same precedence are evaluated left to right
result = 20 % 6 * 2

print("Result:", result)



# ---------------- Concept 11: Comparison Operator Precedence ----------------

# Arithmetic operations are evaluated before Comparison
result = 10 + 5 > 12

print("Result:", result)



# ---------------- Concept 12: not Operator Precedence ----------------

# Comparison is evaluated before not
result = not 10 > 5

print("Result:", result)



# ---------------- Concept 13: and Operator Precedence ----------------

# Comparison operators are evaluated before and
result = 10 > 5 and 20 > 10

print("Result:", result)



# ---------------- Concept 14: or Operator Precedence ----------------

# and has higher precedence than or
result = False or True and False

print("Result:", result)



# ---------------- Concept 15: Using Parentheses with Logical Operators ----------------

# Parentheses make the evaluation order clear
result = (False or True) and False

print("Result:", result)



# ---------------- Concept 16: Complex Expression ----------------

# Follow Python Operator Precedence rules
result = 10 + 5 * 2 ** 3

print("Result:", result)



# ---------------- Concept 17: Complex Expression with Parentheses ----------------

# Parentheses change the calculation order
result = (10 + 5) * 2 ** 3

print("Result:", result)