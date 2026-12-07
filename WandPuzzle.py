

from time import sleep_ms

from machine import I2C
from modulino import ModulinoPixels
from pn532 import PN532, TCA9548A, CardWatcher



MUX_I2C_ID = 1  #Das der Multiplexer an I2C 1 hängt. Braucht es das? Ist es richtig?

# Zuordnung der Richtigen Chips
LOESUNG = {
    0: b'\xba\x8eh\x9d',      
    1: b'\x17\x0b\xf0\xbd',   
    2: b'\x9ag[\x9d',         
    3: b'\xea\x90^\x9d',      
    4: b'+\xefnw',            
    5: b'{\xd6|r',            
}


mux = TCA9548A(I2C(MUX_I2C_ID, freq=100_000))
pixels = ModulinoPixels()  

watchers = {port: CardWatcher(PN532(mux.get_port(port))) for port in LOESUNG}

korrekt = []  #Liste für die Korrekt zugewiesenen Chips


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
    for port, watcher in watchers.items():
        event = watcher.update() #Braucht es das?

        if event == CardWatcher.ARRIVED:
            uid = watcher.target.uid
            richtig = (uid == LOESUNG[port])
            print("Base %d: UID %s -> %s"
                  % (port, watcher.target.uid_hex, "RICHTIG" if richtig else "FALSCH"))

            if richtig:
                if port not in korrekt:
                    korrekt.append(port)
                blinken(0, 255, 0)
            else:
                if port in korrekt:
                    korrekt.remove(port)
                blinken(255, 0, 0)

            print("Korrekt: %d/%d %s" % (len(korrekt), len(LOESUNG), korrekt))
            if len(korrekt) == len(LOESUNG):
                print("Puzzle gelöst!")

        elif event == CardWatcher.REMOVED:
            print("Base %d: Teil entfernt" % port)
            if port in korrekt:
                korrekt.remove(port)
                zeige_fortschritt()
                print("Korrekt: %d/%d %s" % (len(korrekt), len(LOESUNG), korrekt))

    sleep_ms(50)
