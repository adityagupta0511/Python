# ---------------- Python **kwargs ----------------

"""
Definition:
-----------
**kwargs allows a function to accept any number of Keyword Arguments.

Instead of defining a fixed number of parameters, **kwargs collects all
Keyword Arguments into a Dictionary.

Example:
--------
def display_info(**data):
    print(data)

display_info(name="Aditya", age=20)

Output:
-------
{'name': 'Aditya', 'age': 20}

Logic:
------
Step 1: Define a function using **kwargs.
Step 2: Pass any number of Keyword Arguments.
Step 3: Python collects all arguments into a Dictionary.
Step 4: Access keys and values from the Dictionary.

Syntax:
-------
def function_name(**kwargs):
    statements

function_name(key1=value1, key2=value2)

Important Points:
-----------------
1. **kwargs accepts any number of Keyword Arguments.
2. The values are stored as a Dictionary.
3. The name kwargs is conventional and can be changed.
4. The ** is important for variable Keyword Arguments.
5. **kwargs is useful when the number of Keyword Arguments is unknown.

"""


# ---------------- Concept 1: Basic **kwargs ----------------

# Define a function with **kwargs
def display_info(**data):

    # Display all arguments as a Dictionary
    print(data)

# Pass multiple Keyword Arguments
display_info(name="Aditya", age=20, city="Lucknow")



# ---------------- Concept 2: **kwargs is Stored as a Dictionary ----------------

# Define a function with **kwargs
def show_data(**data):

    # Display the Dictionary
    print(data)

    # Display the data type
    print(type(data))

# Pass Keyword Arguments
show_data(name="Aditya", course="Python", age=20)



# ---------------- Concept 3: Access Values Using Keys ----------------

# Define a function with **kwargs
def student_info(**data):

    # Access values using Dictionary keys
    print("Name:", data["name"])
    print("Age:", data["age"])

# Pass Keyword Arguments
student_info(name="Aditya", age=20)



# ---------------- Concept 4: Loop Through **kwargs ----------------

# Define a function with **kwargs
def display_details(**data):

    # Loop through keys and values
    for key, value in data.items():
        print(key, ":", value)

# Pass multiple Keyword Arguments
display_details(
    name="Aditya",
    age=20,
    city="Lucknow",
    course="Python"
)



# ---------------- Concept 5: **kwargs with Different Data Types ----------------

# Define a function with **kwargs
def display_data(**data):

    # Display each key and value
    for key, value in data.items():
        print(key, ":", value)

# Pass different data types
display_data(
    name="Aditya",
    age=20,
    marks=95.5,
    is_student=True
)



# ---------------- Concept 6: **kwargs with Normal Parameters ----------------

# Define a function with normal parameter and **kwargs
def employee_info(name, **details):

    # Display the required name
    print("Name:", name)

    # Display additional details
    for key, value in details.items():
        print(key, ":", value)

# First value goes to name
# Remaining Keyword Arguments go to details
employee_info(
    "Aditya",
    age=20,
    city="Lucknow",
    department="IT"
)



# ---------------- Concept 7: Check Whether a Key Exists ----------------

# Define a function with **kwargs
def check_data(**data):

    # Check whether age key exists
    if "age" in data:
        print("Age:", data["age"])
    else:
        print("Age not provided")

# Pass Keyword Arguments
check_data(name="Aditya", age=20)



# ---------------- Concept 8: Use get() with **kwargs ----------------

# Define a function with **kwargs
def get_student_info(**data):

    # Safely get the name
    name = data.get("name", "Guest")

    # Safely get the age
    age = data.get("age", 0)

    # Display the values
    print("Name:", name)
    print("Age:", age)

# Pass only name
get_student_info(name="Aditya")



# ---------------- Concept 9: **kwargs with Conditional Statements ----------------

# Define a function with **kwargs
def check_eligibility(**data):

    # Get age from Keyword Arguments
    age = data.get("age", 0)

    # Check voting eligibility
    if age >= 18:
        print("Eligible for Voting")
    else:
        print("Not Eligible for Voting")

# Pass age as Keyword Argument
check_eligibility(name="Aditya", age=20)



# ---------------- Concept 10: Return **kwargs Dictionary ----------------

# Define a function with **kwargs
def get_profile(**data):

    # Return the Dictionary
    return data

# Store the returned Dictionary
profile = get_profile(
    name="Aditya",
    age=20,
    city="Lucknow"
)

# Display the Dictionary
print(profile)



# ---------------- Concept 11: **kwargs with User Input ----------------

# Define a function with **kwargs
def display_user(**data):

    # Display user details
    for key, value in data.items():
        print(key, ":", value)

# Take name from the user
name = input("Enter your name: ")

# Take age from the user
age = int(input("Enter your age: "))

# Pass values as Keyword Arguments
display_user(name=name, age=age)



# ---------------- Concept 12: Combining *args and **kwargs ----------------

# Define a function with *args and **kwargs
def display_all(*args, **kwargs):

    # Display Positional Arguments
    print("Arguments:", args)

    # Display Keyword Arguments
    print("Keyword Arguments:", kwargs)

# Pass both types of arguments
display_all(
    10,
    20,
    30,
    name="Aditya",
    age=20
)



# ---------------- Concept 13: Real-Life Example - Student Profile ----------------

# Define a function with **kwargs
def create_student_profile(**details):
    
    # Display student profile
    print("Student Profile")

    # Display all details
    for key, value in details.items():
        print(key.title(), ":", value)

# Pass student details
create_student_profile(
    name="Aditya",
    age=20,
    city="Lucknow",
    course="Python",
    marks=95.5
)