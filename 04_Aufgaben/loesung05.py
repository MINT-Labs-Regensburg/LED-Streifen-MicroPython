"""
AUFGABE 5: Einfaches Lauflicht

Lass eine LED in einer Farbe von links nach rechts laufen.
"""

import machine
import time
from neopixel import NeoPixel

PIN_NR = 16
ANZAHL_LEDS = 10
data_pin = machine.Pin(PIN_NR, machine.Pin.OUT)
leds = NeoPixel(data_pin, ANZAHL_LEDS)

farbe = (0, 100, 255)
aus = (0, 0, 0)

while True:
    for i in range(ANZAHL_LEDS):
        for j in range(ANZAHL_LEDS):
            leds[j] = aus
        leds[i] = farbe
        leds.write()
        time.sleep(0.1)
