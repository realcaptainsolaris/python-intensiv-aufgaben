messwerte = [12, 45, 8, 67, 23, 5, 89, 34]

gueltige_werte = []

for wert in messwerte:
    if wert >= 10 and wert <= 50:
        gueltige_werte.append(wert)

print("Gültige Messwerte:", gueltige_werte)
