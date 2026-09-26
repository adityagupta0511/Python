# ---------------- Reading and Writing CSV Files ----------------

"""
Definition:
-----------
Reading and Writing CSV Files means using Python to retrieve data from CSV
files and store data into CSV files.
Python provides the built-in csv module for working with CSV files.

Reading means loading existing CSV data into a Python program.
Writing means creating a CSV file or adding data to a CSV file.

Syntax:
-------
import csv

# Writing
with open("file.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["value1", "value2"])

# Reading
with open("file.csv", "r", newline="") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)

Examples:
---------
Name,Age,Marks
Aditya,20,90
Rahul,21,85
Aman,19,88

Logic:
------
Step 1: Import the csv module.
Step 2: Open the CSV file using open().
Step 3: Use csv.writer() or csv.reader() depending on the operation.
Step 4: Write rows into the file or read rows from the file.
Step 5: Use with open() so the file is automatically closed.

Important Points:
-----------------
1. Use csv.reader() to read CSV data.
2. Use csv.writer() to write CSV data.
3. Use "r" mode for reading.
4. Use "w" mode for writing and replacing existing content.
5. Use "a" mode for adding new rows to an existing CSV file.
6. Use newline="" when opening CSV files for reading or writing.
7. CSV values read using csv.reader() are returned as strings.
8. Use csv.DictReader() and csv.DictWriter() when working with column names.
"""


# ---------------- Concept 1: Writing a CSV File ----------------

import csv


# Open the CSV file for writing
with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)

    # Write the header row
    writer.writerow(["Name", "Age", "Marks"])

    # Write student records
    writer.writerow(["Aditya", 20, 90])
    writer.writerow(["Rahul", 21, 85])
    writer.writerow(["Aman", 19, 88])


print("CSV file written successfully")



# ---------------- Concept 2: Reading a CSV File ----------------

import csv


# Open the CSV file for reading
with open("students.csv", "r", newline="") as file:
    reader = csv.reader(file)

    # Read each row
    for row in reader:
        print(row)



# ---------------- Concept 3: Reading CSV Rows and Columns ----------------

import csv


with open("students.csv", "r", newline="") as file:
    reader = csv.reader(file)

    for row in reader:
        # Access individual columns
        print("Name:", row[0])
        print("Age:", row[1])
        print("Marks:", row[2])
        print()



# ---------------- Concept 4: Skipping the Header While Reading ----------------

import csv


with open("students.csv", "r", newline="") as file:
    reader = csv.reader(file)

    # Skip the header row
    next(reader)

    # Read only student records
    for row in reader:
        print(row)



# ---------------- Concept 5: Writing Multiple Rows ----------------

import csv


students = [
    ["Name", "Age", "Marks"],
    ["Aditya", 20, 90],
    ["Rahul", 21, 85],
    ["Aman", 19, 88]
]


with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)

    # Write multiple rows at once
    writer.writerows(students)


print("Multiple rows written successfully")



# ---------------- Concept 6: Appending Data to a CSV File ----------------

import csv


# Open the CSV file in append mode
with open("students.csv", "a", newline="") as file:
    writer = csv.writer(file)

    # Add a new student
    writer.writerow(["Vikas", 22, 92])


print("New row added successfully")



# ---------------- Concept 7: Converting CSV Values to Correct Data Types ----------------

import csv


with open("students.csv", "r", newline="") as file:
    reader = csv.reader(file)

    # Skip the header
    next(reader)

    for row in reader:
        # Convert string values to required types
        name = row[0]
        age = int(row[1])
        marks = float(row[2])

        print("Name:", name)
        print("Age:", age)
        print("Marks:", marks)



# ---------------- Concept 8: Reading and Writing CSV Using DictReader and DictWriter ----------------

import csv


# Write CSV using dictionaries
with open("employees.csv", "w", newline="") as file:
    fieldnames = ["Name", "Age", "Department"]

    # Create a dictionary-based writer
    writer = csv.DictWriter(file, fieldnames=fieldnames)

    # Write column names
    writer.writeheader()

    # Write employee records
    writer.writerow({
        "Name": "Aditya",
        "Age": 25,
        "Department": "IT"
    })

    writer.writerow({
        "Name": "Rahul",
        "Age": 28,
        "Department": "HR"
    })


# Read CSV using dictionaries
with open("employees.csv", "r", newline="") as file:
    reader = csv.DictReader(file)

    # Each row is returned as a dictionary
    for row in reader:
        print("Name:", row["Name"])
        print("Age:", row["Age"])
        print("Department:", row["Department"])