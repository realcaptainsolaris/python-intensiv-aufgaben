"""Movie Catalog Service – Tag 2: Musterlösung.

Alle Auswertungen stehen bewusst direkt im Skript.
Funktionen und Module werden erst an Tag 3 eingeführt.
"""

movies = [
    {"title": "The Matrix", "year": 1999, "genre": "Sci-Fi", "rating": 8.7, "country": "USA"},
    {"title": "Alien", "year": 1979, "genre": "Sci-Fi", "rating": 8.5, "country": "USA"},
    {"title": "Gladiator", "year": 2000, "genre": "Action", "rating": 8.4, "country": "USA"},
    {"title": "Inception", "year": 2010, "genre": "Sci-Fi", "rating": 8.8, "country": "USA"},
    {"title": "The Dark Knight", "year": 2008, "genre": "Action", "rating": 9.0, "country": "USA"},
    {"title": "Interstellar", "year": 2014, "genre": "Sci-Fi", "rating": 8.7, "country": "USA"},
    {"title": "Parasite", "year": 2019, "genre": "Thriller", "rating": 8.5, "country": "South Korea"},
    {"title": "The Godfather", "year": 1972, "genre": "Crime", "rating": 9.2, "country": "USA"},
    {"title": "Spirited Away", "year": 2001, "genre": "Animation", "rating": 8.6, "country": "Japan"},
    {"title": "Pulp Fiction", "year": 1994, "genre": "Crime", "rating": 8.9, "country": "USA"},
]

# Aufgabe 1: Alle Filme anzeigen
print("=== Aufgabe 1: Alle Filme ===")
for movie in movies:
    print(f"{movie['title']} ({movie['year']}) - {movie['genre']} - Bewertung: {movie['rating']}")

# Aufgabe 2: Sci-Fi-Filme filtern
print("\n=== Aufgabe 2: Sci-Fi-Filme ===")
sci_fi_movies = []
for movie in movies:
    if movie["genre"] == "Sci-Fi":
        sci_fi_movies.append(movie)
for movie in sci_fi_movies:
    print(movie["title"])

# Aufgabe 3: Filme mit Bewertung >= 8.8
print("\n=== Aufgabe 3: Filme ab Bewertung 8.8 ===")
top_rated_movies = []
for movie in movies:
    if movie["rating"] >= 8.8:
        top_rated_movies.append(movie)
for movie in top_rated_movies:
    print(f"{movie['title']} - {movie['rating']}")

# Aufgabe 4: Durchschnittliche Bewertung
print("\n=== Aufgabe 4: Durchschnittliche Bewertung ===")
total_rating = 0
for movie in movies:
    total_rating += movie["rating"]
if movies:
    average_rating = total_rating / len(movies)
else:
    average_rating = 0.0
print(f"Durchschnittliche Bewertung: {average_rating:.2f}")

# Aufgabe 5: Unterschiedliche Genres
print("\n=== Aufgabe 5: Unterschiedliche Genres ===")
genres = set()
for movie in movies:
    genres.add(movie["genre"])
print(genres)

# Aufgabe 6: Filme pro Genre zählen
print("\n=== Aufgabe 6: Filme pro Genre ===")
genre_count = {}
for movie in movies:
    genre = movie["genre"]
    if genre not in genre_count:
        genre_count[genre] = 0
    genre_count[genre] += 1
for genre, count in genre_count.items():
    print(f"{genre}: {count}")

# Aufgabe 7: Filme ab dem Jahr 2010
print("\n=== Aufgabe 7: Filme ab 2010 ===")
recent_movies = []
for movie in movies:
    if movie["year"] >= 2010:
        recent_movies.append(movie)
for movie in recent_movies:
    print(f"{movie['title']} ({movie['year']})")

# Aufgabe 8: Unterschiedliche Produktionsländer
print("\n=== Aufgabe 8: Produktionsländer ===")
countries = set()
for movie in movies:
    countries.add(movie["country"])
print(f"Länder: {sorted(countries)}")
print(f"Anzahl unterschiedlicher Länder: {len(countries)}")

# Bonusaufgabe 1: Film mit der höchsten Bewertung
print("\n=== Bonus 1: Bester Film ===")
if movies:
    best_movie = movies[0]
    for movie in movies:
        if movie["rating"] > best_movie["rating"]:
            best_movie = movie
    print(f"Bester Film: {best_movie['title']} ({best_movie['rating']})")
else:
    print("Keine Filme vorhanden.")

# Bonusaufgabe 2: Filme nach Erscheinungsjahr sortieren
print("\n=== Bonus 2: Filme nach Erscheinungsjahr ===")
sorted_movies = sorted(movies, key=lambda movie: movie["year"])
for movie in sorted_movies:
    print(f"{movie['year']}: {movie['title']}")
