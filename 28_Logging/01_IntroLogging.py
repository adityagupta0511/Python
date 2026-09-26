# ---------------- Introduction of Logging ----------------

"""
Definition:
-----------
Logging is the process of recording important information about
a program while it is running.

Logging helps developers monitor program execution, understand
errors, debug problems, and keep track of important events.

Python provides the built-in `logging` module for creating logs.

Syntax:
-------
import logging

logging.basicConfig(level=logging.INFO)

logging.info("Message")
logging.warning("Message")
logging.error("Message")

Examples:
---------
import logging

logging.basicConfig(level=logging.INFO)

logging.info("Program started")
logging.warning("Low memory")
logging.error("Something went wrong")

Logic:
------
Step 1: Import the built-in logging module.
Step 2: Configure the logging system.
Step 3: Select the minimum logging level to display.
Step 4: Add log messages at important points in the program.
Step 5: Run the program and observe the generated log messages.

Important Points:
-----------------
1. Logging records events that happen during program execution.
2. Python provides logging through the built-in `logging` module.
3. Logging is useful for debugging and monitoring applications.
4. Logging is generally better than using print() for application monitoring.
5. Log messages can contain useful information about program execution.
6. Logging levels indicate the importance or severity of a message.
7. `basicConfig()` is commonly used for basic logging configuration.
"""


# ---------------- Concept 1: Import logging Module ----------------

import logging

# Display an informational message
logging.warning("This is a warning message")



# ---------------- Concept 2: Basic Logging Configuration ----------------

import logging

# Configure logging to display INFO level and above
logging.basicConfig(level=logging.INFO)

# Display an informational message
logging.info("Program started")

# Display a warning message
logging.warning("This is a warning")

# Display an error message
logging.error("An error occurred")



# ---------------- Concept 3: Logging Levels ----------------

"""
Python provides the following standard logging levels:

DEBUG
-----
Detailed information used mainly for debugging.

INFO
----
Confirmation that the program is working as expected.

WARNING
-------
Something unexpected happened, but the program can continue.

ERROR
-----
A serious problem occurred and some operation failed.

CRITICAL
--------
A very serious error occurred that may prevent the program
from continuing.

Level order:

DEBUG < INFO < WARNING < ERROR < CRITICAL

By default, WARNING and higher-level messages are displayed.
"""


# ---------------- Concept 4: DEBUG Level ----------------

import logging

# Configure logging to show DEBUG and higher messages
logging.basicConfig(level=logging.DEBUG)

# Display detailed debugging information
logging.debug("Variable calculation started")



# ---------------- Concept 5: INFO Level ----------------

import logging

logging.basicConfig(level=logging.INFO)

# Record normal program execution
logging.info("User logged in successfully")



# ---------------- Concept 6: WARNING Level ----------------

import logging

logging.basicConfig(level=logging.WARNING)

# Record an unexpected but non-critical situation
logging.warning("Disk space is getting low")



# ---------------- Concept 7: ERROR Level ----------------

import logging

logging.basicConfig(level=logging.ERROR)

# Record an operation failure
logging.error("Unable to open the file")



# ---------------- Concept 8: CRITICAL Level ----------------

import logging

logging.basicConfig(level=logging.CRITICAL)

# Record a very serious problem
logging.critical("System failure detected")



# ---------------- Concept 9: Using Different Logging Levels ----------------

import logging

# Configure the minimum level to INFO
logging.basicConfig(level=logging.INFO)

# Debug message is hidden because the level is INFO
logging.debug("Debug information")

# INFO and higher-level messages are displayed
logging.info("Application started")
logging.warning("Configuration is missing")
logging.error("Database connection failed")
logging.critical("Application cannot continue")



# ---------------- Concept 10: Logging Levels with a Program ----------------

import logging

logging.basicConfig(level=logging.INFO)


def divide(a, b):

    # Record the values before performing the operation
    logging.info(f"Dividing {a} by {b}")

    try:
        result = a / b

        # Record successful execution
        logging.info("Division completed successfully")

        return result

    except ZeroDivisionError:

        # Record the error
        logging.error("Cannot divide by zero")

        return None


print(divide(10, 2))
print(divide(10, 0))