"""
AUFGABE 3: Farben programmieren

Zeige nacheinander Rot, Grün und Blau auf der ersten LED des Streifens.
"""

import machine
import time
from neopixel import NeoPixel

PIN_NR = 16
ANZAHL_LEDS = 10
data_pin = machine.Pin(PIN_NR, machine.Pin.OUT)
leds = NeoPixel(data_pin, ANZAHL_LEDS)

farben = [
    (255, 0, 0),  # Rot
    (0, 255, 0),  # Grün
    (0, 0, 255),  # Blau
]

for farbe in farben:
    leds[0] = farbe
    leds.write()
    time.sleep(1)

leds[0] = (0, 0, 0)
leds.write()
