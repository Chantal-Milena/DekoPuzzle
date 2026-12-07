# Deko Puzzle

An interactive wall puzzle for seniors with 8 fields.
NFC tags are used to detect whether the puzzle pieces are placed correctly.

Each piece has an NFC tag attached to its underside, and there is a reader behind each field.
The LEDs on the Modulino Pixels show whether a piece is correct.

Project in the Digital Design degree programme, OST – Informatikseminar 1, HS26

Team: Group 7 – Amy, Chantal and Yanick

## Materials
- Board with MicroPython
- 8 PN532 NFC readers
- TCA9548A I2C multiplexer
- Modulino Pixels
- 8 NFC tags

## Setup
The puzzle has 8 fields (0–7). Each reader is connected to the multiplexer
port with the same number, so field 0 goes to port 0, and so on.
We need the multiplexer because all PN532 readers have the same I2C address.

## Logic
The program continuously checks all fields to see if a piece has been placed.

- If the piece is correct, the LEDs flash green.
- If it is wrong, they flash red.
- After that, one LED lights up blue for each correct piece.
- When all 8 pieces are correct, the terminal shows «Puzzle gelöst!» (Puzzle solved!).

Which piece belongs on which field is defined in `LOESUNG` in the code.

## Reading the tags
Before the puzzle works, you first need to read all the tags.
Each tag has its own number (UID).

1. Start the program and place a puzzle piece on a reader.
   The terminal then shows the UID, e.g. `Base 1: UID 170bf0bd`.
2. Write down the UID together with the field the piece belongs on.
3. Repeat this for all 8 pieces.
4. Convert the UIDs, e.g. `170bf0bd` to `b'\x17\x0b\xf0\xbd'`.
5. Enter each UID at the correct port in `LOESUNG`.

## Installation
1. Upload the `pn532` and `modulino` libraries to the board.
2. Copy `WandPuzzle.py` to the board.
3. Start the program.
