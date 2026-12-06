"""
Aufgabe 1 (leicht):
Ein Hostname soll automatisch angepasst werden.

Ist die Länge des Hostnamens durch 4 teilbar, wird der komplette
Hostname umgedreht.

Andernfalls bleibt der Hostname unverändert.

Verwende:
- len()
- %
- Slicing

Beispiel:
----------
Host: BACKUP
Ergebnis: BACKUP

Host: WEB1
Ergebnis: 1BEW

Host: SERVER01
Ergebnis: 10REVRES
"""

hostname = "webdev"


"""
Aufgabe 2 (mittel):
Zwei Server werden zu einem Cluster zusammengeführt.

Gib zwei Servernamen ein, die durch ein Leerzeichen getrennt sind (input).

Vertausche anschließend die ersten beiden Zeichen der beiden
Servernamen.

Verwende String-Slicing.

Beispiel:
----------
Eingabe:
web01 db01

Ausgabe:
dbb01 web01

Eingabe:
alpha backup

Ausgabe:
bapha alckup
"""
# eingabe = input("Bitte geben Sie zwei Servernamen ein: ")


"""
Aufgabe 3 (mittel):
Ein Dateiname soll automatisch erweitert werden.

Ist der Dateiname kürzer als 3 Zeichen,
bleibt er unverändert.

Endet der Dateiname bereits auf "log",
füge "1" an.

Andernfalls füge "log" an.

Verwende:
- len()
- endswith()

Beispiel:
----------
Eingabe: ab
Ausgabe: ab

Eingabe: backup
Ausgabe: backuplog

Eingabe: systemlog
Ausgabe: systemlog1
"""
# dateiname = input("Bitte geben Sie einen Dateinamen ein: ")


"""
Aufgabe 4 (schwer):
Ein Lizenzschlüssel soll geprüft werden.

Enthalten die ersten vier Zeichen mindestens zwei Großbuchstaben,
wird der komplette Schlüssel in Großbuchstaben ausgegeben.

Andernfalls bleibt er unverändert.

Verwende:
- Slicing
- isupper() => true, wenn der Buchstabe groß ist
- eine Zählvariable
- if

Beispiel:
----------
Eingabe: PyThon123
Ausgabe: PYTHON123

Eingabe: Python123
Ausgabe: Python123

Eingabe: ABcd-4711
Ausgabe: ABCD-4711
"""
