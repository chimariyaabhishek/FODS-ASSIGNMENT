def search_country(countries: list, country: str):
    for index in range(len(countries)):
        if countries[index].lower() == country.lower():
            return index
    return "Not Found in List"
n = int(input("How many countries do you want to enter? "))
countries = []
print("Enter the country names:")
for i in range(n):
    country = input(f"  Country {i + 1}: ")
    countries.append(country)
print("\nCountries List:", countries)
search = input("\nEnter the country to search: ")
result = search_country(countries, search)
if result == "Not Found in List":
    print(f"'{search}' was Not Found in List")
else:
    print(f"'{search}' found at index {result}")

