# Deko Puzzle

Ein interaktives Wandpuzzle für Seniorinnen und Senioren mit 8 Feldern.
Mit NFC-Tags wird erkannt, ob die Puzzleteile richtig liegen.

Unter jedem Teil klebt ein NFC-Tag und hinter jedem Feld ist ein Lesegerät.
Die LEDs vom Modulino Pixels zeigen an, ob ein Teil richtig ist.

Projekt im Studiengang Digital Design, OST – Informatikseminar 1, HS26

Team: Gruppe 7 – Amy, Chantal und Yanick

## Material
- Board mit MicroPython
- 8 NFC-Lesegeräte PN532
- I2C-Multiplexer TCA9548A
- Modulino Pixels
- 8 NFC-Tags

## Aufbau
Das Puzzle hat 8 Felder (0–7). Jedes Lesegerät ist am Multiplexer
am Port mit der gleichen Nummer angeschlossen, also Feld 0 an Port 0 usw.
Den Multiplexer brauchen wir, weil alle PN532 die gleiche I2C-Adresse haben.

## Logik
Das Programm schaut die ganze Zeit bei allen Feldern, ob ein Teil hingelegt wird.

- Wenn das Teil richtig ist, blinken die LEDs grün.
- Wenn es falsch ist, blinken sie rot.
- Für jedes richtige Teil leuchtet danach eine LED blau.
- Wenn alle 8 Teile richtig sind, steht im Terminal «Puzzle gelöst!».

Welches Teil auf welches Feld gehört, steht im Code in `LOESUNG`.

## Tags auslesen
Bevor das Puzzle funktioniert, muss man zuerst alle Tags auslesen.
Jeder Tag hat eine eigene Nummer (UID).

1. Das Programm starten und ein Puzzleteil auf ein Lesegerät legen.
   Im Terminal steht dann die UID, z. B. `Base 1: UID 170bf0bd`.
2. Die UID aufschreiben, zusammen mit dem Feld, auf das das Teil gehört.
3. Das mit allen 8 Teilen machen.
4. Die UIDs umschreiben, z. B. `170bf0bd` zu `b'\x17\x0b\xf0\xbd'`.
5. Alle UIDs beim richtigen Port in `LOESUNG` eintragen.

## Installation
1. Die Bibliotheken `pn532` und `modulino` auf das Board laden.
2. `WandPuzzle.py` auf das Board kopieren.
3. Das Programm starten.
