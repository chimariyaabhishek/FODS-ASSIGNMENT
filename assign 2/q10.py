import random
print("=" * 40)
print("       🎲 DICE GUESSING GAME 🎲")
print("=" * 40)
while True:
    dice = random.randint(1, 6)
    try:
        guess = int(input("\nGuess the dice value (1-6): "))
        if guess < 1 or guess > 6:
            print("  Please enter a number between 1 and 6!")
            continue
    except ValueError:
        print("  Invalid input! Please enter a number.")
        continue
    print(f"\n  Your Guess : {guess}")
    print(f"  Dice Roll  : {dice}")
    print("-" * 40)
    difference = abs(dice - guess)
    if difference == 0:
        print("  😊 Correct! Well done!")
    elif difference == 1:
        print("  😐 So close! You were off by 1.")
    else:
        print(f"  😞 Wrong! You were off by {difference}.")
    print("-" * 40)
    play_again = input("\nPlay again? (yes/no): ").strip().lower()
    if play_again != "yes":
        print("\nThanks for playing! Goodbye 👋")
        break