from collections.abc import Callable


def get_movies_by_genre(movies: list[dict], genre: str) -> list[dict]:
    """Gibt alle Filme eines bestimmten Genres zurück."""
    result = []

    for movie in movies:
        if movie["genre"] == genre:
            result.append(movie)

    return result


def get_movies_by_min_rating(movies: list[dict], min_rating: float) -> list[dict]:
    """Gibt alle Filme mit mindestens der angegebenen Bewertung zurück."""
    result = []

    for movie in movies:
        if movie["rating"] >= min_rating:
            result.append(movie)

    return result


def get_average_rating(movies: list[dict]) -> float:
    """Berechnet die durchschnittliche Bewertung aller Filme."""
    if not movies:
        return 0.0

    total_rating = 0

    for movie in movies:
        total_rating += movie["rating"]

    return total_rating / len(movies)


def get_genres(movies: list[dict]) -> set[str]:
    """Ermittelt alle unterschiedlichen Filmgenres."""
    genres = set()

    for movie in movies:
        genres.add(movie["genre"])

    return genres


def count_movies_by_genre(movies: list[dict]) -> dict[str, int]:
    """Zählt die Filme pro Genre."""
    genre_count = {}

    for movie in movies:
        genre = movie["genre"]

        if genre not in genre_count:
            genre_count[genre] = 0

        genre_count[genre] += 1

    return genre_count


def get_movies_since_year(movies: list[dict], year: int) -> list[dict]:
    """Gibt alle Filme ab dem angegebenen Erscheinungsjahr zurück."""
    result = []

    for movie in movies:
        if movie["year"] >= year:
            result.append(movie)

    return result


def get_countries(movies: list[dict]) -> set[str]:
    """Ermittelt alle unterschiedlichen Produktionsländer."""
    countries = set()

    for movie in movies:
        countries.add(movie["country"])

    return countries


def get_best_movie(movies: list[dict]) -> dict | None:
    """Gibt den Film mit der höchsten Bewertung zurück."""
    if not movies:
        return None

    best_movie = movies[0]

    for movie in movies:
        if movie["rating"] > best_movie["rating"]:
            best_movie = movie

    return best_movie


# Bonusaufgabe: Allgemeine Sortierfunktion


def sort_movies(
    movies: list[dict],
    key_function: Callable[[dict], object],
    reverse: bool = False,
) -> list[dict]:
    """Sortiert Filme anhand einer übergebenen Funktion."""
    return sorted(
        movies,
        key=key_function,
        reverse=reverse,
    )
