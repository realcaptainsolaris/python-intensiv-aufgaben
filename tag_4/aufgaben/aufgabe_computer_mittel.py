"""
MITTEL
Aufgabe: Einen Computer mit Prozessor entwickeln

Ein Computer besitzt einen Prozessor. Wir modellieren diese
Beziehung mithilfe von Komposition.

1. Klasse Processor

   Erstelle eine Klasse mit folgenden Attributen:
   - manufacturer (Hersteller)
   - cores (Anzahl der Prozessorkerne)

   Erstelle eine Methode show_info(), die beide Werte ausgibt.

2. Klasse Computer

   Erstelle eine Klasse mit folgenden Attributen:
   - name (Computername)
   - processor (ein Processor-Objekt)

   Der Konstruktor soll ein bereits erzeugtes Processor-Objekt
   entgegennehmen und in self.processor speichern.

   Erstelle eine Methode show_info(), die den Computernamen
   und die Informationen des Prozessors ausgibt.

3. Prozessor aufrüsten

   Erstelle eine Methode upgrade_processor(), die ein neues
   Processor-Objekt entgegennimmt und den bisherigen
   Prozessor ersetzt.

4. Hauptprogramm

   Verwende folgende Instanziierungen und Methodenaufrufe:

   processor = Processor("Intel", 4)
   computer = Computer(name="Office-PC", processor=processor)

   computer.show_info()

   new_processor = Processor("AMD", 8)
   computer.upgrade_processor(new_processor)

   computer.show_info()

Beispielausgabe:

Computer: Office-PC
Prozessor: Intel
Kerne: 4

Computer: Office-PC
Prozessor: AMD
Kerne: 8
"""
