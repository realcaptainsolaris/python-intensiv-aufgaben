from tabulate import tabulate


def print_movies(movies: list[dict]) -> None:
    """Gibt eine Filmliste auf der Konsole aus."""
    if not movies:
        print("Keine Filme gefunden.")
        return

    for movie in movies:
        print(
            f"{movie['title']} ({movie['year']}) - "
            f"{movie['genre']} - "
            f"Bewertung: {movie['rating']}"
        )


def print_movies_table(movies: list[dict]) -> None:
    """Gibt eine Filmliste als Tabelle aus."""
    if not movies:
        print("Keine Filme gefunden.")
        return

    rows = []

    for movie in movies:
        rows.append(
            [
                movie["title"],
                movie["year"],
                movie["genre"],
                movie["rating"],
                movie["country"],
            ]
        )

    print(
        tabulate(
            rows,
            headers=["Titel", "Jahr", "Genre", "Bewertung", "Land"],
            tablefmt="grid",
        )
    )
