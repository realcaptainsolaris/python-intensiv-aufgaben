lebensmittel = ["Brot", "Milch", "Eier", "Butter", "Käse"]

print("Einkaufsliste:", lebensmittel)

print("Erstes Lebensmittel:", lebensmittel[0])
print("Letztes Lebensmittel:", lebensmittel[-1])

lebensmittel.append("Äpfel")
lebensmittel.remove("Eier")
lebensmittel[1] = "Joghurt"

print("Anzahl Lebensmittel:", len(lebensmittel))

print("Meine Einkaufsliste:")
for produkt in lebensmittel:
    print(produkt)

# Zusatzaufgabe
lebensmittel.sort()
print("Alphabetisch sortiert:", lebensmittel)
