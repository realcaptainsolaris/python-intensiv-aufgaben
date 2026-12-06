# Nachmittagsprojekt: Movie Catalog Service

## Tag 3: Vom Skript zum strukturierten Python-Projekt

### Ziel

An Tag 2 hast du einen Movie Catalog Service entwickelt. In deiner Datei `main.py` werden Filmdaten gespeichert, gefiltert und ausgewertet.

Bisher steht der gesamte Programmcode in einer einzigen Datei.

Heute wirst du deine bestehende Anwendung verbessern. Dazu zerlegst du den Code in **Funktionen** und verteilst ihn anschließend auf **mehrere Python-Module**.

Außerdem lernst du, wie du eine **virtuelle Umgebung** erstellst und **externe Python-Pakete** installierst.

### Voraussetzungen

Verwende deine fertige **`main.py` aus Tag 2**.

Du benötigst keine neuen Filmdaten. Alle bisherigen Auswertungen sollen erhalten bleiben.

### Themen

- Funktionen mit Parametern und Rückgabewerten
- Type Hints
- Module und `import`
- `main()` als Programmeinstieg
- Virtuelle Umgebungen mit `venv`
- Externe Pakete mit `pip`
- Abhängigkeiten mit `requirements.txt` dokumentieren

---

## Aufgabe 1: Bestehendes Projekt vorbereiten

Öffne deine Datei `main.py` aus Tag 2.

Erstelle einen neuen Projektordner `movie_catalog` und kopiere deine Datei hinein.

Dein Projekt sieht zunächst so aus:

```text
movie_catalog/
└── main.py
```

Überprüfe, ob dein Programm weiterhin funktioniert.

**Wichtig:** Lösche deine bisherige Lösung nicht. Du wirst den vorhandenen Code Schritt für Schritt umstrukturieren.

---

## Aufgabe 2: Bestehenden Code in Funktionen zerlegen

An Tag 2 hast du verschiedene Auswertungen direkt in `main.py` programmiert.

Heute sollen diese Auswertungen in wiederverwendbare Funktionen umgewandelt werden.

Erstelle zunächst folgende Funktionen in deiner bestehenden `main.py`.

### 2.1 Filme nach Genre filtern

```python
def get_movies_by_genre(movies: list[dict], genre: str) -> list[dict]:
    ...
```

Die Funktion erhält eine Filmliste und ein Genre.

Sie gibt eine neue Liste mit allen Filmen des angegebenen Genres zurück.

**Beispiel:**

```python
sci_fi_movies = get_movies_by_genre(movies, "Sci-Fi")
```

Verwende dafür deinen Code aus **Aufgabe 2 von Tag 2**.

### 2.2 Filme nach Mindestbewertung filtern

```python
def get_movies_by_min_rating(
    movies: list[dict], min_rating: float
) -> list[dict]:
    ...
```

Die Funktion gibt alle Filme zurück, deren Bewertung mindestens `min_rating` beträgt.

**Beispiel:**

```python
top_movies = get_movies_by_min_rating(movies, 8.8)
```

Verwende deinen Code aus **Aufgabe 3 von Tag 2**.

### 2.3 Durchschnittliche Bewertung berechnen

```python
def get_average_rating(movies: list[dict]) -> float:
    ...
```

Die Funktion berechnet die durchschnittliche Bewertung aller Filme.

Falls die Liste leer ist, soll `0.0` zurückgegeben werden.

Verwende deinen Code aus **Aufgabe 4 von Tag 2**.

### 2.4 Unterschiedliche Genres ermitteln

```python
def get_genres(movies: list[dict]) -> set[str]:
    ...
```

Die Funktion gibt ein Set mit allen unterschiedlichen Genres zurück.

Verwende deinen Code aus **Aufgabe 5 von Tag 2**.

### 2.5 Filme pro Genre zählen

```python
def count_movies_by_genre(movies: list[dict]) -> dict[str, int]:
    ...
```

Die Funktion gibt ein Dictionary zurück, das die Anzahl der Filme pro Genre enthält.

Verwende deinen Code aus **Aufgabe 6 von Tag 2**.

### 2.6 Weitere Funktionen (Zusatz)

Wandle auch die übrigen Auswertungen aus Tag 2 in Funktionen um:

```python
def get_movies_since_year(movies: list[dict], year: int) -> list[dict]:
    ...

def get_countries(movies: list[dict]) -> set[str]:
    ...

def get_best_movie(movies: list[dict]) -> dict | None:
    ...
```

Bei `get_best_movie()` soll `None` zurückgegeben werden, wenn die Liste leer ist.

**Wichtig für alle Funktionen:**

Die Funktionen sollen ihre Ergebnisse mit `return` zurückgeben.

Verwende `print()` nur dort, wo tatsächlich etwas ausgegeben werden soll.

---

## Aufgabe 3: Ausgabefunktion erstellen

Erstelle eine Funktion, die Filme übersichtlich auf der Konsole ausgibt.

```python
def print_movies(movies: list[dict]) -> None:
    ...
```

Die Funktion erhält eine Liste mit Filmen und gibt deren Informationen aus.

**Beispielausgabe:**

```text
The Matrix (1999) - Sci-Fi - Bewertung: 8.7
Alien (1979) - Sci-Fi - Bewertung: 8.5
Gladiator (2000) - Action - Bewertung: 8.4
```

Verwende dafür deinen Ausgabecode aus **Aufgabe 1 von Tag 2**.

---

## Aufgabe 4: Eigenes Modul erstellen

Bisher befinden sich die Filmdaten und alle Funktionen in `main.py`.

Jetzt sollst du den Code auf mehrere Dateien verteilen.

Erstelle folgende Projektstruktur:

```text
movie_catalog/
│
├── main.py
├── movie_data.py
├── movie_queries.py
└── movie_display.py
```

### Datei `movie_data.py`

Verschiebe die Liste `movies` aus deiner bisherigen `main.py` in diese Datei.

### Datei `movie_queries.py`

Verschiebe alle Funktionen zur Filterung und Auswertung der Filme in dieses Modul.

Dazu gehören beispielsweise:

- `get_movies_by_genre()`
- `get_movies_by_min_rating()`
- `get_average_rating()`
- `get_genres()`
- `count_movies_by_genre()`

### Datei `movie_display.py`

Verschiebe die Funktion `print_movies()` in dieses Modul.

### Datei `main.py`

In `main.py` sollen sich jetzt hauptsächlich die Imports und die Aufrufe der Funktionen befinden.

Importiere dazu die Filmdaten und die benötigten Funktionen.

**Beispiel:**

```python
from movie_data import movies
from movie_queries import get_movies_by_genre
from movie_display import print_movies

sci_fi_movies = get_movies_by_genre(movies, "Sci-Fi")

print_movies(sci_fi_movies)
```

Überprüfe, ob deine Anwendung nach der Aufteilung weiterhin dieselben Ergebnisse wie an Tag 2 liefert.

---

## Aufgabe 5: Programmeinstieg mit `main()`

Erstelle in deiner Datei `main.py` eine Funktion `main()`.

In dieser Funktion sollen die verschiedenen Auswertungen aufgerufen werden.

Verwende anschließend:

```python
if __name__ == "__main__":
    main()
```

Deine `main.py` könnte beispielsweise so aussehen:

```python
from movie_data import movies
from movie_queries import (
    get_movies_by_genre,
    get_average_rating,
)
from movie_display import print_movies


def main() -> None:
    print("=== Movie Catalog Service ===")

    sci_fi_movies = get_movies_by_genre(movies, "Sci-Fi")

    print("\nSci-Fi-Filme:")
    print_movies(sci_fi_movies)

    average = get_average_rating(movies)
    print(f"\nDurchschnittliche Bewertung: {average:.2f}")


if __name__ == "__main__":
    main()
```

Ergänze anschließend die übrigen Auswertungen aus Tag 2.

---

## Aufgabe 6: Virtuelle Umgebung erstellen

Erstelle für deinen Movie Catalog Service eine eigene virtuelle Python-Umgebung.

Öffne dafür ein Terminal im Projektordner.

### Windows

```powershell
py -m venv .venv
```

Aktiviere die Umgebung:

```powershell
.venv\Scripts\Activate.ps1
```

### Linux/macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Wenn die virtuelle Umgebung aktiv ist, erscheint normalerweise `(.venv)` am Anfang der Terminalzeile.

**Frage:** Warum ist es sinnvoll, für unterschiedliche Python-Projekte jeweils eine eigene virtuelle Umgebung zu verwenden?

---

## Aufgabe 7: Externes Python-Paket installieren

Installiere in deiner virtuellen Umgebung das Paket `tabulate`.

```bash
python -m pip install tabulate
```

Mit diesem Paket kannst du Daten als übersichtliche Tabellen in der Konsole darstellen.

Erweitere dein Modul `movie_display.py` um folgende Funktion:

```python
def print_movies_table(movies: list[dict]) -> None:
    ...
```

Die Funktion soll eine Filmliste mithilfe von `tabulate` als Tabelle ausgeben.

### Beispiel zur Verwendung

```python
from tabulate import tabulate

data = [
    ["The Matrix", 1999, "Sci-Fi", 8.7],
    ["Alien", 1979, "Sci-Fi", 8.5],
]

print(
    tabulate(
        data,
        headers=["Titel", "Jahr", "Genre", "Bewertung"],
        tablefmt="grid",
    )
)
```

Übertrage dieses Prinzip auf deine vollständige Filmliste.

Rufe `print_movies_table()` anschließend in deiner `main()`-Funktion auf.

---

## Aufgabe 8: Abhängigkeiten dokumentieren

Erstelle eine Datei `requirements.txt`.

Führe dazu bei aktivierter virtueller Umgebung folgenden Befehl aus:

```bash
python -m pip freeze > requirements.txt
```

Überprüfe den Inhalt der Datei.

Das Paket `tabulate` sollte mit seiner installierten Version aufgeführt sein.

**Zusatzfrage:** Welchen Vorteil hat eine `requirements.txt`, wenn mehrere Entwickler gemeinsam an einem Python-Projekt arbeiten?

---

## Bonusaufgabe: Allgemeine Sortierfunktion (Ninja Level)

Erstelle im Modul `movie_queries.py` eine Funktion:

```python
def sort_movies(
    movies: list[dict],
    key_function,
    reverse: bool = False,
) -> list[dict]:
    ...
```

Die Funktion soll Filme anhand eines frei wählbaren Kriteriums sortieren.

Verwende dafür `sorted()`.

### Beispiele

**Nach Erscheinungsjahr sortieren:**

```python
sorted_by_year = sort_movies(
    movies,
    lambda movie: movie["year"],
)
```

**Nach Bewertung absteigend sortieren:**

```python
sorted_by_rating = sort_movies(
    movies,
    lambda movie: movie["rating"],
    reverse=True,
)
```

Gib die sortierten Filme anschließend mit `print_movies_table()` aus.

---

## Erwartete Projektstruktur

Am Ende von Tag 3 sollte dein Projekt ungefähr so aussehen:

```text
movie_catalog/
│
├── .venv/
├── main.py
├── movie_data.py
├── movie_queries.py
├── movie_display.py
└── requirements.txt
```

### Abschluss

Dein Movie Catalog Service soll weiterhin alle Auswertungen von Tag 2 unterstützen.

Der Unterschied besteht darin, dass dein Programm jetzt:

- aus mehreren Python-Modulen besteht,
- wiederverwendbare Funktionen verwendet,
- Parameter und Rückgabewerte besitzt,
- Type Hints verwendet,
- über eine `main()`-Funktion gestartet wird,
- eine eigene virtuelle Umgebung besitzt,
- das externe Paket `tabulate` verwendet.

**Wichtig:** Bewahre dein fertiges Projekt auf.

An **Tag 4** wird der Movie Catalog Service erweitert, sodass die Filmdaten nicht mehr direkt im Python-Code gespeichert werden müssen, sondern aus Dateien geladen werden können.
