from movie import Series
from movie_catalog import MovieCatalog
from movie_data import movies
from movie_display import print_movies, print_movies_table


def main() -> None:
    catalog = MovieCatalog()

    # Alle Filme aus movie_data.py hinzufügen
    for movie in movies:
        catalog.add_movie(movie)

    print("=== MOVIE CATALOG SERVICE ===")

    # Aufgabe 4: Film anhand seiner ID suchen
    print("\n=== Film mit ID 3 ===")

    movie = catalog.get_movie_by_id(3)

    if movie is not None:
        print(movie)
    else:
        print("Film nicht gefunden.")

    # Test: Unbekannte ID
    print("\n=== Film mit ID 99 ===")

    movie = catalog.get_movie_by_id(99)

    if movie is not None:
        print(movie)
    else:
        print("Film nicht gefunden.")

    # Aufgabe 5: Filme nach Genre filtern
    print("\n=== Sci-Fi-Filme ===")

    sci_fi_movies = catalog.get_movies_by_genre("Sci-Fi")

    for movie in sci_fi_movies:
        print(movie)

    # Bonus: Serie erstellen und hinzufügen
    print("\n=== Bonus: Serie ===")

    series = Series(
        6,
        "Breaking Bad",
        2008,
        "Drama",
        9.5,
        5,
    )

    catalog.add_movie(series)

    found_series = catalog.get_movie_by_id(6)

    if found_series is not None:
        print(found_series)

    # Alle Filme als Tabelle ausgeben
    print_movies_table(catalog.movies)

    # Nur Sci-Fi-Filme anzeigen
    sci_fi_movies = catalog.get_movies_by_genre("Sci-Fi")

    print_movies(sci_fi_movies)


if __name__ == "__main__":
    main()
