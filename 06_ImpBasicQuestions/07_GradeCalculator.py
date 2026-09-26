# ---------------- Python Grade Calculator ----------------

"""
Definition:
-----------
A Grade Calculator is used to assign a grade based on marks.

The grade is determined using conditional statements.

Example Grading System:
90 to 100 -> A+
80 to 89  -> A
70 to 79  -> B
60 to 69  -> C
50 to 59  -> D
Below 50  -> F

Logic:
------
Step 1: Take marks.
Step 2: Check whether marks are valid.
Step 3: Compare marks with grade ranges.
Step 4: Assign the appropriate grade.
Step 5: Display the grade.

Syntax:
-------
if marks >= 90:
    grade = "A+"
elif marks >= 80:
    grade = "A"
else:
    grade = "F"

Important Points:
-----------------
1. if-elif-else is commonly used for Grade Calculators.
2. Conditions should be checked from highest marks to lowest marks.
3. Marks should usually be between 0 and 100.
4. Invalid marks should be handled separately.

"""

# ---------------- Concept 1: Basic Grade Calculator ----------------

# Store marks
marks = 85

# Check the grade based on marks
if marks >= 90:

    # Assign A+ grade
    print("Grade: A+")

elif marks >= 80:
    # Assign A grade
    print("Grade: A")

elif marks >= 70:
    # Assign B grade
    print("Grade: B")

elif marks >= 60:
    # Assign C grade
    print("Grade: C")

elif marks >= 50:
    # Assign D grade
    print("Grade: D")

else:
    # Assign F grade
    print("Grade: F")



# ---------------- Concept 2: Grade A+ ----------------

# Store marks
marks = 95

# Check the grade
if marks >= 90:
    # Display A+ grade
    print("Grade: A+")

elif marks >= 80:
    print("Grade: A")

elif marks >= 70:
    print("Grade: B")

elif marks >= 60:
    print("Grade: C")

elif marks >= 50:
    print("Grade: D")

else:
    print("Grade: F")



# ---------------- Concept 3: Grade F ----------------

# Store marks
marks = 35

# Check the grade
if marks >= 90:
    # Display A+ grade
    print("Grade: A+")

elif marks >= 80:
    print("Grade: A")

elif marks >= 70:
    print("Grade: B")

elif marks >= 60:
    print("Grade: C")

elif marks >= 50:
    print("Grade: D")

else:
    # Display F grade
    print("Grade: F")



# ---------------- Concept 4: Grade Calculator with User Input ----------------

# Take marks from the user
marks = float(input("Enter your marks: "))

# Check whether marks are valid
if marks < 0 or marks > 100:
    # Display invalid marks message
    print("Invalid Marks")

# Check for A+ grade
elif marks >= 90:
    # Display grade
    print("Grade: A+")

# Check for A grade
elif marks >= 80:
    # Display grade
    print("Grade: A")

# Check for B grade
elif marks >= 70:
    # Display grade
    print("Grade: B")

# Check for C grade
elif marks >= 60:
    # Display grade
    print("Grade: C")

# Check for D grade
elif marks >= 50:
    # Display grade
    print("Grade: D")

# Handle marks below 50
else:
    # Display grade
    print("Grade: F")



# ---------------- Concept 5: Grade with Result Status ----------------

# Store marks
marks = 72

# Check the grade and result
if marks >= 90:
    # Assign grade and status
    grade = "A+"
    status = "Pass"

elif marks >= 80:
    # Assign grade and status
    grade = "A"
    status = "Pass"

elif marks >= 70:
    # Assign grade and status
    grade = "B"
    status = "Pass"

elif marks >= 60:
    # Assign grade and status
    grade = "C"
    status = "Pass"

elif marks >= 50:
    # Assign grade and status
    grade = "D"
    status = "Pass"

else:
    # Assign grade and status
    grade = "F"
    status = "Fail"

# Display the grade
print("Grade:", grade)

# Display the result status
print("Result:", status)



# ---------------- Concept 6: Using a Function ----------------

# Define a function to calculate grade
def calculate_grade(marks):

    # Check for invalid marks
    if marks < 0 or marks > 100:
        return "Invalid Marks"

    # Return A+ grade
    elif marks >= 90:
        return "A+"

    # Return A grade
    elif marks >= 80:
        return "A"

    # Return B grade
    elif marks >= 70:
        return "B"

    # Return C grade
    elif marks >= 60:
        return "C"

    # Return D grade
    elif marks >= 50:
        return "D"

    # Return F grade
    else:
        return "F"

# Call the function
result = calculate_grade(88)

# Display the grade
print("Grade:", result)



# ---------------- Concept 7: Check Multiple Students ----------------

# Create a List of marks
marks_list = [95, 85, 75, 65, 55, 40]

# Check each student's marks
for marks in marks_list:

    # Check for A+ grade
    if marks >= 90:
        grade = "A+"

    elif marks >= 80:
        grade = "A"

    elif marks >= 70:
        grade = "B"

    elif marks >= 60:
        grade = "C"

    elif marks >= 50:
        grade = "D"

    else:
        grade = "F"

    # Display marks and grade
    print("Marks:", marks, "| Grade:", grade)



# ---------------- Concept 8: Calculate Percentage and Grade ----------------

# Store obtained marks
obtained_marks = 450

# Store total marks
total_marks = 500

# Calculate percentage
percentage = (obtained_marks / total_marks) * 100

# Display percentage
print("Percentage:", percentage)

# Calculate grade based on percentage
if percentage >= 90:
    # Display A+ grade
    print("Grade: A+")

elif percentage >= 80:
    # Display A grade
    print("Grade: A")

elif percentage >= 70:
    # Display B grade
    print("Grade: B")

elif percentage >= 60:
    # Display C grade
    print("Grade: C")

elif percentage >= 50:
    # Display D grade
    print("Grade: D")

else:
    # Display F grade
    print("Grade: F")



# ---------------- Concept 9: Real-Life Student Result Example ----------------

# Store student name
name = "Aditya"

# Store student marks
marks = 92

# Check the student's grade
if marks >= 90:
    grade = "A+"

elif marks >= 80:
    grade = "A"

elif marks >= 70:
    grade = "B"

elif marks >= 60:
    grade = "C"

elif marks >= 50:
    grade = "D"
    
else:
    grade = "F"

# Display student name
print("Student:", name)

# Display marks
print("Marks:", marks)

# Display grade
print("Grade:", grade)