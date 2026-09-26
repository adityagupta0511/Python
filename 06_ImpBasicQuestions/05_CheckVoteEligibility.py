# ---------------- Python Check Voting Eligibility ----------------

"""
Definition:
-----------
Voting Eligibility determines whether a person is eligible to vote based
on their age.

In India, a person must be 18 years old or older to vote.

If age is greater than or equal to 18:
The person is eligible to vote.

If age is less than 18:
The person is not eligible to vote.

Syntax:
-------
if age >= 18:
    print("Eligible to Vote")
else:
    print("Not Eligible to Vote")

Logic:
------
Step 1: Take the person's age.
Step 2: Compare the age with 18.
Step 3: If age is 18 or greater, the person is eligible.
Step 4: Otherwise, the person is not eligible.

Important Points:
-----------------
1. The minimum voting age in India is 18 years.
2. >= is used to check whether age is 18 or greater.
3. if-else is commonly used for eligibility checking.
4. Age should not be negative.

"""


# ---------------- Concept 1: Basic Voting Eligibility Check ----------------

# Store the person's age
age = 20

# Check whether age is 18 or greater
if age >= 18:

    # Display eligibility message
    print("Eligible to Vote")

else:
    # Display ineligibility message
    print("Not Eligible to Vote")



# ---------------- Concept 2: Person Below Voting Age ----------------

# Store the person's age
age = 16

# Check voting eligibility
if age >= 18:

    # Display eligibility message
    print("Eligible to Vote")

else:
    # Display ineligibility message
    print("Not Eligible to Vote")



# ---------------- Concept 3: Exactly 18 Years Old ----------------

# Store the person's age
age = 18

# Check voting eligibility
if age >= 18:

    # Display eligibility message
    print("Eligible to Vote")

else:
    # Display ineligibility message
    print("Not Eligible to Vote")



# ---------------- Concept 4: Using User Input ----------------

# Take age from the user
age = int(input("Enter your age: "))

# Check whether age is valid
if age < 0:

    # Display invalid age message
    print("Invalid Age")

# Check whether person is eligible
elif age >= 18:

    # Display eligibility message
    print("You are Eligible to Vote")

# Handle age below 18
else:
    # Display ineligibility message
    print("You are Not Eligible to Vote")



# ---------------- Concept 5: Calculate Years Remaining ----------------

# Store the person's age
age = 15

# Check whether the person is eligible
if age >= 18:

    # Display eligibility message
    print("Eligible to Vote")

else:
    # Calculate remaining years
    years_remaining = 18 - age

    # Display remaining years
    print("Not Eligible to Vote")
    print("Years Remaining:", years_remaining)



# ---------------- Concept 6: Using Ternary Operator ----------------

# Store the person's age
age = 25

# Check eligibility using Ternary Operator
result = "Eligible to Vote" if age >= 18 else "Not Eligible to Vote"

# Display the result
print(result)



# ---------------- Concept 7: Check Multiple Ages ----------------

# Create a List of ages
ages = [15, 18, 20, 16, 25]

# Check each age
for age in ages:

    # Check whether age is 18 or greater
    if age >= 18:

        # Display eligibility result
        print(age, "- Eligible to Vote")

    else:
        # Display ineligibility result
        print(age, "- Not Eligible to Vote")



# ---------------- Concept 8: Function to Check Eligibility ----------------

# Define a function
def check_voting_eligibility(age):

    # Check whether the age is valid
    if age < 0:

        # Return invalid age message
        return "Invalid Age"

    # Check whether the person is eligible
    elif age >= 18:

        # Return eligibility message
        return "Eligible to Vote"

    # Handle age below 18
    else:
        # Return ineligibility message
        return "Not Eligible to Vote"

# Call the function
result = check_voting_eligibility(21)

# Display the result
print(result)



# ---------------- Concept 9: Real-Life Example ----------------

# Store the person's name
name = "Aditya"

# Store the person's age
age = 20

# Check voting eligibility
if age >= 18:

    # Display the person's eligibility
    print(name, "is Eligible to Vote")
    
else:
    # Display the person's ineligibility
    print(name, "is Not Eligible to Vote")