# ---------------- Logging to Files ----------------

"""
Definition:
-----------
Logging to files means storing log messages in a file instead of
displaying them only on the console.

Python's `logging` module can write log messages to a file using
the `filename` parameter of `logging.basicConfig()`.

This is useful for keeping a permanent record of program events,
warnings, errors, and debugging information.

Syntax:
-------
import logging

logging.basicConfig(
    filename="app.log",
    level=logging.INFO
)

logging.info("Message")
logging.error("Error message")

Examples:
---------
import logging

logging.basicConfig(
    filename="app.log",
    level=logging.INFO
)

logging.info("Application started")
logging.warning("Low memory")
logging.error("File not found")

Logic:
------
Step 1: Import the logging module.
Step 2: Configure logging with a file name.
Step 3: Set the minimum logging level.
Step 4: Write log messages using logging methods.
Step 5: Python stores the messages in the specified log file.

Important Points:
-----------------
1. `filename` specifies the file where logs are stored.
2. `level` specifies the minimum logging level.
3. `INFO` stores INFO, WARNING, ERROR, and CRITICAL messages.
4. DEBUG messages require `level=logging.DEBUG`.
5. Logs are useful for debugging and monitoring applications.
6. The log file can preserve information after the program finishes.
7. `filemode="a"` appends new logs to the existing file by default.
8. `filemode="w"` overwrites the log file each time the program starts.
"""


# ---------------- Concept 1: Basic Logging to a File ----------------

import logging

# Configure logging to write messages to a file
logging.basicConfig(
    filename="app.log",
    level=logging.INFO
)

# Store an informational message in the log file
logging.info("Application started")

# Store a warning message in the log file
logging.warning("This is a warning")

# Store an error message in the log file
logging.error("An error occurred")



# ---------------- Concept 2: Logging Different Levels to a File ----------------

import logging

# Enable all standard logging levels
logging.basicConfig(
    filename="application.log",
    level=logging.DEBUG
)

# Store detailed debugging information
logging.debug("Checking application variables")

# Store normal program information
logging.info("User logged in")

# Store a potential problem
logging.warning("Storage space is low")

# Store an operation failure
logging.error("Unable to connect to the database")



# ---------------- Concept 3: Log File Mode ----------------

import logging

# Append new logs to the existing file
logging.basicConfig(
    filename="app.log",
    filemode="a",
    level=logging.INFO
)

# Add a new message without deleting previous logs
logging.info("New application session started")


"""
Common file modes:

"a"
---
Adds new log messages to the existing file.
This is the default mode.

"w"
---
Clears the existing file and writes new logs.
"""


# ---------------- Concept 4: Logging with Date and Time ----------------

import logging

# Include date and time in every log message
logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Store a timestamped message
logging.info("Application started")

# Store a timestamped warning
logging.warning("Configuration file is missing")

# Store a timestamped error
logging.error("Unable to load configuration")



# ---------------- Concept 5: Logging a Program's Execution ----------------

import logging

logging.basicConfig(
    filename="calculator.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def divide(a, b):

    # Record the operation being performed
    logging.info(f"Dividing {a} by {b}")

    try:
        result = a / b

        # Record successful execution
        logging.info("Division completed successfully")

        return result

    except ZeroDivisionError:

        # Record the error in the log file
        logging.error("Cannot divide by zero")

        return None


print(divide(10, 2))
print(divide(10, 0))



# ---------------- Concept 6: Logging to a Specific File ----------------

import logging

# Store logs in the specified file
logging.basicConfig(
    filename="logs/application.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Store an application event
logging.info("Application is running")