# ---------------- Regular Expressions ----------------

"""
Definition:
-----------
Regular Expressions (Regex) are patterns used to search, match, extract,
replace, and validate text.
Python provides the built-in re module for working with regular expressions.

Regex is commonly used for finding emails, phone numbers, dates, numbers,
specific words, and patterns inside text.

Syntax:
-------
import re

re.findall(pattern, string)
re.sub(pattern, replacement, string)
re.search(pattern, string)
re.match(pattern, string)

Examples:
---------
r"\d+"       -> Find one or more digits
r"[A-Z]+"    -> Find one or more uppercase letters
r"\w+"       -> Find one or more word characters
r"\s+"       -> Find one or more whitespace characters

Logic:
------
Step 1: Import the re module.
Step 2: Create a regex pattern.
Step 3: Apply the pattern to a string.
Step 4: Python searches the string according to the pattern.
Step 5: Extract, replace, or process the matching text.

Important Points:
-----------------
1. Regex is used for pattern matching in text.
2. Python provides the built-in re module.
3. Use raw strings such as r"\d+" for regex patterns.
4. Character classes define which characters can match.
5. Quantifiers define how many times a pattern can occur.
6. findall() is commonly used to extract all matches.
7. sub() is commonly used to replace matching text.
8. Groups are used to capture specific parts of a match.
"""


# ---------------- Concept 1: re Module ----------------

import re

text = "Python is easy to learn"

# Search for the word Python
result = re.search(r"Python", text)

if result:
    print("Pattern found")
else:
    print("Pattern not found")



# ---------------- Concept 2: Regex Patterns ----------------

import re

text = "My age is 20 and my marks are 90"

# Find all numbers
numbers = re.findall(r"\d+", text)

print("Numbers:", numbers)



# ---------------- Concept 3: Character Classes ----------------

"""
Common Character Classes:
-------------------------
[abc]       -> Match a, b, or c
[a-z]       -> Match lowercase letters
[A-Z]       -> Match uppercase letters
[0-9]       -> Match digits
\d          -> Match a digit
\D          -> Match a non-digit
\w          -> Match a word character
\W          -> Match a non-word character
\s          -> Match whitespace
\S          -> Match non-whitespace
"""


import re

text = "Python 123 Java 456"

# Find all digits
digits = re.findall(r"[0-9]+", text)

# Find all words
words = re.findall(r"[A-Za-z]+", text)

print("Digits:", digits)
print("Words:", words)



# ---------------- Concept 4: Quantifiers ----------------

"""
Common Quantifiers:
-------------------
*       -> Zero or more occurrences
+       -> One or more occurrences
?       -> Zero or one occurrence
{n}     -> Exactly n occurrences
{n,}    -> At least n occurrences
{n,m}   -> Between n and m occurrences
"""


import re

text = "a aa aaa aaaa aaaaa"

# Match two or more a's
matches = re.findall(r"a{2,}", text)

print("Matches:", matches)



# ---------------- Concept 5: findall() ----------------

import re

text = "I have 10 apples, 20 bananas and 30 oranges."

# Find all numbers
numbers = re.findall(r"\d+", text)

print("Numbers:", numbers)



# ------- Concept 6: findall() with Character Classes and Quantifiers ----------------

import re

text = "cat bat rat dog"


# Find words ending with "at"
words = re.findall(r"[a-z]+at", text)

print("Matching words:", words)



# ---------------- Concept 7: sub() ----------------

import re

text = "Python is difficult. Python is powerful."

# Replace Python with Java
new_text = re.sub(r"Python", "Java", text)

print(new_text)



# ---------------- Concept 8: sub() with Regular Expression Pattern ----------------

import re

text = "My phone numbers are 9876543210 and 9123456789."

# Replace phone numbers with hidden text
new_text = re.sub(r"\d{10}", "XXXXXXXXXX", text)

print(new_text)



# ---------------- Concept 9: Groups ----------------

import re

text = "Name: Aditya, Age: 20"

# Create groups for name and age
pattern = r"Name: (\w+), Age: (\d+)"

match = re.search(pattern, text)

if match:
    # Access captured groups
    print("Name:", match.group(1))
    print("Age:", match.group(2))



# ---------------- Concept 10: Named Groups ----------------

import re

text = "Name: Aditya, Age: 20"

# Create named groups
pattern = r"Name: (?P<name>\w+), Age: (?P<age>\d+)"

match = re.search(pattern, text)

if match:
    # Access groups using their names
    print("Name:", match.group("name"))
    print("Age:", match.group("age"))



# ---------------- Concept 11: Practical Email Pattern ----------------

import re

text = "Contact us at support@example.com or admin@gmail.com"

# Find email addresses
emails = re.findall(
    r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
    text
)

print("Emails:", emails)



# ---------------- Concept 12: Practical Phone Number Pattern ----------------

import re

text = "Call 9876543210 or 9123456789"

# Find 10-digit phone numbers
phone_numbers = re.findall(r"\b\d{10}\b", text)

print("Phone Numbers:", phone_numbers)