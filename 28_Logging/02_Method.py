# ---------------- DEBUG, INFO, WARNING, ERROR ----------------

"""
Definition:
-----------
Logging levels indicate the importance and severity of log messages.

The four commonly used logging levels are:
DEBUG, INFO, WARNING, and ERROR.

Syntax:
-------
logging.debug("Debug message")
logging.info("Info message")
logging.warning("Warning message")
logging.error("Error message")

Examples:
---------
logging.debug("Checking variable values")
logging.info("User logged in")
logging.warning("Storage space is low")
logging.error("Unable to open file")

Logic:
------
DEBUG
-----
Used for detailed information that helps developers debug a program.

INFO
----
Used to record normal events and confirm that the program is working
as expected.

WARNING
-------
Used when something unexpected happens, but the program can still
continue running.

ERROR
-----
Used when a serious problem occurs and an operation cannot be completed.

Level order:
------------
DEBUG < INFO < WARNING < ERROR

Important Points:
-----------------
1. DEBUG is mainly used during development and troubleshooting.
2. INFO records normal application events.
3. WARNING indicates a potential problem.
4. ERROR indicates that an operation has failed.
5. A logging level also acts as a minimum level for displayed logs.
6. If the level is INFO, DEBUG messages are normally ignored.
7. If the level is WARNING, DEBUG and INFO messages are ignored.
"""


# ---------------- Concept 1: DEBUG ----------------

import logging

# Configure logging to show DEBUG and higher levels
logging.basicConfig(level=logging.DEBUG)

# Show detailed debugging information
logging.debug("Checking the value of the variable")



# ---------------- Concept 2: INFO ----------------

import logging

# Configure logging to show INFO and higher levels
logging.basicConfig(level=logging.INFO)

# Record a normal program event
logging.info("Program started successfully")



# ---------------- Concept 3: WARNING ----------------

import logging

# Configure logging to show WARNING and higher levels
logging.basicConfig(level=logging.WARNING)

# Record a potential problem
logging.warning("Disk space is getting low")



# ---------------- Concept 4: ERROR ----------------

import logging

# Configure logging to show ERROR and higher levels
logging.basicConfig(level=logging.ERROR)

# Record a failed operation
logging.error("Unable to open the file")



# ---------------- Concept 5: Comparing Logging Levels ----------------

import logging

# Configure the minimum logging level
logging.basicConfig(level=logging.DEBUG)

# Detailed debugging message
logging.debug("Debugging the calculation")

# Normal program information
logging.info("Calculation started")

# Potential problem
logging.warning("Input value is very large")

# Operation failure
logging.error("Calculation failed")



# ---------------- Concept 6: Logging Level Filtering ----------------

import logging

# Only WARNING and ERROR messages will be displayed
logging.basicConfig(level=logging.WARNING)

# This message is hidden
logging.debug("Debug message")

# This message is hidden
logging.info("Information message")

# This message is displayed
logging.warning("Warning message")

# This message is displayed
logging.error("Error message")