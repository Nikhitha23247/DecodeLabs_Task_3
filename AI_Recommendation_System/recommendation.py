items = {
    "technology": ["AI Course", "Python Course", "Machine Learning"],
    "movies": ["Interstellar", "Avengers", "Batman"],
    "music": ["Pop", "Rock", "Classical"]
}

choice = input("Enter your interest: ").lower()

if choice in items:
    print("Recommended items:")
    for item in items[choice]:
        print("-", item)
else:
    print("No recommendations found")
