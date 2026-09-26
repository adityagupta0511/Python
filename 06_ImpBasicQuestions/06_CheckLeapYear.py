# ---------------- Python Check Leap Year ----------------

"""
Definition:
-----------
A Leap Year has 366 days instead of 365 days.

A year is a Leap Year if:
1. It is divisible by 400.

OR

2. It is divisible by 4 but not divisible by 100.

Examples:
2000 -> Leap Year
2024 -> Leap Year
1900 -> Not a Leap Year
2023 -> Not a Leap Year

Logic:
------
Step 1: Take a year.
Step 2: Check whether the year is divisible by 400.
Step 3: If True, it is a Leap Year.
Step 4: Otherwise, check whether it is divisible by 4 and not by 100.
Step 5: If True, it is a Leap Year.
Step 6: Otherwise, it is not a Leap Year.

Syntax:
-------
if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
    print("Leap Year")
else:
    print("Not a Leap Year")

Important Points:
-----------------
1. A Leap Year has 366 days.
2. A year divisible by 400 is always a Leap Year.
3. A year divisible by 100 is not a Leap Year unless divisible by 400.
4. A year divisible by 4 is a Leap Year if it is not divisible by 100.

"""

# ---------------- Concept 1: Basic Leap Year Check ----------------

# Store a year
year = 2024

# Check Leap Year condition
if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):

    # Display Leap Year result
    print(year, "is a Leap Year")

else:
    # Display Non-Leap Year result
    print(year, "is Not a Leap Year")



# ---------------- Concept 2: Year Divisible by 4 ----------------

# Store a year divisible by 4
year = 2028

# Check Leap Year condition
if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):

    # Display Leap Year result
    print(year, "is a Leap Year")

else:
    # Display Non-Leap Year result
    print(year, "is Not a Leap Year")



# ---------------- Concept 3: Century Year Not Divisible by 400 ----------------

# Store a century year
year = 1900

# Check Leap Year condition
if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):

    # Display Leap Year result
    print(year, "is a Leap Year")

else:
    # Display Non-Leap Year result
    print(year, "is Not a Leap Year")



# ---------------- Concept 4: Century Year Divisible by 400 ----------------

# Store a century year
year = 2000

# Check Leap Year condition
if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):

    # Display Leap Year result
    print(year, "is a Leap Year")

else:
    # Display Non-Leap Year result
    print(year, "is Not a Leap Year")



# ---------------- Concept 5: Non-Leap Year ----------------

# Store a normal year
year = 2023

# Check Leap Year condition
if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):

    # Display Leap Year result
    print(year, "is a Leap Year")

else:
    # Display Non-Leap Year result
    print(year, "is Not a Leap Year")



# ---------------- Concept 6: Using User Input ----------------

# Take a year from the user
year = int(input("Enter a year: "))

# Check Leap Year condition
if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):

    # Display Leap Year result
    print(year, "is a Leap Year")

else:
    # Display Non-Leap Year result
    print(year, "is Not a Leap Year")



# ---------------- Concept 7: Using Nested Conditions ----------------

# Store a year
year = 2024

# Check whether year is divisible by 4
if year % 4 == 0:

    # Check whether year is divisible by 100
    if year % 100 == 0:

        # Check whether year is divisible by 400
        if year % 400 == 0:

            # Display Leap Year result
            print(year, "is a Leap Year")

        else:
            # Display Non-Leap Year result
            print(year, "is Not a Leap Year")

    else:
        # Display Leap Year result
        print(year, "is a Leap Year")

else:
    # Display Non-Leap Year result
    print(year, "is Not a Leap Year")



# ---------------- Concept 8: Using Ternary Operator ----------------

# Store a year
year = 2024

# Check Leap Year using Ternary Operator
result = (
    "Leap Year"
    if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)
    else "Not a Leap Year"
)

# Display the result
print(year, "is a", result)



# ---------------- Concept 9: Function to Check Leap Year ----------------

# Define a function
def check_leap_year(year):

    # Check Leap Year condition
    if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):

        # Return Leap Year result
        return "Leap Year"
    
    else:
        # Return Non-Leap Year result
        return "Not a Leap Year"

# Call the function
result = check_leap_year(2028)

# Display the result
print("2028 is a", result)



# ---------------- Concept 10: Check Multiple Years ----------------

# Create a List of years
years = [2020, 2021, 2024, 1900, 2000]

# Check each year
for year in years:

    # Check Leap Year condition
    if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):

        # Display Leap Year result
        print(year, "-> Leap Year")
        
    else:
        # Display Non-Leap Year result
        print(year, "-> Not a Leap Year")