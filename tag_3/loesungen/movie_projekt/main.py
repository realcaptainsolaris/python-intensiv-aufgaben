from movie_data import movies
from movie_display import print_movies, print_movies_table
from movie_queries import (
    count_movies_by_genre,
    get_average_rating,
    get_best_movie,
    get_countries,
    get_genres,
    get_movies_by_genre,
    get_movies_by_min_rating,
    get_movies_since_year,
    sort_movies,
)


def main() -> None:
    """Startet den Movie Catalog Service."""

    print("=== MOVIE CATALOG SERVICE ===")

    # Aufgabe 1: Alle Filme anzeigen
    print("\n=== 1. Alle Filme ===")
    print_movies(movies)

    # Aufgabe 2: Filme nach Genre filtern
    print("\n=== 2. Sci-Fi-Filme ===")
    sci_fi_movies = get_movies_by_genre(movies, "Sci-Fi")
    print_movies(sci_fi_movies)

    # Aufgabe 3: Filme nach Mindestbewertung filtern
    print("\n=== 3. Filme mit Bewertung ab 8.8 ===")
    top_movies = get_movies_by_min_rating(movies, 8.8)
    print_movies(top_movies)

    # Aufgabe 4: Durchschnittliche Bewertung
    print("\n=== 4. Durchschnittliche Bewertung ===")
    average = get_average_rating(movies)
    print(f"Durchschnittliche Bewertung: {average:.2f}")

    # Aufgabe 5: Unterschiedliche Genres
    print("\n=== 5. Unterschiedliche Genres ===")
    genres = get_genres(movies)
    print(sorted(genres))

    # Aufgabe 6: Filme pro Genre zählen
    print("\n=== 6. Filme pro Genre ===")
    genre_count = count_movies_by_genre(movies)

    for genre, count in genre_count.items():
        print(f"{genre}: {count}")

    # Aufgabe 7: Filme ab dem Jahr 2010
    print("\n=== 7. Filme ab 2010 ===")
    recent_movies = get_movies_since_year(movies, 2010)
    print_movies(recent_movies)

    # Aufgabe 8: Unterschiedliche Produktionsländer
    print("\n=== 8. Produktionsländer ===")
    countries = get_countries(movies)

    print(sorted(countries))
    print(f"Anzahl unterschiedlicher Länder: {len(countries)}")

    # Bonusaufgabe 1: Film mit der höchsten Bewertung
    print("\n=== Bonus 1: Bester Film ===")
    best_movie = get_best_movie(movies)

    if best_movie is not None:
        print(f"Bester Film: {best_movie['title']} ({best_movie['rating']})")

    # Neue Funktion: Tabellarische Ausgabe
    print("\n=== Filmtabelle ===")
    print_movies_table(movies)

    # Bonusaufgabe 2: Allgemeine Sortierfunktion
    print("\n=== Bonus 2: Filme nach Bewertung sortieren ===")

    sorted_by_rating = sort_movies(
        movies,
        lambda movie: movie["rating"],
        reverse=True,
    )

    print_movies_table(sorted_by_rating)

    print("\n=== Filme nach Erscheinungsjahr sortieren ===")

    sorted_by_year = sort_movies(
        movies,
        lambda movie: movie["year"],
    )

    print_movies_table(sorted_by_year)


if __name__ == "__main__":
    main()
