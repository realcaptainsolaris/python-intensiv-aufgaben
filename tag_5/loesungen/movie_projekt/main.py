"""Tag 5 – Musterlösung Nachmittagsprojekt Movie Catalog Service.

Start: python main.py
Voraussetzung für die Tabellenansicht: pip install tabulate
Erzeugt movies.db, movie_catalog.log und movie_report.txt im Projektordner.
"""
import logging
import os
import sqlite3
import sys
import time
from pathlib import Path

from movie_catalog import MovieCatalog, MovieNotFoundError, require_movie_by_id
from movie_data import movies
from movie_display import print_movies_table
from movie_export import export_movies
from movie_storage import load_movies, load_movies_by_genre, save_movies

# Logger wie in der Tag-5-Praxis: erst konfigurieren, dann benannten Logger holen.
BASE_DIR = Path(__file__).resolve().parent
DB_PATH = str(BASE_DIR / "movies.db")
REPORT_PATH = str(BASE_DIR / "movie_report.txt")
LOG_PATH = BASE_DIR / "movie_catalog.log"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler(LOG_PATH, encoding="utf-8"),
    ],
)
logger = logging.getLogger(__name__)


def main() -> None:
    logger.info("Movie Catalog Service gestartet.")

    catalog = MovieCatalog()
    for movie in movies:
        catalog.add_movie(movie)

    # Aufgaben 2–4: SQLite und try/except/else/finally
    loaded_movies = []
    try:
        save_movies(catalog.movies, DB_PATH)
        # Zweiter Aufruf zum Test: Die PRIMARY KEY verhindert doppelte IDs.
        save_movies(catalog.movies, DB_PATH)
        loaded_movies = load_movies(DB_PATH)
    except sqlite3.Error as error:
        print(f"Datenbankfehler: {error}")
        logger.exception("Datenbankoperation fehlgeschlagen.")
    else:
        print("Filme erfolgreich gespeichert und geladen.")
        logger.info("Speichern und Laden erfolgreich abgeschlossen.")
        print_movies_table(loaded_movies)
    finally:
        logger.info("Datenbankverarbeitung abgeschlossen.")

    # Aufgabe 5: Textbericht schreiben, Fehler behandeln
    if loaded_movies:
        try:
            export_movies(loaded_movies, REPORT_PATH)
        except OSError as error:
            print(f"Dateifehler: {error}")
            logger.exception("Filmbericht konnte nicht geschrieben werden.")
        else:
            print("Filmbericht erfolgreich erstellt.")

    # Bonus A: eigene Exception
    try:
        require_movie_by_id(catalog, 99)
    except MovieNotFoundError as error:
        logger.warning("Filmsuche: %s", error)

    # Bonus B: WHERE-Abfrage
    try:
        sci_fi = load_movies_by_genre(DB_PATH, "Sci-Fi")
        print(f"Sci-Fi-Filme in der Datenbank: {len(sci_fi)}")
    except sqlite3.Error:
        logger.exception("Genre-Abfrage fehlgeschlagen.")

    # Bonus C: Systeminformationen und Laufzeit
    print(f"Betriebssystem (os.name): {os.name}")
    print(f"Python-Version: {sys.version_info.major}.{sys.version_info.minor}")
    try:
        start = time.perf_counter()
        load_movies(DB_PATH)
        duration = time.perf_counter() - start
        print(f"Ladezeit: {duration:.6f} Sekunden")
    except sqlite3.Error:
        logger.exception("Laufzeitmessung fehlgeschlagen.")

    logger.info("Movie Catalog Service beendet.")


if __name__ == "__main__":
    main()
