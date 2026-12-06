# Nachmittagsprojekt: Movie Catalog Service

## Tag 2: Filmdaten verwalten und auswerten

**Schwierigkeit:** Leicht bis mittel

### Projektbeschreibung

Du entwickelst einen einfachen Movie Catalog Service zur Verwaltung und Auswertung einer Filmsammlung.

Die Anwendung soll Informationen über Filme speichern, bestimmte Filme herausfiltern und verschiedene statistische Auswertungen durchführen.

Das Projekt wird an den folgenden Unterrichtstagen schrittweise erweitert.

Heute werden alle Filmdaten direkt im Python-Code gespeichert. Eine Datenbank oder externe Dateien werden noch nicht benötigt.

### Lernziele

Du übst insbesondere:

- Datenmodellierung mit Listen und Dictionaries
- Zugriff auf Dictionary-Werte
- Iteration mit `for`-Schleifen
- Filterung mit `if` und `else`
- Verarbeitung von Listen mit `append()`
- Berechnungen mit Zahlen
- Verwendung von Sets zur Ermittlung eindeutiger Werte
- List und Set Comprehensions (optional)

---

## Ausgangsdaten

Erstelle eine Python-Datei mit dem Namen `main.py`.

Übernimm folgende Filmdaten:

```python
movies = [
    {"title": "The Matrix", "year": 1999, "genre": "Sci-Fi", "rating": 8.7, "country": "USA"},
    {"title": "Alien", "year": 1979, "genre": "Sci-Fi", "rating": 8.5, "country": "USA"},
    {"title": "Gladiator", "year": 2000, "genre": "Action", "rating": 8.4, "country": "USA"},
    {"title": "Inception", "year": 2010, "genre": "Sci-Fi", "rating": 8.8, "country": "USA"},
    {"title": "The Dark Knight", "year": 2008, "genre": "Action", "rating": 9.0, "country": "USA"},
    {"title": "Interstellar", "year": 2014, "genre": "Sci-Fi", "rating": 8.7, "country": "USA"},
    {"title": "Parasite", "year": 2019, "genre": "Thriller", "rating": 8.5, "country": "South Korea"},
    {"title": "The Godfather", "year": 1972, "genre": "Crime", "rating": 9.2, "country": "USA"},
    {"title": "Spirited Away", "year": 2001, "genre": "Animation", "rating": 8.6, "country": "Japan"},
    {"title": "Pulp Fiction", "year": 1994, "genre": "Crime", "rating": 8.9, "country": "USA"},
]
```

Jeder Film wird durch ein Dictionary beschrieben.

Die Liste `movies` enthält alle Filme des Katalogs.

---

## Aufgabe 1: Alle Filme anzeigen (leicht)

Gib alle Filme mit ihrem Titel, Erscheinungsjahr, Genre und ihrer Bewertung aus.

Verwende eine `for`-Schleife und f-Strings.

**Beispielausgabe:**

```text
The Matrix (1999) - Sci-Fi - Bewertung: 8.7
Alien (1979) - Sci-Fi - Bewertung: 8.5
Gladiator (2000) - Action - Bewertung: 8.4
...
```

---

## Aufgabe 2: Filme nach Genre filtern (leicht)

Erstelle eine neue Liste mit dem Namen `sci_fi_movies`.

Diese Liste soll ausschließlich Filme aus dem Genre `"Sci-Fi"` enthalten.

Durchlaufe dazu die Liste `movies` und überprüfe das Genre jedes Films.

Speichere die passenden Filme mit `append()` in der neuen Liste.

Gib anschließend die Titel der gefundenen Filme aus.

**Erwartete Ausgabe:**

```text
The Matrix
Alien
Inception
Interstellar
```

---

## Aufgabe 3: Filme nach Bewertung filtern (leicht)

Erstelle eine Liste `top_rated_movies`.

Die Liste soll alle Filme enthalten, deren Bewertung mindestens `8.8` beträgt.

Verwende eine `for`-Schleife und eine `if`-Bedingung.

**Erwartete Ausgabe:**

```text
Inception - 8.8
The Dark Knight - 9.0
The Godfather - 9.2
Pulp Fiction - 8.9
```

**Wichtig:** Eine Bewertung von genau `8.8` soll ebenfalls berücksichtigt werden.

---

## Aufgabe 4: Durchschnittliche Bewertung berechnen (mittel)

Berechne die durchschnittliche Bewertung aller Filme.

Gehe dabei folgendermaßen vor:

1. Erstelle eine Variable `total_rating` mit dem Startwert `0`.
2. Durchlaufe alle Filme.
3. Addiere die Bewertung jedes Films zu `total_rating`.
4. Teile die Summe durch die Anzahl der Filme.
5. Gib das Ergebnis auf zwei Nachkommastellen gerundet aus.

**Erwartete Ausgabe:**

```text
Durchschnittliche Bewertung: 8.73
```

**Hinweis:** Mit `len(movies)` erhältst du die Anzahl der Filme.

---

## Aufgabe 5: Unterschiedliche Genres ermitteln (leicht)

Erstelle ein Set mit dem Namen `genres`.

Das Set soll alle unterschiedlichen Filmgenres enthalten.

Verwende dazu eine `for`-Schleife und die Methode `add()`.

**Erwartetes Ergebnis:**

```python
{"Sci-Fi", "Action", "Thriller", "Crime", "Animation"}
```

Die Reihenfolge der Elemente spielt keine Rolle.

**Zusatz:** Löse die Aufgabe alternativ mit einer Set Comprehension.

---

## Aufgabe 6: Filme pro Genre zählen (mittel)

Erstelle ein Dictionary mit dem Namen `genre_count`.

Das Dictionary soll speichern, wie viele Filme zu jedem Genre gehören.

**Erwartetes Ergebnis:**

```python
{
    "Sci-Fi": 4,
    "Action": 2,
    "Thriller": 1,
    "Crime": 2,
    "Animation": 1
}
```

**Hinweis:** Prüfe zunächst, ob das Genre bereits als Schlüssel im Dictionary vorhanden ist.

Falls nicht, lege den Schlüssel mit dem Wert `0` an.

Erhöhe anschließend den Zähler um `1`.

---

## Aufgabe 7: Filme nach Erscheinungsjahr filtern (mittel)

Erstelle eine Liste `recent_movies`.

Diese soll alle Filme enthalten, die **ab dem Jahr 2010** erschienen sind.

Gib die Titel und Erscheinungsjahre aus.

**Erwartete Ausgabe:**

```text
Inception (2010)
Interstellar (2014)
Parasite (2019)
```

---

## Aufgabe 8: Filme aus verschiedenen Ländern (mittel)

Ermittle alle unterschiedlichen Produktionsländer der Filmsammlung.

Verwende dafür ein Set.

Gib anschließend die Anzahl der unterschiedlichen Länder aus.

**Erwartete Ausgabe:**

```text
Anzahl unterschiedlicher Länder: 3
```

---

## Bonusaufgabe 1: Den Film mit der höchsten Bewertung finden (schwer)

Ermittle den Film mit der höchsten Bewertung.

Verwende eine `for`-Schleife und eine Variable, in der du den bisher am besten bewerteten Film speicherst.

**Erwartete Ausgabe:**

```text
Bester Film: The Godfather (9.2)
```

**Hinweis:** Du kannst zunächst den ersten Film der Liste als besten Film festlegen.

---

## Bonusaufgabe 2: Filme sortieren (Ninja Level)

Sortiere die Filme nach ihrem Erscheinungsjahr.

Verwende dafür die Funktion `sorted()`.

**Hinweis:**

```python
sorted_movies = sorted(
    movies,
    key=lambda movie: movie["year"]
)
```

Gib die Filme anschließend in aufsteigender Reihenfolge aus.

---

## Abschluss

Am Ende des zweiten Projekttages soll dein Programm folgende Funktionen erfüllen:

- Alle Filme anzeigen
- Filme nach Genre filtern
- Filme nach Bewertung filtern
- Durchschnittliche Bewertung berechnen
- Unterschiedliche Genres ermitteln
- Filme pro Genre zählen
- Filme nach Erscheinungsjahr filtern
- Unterschiedliche Produktionsländer ermitteln

### Wichtig für die nächsten Projekttage

Speichere deine fertige Datei `main.py`.

An Tag 3 wird das Programm weiterentwickelt.

Dabei werden die bisherigen Auswertungen in **Funktionen** umgewandelt und anschließend auf mehrere Python-Module verteilt.

Du musst deshalb heute noch keine eigenen Funktionen erstellen.
