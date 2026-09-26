# ---------------- Python Set Comprehension ----------------
"""
Definition:
-----------
Set Comprehension is a short and simple way to create a Set using a single line of code.

It allows us to generate Set elements from an iterable using an expression and optionally a condition.

Syntax:
-------
set_name = {expression for item in iterable}

set_name = {expression for item in iterable if condition}

Examples:
---------
numbers = {x for x in range(1, 6)}

even_numbers = {x for x in range(1, 11) if x % 2 == 0}

squares = {x * x for x in range(1, 6)}

Logic:
------
Step 1: Choose an iterable such as a List, Tuple, String, or range().
Step 2: Take each element from the iterable one by one.
Step 3: Apply the expression to the element.
Step 4: Optionally check a condition using if.
Step 5: Add the resulting value to the Set.
Step 6: Duplicate values are automatically removed.

Important Points:
-----------------
1. Set Comprehension is used to create Sets in a concise way.
2. Set Comprehension uses curly braces {}.
3. It contains an expression, for loop, and iterable.
4. An if condition can optionally be added.
5. Duplicate values are automatically removed.
6. Set Comprehension returns a Set.
7. Set Comprehension can be used with Lists, Tuples, Strings, and range().
8. Set Comprehension is usually shorter than a normal for loop.
9. The expression is evaluated for every element.
10. Set Comprehension is useful for filtering and transforming data.
"""


# ---------------- Concept 1: Basic Set Comprehension ----------------

# Create a Set using Set Comprehension
numbers = {x for x in range(1, 6)}

# Display the Set
print(numbers)



# ---------------- Concept 2: Set Comprehension with Squares ----------------

# Create a Set of squares
squares = {x * x for x in range(1, 6)}

# Display the Set
print(squares)



# ---------------- Concept 3: Set Comprehension with Even Numbers ----------------

# Create a Set of even numbers
even_numbers = {x for x in range(1, 11) if x % 2 == 0}

# Display the Set
print(even_numbers)



# ---------------- Concept 4: Set Comprehension with Odd Numbers ----------------

# Create a Set of odd numbers
odd_numbers = {x for x in range(1, 11) if x % 2 != 0}

# Display the Set
print(odd_numbers)



# ---------------- Concept 5: Set Comprehension with Condition ----------------

# Create a Set containing numbers greater than 5
numbers = {x for x in range(1, 11) if x > 5}

# Display the Set
print(numbers)



# ---------------- Concept 6: Set Comprehension with Multiplication ----------------

# Create a Set by multiplying each number by 2
numbers = {x * 2 for x in range(1, 6)}

# Display the Set
print(numbers)



# ---------------- Concept 7: Set Comprehension with Addition ----------------

# Create a Set by adding 10 to each number
numbers = {x + 10 for x in range(1, 6)}

# Display the Set
print(numbers)



# ---------------- Concept 8: Set Comprehension from a List ----------------

# Create a List
numbers_list = [1, 2, 3, 4, 5]

# Create a Set using Set Comprehension
numbers = {x for x in numbers_list}

# Display the Set
print(numbers)



# ---------------- Concept 9: Set Comprehension from a List with Duplicates ----------------

# Create a List with duplicate values
numbers_list = [10, 20, 20, 30, 30, 40]

# Create a Set using Set Comprehension
numbers = {x for x in numbers_list}

# Display the Set
print(numbers)

# Duplicate values are automatically removed.



# ---------------- Concept 10: Set Comprehension from a Tuple ----------------

# Create a Tuple
numbers_tuple = (10, 20, 30, 40, 50)

# Create a Set using Set Comprehension
numbers = {x for x in numbers_tuple}

# Display the Set
print(numbers)



# ---------------- Concept 11: Set Comprehension from a String ----------------

# Create a String
text = "Python"

# Create a Set of characters
characters = {char for char in text}

# Display the Set
print(characters)



# ---------------- Concept 12: Set Comprehension from a String with Duplicates ----------------

# Create a String with duplicate characters
text = "banana"

# Create a Set of unique characters
characters = {char for char in text}

# Display the Set
print(characters)

# Duplicate characters are automatically removed.



# ---------------- Concept 13: Set Comprehension with String Condition ----------------

# Create a String
text = "Python Programming"

# Create a Set containing vowels
vowels = {char for char in text if char.lower() in "aeiou"}

# Display the Set
print(vowels)



# ---------------- Concept 14: Set Comprehension for Even Squares ----------------

# Create a Set of squares of even numbers
squares = {x * x for x in range(1, 11) if x % 2 == 0}

# Display the Set
print(squares)



# ---------------- Concept 15: Set Comprehension for Odd Squares ----------------

# Create a Set of squares of odd numbers
squares = {x * x for x in range(1, 11) if x % 2 != 0}

# Display the Set
print(squares)



# ---------------- Concept 16: Set Comprehension with if-else ----------------

# Create a Set containing Even or Odd
result = {"Even" if x % 2 == 0 else "Odd" for x in range(1, 6)}

# Display the Set
print(result)



# ---------------- Concept 17: Set Comprehension for Positive Numbers ----------------

# Create a List
numbers_list = [-5, -2, 0, 3, 7, 10]

# Create a Set containing positive numbers
positive_numbers = {x for x in numbers_list if x > 0}

# Display the Set
print(positive_numbers)



# ---------------- Concept 18: Set Comprehension for Negative Numbers ----------------

# Create a List
numbers_list = [-5, -2, 0, 3, 7, 10]

# Create a Set containing negative numbers
negative_numbers = {x for x in numbers_list if x < 0}

# Display the Set
print(negative_numbers)



# ---------------- Concept 19: Set Comprehension for Numbers Divisible by 3 ----------------

# Create a Set of numbers divisible by 3
numbers = {x for x in range(1, 21) if x % 3 == 0}

# Display the Set
print(numbers)



# ---------------- Concept 20: Set Comprehension for String Lengths ----------------

# Create a List of words
words = ["Python", "Java", "C", "JavaScript"]

# Create a Set of word lengths
lengths = {len(word) for word in words}

# Display the Set
print(lengths)



# ---------------- Concept 21: Set Comprehension with Uppercase Strings ----------------

# Create a List of words
words = ["python", "java", "sql"]

# Create a Set of uppercase words
uppercase_words = {word.upper() for word in words}

# Display the Set
print(uppercase_words)



# ---------------- Concept 22: Set Comprehension with Lowercase Strings ----------------

# Create a List of words
words = ["PYTHON", "JAVA", "SQL"]

# Create a Set of lowercase words
lowercase_words = {word.lower() for word in words}

# Display the Set
print(lowercase_words)



# ---------------- Concept 23: Set Comprehension to Remove Duplicates ----------------

# Create a List with duplicate values
numbers_list = [10, 20, 20, 30, 30, 40, 40, 50]

# Create a Set using Set Comprehension
unique_numbers = {x for x in numbers_list}

# Display unique values
print(unique_numbers)



# ---------------- Concept 24: Set Comprehension with Multiple Conditions ----------------

# Create a Set of numbers greater than 10 and divisible by 2
numbers = {x for x in range(1, 31) if x > 10 and x % 2 == 0}

# Display the Set
print(numbers)



# ---------------- Concept 25: Set Comprehension with Nested for Loop ----------------

# Create a Set of pairs
pairs = {(x, y) for x in range(1, 4) for y in range(1, 4)}

# Display the Set
print(pairs)



# ---------------- Concept 26: Set Comprehension with Nested Loop and Condition ----------------

# Create a Set of pairs where the sum is even
pairs = {(x, y) for x in range(1, 4) for y in range(1, 4) if (x + y) % 2 == 0}

# Display the Set
print(pairs)



# ---------------- Concept 27: Set Comprehension vs Normal for Loop ----------------

# Create a Set using a normal for loop
numbers = set()

for x in range(1, 6):
    numbers.add(x * x)

# Display the Set
print(numbers)

# Create the same Set using Set Comprehension
squares = {x * x for x in range(1, 6)}

# Display the Set
print(squares)



# ---------------- Concept 28: Set Comprehension with User Input ----------------

# Take numbers from the user
values = input("Enter numbers separated by spaces: ")

# Convert input into a List
numbers_list = values.split()

# Create a Set of Integers using Set Comprehension
numbers = {int(x) for x in numbers_list}

# Display the Set
print(numbers)



# ---------------- Concept 29: Set Comprehension with User Input and Condition ----------------

# Take numbers from the user
values = input("Enter numbers separated by spaces: ")

# Convert input into a List
numbers_list = values.split()

# Create a Set containing only even numbers
even_numbers = {int(x) for x in numbers_list if int(x) % 2 == 0}

# Display the Set
print(even_numbers)



# ---------------- Concept 30: Set Comprehension with Conditional Transformation ----------------

# Create a Set
numbers = {x * 2 if x % 2 == 0 else x * 3 for x in range(1, 6)}

# Display the Set
print(numbers)