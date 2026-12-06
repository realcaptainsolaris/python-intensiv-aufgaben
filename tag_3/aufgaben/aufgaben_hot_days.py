"""
Aufgabe: Heiße Arbeitstage ermitteln (mittel)

Gegeben ist eine Liste mit Wetterdaten. Jeder Eintrag ist ein Dictionary
und enthält den Wochentag, das Datum und die gemessene Temperatur.

Schreibe eine Funktion:

get_hot_work_days(temp: list[dict], min_temp: int) -> list[tuple]

Die Funktion soll alle Arbeitstage (Montag bis Freitag) ermitteln,
an denen die Temperatur mindestens min_temp Grad Celsius beträgt.

Anforderungen:
1. Durchlaufe die übergebene Liste mit Wetterdaten.
2. Berücksichtige ausschließlich Montag bis Freitag.
3. Wähle nur Tage aus, deren Temperatur >= min_temp ist.
4. Speichere Datum und Temperatur als Tupel (date, temperature).
5. Gib eine Liste mit diesen Tupeln zurück.

Wichtig:
- Samstag und Sonntag zählen nicht als Arbeitstage.
- Die Mindesttemperatur zählt mit (>=).
- Die Reihenfolge der Wetterdaten soll erhalten bleiben.
- Falls keine passenden Tage gefunden werden, gib eine leere Liste zurück.
- Die Funktion soll nichts ausgeben, sondern die Liste zurückgeben.
- Verwende die vorgegebene Konstante WEEKEND.

Beispiel für min_temp = 30:

[
    ("2019-07-15", 31),
    ("2019-07-16", 33),
    ("2019-07-19", 30),
    ("2019-07-23", 31),
]

Hinweis:
Du kannst die Aufgabe mit einer normalen for-Schleife oder
einer List Comprehension lösen.
"""

from typing import Final

MIN_TEMPERATURE: Final = 30
WEEKEND: Final = ("Saturday", "Sunday")


# DEIN CODE


# Kommentare entfernen und Tests laufen lassen:
# assert get_hot_work_days(weekday_temperatures, 30) == [
#     ("2019-07-15", 31),
#     ("2019-07-16", 33),
#     ("2019-07-19", 30),
#     ("2019-07-23", 31),
# ]

# assert get_hot_work_days(weekday_temperatures, 31) == [
#     ("2019-07-15", 31),
#     ("2019-07-16", 33),
#     ("2019-07-23", 31),
# ]

# assert get_hot_work_days(weekday_temperatures, 33) == [
#     ("2019-07-16", 33),
# ]

# assert get_hot_work_days(weekday_temperatures, 40) == []

# assert get_hot_work_days([], 30) == []
