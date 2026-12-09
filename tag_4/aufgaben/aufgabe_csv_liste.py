"""
Aufgabe: Produktdaten importieren

Ein Warenwirtschaftssystem erhält mehrere Produktdatensätze
als Strings. Aus jedem String soll ein Product-Objekt entstehen.

Gegeben sind folgende Daten:

product_data = [
    "Keyboard;49.90;10",
    "Mouse;19.90;25",
    "Monitor;249.00;5",
    "USB-C Cable;9.90;50",
]

1. Erstelle eine Klasse Product mit den Attributen:
   - name (str)
   - price (float)
   - quantity (int)

2. Implementiere eine Methode show_info(), die den Namen,
   den Preis und die Lagermenge eines Produkts ausgibt.

3. Erstelle außerhalb der Klasse eine leere Liste products.

4. Iteriere mit einer for-Schleife über product_data.

   In jeder Iteration soll:
   - Der String mit split(";") zerlegt werden.
   - Der Preis in float umgewandelt werden.
   - Die Menge in int umgewandelt werden.
   - Ein neues Product-Objekt erzeugt werden.
   - Das Objekt in products gespeichert werden.

5. Iteriere anschließend über die Liste products
   und rufe für jedes Objekt show_info() auf.

Erwartete Ausgabe:

Produkt: Keyboard | Preis: 49.90 € | Menge: 10
Produkt: Mouse | Preis: 19.90 € | Menge: 25
Produkt: Monitor | Preis: 249.00 € | Menge: 5
Produkt: USB-C Cable | Preis: 9.90 € | Menge: 50

Hinweis:
Jeder Datensatz erzeugt eine eigene Instanz der Klasse Product.
Die Liste products enthält anschließend vier Product-Objekte.
Eine Fehlerbehandlung ist nicht erforderlich.
"""
