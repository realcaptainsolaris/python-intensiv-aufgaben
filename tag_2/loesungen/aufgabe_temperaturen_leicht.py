temperaturen = [18, 21, 19, 24, 22]

print("Temperaturen:", temperaturen)
print("Erste Temperatur:", temperaturen[0])
print("Letzte Temperatur:", temperaturen[-1])

temperaturen.append(25)

temperaturen[1] = 23

print("Anzahl Messwerte:", len(temperaturen))

print("Höchste Temperatur:", max(temperaturen))
print("Niedrigste Temperatur:", min(temperaturen))

durchschnitt = sum(temperaturen) / len(temperaturen)

print(f"Durchschnitt: {durchschnitt:.2f} °C")
