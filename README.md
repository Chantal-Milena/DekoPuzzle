# Deko Puzzle

Ein interaktives Puzzle mit 8 Feldern, das mit NFC-Tags erkennt,
ob die Puzzleteile richtig liegen.

Unter jedem Teil klebt ein NFC-Tag. Jedes Feld hat ein eigenes Lesegerät.
Ein Modulino Pixels zeigt den Fortschritt an: Pro richtig gelegtem Teil
leuchtet eine LED grün.

Projekt im Studiengang Digital Design, OST – Informatikseminar 1, HS26
Team: Gruppe 7 - Amy, Chantal und Yanick

## Skizze
![Skizze des Aufbaus](skizze.jpg)

## Material
- Board mit MicroPython
- 8 NFC-Lesegeräte PN532 (im I2C-Modus)
- I2C-Multiplexer mit 8 Ports (TCA9548A)
- Modulino Pixels (8 LEDs)
- 8 NFC-Tags (einer pro Puzzleteil)

## Aufbau
Das Puzzle hat 8 Felder (0–7), angeordnet in 4 Reihen mit je 2 Feldern.
Unter jedem Feld liegt ein Lesegerät.
Jedes Lesegerät ist am Port mit derselben Nummer am Multiplexer angeschlossen:
Feld 0 an Port 0, Feld 1 an Port 1 usw.
Der Multiplexer ist nötig, weil alle PN532 dieselbe I2C-Adresse haben.
Der Modulino Pixels ist direkt am Board angeschlossen.

## Logik
Für alle Ports:
1. Den Tag auf dem Feld lesen.
2. Ist die UID gleich der richtigen UID aus der Liste `tags`:
   «korrekt» ausgeben und in `korrekte_tags` für diesen Port `True` speichern.
3. Sonst: «inkorrekt» ausgeben und `False` speichern.

Fortschritt anzeigen:
Alle `True` in der Liste `korrekte_tags` zählen.
So viele LEDs leuchten auf dem Pixels grün.

Beispiel:

| Port | Tag (richtige UID) | Korrekt |
|------|--------------------|---------|
| 0    | 0x45               | False   |
| 1    | 0x89               | True    |
| …    | …                  | …       |

→ Fortschritt: 1 LED leuchtet grün.

## Installation
1. Die Bibliotheken `pn532` und `modulino` auf das Board laden.
2. `main.py` auf das Board kopieren.
3. Das Programm starten.

## Lösung anpassen
Die richtigen UIDs stehen im Code in der Liste `tags`,
eine Zeile pro Port.
1. Mit `Test_Lesegeraet.py` den Tag eines Puzzleteils auslesen.
2. Die UID, z. B. `170BF0BD`, umschreiben zu `b'\x1# DekoPuzzle
Informatikseminar 1 - Prototyp Projekt
