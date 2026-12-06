"""
Aufgabe (mittel)

Ein Netzwerkmonitor hat die Anzahl empfangener und gesendeter
Pakete pro Minute aufgezeichnet.

Vergleiche beide Listen.

Gib für jede Minute aus, ob mehr Pakete empfangen oder mehr Pakete
gesendet wurden. Sind beide Werte gleich, gib "gleich viele" aus.

Verwende:
- for
- enumerate()
- if / elif / else

Beispiel:

Empfangen:
[120, 95, 180, 75]

Gesendet:
[100, 110, 180, 90]

Ausgabe:
Minute 1: mehr empfangen
Minute 2: mehr gesendet
Minute 3: gleich viele
Minute 4: mehr gesendet
"""

received = [120, 95, 180, 75]
sent = [100, 110, 180, 90]
