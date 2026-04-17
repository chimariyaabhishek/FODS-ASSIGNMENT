import random

def play_game():
    secret_number = random.randint(1, 50)
    max_attempts = 7

    print("\n" + "=" * 40)
    print("   Welcome to the Number Guessing Game!")
    print("=" * 40)
    print(f"Guess a number between 1 and 50.")
    print(f"You have {max_attempts} attempts.\n")

    for attempt in range(1, max_attempts + 1):
        # Input validation
        while True:
            try:
                guess = int(input(f"Attempt {attempt}/{max_attempts} - Your guess: "))
                if 1 <= guess <= 50:
                    break
                print("Please enter a number between 1 and 50.")
            except ValueError:
                print("Invalid input. Enter a whole number.")

        # Check guess
        if guess == secret_number:
            print(f"\nCorrect! You guessed it in {attempt} attempt(s). Well done!")
            return True
        elif guess < secret_number:
            print(f"Too low!  Attempts left: {max_attempts - attempt}")
        else:
            print(f"Too high! Attempts left: {max_attempts - attempt}")

    print(f"\nGame Over! The secret number was {secret_number}.")
    return False

# Main loop
while True:
    play_game()
    again = input("\nPlay again? (yes/no): ").strip().lower()
    if again not in ("yes", "y"):
        print("Thanks for playing. Goodbye!")
        break