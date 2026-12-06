from movie import Movie
from tabulate import tabulate


def print_movies(movies: list[Movie]) -> None:
    """Gibt eine Filmliste auf der Konsole aus."""
    if not movies:
        print("Keine Filme gefunden.")
        return

    for movie in movies:
        print(movie)  # Verwendet die __str__()-Methode


def print_movies_table(movies: list[Movie]) -> None:
    """Gibt eine Filmliste als Tabelle aus."""
    if not movies:
        print("Keine Filme gefunden.")
        return

    rows = []

    for movie in movies:
        rows.append(
            [
                movie.movie_id,
                movie.title,
                movie.year,
                movie.genre,
                movie.rating,
            ]
        )

    print(
        tabulate(
            rows,
            headers=["ID", "Titel", "Jahr", "Genre", "Bewertung"],
            tablefmt="grid",
        )
    )
