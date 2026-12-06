"""Tag 5: SQLite-Speicherung für Movie-Objekte."""
import logging
import sqlite3

from movie import Movie

logger = logging.getLogger(__name__)


def save_movies(movies: list[Movie], db_path: str) -> None:
    """Speichert Filme; dieselbe ID wird beim erneuten Speichern aktualisiert."""
    connection = sqlite3.connect(db_path)
    try:
        cursor = connection.cursor()
        cursor.execute(
            """CREATE TABLE IF NOT EXISTS movies (
                movie_id INTEGER PRIMARY KEY,
                title TEXT NOT NULL,
                year INTEGER NOT NULL,
                genre TEXT NOT NULL,
                rating REAL NOT NULL
            )"""
        )
        for movie in movies:
            cursor.execute(
                """INSERT OR REPLACE INTO movies
                   (movie_id, title, year, genre, rating)
                   VALUES (?, ?, ?, ?, ?)""",
                (movie.movie_id, movie.title, movie.year, movie.genre, movie.rating),
            )
        connection.commit()
        logger.info("%d Filme in %s gespeichert.", len(movies), db_path)
    except sqlite3.Error:
        connection.rollback()
        logger.exception("Fehler beim Speichern der Filme.")
        raise
    finally:
        connection.close()


def load_movies(db_path: str) -> list[Movie]:
    """Lädt alle gespeicherten Filme als Movie-Objekte."""
    connection = sqlite3.connect(db_path)
    try:
        cursor = connection.cursor()
        cursor.execute("SELECT movie_id, title, year, genre, rating FROM movies ORDER BY movie_id")
        rows = cursor.fetchall()
        movies = []
        for movie_id, title, year, genre, rating in rows:
            movies.append(Movie(movie_id, title, year, genre, rating))
        logger.info("%d Filme aus %s geladen.", len(movies), db_path)
        return movies
    except sqlite3.Error:
        logger.exception("Fehler beim Laden der Filme.")
        raise
    finally:
        connection.close()


# Bonus B: Abfrage mit SQL-WHERE und Parameter

def load_movies_by_genre(db_path: str, genre: str) -> list[Movie]:
    connection = sqlite3.connect(db_path)
    try:
        cursor = connection.cursor()
        cursor.execute(
            "SELECT movie_id, title, year, genre, rating FROM movies WHERE genre = ? ORDER BY movie_id",
            (genre,),
        )
        return [Movie(*row) for row in cursor.fetchall()]
    finally:
        connection.close()
