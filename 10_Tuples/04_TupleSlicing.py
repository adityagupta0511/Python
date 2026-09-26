# ---------------- Python Tuple Slicing ----------------

"""
Definition:
-----------
Tuple Slicing is used to extract a portion of a Tuple.

Syntax:
-------
tuple_name[start : stop : step]

Important Rules:
----------------
1. start  -> Starting Index (included).
2. stop   -> Ending Index (not included).
3. step   -> Number of positions to move.
4. Slicing creates a new Tuple.
5. The original Tuple remains unchanged.
6. Tuples support Positive and Negative Indexing.

"""


# ---------------- Concept 1: Slice from Start to Stop ----------------

# Create a Tuple
numbers = (10, 20, 30, 40, 50)

# Get elements from Index 1 to Index 3
result = numbers[1:4]

# Display result
print(result)



# ---------------- Concept 2: Slice from Beginning ----------------

# Create a Tuple
numbers = (10, 20, 30, 40, 50)

# Get elements from the beginning to Index 2
result = numbers[:3]

# Display result
print(result)



# ---------------- Concept 3: Slice Until the End ----------------

# Create a Tuple
numbers = (10, 20, 30, 40, 50)

# Get elements from Index 2 until the end
result = numbers[2:]

# Display result
print(result)



# ---------------- Concept 4: Copy Entire Tuple ----------------

# Create a Tuple
numbers = (10, 20, 30, 40, 50)

# Slice the complete Tuple
result = numbers[:]

# Display result
print(result)



# ---------------- Concept 5: Every Second Element ----------------

# Create a Tuple
numbers = (10, 20, 30, 40, 50, 60)

# Get every second element
result = numbers[::2]

# Display result
print(result)



# ---------------- Concept 6: Every Third Element ----------------

# Create a Tuple
numbers = (10, 20, 30, 40, 50, 60, 70)

# Get every third element
result = numbers[::3]

# Display result
print(result)



# ---------------- Concept 7: Slice with Start, Stop, and Step ----------------

# Create a Tuple
numbers = (10, 20, 30, 40, 50, 60, 70)

# Start at Index 1, stop before Index 6, move by 2
result = numbers[1:6:2]

# Display result
print(result)



# ---------------- Concept 8: Slice Using Negative Indexes ----------------

# Create a Tuple
numbers = (10, 20, 30, 40, 50)

# Get elements from Index -4 to -1
result = numbers[-4:-1]

# Display result
print(result)



# ---------------- Concept 9: Get Last Three Elements ----------------

# Create a Tuple
numbers = (10, 20, 30, 40, 50)

# Get the last three elements
result = numbers[-3:]

# Display result
print(result)



# ---------------- Concept 10: Remove Last Two Elements ----------------

# Create a Tuple
numbers = (10, 20, 30, 40, 50)

# Get everything except the last two elements
result = numbers[:-2]

# Display result
print(result)



# ---------------- Concept 11: Reverse Using Slicing ----------------

# Create a Tuple
numbers = (10, 20, 30, 40, 50)

# Reverse the Tuple
result = numbers[::-1]

# Display reversed Tuple
print(result)



# ---------------- Concept 12: Reverse String Tuple ----------------

# Create a Tuple
fruits = ("Apple", "Banana", "Mango", "Orange")

# Reverse the Tuple
result = fruits[::-1]

# Display reversed Tuple
print(result)



# ---------------- Concept 13: Reverse Every Element ----------------

# Create a Tuple
numbers = (10, 20, 30, 40, 50)

# Move backward through the Tuple
result = numbers[::-1]

# Display result
print(result)



# ---------------- Concept 14: Every Second Element in Reverse ----------------

# Create a Tuple
numbers = (10, 20, 30, 40, 50, 60)

# Get every second element from the end
result = numbers[::-2]

# Display result
print(result)



# ---------------- Concept 15: Reverse a Specific Portion ----------------

# Create a Tuple
numbers = (10, 20, 30, 40, 50, 60)

# Slice from Index 4 down to Index 1
result = numbers[4:1:-1]

# Display result
print(result)



# ---------------- Concept 16: Slice Tuple Elements ----------------

# Create a Tuple
words = ("Python", "Java", "JavaScript")

# Get the first two elements
result = words[:2]

# Display result
print(result)



# ---------------- Concept 17: Slice a String Inside a Tuple ----------------

# Create a Tuple
words = ("Python", "Java", "JavaScript")

# Access the first String and slice it
result = words[0][0:3]

# Display result
print(result)



# ---------------- Concept 18: Slice Outer Tuple ----------------

# Create a Nested Tuple
data = (
    (10, 20),
    (30, 40),
    (50, 60)
)

# Get the first two Inner Tuples
result = data[:2]

# Display result
print(result)



# ---------------- Concept 19: Slice Inner Tuple ----------------

# Create a Nested Tuple
data = (
    (10, 20, 30),
    (40, 50, 60)
)

# Slice the first Inner Tuple
result = data[0][1:]

# Display result
print(result)



# ---------------- Concept 20: Original Tuple Remains Unchanged ----------------

# Create a Tuple
numbers = (10, 20, 30, 40, 50)

# Create a sliced Tuple
result = numbers[1:4]

# Display original Tuple
print("Original:", numbers)

# Display sliced Tuple
print("Sliced:", result)



# ---------------- Concept 21: Slice User Input Tuple ----------------

# Take values from the user
values = input("Enter values separated by spaces: ").split()

# Convert List into Tuple
data = tuple(values)

# Take starting Index
start = int(input("Enter starting Index: "))

# Take ending Index
stop = int(input("Enter ending Index: "))

# Slice the Tuple
result = data[start:stop]

# Display result
print("Sliced Tuple:", result)



# ---------------- Concept 22: Get First Three Days ----------------

# Create a Tuple of days
days = (
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
)

# Get the first three days
weekdays = days[:3]

# Display result
print("First Three Days:", weekdays)




# ---------------- Concept 23: Get Weekend Days ----------------

# Create a Tuple of days
days = (
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
)

# Get Saturday and Sunday
weekend = days[-2:]

# Display result
print("Weekend:", weekend)



# ---------------- Concept 24: Get Recent Transactions ----------------

# Create a Tuple of transactions
transactions = (
    "Transaction 1",
    "Transaction 2",
    "Transaction 3",
    "Transaction 4",
    "Transaction 5"
)

# Get the last three transactions
recent_transactions = transactions[-3:]

# Display result
print("Recent Transactions:", recent_transactions)