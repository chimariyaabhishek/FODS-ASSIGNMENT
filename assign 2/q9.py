movies = {}
for i in range(1, 4):
    print(f"\nEnter details for Movie {i}:")
    title    = input("  Title : ")
    director = input("  Director : ")
    year     = input("  Release Year : ")
    rating   = input("  Rating : ")
    movies[title] = {
        "Director"     : director,
        "Release Year" : year,
        "Rating"       : rating
    }
print("\n" + "=" * 40)
print("         MOVIE INFORMATION")
print("=" * 40)
for title, details in movies.items():
    print(f"\n  Title        : {title}")
    print(f"  Director     : {details['Director']}")
    print(f"  Release Year : {details['Release Year']}")
    print(f"  Rating       : {details['Rating']}")
    print("-" * 40)