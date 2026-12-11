"""
AUFGABE 4: Alle 10 LEDs steuern

Schalte alle LEDs in derselben Farbe ein.
"""

import machine
from neopixel import NeoPixel

PIN_NR = 16
ANZAHL_LEDS = 10
data_pin = machine.Pin(PIN_NR, machine.Pin.OUT)
leds = NeoPixel(data_pin, ANZAHL_LEDS)

farbe = (0, 100, 255)

for i in range(ANZAHL_LEDS):
    leds[i] = farbe

leds.write()
