"""
Aufgabe: Zufallszahlen und Wertebereiche (leicht)

Die Python-Bibliothek random bietet Funktionen zum Erzeugen von Zufallszahlen.
Mit random.randint(1, 8) erzeugen wir eine zufällige ganze Zahl zwischen
1 und 8 (einschließlich).

Aufgabe:
Schreibe ein Programm, das eine Zufallszahl zwischen 1 und 8 erzeugt
und mithilfe von if, elif und else überprüft, in welchen Wertebereich
die Zahl fällt.

Die Wertebereiche sind:
a) 6 bis 8
b) 3 bis 5
c) 1 bis 2

Wichtig:
Die drei Intervalle decken alle ganzen Zahlen von 1 bis 8 ab.
Es gibt keine Lücken oder Überschneidungen.
Jede mögliche Zufallszahl gehört somit zu genau einem Wertebereich.

Verwende für die Ausgabe einen f-String.

Beispielausgabe:
Die gewürfelte Zahl 7 liegt im Wertebereich a.
"""

import random

# Zufallszahl zwischen 1 und 8 (einschließlich)
random_number = random.randint(1, 8)
