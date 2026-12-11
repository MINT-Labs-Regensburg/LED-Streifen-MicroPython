"""
OPTIONAL FÜR FORTGESCHRITTENE: Taster und LED-Streifen

Bei gedrücktem Taster leuchtet der Streifen, sonst ist er aus.
Der Taster liegt zwischen GP15 und 3V3.
"""

import machine
import time
from neopixel import NeoPixel

PIN_NR = 16
ANZAHL_LEDS = 10
data_pin = machine.Pin(PIN_NR, machine.Pin.OUT)
leds = NeoPixel(data_pin, ANZAHL_LEDS)
taster = machine.Pin(15, machine.Pin.IN, machine.Pin.PULL_DOWN)

farbe = (0, 100, 255)
aus = (0, 0, 0)

while True:
    if taster.value():
        for i in range(ANZAHL_LEDS):
            leds[i] = farbe
    else:
        for i in range(ANZAHL_LEDS):
            leds[i] = aus

    leds.write()
    time.sleep(0.02)
