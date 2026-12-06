"""Ausgabe von Movie-Objekten (angepasst aus Tag 3)."""
from movie import Movie


def print_movies(movies: list[Movie]) -> None:
    if not movies:
        print("Keine Filme gefunden.")
        return
    for movie in movies:
        print(movie)


def print_movies_table(movies: list[Movie]) -> None:
    if not movies:
        print("Keine Filme gefunden.")
        return

    from tabulate import tabulate

    rows = []
    for movie in movies:
        rows.append([movie.movie_id, movie.title, movie.year, movie.genre, movie.rating])
    print(tabulate(rows, headers=["ID", "Titel", "Jahr", "Genre", "Bewertung"], tablefmt="grid"))
