# Nachmittagsprojekt: Movie Catalog Service

## Tag 4: Objektorientierte Programmierung

**Bearbeitungszeit:** 60 Minuten

### Ziel

An Tag 3 hast du deinen Movie Catalog Service in Funktionen und Module aufgeteilt.

Heute entwickelst du das bestehende Projekt weiter und lernst, wie du mit **Klassen und Objekten** arbeiten kannst.

Bisher wurden Filme als Dictionaries gespeichert. Jetzt soll jeder Film durch ein eigenes Objekt dargestellt werden.

Zusätzlich erstellst du einen Filmkatalog, der mehrere Filmobjekte verwaltet.

### Themen

- Klassen und Objekte
- Konstruktoren und Attribute
- Instanzmethoden
- `self`
- Magische Methode `__str__()`
- Komposition
- Vererbung mit `super()` (Bonus)

---

## Aufgabe 1: Klasse `Movie` erstellen (15 Minuten)

Verwende dein Projekt aus **Tag 3**.

Erstelle eine neue Datei `movie.py`.

Implementiere darin eine Klasse `Movie`.

Jeder Film soll folgende Attribute besitzen:

| Attribut | Datentyp |
|---|---|
| `movie_id` | `int` |
| `title` | `str` |
| `year` | `int` |
| `genre` | `str` |
| `rating` | `float` |

### Konstruktor

```python
class Movie:
    def __init__(
        self,
        movie_id: int,
        title: str,
        year: int,
        genre: str,
        rating: float,
    ) -> None:
        ...
```

Speichere alle übergebenen Werte als Attribute des Objekts.

### Methode `__str__()`

Ergänze folgende Methode:

```python
def __str__(self) -> str:
    ...
```

Sie soll eine lesbare Beschreibung des Films zurückgeben.

**Beispiel:**

```python
movie = Movie(1, "The Matrix", 1999, "Sci-Fi", 8.7)

print(movie)
```

**Erwartete Ausgabe:**

```text
[1] The Matrix (1999) - Sci-Fi - 8.7
```

---

## Aufgabe 2: Filmobjekte erstellen (10 Minuten)

Öffne die Datei `movie_data.py` aus Tag 3.

Bisher wurden Filme als Dictionaries gespeichert:

```python
{
    "title": "The Matrix",
    "year": 1999,
    "genre": "Sci-Fi",
    "rating": 8.7,
    "country": "USA",
}
```

Erstelle stattdessen eine Liste mit `Movie`-Objekten.

Verwende dafür zunächst nur **fünf Filme** aus deiner bisherigen Filmsammlung.

**Beispiel:**

```python
from movie import Movie

movies = [
    Movie(1, "The Matrix", 1999, "Sci-Fi", 8.7),
    Movie(2, "Alien", 1979, "Sci-Fi", 8.5),
    Movie(3, "Gladiator", 2000, "Action", 8.4),
    Movie(4, "Inception", 2010, "Sci-Fi", 8.8),
    Movie(5, "The Dark Knight", 2008, "Action", 9.0),
]
```

**Wichtig:** Die bisherigen Funktionen aus `movie_queries.py` müssen heute nicht vollständig angepasst werden. Konzentriere dich auf die neuen Klassen.

---

## Aufgabe 3: Klasse `MovieCatalog` erstellen (15 Minuten)

Erstelle eine neue Datei `movie_catalog.py`.

Implementiere darin die Klasse `MovieCatalog`.

Ein Katalog soll mehrere Filme verwalten können.

### Konstruktor

```python
from movie import Movie


class MovieCatalog:
    def __init__(self) -> None:
        self.movies: list[Movie] = []
```

### Methode `add_movie()`

Ergänze folgende Methode:

```python
def add_movie(self, movie: Movie) -> None:
    ...
```

Die Methode soll einen Film zur Liste `self.movies` hinzufügen.

### Methode `get_movie_by_id()`

Ergänze folgende Methode:

```python
def get_movie_by_id(self, movie_id: int) -> Movie | None:
    ...
```

Die Methode soll einen Film anhand seiner ID suchen.

- Wird ein passender Film gefunden, soll das Filmobjekt zurückgegeben werden.
- Existiert die ID nicht, soll `None` zurückgegeben werden.

**Hinweis:** Verwende eine `for`-Schleife und eine `if`-Bedingung.

---

## Aufgabe 4: Filmkatalog verwenden (10 Minuten)

Öffne deine Datei `main.py` aus Tag 3.

Für die heutige Übung kannst du die bisherigen Funktionsaufrufe vorübergehend auskommentieren.

Importiere die benötigten Klassen und Daten:

```python
from movie_catalog import MovieCatalog
from movie_data import movies
```

Erstelle anschließend einen Katalog und füge alle Filme hinzu.

**Beispiel:**

```python
def main() -> None:
    catalog = MovieCatalog()

    for movie in movies:
        catalog.add_movie(movie)

    movie = catalog.get_movie_by_id(3)

    if movie is not None:
        print(movie)
    else:
        print("Film nicht gefunden.")


if __name__ == "__main__":
    main()
```

**Erwartete Ausgabe:**

```text
[3] Gladiator (2000) - Action - 8.4
```

Teste anschließend auch eine ID, die nicht existiert.

Beispielsweise:

```python
movie = catalog.get_movie_by_id(99)
```

---

## Aufgabe 5: Filme nach Genre filtern (10 Minuten)

Erweitere die Klasse `MovieCatalog` um folgende Methode:

```python
def get_movies_by_genre(self, genre: str) -> list[Movie]:
    ...
```

Die Methode soll alle Filme eines bestimmten Genres zurückgeben.

Verwende dafür die Filterlogik aus **Tag 3**.

**Wichtig:** Die Filme sind jetzt Objekte.

Statt:

```python
movie["genre"]
```

verwendest du:

```python
movie.genre
```

### Beispiel

```python
sci_fi_movies = catalog.get_movies_by_genre("Sci-Fi")

for movie in sci_fi_movies:
    print(movie)
```

**Erwartete Ausgabe:**

```text
[1] The Matrix (1999) - Sci-Fi - 8.7
[2] Alien (1979) - Sci-Fi - 8.5
[4] Inception (2010) - Sci-Fi - 8.8
```

---

## Bonusaufgabe: Vererbung mit `Series` (Ninja Level)

Erstelle in `movie.py` eine Klasse `Series`, die von `Movie` erbt.

Eine Serie besitzt dieselben Attribute wie ein Film, zusätzlich aber die Anzahl der Staffeln.

```python
class Series(Movie):
    def __init__(
        self,
        movie_id: int,
        title: str,
        year: int,
        genre: str,
        rating: float,
        seasons: int,
    ) -> None:
        ...
```

### Anforderungen

- Verwende `super().__init__()`, um die Attribute der Basisklasse zu initialisieren.
- Speichere die Anzahl der Staffeln in `self.seasons`.
- Überschreibe `__str__()`, sodass die Anzahl der Staffeln ausgegeben wird.

**Beispiel:**

```python
series = Series(
    6,
    "Breaking Bad",
    2008,
    "Drama",
    9.5,
    5,
)

print(series)
```

**Erwartete Ausgabe:**

```text
[6] Breaking Bad (2008) - 5 Staffeln - 9.5
```

Füge die Serie anschließend deinem Katalog hinzu und suche sie über ihre ID.

---

## Erwartete Projektstruktur

```text
movie_catalog/
│
├── main.py
├── movie.py
├── movie_catalog.py
├── movie_data.py
├── movie_queries.py
├── movie_display.py
└── requirements.txt
```

Die bestehenden Module aus Tag 3 bleiben erhalten. Sie werden heute nicht vollständig umgeschrieben.

---

## Abschluss

Am Ende von Tag 4 soll dein Movie Catalog Service:

- Filme als Objekte der Klasse `Movie` speichern.
- Filmattribute über `self` verwalten.
- Filme mithilfe von `__str__()` lesbar ausgeben.
- Mehrere Filme in einem `MovieCatalog` verwalten.
- Filme anhand ihrer ID finden.
- Filme nach Genre filtern.

**Bonus:** Eine eigene Klasse `Series` erstellen, die von `Movie` erbt.

Speichere dein Projekt. An Tag 5 wird der Movie Catalog Service weiterentwickelt.

**Freiwillige Zusatzaufgabe:** Wer noch Zeit und Lust hat, kann alle übrigen Query-Funktionen aus Tag 3 als Methoden in die Klasse `MovieCatalog` übertragen und die Ergebnisse mithilfe der Funktionen aus `movie_display.py` darstellen.
