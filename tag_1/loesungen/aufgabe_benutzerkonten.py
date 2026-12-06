MAX_BENUTZERKONTEN = 100

anzahl = input("Bitte geben Sie die Anzahl der Benutzerkonten ein: ")
anzahl = int(anzahl)

if anzahl <= MAX_BENUTZERKONTEN:
    print("Es können weitere Benutzerkonten angelegt werden.")
else:
    print("Das Benutzerlimit wurde überschritten.")
