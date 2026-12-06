# Nachmittagsaufgabe – Tag 5: Movie Catalog Service abschließen

**Bearbeitungszeit:** ca. 60 Minuten  
**Ausgangspunkt:** Dein Movie Catalog Service aus **Tag 4**  
**Ziel:** Filme dauerhaft speichern, Fehler abfangen und wichtige Aktionen protokollieren.

## Ausgangslage

An Tag 3 hast du Filmabfragen in Funktionen und Module ausgelagert. An Tag 4 hast du `Movie`-Objekte und einen `MovieCatalog` eingeführt. Bisher liegen die Filme aber nur im Arbeitsspeicher: Nach dem Programmende sind Änderungen verloren.

Heute ergänzt du **SQLite**, **Exception Handling**, **Logging** und einen **Dateiexport**. Verwende weiterhin deine bestehenden Klassen und Methoden. Du musst das Projekt **nicht neu schreiben**.

> **Wichtig:** Verwende die `Movie`-Klasse aus Tag 4 mit den Attributen `movie_id`, `title`, `year`, `genre` und `rating`. Die Klasse hat in dieser Version kein `country`-Attribut.

## Aufgabe 1 – Projekt vorbereiten (5 Minuten)

Ergänze dein Projekt um die Datei `movie_storage.py`. Die vorhandenen Dateien `movie.py`, `movie_catalog.py`, `movie_data.py`, `movie_display.py` und `main.py` bleiben erhalten.

Importiere die benötigten Standardbibliotheken dort, wo du sie verwendest:

```python
import sqlite3
import logging
from datetime import datetime
```

Für SQLite und Logging musst du **nichts mit `pip` installieren**. Für die Tabellenausgabe mit `tabulate` kannst du deine Installation aus Tag 3 weiterverwenden.

## Aufgabe 2 – Filme in SQLite speichern (20 Minuten)

Erstelle in `movie_storage.py` eine Funktion:

```python
def save_movies(movies: list[Movie], db_path: str) -> None:
    ...
```

**Anforderungen:**

1. Öffne eine SQLite-Datenbank mit `sqlite3.connect(db_path)`.
2. Erstelle eine Tabelle `movies`, falls sie noch nicht existiert.
3. Speichere alle Filme aus der übergebenen Liste.
4. Nutze für Werte **SQL-Parameter (`?`)** statt Zeichenketten zusammenzubauen.
5. Schließe die Verbindung auch dann, wenn ein Fehler auftritt.
6. Beim erneuten Speichern dürfen **keine doppelten Filme mit derselben ID** entstehen.

Die Tabelle benötigt diese Spalten:

| Spalte | SQLite-Typ |
|---|---|
| `movie_id` | `INTEGER PRIMARY KEY` |
| `title` | `TEXT` |
| `year` | `INTEGER` |
| `genre` | `TEXT` |
| `rating` | `REAL` |

**Hinweis:** `CREATE TABLE IF NOT EXISTS` und `INSERT OR REPLACE` können dir helfen.

## Aufgabe 3 – Filme wieder laden (15 Minuten)

Ergänze in `movie_storage.py` eine zweite Funktion:

```python
def load_movies(db_path: str) -> list[Movie]:
    ...
```

**Anforderungen:**

1. Lies mit `SELECT` alle Filme aus der Tabelle `movies`.
2. Erzeuge aus jeder Datenbankzeile ein neues `Movie`-Objekt.
3. Gib die Filmobjekte als Liste zurück.
4. Schließe die Datenbankverbindung zuverlässig.

**Test in `main.py`:**

- Erzeuge wie an Tag 4 einen `MovieCatalog` und füge die fünf Filmobjekte hinzu.
- Speichere `catalog.movies` in `movies.db`.
- Lade die Filme anschließend aus der Datenbank.
- Gib die geladenen Filme mit `print_movies_table(...)` aus `movie_display.py` aus.

**Erwartung:** Die geladenen Filme besitzen dieselben IDs, Titel, Jahre, Genres und Bewertungen wie vor dem Speichern.

## Aufgabe 4 – Fehlerbehandlung und Logging (10 Minuten)

Erweitere `main.py`:

1. Richte Logging in einer Datei `movie_catalog.log` ein (`logging.basicConfig(...)`).
2. Schreibe einen `INFO`-Logeintrag nach erfolgreichem Speichern und Laden.
3. Fange mögliche Datenbankfehler mit `try` und `except sqlite3.Error` ab.
4. Gib im Fehlerfall eine verständliche Meldung aus und protokolliere den Fehler mit `logging.exception(...)`.
5. Verwende `else` für eine Erfolgsmeldung und `finally` für eine Abschlussmeldung.

**Beispiel für die Protokollierung:**

```python
logging.info("Filme erfolgreich gespeichert")
```

**Wichtig:** Eine Exception soll nicht einfach ignoriert werden. Der Benutzer soll verstehen, was schiefgegangen ist.

## Aufgabe 5 – Filmbericht als Textdatei (10 Minuten)

Erstelle eine Funktion:

```python
def export_movies(movies: list[Movie], filename: str) -> None:
    ...
```

**Anforderungen:**

- Schreibe eine Datei `movie_report.txt` mit `open(..., "w", encoding="utf-8")`.
- Schreibe in die erste Zeile das aktuelle Datum und die Uhrzeit mit `datetime.now()`.
- Schreibe danach jeden Film in eine eigene Zeile. Verwende dazu `str(movie)`.
- Verwende `with open(...)`, damit die Datei zuverlässig geschlossen wird.
- Fange beim Aufruf mögliche `OSError`-Fehler ab.

**Beispielinhalt:**

```text
Filmbericht vom 05.12.2026 18:00
[1] The Matrix (1999) - Sci-Fi - 8.7
[2] Alien (1979) - Sci-Fi - 8.5
...
```

## Bonus – Für alle, die früher fertig sind

**Bonus A: Eigene Exception**  
Erstelle `MovieNotFoundError(Exception)`. Ergänze im Katalog eine Methode `require_movie_by_id(movie_id)`, die den Film zurückgibt oder diese Exception auslöst. Fange sie in `main.py` ab.

**Bonus B: SQL-Abfrage**  
Erstelle eine Funktion `load_movies_by_genre(db_path: str, genre: str) -> list[Movie]`, die mit einer `WHERE`-Bedingung nur Filme eines Genres lädt. Verwende auch hier SQL-Parameter (`?`).

**Bonus C: Systeminformationen und Laufzeit**  
Gib mit `os.name` das Betriebssystem und mit `sys.version_info` die Python-Version aus. Miss mit `time.perf_counter()` die Dauer des Datenbankladens.

## Erwartete Projektstruktur

```text
movie_catalog/
├── main.py
├── movie.py
├── movie_catalog.py
├── movie_data.py
├── movie_queries.py       # aus Tag 3; optional angepasst
├── movie_display.py       # für Movie-Objekte angepasst
├── movie_storage.py       # NEU
├── requirements.txt
├── movies.db              # wird beim Ausführen erstellt
├── movie_catalog.log      # wird beim Ausführen erstellt
└── movie_report.txt       # wird beim Ausführen erstellt
```

## Abschlusskontrolle

- [ ] Meine Filme werden in SQLite gespeichert.
- [ ] Ein zweiter Speichervorgang erzeugt keine doppelten IDs.
- [ ] Ich kann Filme wieder als `Movie`-Objekte laden.
- [ ] Ich kann die geladenen Filme mit `movie_display.py` ausgeben.
- [ ] Datenbank- und Dateifehler werden verständlich behandelt.
- [ ] Eine Logdatei dokumentiert wichtige Aktionen.
- [ ] Ein Textbericht enthält das Datum und alle Filme.

**Geschafft!** Du hast deinen Movie Catalog Service über fünf Tage von einfachen Datenstrukturen zu einer objektorientierten Anwendung mit dauerhafter Datenspeicherung weiterentwickelt.

### Wie geht es nach dem Grundkurs weiter?

Für automatisierte Tests bietet sich **pytest** an. Für Datenanalyse sind **NumPy** und **Pandas** interessante nächste Schritte. Weitere Richtungen sind **Webentwicklung**, **Systemadministration**, **Datenanalyse** und **Machine Learning**.
