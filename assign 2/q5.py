def reverse_sort_names(names):
    return sorted(names, reverse=True)
def display_result(original, sorted_names):
    print("-" * 40)
    print(f"  Total Students : {len(original)}")
    print()
    print(f"  {'Original Order':<20} {'Sorted (Z → A)'}")
    print(f"  {'──────────────':<20} {'──────────────'}")
    for i in range(len(original)):
        print(f"  {original[i]:<20} {sorted_names[i]}")
    print("-" * 40)
if __name__ == "__main__":

    print("=" * 40)
    print("   STUDENT NAMES - REVERSE SORT")
    print("=" * 40)
    try:
        count = int(input("\nHow many students? : "))
        if count <= 0:
            print("Please enter a number greater than 0.")
        else:
            names = []
            print()
            for i in range(1, count + 1):
                name = input(f"  Enter student {i} name : ").strip()
                names.append(name)
            result = reverse_sort_names(names)
            print()
            display_result(names, result)
            print("\n✅ Sorting completed successfully!")
            print("=" * 40)
    except ValueError:
        print("Invalid input! Please enter a valid number.")