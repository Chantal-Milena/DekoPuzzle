
# Deko Puzzle - main program (Version 2)
# 6 NFC readers on a 6-port hub instead of an 8-port multiplexer.
# The 6 readers are connected to hub ports 0-5, the hub to I2C 1.
# The Modulino Pixels are connected separately to I2C 0 (detected automatically).
# Improvements with help from Simon.

from time import sleep_ms, ticks_ms, ticks_diff

from machine import I2C, Pin
from modulino import ModulinoPixels
from pn532 import PN532, TCA9548A, CardWatcher, PN532Error

# Lets us write the UIDs below as readable hex text
from binascii import unhexlify


# Hub on I2C 1: pin D5 = SCL, pin D6 = SDA
bus = I2C(1, scl=Pin("D5"), sda=Pin("D6"), freq=100_000)

# Check at startup: is the hub a real multiplexer?
# A multiplexer answers with an address between 0x70 and 0x77.
# A passive splitter (without a chip) shows the readers directly (0x24).
# That does NOT work, because all PN532 readers have the same address.
adressen = bus.scan()
print("Gefundene I2C-Adressen:", [hex(a) for a in adressen])
hub_adresse = None
for a in adressen:
    if 0x70 <= a <= 0x77:
        hub_adresse = a
if hub_adresse is None:
    print("ACHTUNG: kein Multiplexer gefunden! Hub-Kabel an I2C 1 pruefen.")
    if 0x24 in adressen:
        print(
            "Leser direkt sichtbar -> Hub ist ein passiver Verteiler, das geht nicht."
        )
    # Stop here, the program cannot work without the hub
    raise SystemExit

# Reset the hub at startup (close all ports).
# The hub remembers the last open port, even after a soft reset.
bus.writeto(hub_adresse, b"\x00")

hub = TCA9548A(bus, hub_adresse)
pixels = ModulinoPixels()

# Correct tag for each field: position in the list = hub port = base (field)
LOESUNG = [
    unhexlify("BA8E689D"),  # Base 0
    unhexlify("170BF0BD"),  # Base 1
    unhexlify("9A675B9D"),  # Base 2
    unhexlify("EA905E9D"),  # Base 3
    unhexlify("2BEF6E77"),  # Base 4
    unhexlify("7BD67C72"),  # Base 5
]

# Start each reader separately.
# A missing or broken reader does not stop the whole program.
watchers = []
for port in range(6):
    try:
        watchers.append(CardWatcher(PN532(hub.get_port(port))))
        print("Base %d: Leser OK" % port)
    except (PN532Error, OSError) as fehler:
        print("Base %d: KEIN Leser (%s)" % (port, fehler))
        watchers.append(None)

korrekt = []  # Bases (fields) that currently have the correct piece

# A piece only counts as removed after this time (avoids false alarms)
WEG_ZEIT_MS = 1000
aktuelle_uid = [None] * 6  # Last UID detected on each base
weg_seit = [None] * 6  # Time of the REMOVED message for each base


def alle_leds(r, g, b):
    for i in range(8):
        pixels.set_rgb(i, r, g, b, 20)
    pixels.show()


def zeige_fortschritt():
    pixels.clear_all()
    for i in range(min(len(korrekt), 8)):
        pixels.set_rgb(i, 0, 0, 255, 20)
    pixels.show()


def blinken(r, g, b):
    for _ in range(3):
        alle_leds(r, g, b)
        sleep_ms(150)
        pixels.clear_all()
        pixels.show()
        sleep_ms(150)
    zeige_fortschritt()


zeige_fortschritt()
print("Warte auf Puzzleteile...")

while True:
    for base in range(6):
        watcher = watchers[base]

        # Skip a base without a reader
        if watcher is None:
            continue

        # update() checks the reader without waiting.
        # It returns ARRIVED (piece placed), REMOVED (piece taken away) or None.
        try:
            event = watcher.update()
        except (PN532Error, OSError) as fehler:
            # e.g. loose cable: print a message and try again next time
            print("Base %d: Lesefehler %s" % (base, fehler))
            continue

        if event == CardWatcher.ARRIVED:
            uid = watcher.target.uid

            # Same piece was only gone for a moment -> ignore
            if weg_seit[base] is not None and uid == aktuelle_uid[base]:
                weg_seit[base] = None
                continue
            weg_seit[base] = None
            aktuelle_uid[base] = uid

            richtig = uid == LOESUNG[base]
            print(
                "Base %d: UID %s -> %s"
                % (base, watcher.target.uid_hex, "RICHTIG" if richtig else "FALSCH")
            )

            if richtig:
                if base not in korrekt:
                    korrekt.append(base)
                blinken(0, 255, 0)
            else:
                if base in korrekt:
                    korrekt.remove(base)
                blinken(255, 0, 0)

            print("Korrekt: %d/6 %s" % (len(korrekt), korrekt))
            if len(korrekt) == 6:
                print("Puzzle geloest!")

        elif event == CardWatcher.REMOVED:
            # Do NOT count as removed yet, only remember the time
            if weg_seit[base] is None:
                weg_seit[base] = ticks_ms()

        # Only remove the piece after it has been gone for WEG_ZEIT_MS
        if (
            weg_seit[base] is not None
            and ticks_diff(ticks_ms(), weg_seit[base]) > WEG_ZEIT_MS
        ):
            weg_seit[base] = None
            aktuelle_uid[base] = None
            print("Base %d: Teil entfernt" % base)
            if base in korrekt:
                korrekt.remove(base)
                zeige_fortschritt()
                print("Korrekt: %d/6 %s" % (len(korrekt), korrekt))

    sleep_ms(50)
