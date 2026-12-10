"""
Read the UID of an NFC tag, for example to fill the LOESUNG list in WandPuzzle.py.

How to use:
1. Connect ONE PN532 reader directly to I2C 1 (without the hub).
   The PN532 must be set to I2C mode.
2. Run this file and hold a tag to the reader.
3. Copy the printed UID into LOESUNG in WandPuzzle.py.

Based on an example from the pn532 library.
"""

from time import sleep_ms

from machine import I2C
from pn532 import PN532

i2c = I2C(1)
nfc = PN532(i2c)

ic, version, revision, _ = nfc.firmware_version()
print("Found PN5%02X, firmware %d.%d" % (ic, version, revision))
print("Waiting for a card...")

last_uid = None
while True:
    target = nfc.read_passive_target(timeout_ms=500)
    if target is None:
        last_uid = None
        continue
    if target.uid != last_uid:
        print("Card found:", target)
        last_uid = target.uid
    sleep_ms(200)
