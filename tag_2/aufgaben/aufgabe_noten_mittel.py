"""
MITTEL

**Aufgabe: Statistik über Studentenleistungen**

Du bist ein Dozent an einer Universität und möchtest die Leistungen deiner Studenten in einem Kurs analysieren. Du hast eine Liste von Noten (zwischen 0 - 100) für jeden Studenten in deinem Kurs. Deine Aufgabe ist es, verschiedene Statistiken über die Noten zu berechnen.

Gegeben ist eine Liste `noten`, die die Noten der Studenten enthält:

noten = [80, 90, 75, 85, 95, 65, 70, 88, 92, 83]


1. Berechne den Durchschnitt (Mittelwert) der Noten. Nutze dazu len(noten) und sum(noten)
2. Finde die höchste und niedrigste Note in der Liste.
3. Bestimme die Anzahl der Studenten, die eine Note über 90 erreicht haben.
4. Erstelle eine neue Liste `passing_grades`, die nur die Noten enthält, die größer oder gleich 70 sind.
5. Konvertiere alle Noten in Buchstaben (A, B, C, D, F) basierend auf folgender Skala:
   - A: 90-100
   - B: 80-89
   - C: 70-79
   - D: 60-69
   - F: weniger als 60


Durchschnitt: 82.3
Höchste Note: 95
Niedrigste Note: 65
Anzahl der Noten über 90: 2
Noten über oder gleich 70: [80, 90, 75, 85, 95, 70, 88, 92, 83]
Noten in Buchstaben: ['B', 'A', 'C', 'B', 'A', 'D', 'C', 'B', 'A', 'B']

"""
