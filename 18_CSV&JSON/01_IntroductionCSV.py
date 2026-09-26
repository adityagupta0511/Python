# ---------------- Introduction of CSV ----------------

"""
Definition:
-----------
CSV stands for Comma-Separated Values.
A CSV file is a simple text file used to store tabular data in rows and columns.
Each row represents a record, and values in a row are usually separated by
commas.

CSV files are commonly used to store and exchange data between applications,
such as Excel, databases, Python programs, and data analysis tools.

Syntax:
-------
import csv

with open("file.csv", "mode", newline="") as file:
    # Read or write CSV data
    pass

Examples:
---------
name,age,marks
Aditya,20,90
Rahul,21,85
Aman,19,88

Logic:
------
Step 1: Create or open a CSV file.
Step 2: Store data in rows and columns.
Step 3: Use a delimiter such as comma to separate values.
Step 4: Use Python's csv module to read or write CSV data.
Step 5: Process each row as required.

Important Points:
-----------------
1. CSV stands for Comma-Separated Values.
2. CSV is commonly used for tabular data.
3. Each line normally represents one row.
4. Commas normally separate values within a row.
5. CSV files usually use the .csv extension.
6. Python provides the built-in csv module for working with CSV files.
7. CSV files can be opened and edited using spreadsheet applications.
8. CSV is commonly used in data analysis, data processing, and machine learning.
"""


# ---------------- Concept 1: Basic CSV Structure ----------------

"""
Example CSV Data:
-----------------
Name,Age,Marks
Aditya,20,90
Rahul,21,85
Aman,19,88

Structure:
----------
Name,Age,Marks  -> Header row
Aditya,20,90    -> First record
Rahul,21,85     -> Second record
Aman,19,88      -> Third record
"""


# ---------------- Concept 2: Creating a CSV File ----------------

import csv


# Open a CSV file for writing
with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)

    # Write the header row
    writer.writerow(["Name", "Age", "Marks"])

    # Write student records
    writer.writerow(["Aditya", 20, 90])
    writer.writerow(["Rahul", 21, 85])
    writer.writerow(["Aman", 19, 88])


print("CSV file created successfully")



# ---------------- Concept 3: Reading a CSV File ----------------

import csv


# Open the CSV file for reading
with open("students.csv", "r", newline="") as file:
    reader = csv.reader(file)

    # Read each row
    for row in reader:
        print(row)



# ---------------- Concept 4: CSV Rows and Columns ----------------

import csv


with open("students.csv", "r", newline="") as file:
    reader = csv.reader(file)

    for row in reader:
        # Access individual columns
        print("Name:", row[0])
        print("Age:", row[1])
        print("Marks:", row[2])
        print()



# ---------------- Concept 5: Header Row in CSV ----------------

import csv


with open("students.csv", "r", newline="") as file:
    reader = csv.reader(file)

    # Read the first row as header
    header = next(reader)

    print("Header:", header)

    # Read remaining records
    for row in reader:
        print("Data:", row)



# ---------------- Concept 6: CSV Delimiter ----------------

"""
Delimiter:
----------
A delimiter is a character used to separate values in a CSV file.

Common delimiters:
------------------
,   -> Comma
;   -> Semicolon
\t  -> Tab

Example:
--------
Name;Age;Marks
Aditya;20;90
"""


import csv


# Create a semicolon-separated file
with open("students_semicolon.csv", "w", newline="") as file:
    writer = csv.writer(file, delimiter=";")

    writer.writerow(["Name", "Age", "Marks"])
    writer.writerow(["Aditya", 20, 90])
    writer.writerow(["Rahul", 21, 85])


print("CSV file with custom delimiter created")



# ---------------- Concept 7: CSV Data Is Read as Strings ----------------

import csv


with open("students.csv", "r", newline="") as file:
    reader = csv.reader(file)

    # Skip header
    next(reader)

    for row in reader:
        # CSV values are initially strings
        name = row[0]
        age = int(row[1])
        marks = float(row[2])

        print("Name:", name)
        print("Age:", age)
        print("Marks:", marks)



# ---------------- Concept 8: CSV Module ----------------

"""
The csv module provides classes and functions for working with CSV files.

Important csv tools:
--------------------
csv.reader()     -> Read CSV rows
csv.writer()     -> Write CSV rows
csv.DictReader() -> Read CSV rows as dictionaries
csv.DictWriter() -> Write dictionaries to CSV

The csv module is built into Python, so no external installation is required.
"""


import csv


# Read CSV data using csv.reader()
with open("students.csv", "r", newline="") as file:
    reader = csv.reader(file)

    for row in reader:
        print(row)