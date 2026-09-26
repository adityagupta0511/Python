# ---------------- DictReader ----------------

"""
Definition:
-----------
DictReader is a class from Python's built-in csv module used to read CSV files
as dictionaries.
Each row is returned as a dictionary where the column names become dictionary
keys and the row values become dictionary values.

Syntax:
-------
import csv

with open("file.csv", "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        print(row)

Examples:
---------
CSV File:
---------
Name,Age,Marks
Aditya,20,90
Rahul,21,85
Aman,19,88

Reading:
--------
with open("students.csv", "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        print(row["Name"])
        print(row["Age"])
        print(row["Marks"])

Logic:
------
Step 1: Import the csv module.
Step 2: Open the CSV file in read mode.
Step 3: Create a DictReader object.
Step 4: DictReader uses the first row as dictionary keys by default.
Step 5: Each remaining row becomes a dictionary.
Step 6: Access values using column names as dictionary keys.

Important Points:
-----------------
1. DictReader is used to read CSV data as dictionaries.
2. It is available in Python's built-in csv module.
3. By default, the first CSV row is used as dictionary keys.
4. Each row is returned as an OrderedDict-like dictionary row object.
5. Values can be accessed using column names.
6. CSV values are read as strings by default.
7. DictReader is easier to understand than csv.reader() when CSV files have headers.
8. The fieldnames parameter can be used when the CSV file does not contain headers.
"""


# ---------------- Concept 1: Basic DictReader ----------------

import csv


# Open the CSV file for reading
with open("students.csv", "r", newline="") as file:
    reader = csv.DictReader(file)

    # Read each row as a dictionary
    for row in reader:
        print(row)



# ---------------- Concept 2: Accessing Values Using Column Names ----------------

import csv


with open("students.csv", "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        # Access values using column names
        print("Name:", row["Name"])
        print("Age:", row["Age"])
        print("Marks:", row["Marks"])
        print()



# ---------------- Concept 3: DictReader Automatically Uses Header ----------------

import csv


"""
CSV File:
---------
Name,Age,Marks
Aditya,20,90
Rahul,21,85

DictReader converts rows approximately into:
---------------------------------------------
{"Name": "Aditya", "Age": "20", "Marks": "90"}
{"Name": "Rahul", "Age": "21", "Marks": "85"}
"""


with open("students.csv", "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        print(row["Name"], row["Age"], row["Marks"])



# ---------------- Concept 4: Converting CSV Values to Correct Data Types ----------------

import csv


with open("students.csv", "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        # Convert string values to numbers
        name = row["Name"]
        age = int(row["Age"])
        marks = float(row["Marks"])

        print("Name:", name)
        print("Age:", age)
        print("Marks:", marks)
        print()



# ---------------- Concept 5: Looping Through Dictionary Keys and Values ----------------

import csv


with open("students.csv", "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        # Display all column names and values
        for key, value in row.items():
            print(key, ":", value)

        print()



# ---------------- Concept 6: Using DictReader with Conditions ----------------

import csv


with open("students.csv", "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        # Convert marks before comparison
        marks = int(row["Marks"])

        # Display students who scored 80 or more
        if marks >= 80:
            print(row["Name"], "-", marks)



# ---------------- Concept 7: DictReader Without a Header ----------------

import csv


"""
CSV File Without Header:
------------------------
Aditya,20,90
Rahul,21,85
Aman,19,88
"""


# Provide column names manually
fieldnames = ["Name", "Age", "Marks"]


with open("students_no_header.csv", "r", newline="") as file:
    reader = csv.DictReader(file, fieldnames=fieldnames)

    for row in reader:
        print(row)



# ---------------- Concept 8: DictReader vs csv.reader ----------------

"""
csv.reader:
-----------
Each row is returned as a list.

Example:
---------
["Aditya", "20", "90"]

Access:
-------
row[0]
row[1]
row[2]

DictReader:
-----------
Each row is returned using column names.

Example:
---------
{"Name": "Aditya", "Age": "20", "Marks": "90"}

Access:
-------
row["Name"]
row["Age"]
row["Marks"]

Main Difference:
----------------
csv.reader()  -> Works with indexes
DictReader    -> Works with column names

DictReader is generally more convenient when the CSV file has meaningful
column headers.
"""