"""
AUFGABE 3: Alle 10 LEDs steuern

Schalte alle LEDs in derselben Farbe ein.
"""

import machine
from neopixel import NeoPixel

LED_GP = 16
ANZAHL_LEDS = 10
pin = machine.Pin(LED_GP, machine.Pin.OUT)
leds = NeoPixel(pin, ANZAHL_LEDS)

farbe = (0, 100, 255)

for i in range(ANZAHL_LEDS):
    leds[i] = farbe

leds.write()
