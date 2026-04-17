def count_frequency(numbers):
    frequency = {}                        
    for num in numbers:                   
        if num in frequency:             
            frequency[num] += 1          
        else:                             
            frequency[num] = 1          
    return frequency                      
def display_result(numbers, frequency):
    print("-" * 40)
    print(f"  Input List   : {numbers}")
    print(f"  Total Items  : {len(numbers)}")
    print(f"  Unique Items : {len(frequency)}")
    print()
    print(f"  {'Number':<12} {'Count'}")
    print(f"  {'------':<12} {'-----'}")
    for num, count in sorted(frequency.items()):
        print(f"  {num:<12} {count}")
    print("-" * 40)
if __name__ == "__main__":
    print("=" * 40)
    print("      NUMBER FREQUENCY COUNTER")
    print("=" * 40)
    print("\n📋 Test List 1: Simple Repeated Numbers")
    list1 = [1, 2, 3, 2, 1, 3, 3, 4, 5, 4]
    result1 = count_frequency(list1)
    display_result(list1, result1)
    print("\n📋 Test List 2: All Same Numbers")
    list2 = [7, 7, 7, 7, 7]
    result2 = count_frequency(list2)
    display_result(list2, result2)
    print("\n📋 Test List 3: No Repetitions")
    list3 = [10, 20, 30, 40, 50]
    result3 = count_frequency(list3)
    display_result(list3, result3)
    print("\n✅ All tests completed successfully!")
    print("=" * 40)