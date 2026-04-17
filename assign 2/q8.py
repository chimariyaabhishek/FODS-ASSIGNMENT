def remove_duplicates_and_sort(numbers):
    return sorted(set(numbers))
user_input = input("Enter numbers separated by spaces: ")
numbers = [int(x) for x in user_input.split()]
result = remove_duplicates_and_sort(numbers)
print("Result:", result)