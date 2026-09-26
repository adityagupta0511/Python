# ---------------- Python while Loop ----------------

"""
Definition:
-----------
The while loop is used to repeatedly execute a block of code as long as
a condition is True.

Syntax:
-------
while condition:
    statement

Example:
number = 1

while number <= 5:
    print(number)
    number += 1

Logic:
------
Step 1: Check the condition.
Step 2: If the condition is True, execute the loop body.
Step 3: Update the variable used in the condition.
Step 4: Check the condition again.
Step 5: The loop stops when the condition becomes False.

Important Points:
-----------------
1. while loop runs as long as the condition is True.
2. The condition must eventually become False.
3. Forgetting to update the condition can create an infinite loop.
4. break can be used to exit the loop immediately.
5. continue can be used to skip the current iteration.

"""

# ---------------- Concept 1: Basic while Loop ----------------

# Initialize the starting number
number = 1

# Run the loop while number is less than or equal to 5
while number <= 5:

    # Print the current number
    print(number)

    # Increase number for the next iteration
    number += 1



# ---------------- Concept 2: Printing Numbers from 1 to 10 ----------------

# Initialize the starting number
number = 1

# Run the loop until number reaches 10
while number <= 10:

    # Print the current number
    print(number)

    # Move to the next number
    number += 1



# ---------------- Concept 3: Printing Numbers in Reverse ----------------

# Initialize the starting number
number = 5

# Run the loop until number reaches 1
while number >= 1:

    # Print the current number
    print(number)

    # Decrease number for the next iteration
    number -= 1



# ---------------- Concept 4: Printing Even Numbers ----------------

# Initialize with the first even number
number = 2

# Run the loop until number reaches 10
while number <= 10:

    # Print the current even number
    print(number)

    # Move to the next even number
    number += 2



# ---------------- Concept 5: Printing Odd Numbers ----------------

# Initialize with the first odd number
number = 1

# Run the loop until number reaches 10
while number <= 10:

    # Print the current odd number
    print(number)

    # Move to the next odd number
    number += 2



# ---------------- Concept 6: Sum of Numbers ----------------

# Initialize the starting number
number = 1

# Initialize total with zero
total = 0

# Run the loop from 1 to 5
while number <= 5:

    # Add the current number to total
    total += number

    # Move to the next number
    number += 1

# Display the final sum
print("Sum:", total)



# ---------------- Concept 7: Multiplication Table ----------------

# Store the number for the table
number = 5

# Initialize the multiplier
count = 1

# Run the loop from 1 to 10
while count <= 10:

    # Print the multiplication result
    print(number, "x", count, "=", number * count)

    # Move to the next multiplier
    count += 1



# ---------------- Concept 8: while Loop with User Input ----------------

# Take a number from the user
number = int(input("Enter a number: "))

# Continue until number reaches 1
while number >= 1:

    # Print the current number
    print(number)

    # Decrease the number
    number -= 1



# ---------------- Concept 9: Using while with Boolean Variable ----------------

# Initialize the loop control variable
is_running = True

# Initialize the counter
count = 1

# Run the loop while is_running is True
while is_running:

    # Print the current count
    print("Count:", count)

    # Increase the counter
    count += 1

    # Check whether the counter is greater than 5
    if count > 5:

        # Stop the loop
        is_running = False



# ---------------- Concept 10: Finding Digits in a Number ----------------

# Store the number
number = 12345

# Initialize the digit counter
count = 0

# Continue until the number becomes 0
while number > 0:

    # Remove the last digit
    number //= 10

    # Increase the digit count
    count += 1

# Display the total digits
print("Total Digits:", count)



# ---------------- Concept 11: Reverse a Number ----------------

# Store the original number
number = 12345

# Initialize the reversed number
reverse = 0

# Continue until all digits are processed
while number > 0:

    # Get the last digit
    digit = number % 10

    # Add the digit to the reversed number
    reverse = reverse * 10 + digit

    # Remove the last digit
    number //= 10

# Display the reversed number
print("Reversed Number:", reverse)



# ---------------- Concept 12: Infinite Loop Example ----------------

# This example is not executed
"""
while True:
    # Print continuously
    print("This loop runs forever")
"""



# ---------------- Concept 13: Real-Life Login Example ----------------

# Store the correct password
correct_password = "python123"

# Take the password from the user
password = input("Enter password: ")

# Continue asking while the password is incorrect
while password != correct_password:
    
    # Inform the user about incorrect password
    print("Incorrect Password")

    # Take the password again
    password = input("Enter password again: ")

# Display successful login message
print("Login Successful")