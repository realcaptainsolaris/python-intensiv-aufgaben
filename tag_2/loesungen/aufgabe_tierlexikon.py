tier = {"tierart": "Delfin", "lebensraum": "Meer", "nahrung": "Fische"}

print(tier)

print(tier["tierart"])
print(tier["lebensraum"])

tier["nahrung"] = "Fische und Tintenfische"

tier["klasse"] = "Säugetiere"

for schluessel, wert in tier.items():
    print(f"{schluessel}: {wert}")
