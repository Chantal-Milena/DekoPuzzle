# Deko Puzzle

An interactive wall puzzle for senior residents in a care home. Each puzzle piece contains an NFC tag. Readers behind the wooden board check if a piece is on the right field, and LEDs show the result.

*Informatikseminar 1 (HS26), OST, Group 7: Amy, Chantal, Yanick*

## Deko Puzzle on the wall
<img width="2048" height="1366" alt="hero-shot" src="https://github.com/user-attachments/assets/7da3551f-e980-4c1d-ab9a-edfd50832384" />

The puzzle is designed for 8 pieces. The current version runs with 6.

## How it works

1. A person places a puzzle piece on a field.
2. The NFC reader behind the field reads the tag in the piece.
3. The microcontroller checks if it is the right piece for this field.
4. The LEDs give feedback:
   - **Correct:** blink green 3 times
   - **Wrong:** blink red 3 times
   - **Progress:** one blue LED for each correct piece

## Hardware

- Arduino Nano ESP32 (runs the MicroPython code)
- 6× PN532 NFC reader (one behind each field)
- 6× NFC tag (one in each puzzle piece)
- I2C multiplexer hub (connects all readers)
- Arduino Modulino Pixels (8 LEDs)

```mermaid
flowchart LR
    T["NFC tags"] -.-> R["6× NFC reader"]
    R --> H["I2C hub"]
    H -- "I2C 1 (D5/D6)" --> M["Arduino Nano ESP32"]
    M -- "I2C 0" --> P["Modulino Pixels"]
```

All readers have the same address, so they cannot share one cable directly. The hub switches between them, so the microcontroller talks to one reader at a time.

## How the code works

**Setup (runs once)**
- Connect to the hub and start the 6 readers. If one reader is missing, the others still work.
- `LOESUNG` is the list of correct tag IDs. Position 0 is field 0, position 1 is field 1, and so on. In the code, a field is called *Base*.
- The tag IDs were read once with `read_tags.py` and then written into this list.

```python
LOESUNG = [
    unhexlify("BA8E689D"),  # Base 0
    unhexlify("170BF0BD"),  # Base 1
    ...
]
```

**Main loop (runs forever)**
- Every 50 ms, the code checks all readers one after another.
- When a piece is placed, its ID is compared with `LOESUNG`. Then the LEDs blink green or red.
- When a piece is removed, it only counts as removed after 1 second. This prevents false alarms when a reader loses the tag for a moment.

## How to run

1. Install MicroPython on the Arduino Nano ESP32.
2. Copy `WandPuzzle.py` onto the board and save it as `main.py`, so it starts automatically.
3. Copy `pn532.py` and the `modulino` library onto the board.
4. Restart the board. The puzzle starts automatically.
