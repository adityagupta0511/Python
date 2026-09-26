# ---------------- Python Sum of First N Natural Numbers ----------------

"""
Definition:
-----------
Natural Numbers are positive counting numbers starting from 1.

Example:
1, 2, 3, 4, 5, ...

The Sum of First N Natural Numbers means adding all numbers from 1 to N.

Example:
N = 5

Sum = 1 + 2 + 3 + 4 + 5
Sum = 15

Formula:
--------
Sum = N * (N + 1) / 2

Logic:
------
Step 1: Take the value of N.
Step 2: Start from 1.
Step 3: Add each number up to N.
Step 4: Store the total.
Step 5: Display the sum.

Important Points:
-----------------
1. Natural numbers start from 1.
2. Loops can be used to calculate the sum.
3. The formula N * (N + 1) / 2 is faster.
4. N should be a positive integer.

"""

# ---------------- Concept 1: Sum Using for Loop ----------------

# Store the value of N
n = 5

# Initialize the sum
total = 0

# Add numbers from 1 to N
for number in range(1, n + 1):

    # Add the current number to total
    total += number

# Display the sum
print("Sum:", total)



# ---------------- Concept 2: Sum Using while Loop ----------------

# Store the value of N
n = 10

# Initialize the counter
number = 1

# Initialize the sum
total = 0

# Add numbers until N
while number <= n:
    # Add the current number
    total += number

    # Move to the next number
    number += 1

# Display the sum
print("Sum:", total)



# ---------------- Concept 3: Sum Using Formula ----------------

# Store the value of N
n = 10

# Calculate sum using the formula
total = n * (n + 1) // 2

# Display the sum
print("Sum:", total)



# ---------------- Concept 4: Using User Input ----------------

# Take N from the user
n = int(input("Enter a positive number: "))

# Check whether N is valid
if n > 0:

    # Initialize the sum
    total = 0

    # Add numbers from 1 to N
    for number in range(1, n + 1):

        # Add the current number
        total += number

    # Display the sum
    print("Sum of First", n, "Natural Numbers:", total)

else:
    # Display invalid input message
    print("Please enter a positive number")



# ---------------- Concept 5: Display Numbers and Their Sum ----------------

# Store the value of N
n = 5

# Initialize the sum
total = 0

# Add and display each number
for number in range(1, n + 1):

    # Add the current number
    total += number

    # Display the current number
    print("Number:", number)

# Display the final sum
print("Final Sum:", total)



# ---------------- Concept 6: Using sum() Function ----------------

# Store the value of N
n = 10

# Calculate the sum using sum()
total = sum(range(1, n + 1))

# Display the sum
print("Sum:", total)


# ---------------- Concept 7: Using a Function ----------------

# Define a function to calculate the sum
def sum_natural_numbers(n):

    # Check whether N is valid
    if n <= 0:
        return "Invalid Input"

    # Initialize the sum
    total = 0

    # Add numbers from 1 to N
    for number in range(1, n + 1):

        # Add the current number
        total += number

    # Return the total
    return total

# Call the function
result = sum_natural_numbers(10)

# Display the result
print("Sum:", result)



# ---------------- Concept 8: Compare Loop and Formula ----------------

# Store the value of N
n = 100

# Initialize loop sum
loop_sum = 0

# Calculate sum using loop
for number in range(1, n + 1):

    # Add the current number
    loop_sum += number

# Calculate sum using formula
formula_sum = n * (n + 1) // 2

# Display both results
print("Loop Sum:", loop_sum)
print("Formula Sum:", formula_sum)



# ---------------- Concept 9: Real-Life Example - Total Steps ----------------

# Store the number of days
days = 7

# Initialize total steps
total_steps = 0

# Add increasing daily steps
for day in range(1, days + 1):
    
    # Add the day's step count
    total_steps += day

# Display total steps
print("Total Steps:", total_steps)