"""Tag 5: Textbericht mit Zeitstempel exportieren."""
import logging
from datetime import datetime

from movie import Movie

logger = logging.getLogger(__name__)


def export_movies(movies: list[Movie], filename: str) -> None:
    with open(filename, "w", encoding="utf-8") as file:
        file.write(f"Filmbericht vom {datetime.now():%d.%m.%Y %H:%M}\n")
        for movie in movies:
            file.write(f"{movie}\n")
    logger.info("Filmbericht in %s geschrieben.", filename)
