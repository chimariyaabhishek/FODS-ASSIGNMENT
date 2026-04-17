positive_sum = 0
negative_sum = 0
print("=" * 35)
print("  Positive & Negative Number Tracker")
print("=" * 35)
while True:
    print("\nMENU")
    print("1. Enter a number")
    print("2. Show sums")
    print("3. Exit")
    choice = input("\nChoose an option (1-3): ").strip()
    if choice == '1':
        try:
            number = float(input("Enter a number: "))
            if number > 0:
                positive_sum += number
                print(f"  ✔ {number} added to positive sum.")
            elif number < 0:
                negative_sum += number
                print(f"  ✔ {number} added to negative sum.")
            else:
                print("  ℹ Zero entered — not added to either sum.")
        except ValueError:
            print("  ✘ Invalid input. Please enter a valid number.")
    elif choice == '2':
        print("\n--- Current Sums ---")
        print(f"  Positive Sum : +{positive_sum}")
        print(f"  Negative Sum : {negative_sum if negative_sum != 0 else 0}")
        print(f"  Overall Total: {positive_sum + negative_sum}")
    elif choice == '3':
        print("\n--- Final Results ---")
        print(f"  Positive Sum : +{positive_sum}")
        print(f"  Negative Sum : {negative_sum if negative_sum != 0 else 0}")
        print(f"  Overall Total: {positive_sum + negative_sum}")
        print("\nGoodbye!")
        break
    else:
        print("  ✘ Invalid choice. Try again.")
         