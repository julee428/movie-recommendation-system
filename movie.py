movies = {
    "Action": ["Avengers", "Batman", "John Wick"],
    "Romance": ["Titanic", "The Notebook", "La La Land"],
    "Comedy": ["The Hangover", "Mr. Bean", "Mask"],
    "Horror": ["The Conjuring", "Annabelle", "The Nun"]
}

while True:
    print("\n🎬 Movie Recommendation System")
    print("1. Show Genres")
    print("2. Get Recommendation")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("\nAvailable Genres:")
        for genre in movies:
            print("-", genre)

    elif choice == "2":
        genre = input("Enter genre: ")

        if genre in movies:
            print("\nRecommended Movies:")
            for movie in movies[genre]:
                print("👉", movie)
        else:
            print("❌ Genre not found")

    elif choice == "3":
        print("Exiting...")
        break

    else:
        print("Invalid choice")