# ---------------- Python Number Guessing Logic ----------------

"""
Definition:
-----------
Number Guessing Logic is a program where the user tries to guess a
secret number.

The program compares the user's guess with the secret number and gives
a hint:

- Too High
- Too Low
- Correct

Logic:
------
Step 1: Store a secret number.
Step 2: Take a guess from the user.
Step 3: Compare the guess with the secret number.
Step 4: If the guess is smaller, display "Too Low".
Step 5: If the guess is greater, display "Too High".
Step 6: Repeat until the correct number is guessed.

Important Points:
-----------------
1. Conditional Statements are used to compare numbers.
2. Loops are used to give multiple attempts.
3. break can stop the game after the correct guess.
4. A counter can be used to track attempts.
5. random module can generate a random secret number.

"""


# ---------------- Concept 1: Basic Number Guessing Logic ----------------

# Store the secret number
secret_number = 7

# Take a guess from the user
guess = int(input("Guess the number: "))

# Compare the guess with the secret number
if guess == secret_number:

    # Display correct message
    print("Correct Guess")

elif guess < secret_number:
    # Display low guess message
    print("Too Low")

else:
    # Display high guess message
    print("Too High")



# ---------------- Concept 2: Number Guessing Using while Loop ----------------

# Store the secret number
secret_number = 10

# Take the first guess
guess = int(input("Guess the number: "))

# Continue until the correct number is guessed
while guess != secret_number:

    # Check whether the guess is too low
    if guess < secret_number:
        print("Too Low")

    else:
        # Display high guess message
        print("Too High")

    # Take another guess
    guess = int(input("Guess again: "))

# Display success message
print("Congratulations! Correct Guess")



# ---------------- Concept 3: Count Number of Attempts ----------------

# Store the secret number
secret_number = 15

# Initialize attempt counter
attempts = 0

# Take the first guess
guess = int(input("Guess the number: "))

# Continue until the correct number is guessed
while guess != secret_number:

    # Increase attempt count
    attempts += 1

    # Give a hint to the user
    if guess < secret_number:
        print("Too Low")
    else:
        print("Too High")

    # Take another guess
    guess = int(input("Guess again: "))

# Count the correct attempt
attempts += 1

# Display success message
print("Correct Guess")

# Display total attempts
print("Total Attempts:", attempts)



# ---------------- Concept 4: Limited Number of Attempts ----------------

# Store the secret number
secret_number = 8

# Set maximum attempts
maximum_attempts = 3

# Initialize attempt counter
attempts = 0

# Run the game for limited attempts
while attempts < maximum_attempts:

    # Take a guess from the user
    guess = int(input("Guess the number: "))

    # Increase attempt count
    attempts += 1

    # Check the guess
    if guess == secret_number:

        # Display success message
        print("Correct Guess")

        # Stop the game
        break

    elif guess < secret_number:
        # Give a low hint
        print("Too Low")

    else:
        # Give a high hint
        print("Too High")

# Check whether all attempts are used
else:
    # Display game over message
    print("Game Over! The Number Was:", secret_number)



# ---------------- Concept 5: Random Number Guessing Game ----------------

# Import the random module
import random

# Generate a random number from 1 to 100
secret_number = random.randint(1, 100)

# Initialize attempt counter
attempts = 0

# Continue until the correct number is guessed
while True:

    # Take a guess from the user
    guess = int(input("Guess a number between 1 and 100: "))

    # Increase attempt count
    attempts += 1

    # Check the guess
    if guess == secret_number:

        # Display success message
        print("Congratulations! You guessed the correct number")

        # Display attempts
        print("Total Attempts:", attempts)

        # Stop the loop
        break

    elif guess < secret_number:
        # Give a low hint
        print("Too Low")

    else:
        # Give a high hint
        print("Too High")



# ---------------- Concept 6: Number Guessing Within a Range ----------------

# Store the minimum number
minimum = 1

# Store the maximum number
maximum = 50

# Generate a random secret number
secret_number = random.randint(minimum, maximum)

# Display the range
print("Guess a number between", minimum, "and", maximum)

# Start the game
while True:
    # Take a guess from the user
    guess = int(input("Enter your guess: "))

    # Check whether guess is within range
    if guess < minimum or guess > maximum:

        # Display invalid range message
        print("Please enter a number within the range")

    elif guess == secret_number:
        # Display success message
        print("Correct Guess")

        # Stop the game
        break

    elif guess < secret_number:
        # Give a low hint
        print("Too Low")

    else:
        # Give a high hint
        print("Too High")



# ---------------- Concept 7: Number Guessing Using Function ----------------

# Import the random module
import random

# Define the number guessing function
def number_guessing_game():
    # Generate a random number
    secret_number = random.randint(1, 20)

    # Initialize attempts
    attempts = 0

    # Start the game loop
    while True:

        # Take a guess from the user
        guess = int(input("Guess a number between 1 and 20: "))

        # Increase attempt count
        attempts += 1

        # Check the guess
        if guess == secret_number:

            # Display success message
            print("Correct Guess in", attempts, "attempts")

            # Stop the game
            break

        elif guess < secret_number:
            # Give a low hint
            print("Too Low")

        else:
            # Give a high hint
            print("Too High")

# Call the game function
number_guessing_game()



# ---------------- Concept 8: Hint Using Difference ----------------

# Store the secret number
secret_number = 50

# Take a guess from the user
guess = int(input("Guess the number: "))

# Calculate the difference
difference = abs(secret_number - guess)

# Check the guess
if guess == secret_number:
    # Display success message
    print("Correct Guess")

elif difference <= 5:
    # Display close hint
    print("Very Close")

elif guess < secret_number:
    # Display low hint
    print("Too Low")

else:
    # Display high hint
    print("Too High")



# ---------------- Concept 9: Real Game with Play Again Option ----------------

# Import the random module
import random

# Control whether the game continues
play_again = "yes"

# Continue while the user wants to play
while play_again == "yes":

    # Generate a random secret number
    secret_number = random.randint(1, 10)

    # Initialize attempts
    attempts = 0

    # Start the guessing loop
    while True:

        # Take a guess from the user
        guess = int(input("Guess a number between 1 and 10: "))

        # Increase attempt count
        attempts += 1

        # Check the guess
        if guess == secret_number:
            
            # Display success message
            print("Correct Guess")

            # Display attempts
            print("Attempts:", attempts)

            # Stop the current game
            break

        elif guess < secret_number:
            # Give a low hint
            print("Too Low")

        else:
            # Give a high hint
            print("Too High")

    # Ask whether the user wants to play again
    play_again = input("Do you want to play again? (yes/no): ").lower()

# Display closing message
print("Thanks for Playing!")