noten = [80, 90, 75, 85, 95, 65, 70, 88, 92, 83]

# 1. Berechne den Durchschnitt (Mittelwert) der Noten.
durchschnitt = sum(noten) / len(noten)
print("Durchschnitt:", durchschnitt)

# 2. Finde die höchste und niedrigste Note in der Liste.
max_note = max(noten)
min_note = min(noten)
print("Höchste Note:", max_note)
print("Niedrigste Note:", min_note)

# 3. Bestimme die Anzahl der Studenten, die eine Note über 90 erreicht haben.
anzahl_über_90 = 0
for note in noten:
    if note > 90:
        anzahl_über_90 += 1
print("Anzahl der Noten über 90:", anzahl_über_90)

# 4. Erstelle eine neue Liste `passing_grades`, die nur die Noten enthält, die größer oder gleich 70 sind.
passing_grades = []
for note in noten:
    if note >= 70:
        passing_grades.append(note)
print("Noten über oder gleich 70:", passing_grades)

# 5. Konvertiere alle Noten in Buchstaben (A, B, C, D, F) basierend auf einer Skala.
noten_in_buchstaben = []
for note in noten:
    if note >= 90:
        noten_in_buchstaben.append("A")
    elif note >= 80:
        noten_in_buchstaben.append("B")
    elif note >= 70:
        noten_in_buchstaben.append("C")
    elif note >= 60:
        noten_in_buchstaben.append("D")
    else:
        noten_in_buchstaben.append("F")
print("Noten in Buchstaben:", noten_in_buchstaben)
